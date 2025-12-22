"""
Data Migration Script: SQLite to Django
========================================
Migrates data from the existing kerala_elections_2025.db to Django models.

Usage:
    cd backend
    conda activate kerala-django
    python scripts/migrate_data.py
"""

import os
import sys
import sqlite3
from pathlib import Path

# Setup Django environment
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kerala_elections.settings')

import django
django.setup()

from django.db import transaction
from elections.models import Alliance, Party, District, LocalBody, Ward, Result


# Source database path
SOURCE_DB = BASE_DIR.parent / 'kerala_elections_2025.db'

# Alliance configurations from Flask backend
ALLIANCE_CONFIG = {
    'UDF': {
        'name': 'United Democratic Front',
        'color': '#1188EE',
        'parties': ['INC', 'IUML', 'KC', 'RSP', 'KC(Jacob)', 'CMPCC(CPJ)', 'KDP', 'KPA', 'AIFB', 'KC(J)']
    },
    'LDF': {
        'name': 'Left Democratic Front',
        'color': '#CC2222',
        'parties': ['CPI(M)', 'CPI', 'KC(M)', 'RJD', 'JD(S)', 'KC(B)', 'INL', 'CON(S)', 'JKC', 'NCP', 'KC(ST)']
    },
    'NDA': {
        'name': 'National Democratic Alliance',
        'color': '#FF7722',
        'parties': ['BJP', 'BDJS', 'LJP', 'SS', 'NPP']
    },
    'OTH': {
        'name': 'Others',
        'color': '#888888',
        'parties': []  # Will include IND and any unassigned parties
    }
}


def get_source_connection():
    """Get SQLite connection to source database"""
    if not SOURCE_DB.exists():
        raise FileNotFoundError(f"Source database not found: {SOURCE_DB}")
    
    conn = sqlite3.connect(str(SOURCE_DB))
    conn.row_factory = sqlite3.Row
    return conn


def migrate_alliances():
    """Create alliance records"""
    print("\n=== Migrating Alliances ===")
    created = 0
    
    for code, config in ALLIANCE_CONFIG.items():
        alliance, was_created = Alliance.objects.get_or_create(
            code=code,
            defaults={
                'name': config['name'],
                'color': config['color']
            }
        )
        if was_created:
            created += 1
            print(f"  Created: {alliance}")
    
    print(f"  Total: {Alliance.objects.count()} alliances ({created} new)")
    return Alliance.objects.count()


def migrate_parties(conn):
    """Create party records from unique party codes in results"""
    print("\n=== Migrating Parties ===")
    
    cursor = conn.execute('SELECT DISTINCT party_code FROM results ORDER BY party_code')
    party_codes = [row['party_code'] for row in cursor.fetchall()]
    
    # Build alliance lookup
    alliance_lookup = {}
    for alliance_code, config in ALLIANCE_CONFIG.items():
        for party in config['parties']:
            alliance_lookup[party] = alliance_code
    
    created = 0
    for code in party_codes:
        alliance_code = alliance_lookup.get(code, 'OTH')
        alliance = Alliance.objects.get(code=alliance_code)
        
        party, was_created = Party.objects.get_or_create(
            code=code,
            defaults={
                'name': code,  # Will be updated if we have full names
                'alliance': alliance
            }
        )
        if was_created:
            created += 1
    
    print(f"  Total: {Party.objects.count()} parties ({created} new)")
    return Party.objects.count()


def migrate_districts(conn):
    """Migrate districts"""
    print("\n=== Migrating Districts ===")
    
    cursor = conn.execute('SELECT * FROM districts ORDER BY district_number')
    rows = cursor.fetchall()
    
    created = 0
    for row in rows:
        district, was_created = District.objects.get_or_create(
            code=row['district_code'],
            defaults={
                'name': row['district_name'],
                'number': row['district_number']
            }
        )
        if was_created:
            created += 1
    
    print(f"  Total: {District.objects.count()} districts ({created} new)")
    return District.objects.count()


def migrate_local_bodies(conn):
    """Migrate local bodies"""
    print("\n=== Migrating Local Bodies ===")
    
    cursor = conn.execute('SELECT * FROM local_bodies ORDER BY lb_name')
    rows = cursor.fetchall()
    
    created = 0
    for row in rows:
        try:
            district = District.objects.get(code=row['district_code'])
            lb, was_created = LocalBody.objects.get_or_create(
                code=row['lb_code'],
                defaults={
                    'name': row['lb_name'],
                    'lb_type': row['lb_type'] or 'P',
                    'district': district,
                    'total_wards': row['total_wards'] or 0
                }
            )
            if was_created:
                created += 1
        except District.DoesNotExist:
            print(f"  Warning: District not found for {row['lb_code']}: {row['district_code']}")
    
    print(f"  Total: {LocalBody.objects.count()} local bodies ({created} new)")
    return LocalBody.objects.count()


