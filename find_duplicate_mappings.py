"""
Find local bodies that are mapped to more than one Assembly Constituency.
This helps identify potential data errors in the AC mapping.
"""
import sqlite3
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

DB_PATH = "kerala_elections_2025.db"

def find_duplicate_mappings():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    
    print("=" * 70)
    print("LOCAL BODIES MAPPED TO MULTIPLE ACs")
    print("=" * 70)
    
    # Find local bodies that appear in multiple AC mappings
    query = """
        SELECT 
            alb.lb_code,
            alb.lb_name,
            alb.lb_type,
            COUNT(DISTINCT alb.ac_code) as ac_count,
            GROUP_CONCAT(ac.ac_number || '. ' || ac.ac_name, ' | ') as acs
        FROM ac_local_body_mapping alb
        JOIN assembly_constituencies ac ON alb.ac_code = ac.ac_code
        GROUP BY alb.lb_code
        HAVING COUNT(DISTINCT alb.ac_code) > 1
        ORDER BY ac_count DESC, alb.lb_name
    """
    
    results = conn.execute(query).fetchall()
    
    if not results:
        print("\n✅ No local bodies are mapped to multiple ACs (this is good!)")
        conn.close()
        return []
    
    print(f"\n⚠️  Found {len(results)} local bodies mapped to multiple ACs:\n")
    
    duplicates = []
    for row in results:
        lb_type_label = {'P': 'Panchayat', 'M': 'Municipality', 'C': 'Corporation'}.get(row['lb_type'], row['lb_type'])
        print(f"  📍 {row['lb_name']} ({lb_type_label})")
        print(f"     LB Code: {row['lb_code']}")
        print(f"     Mapped to {row['ac_count']} ACs: {row['acs']}")
        print()
        
        duplicates.append({
            'lb_code': row['lb_code'],
            'lb_name': row['lb_name'],
            'lb_type': row['lb_type'],
            'ac_count': row['ac_count'],
            'acs': row['acs']
        })
    
    # Show detailed breakdown
    print("-" * 70)
    print("DETAILED BREAKDOWN BY AC:")
    print("-" * 70)
    
    for dup in duplicates:
        detail_query = """
            SELECT 
                ac.ac_number,
                ac.ac_name,
                ac.district,
                alb.wards_included,
                alb.is_complete
            FROM ac_local_body_mapping alb
            JOIN assembly_constituencies ac ON alb.ac_code = ac.ac_code
            WHERE alb.lb_code = ?
            ORDER BY ac.ac_number
        """
        details = conn.execute(detail_query, [dup['lb_code']]).fetchall()
        
        print(f"\n{dup['lb_name']}:")
        for d in details:
            status = "✓ All wards" if d['is_complete'] else f"Wards: {d['wards_included']}"
            print(f"  → AC {d['ac_number']} ({d['ac_name']}, {d['district']}): {status}")
    
    conn.close()
    return duplicates


def find_ward_level_conflicts():
    """Check if specific wards are mapped to multiple ACs"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    
    print("\n" + "=" * 70)
    print("WARD-LEVEL CONFLICTS (same ward in multiple ACs)")
    print("=" * 70)
    
    query = """
        SELECT 
            wam.ward_code,
            wam.ward_number,
            w.ward_name,
            lb.lb_name,
            COUNT(DISTINCT wam.ac_code) as ac_count,
            GROUP_CONCAT(ac.ac_number || '. ' || ac.ac_name, ' | ') as acs
        FROM ward_ac_mapping wam
        JOIN assembly_constituencies ac ON wam.ac_code = ac.ac_code
        LEFT JOIN wards w ON wam.ward_code = w.ward_code
        LEFT JOIN local_bodies lb ON wam.lb_code = lb.lb_code
        GROUP BY wam.ward_code
        HAVING COUNT(DISTINCT wam.ac_code) > 1
        ORDER BY ac_count DESC
        LIMIT 50
    """
    
    results = conn.execute(query).fetchall()
    conn.close()
    
    if not results:
        print("\n✅ No wards are mapped to multiple ACs (this is correct!)")
        return []
    
    print(f"\n⚠️  Found {len(results)} wards mapped to multiple ACs:\n")
    
    for row in results:
        print(f"  Ward #{row['ward_number']} in {row['lb_name']}")
        print(f"     Code: {row['ward_code']}")
        print(f"     Mapped to: {row['acs']}")
        print()
    
    return [dict(r) for r in results]


if __name__ == "__main__":
    duplicates = find_duplicate_mappings()
    ward_conflicts = find_ward_level_conflicts()
    
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"  Local bodies in multiple ACs: {len(duplicates)}")
    print(f"  Wards in multiple ACs: {len(ward_conflicts)}")
    
    if duplicates:
        print("\n⚠️  Some local bodies appear in multiple ACs.")
        print("   This may be intentional (split municipalities/corporations)")
        print("   or may indicate a data error that needs investigation.")