def migrate_wards(conn):
    """Migrate wards"""
    print("\n=== Migrating Wards ===")
    
    cursor = conn.execute('SELECT * FROM wards ORDER BY ward_code')
    rows = cursor.fetchall()
    
    created = 0
    skipped = 0
    
    for row in rows:
        try:
            local_body = LocalBody.objects.get(code=row['lb_code'])
            ward, was_created = Ward.objects.get_or_create(
                code=row['ward_code'],
                defaults={
                    'name': row['ward_name'] or '',
                    'number': row['ward_number'],
                    'local_body': local_body,
                    'total_voters': row['total_voters'],
                    'total_polled': row['total_polled'],
                    'polling_percentage': row['polling_percentage']
                }
            )
            if was_created:
                created += 1
        except LocalBody.DoesNotExist:
            skipped += 1
    
    print(f"  Total: {Ward.objects.count()} wards ({created} new, {skipped} skipped)")
    return Ward.objects.count()


def migrate_results(conn):
    """Migrate election results"""
    print("\n=== Migrating Results ===")
    
    cursor = conn.execute('SELECT * FROM results ORDER BY ward_code, rank')
    rows = cursor.fetchall()
    
    # Pre-load lookups
    wards = {w.code: w for w in Ward.objects.all()}
    parties = {p.code: p for p in Party.objects.all()}
    
    created = 0
    skipped = 0
    batch = []
    batch_size = 1000
    
    for row in rows:
        ward = wards.get(row['ward_code'])
        party = parties.get(row['party_code'])
        
        if not ward:
            # Create ward on-the-fly if missing (from results table)
            lb_code = row['ward_code'][:6]
            try:
                local_body = LocalBody.objects.get(code=lb_code)
                ward_number = int(row['ward_code'][6:]) if row['ward_code'][6:].isdigit() else None
                ward = Ward.objects.create(
                    code=row['ward_code'],
                    name='',
                    number=ward_number,
                    local_body=local_body
                )
                wards[ward.code] = ward
            except (LocalBody.DoesNotExist, ValueError):
                skipped += 1
                continue
        
        if not party:
            skipped += 1
            continue
        
        result = Result(
            ward=ward,
            party=party,
            candidate_name_ml=row['candidate_name_malayalam'] or '',
            candidate_name_en=row['candidate_name_english'] or '',
            votes=row['votes'] or 0,
            rank=row['rank'],
            is_winner=bool(row['is_winner']),
            election_year=2025
        )
        batch.append(result)
        
        if len(batch) >= batch_size:
            Result.objects.bulk_create(batch, ignore_conflicts=True)
            created += len(batch)
            print(f"    Imported {created} results...")
            batch = []
    
    # Final batch
    if batch:
        Result.objects.bulk_create(batch, ignore_conflicts=True)
        created += len(batch)
    
    print(f"  Total: {Result.objects.count()} results ({created} new, {skipped} skipped)")
    return Result.objects.count()


def verify_migration(conn):
    """Verify migration counts"""
    print("\n=== Verification ===")
    
    # Source counts
    src_districts = conn.execute('SELECT COUNT(*) FROM districts').fetchone()[0]
    src_local_bodies = conn.execute('SELECT COUNT(*) FROM local_bodies').fetchone()[0]
    src_wards = conn.execute('SELECT COUNT(*) FROM wards').fetchone()[0]
    src_results = conn.execute('SELECT COUNT(*) FROM results').fetchone()[0]
    
    # Django counts
    django_districts = District.objects.count()
    django_local_bodies = LocalBody.objects.count()
    django_wards = Ward.objects.count()
    django_results = Result.objects.count()
    
    print(f"  Districts:    SQLite={src_districts}, Django={django_districts} {'✓' if src_districts == django_districts else '✗'}")
    print(f"  Local Bodies: SQLite={src_local_bodies}, Django={django_local_bodies} {'✓' if src_local_bodies == django_local_bodies else '✗'}")
    print(f"  Wards:        SQLite={src_wards}, Django={django_wards}")
    print(f"  Results:      SQLite={src_results}, Django={django_results}")
    
    # Alliance breakdown
    print("\n=== Alliance Summary ===")
    for alliance in Alliance.objects.all():
        party_count = alliance.parties.count()
        result_count = Result.objects.filter(party__alliance=alliance).count()
        print(f"  {alliance.code}: {party_count} parties, {result_count} results")


def main():
    """Main migration function"""
    print("=" * 60)
    print("Kerala Elections Data Migration: SQLite → Django")
    print("=" * 60)
    print(f"\nSource DB: {SOURCE_DB}")
    
    conn = get_source_connection()
    
    try:
        with transaction.atomic():
            migrate_alliances()
            migrate_parties(conn)
            migrate_districts(conn)
            migrate_local_bodies(conn)
            migrate_wards(conn)
            migrate_results(conn)
            verify_migration(conn)
    finally:
        conn.close()
    
    print("\n" + "=" * 60)
    print("Migration Complete!")
    print("=" * 60)


if __name__ == '__main__':
    main()
