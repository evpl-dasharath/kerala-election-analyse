"""
Create Final AC Mapping Tables in Database
Creates:
1. assembly_constituencies - 140 ACs
2. ac_local_body_mapping - AC to local body mappings
3. ward_ac_mapping - Individual ward to AC mappings
"""

import sqlite3
import json
import pandas as pd
import re
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass


def parse_ward_range(ward_str):
    """Parse ward range string like '1-12,21-28' into list of ward numbers"""
    if not ward_str or ward_str.lower() in ['all', 'partial', 'nan', 'none']:
        return []
    
    wards = []
    parts = re.split(r'[,;]', str(ward_str))
    
    for part in parts:
        part = part.strip()
        if '-' in part:
            range_parts = re.split(r'[-]', part)
            if len(range_parts) == 2:
                try:
                    start = int(range_parts[0].strip())
                    end = int(range_parts[1].strip())
                    wards.extend(range(start, end + 1))
                except ValueError:
                    pass
        else:
            try:
                wards.append(int(part))
            except ValueError:
                pass
    
    return sorted(set(wards))


def create_tables(conn):
    """Create the AC mapping tables"""
    cursor = conn.cursor()
    
    # Drop existing tables if any
    cursor.execute('DROP TABLE IF EXISTS ward_ac_mapping')
    cursor.execute('DROP TABLE IF EXISTS ac_local_body_mapping')
    cursor.execute('DROP TABLE IF EXISTS assembly_constituencies')
    
    # Create assembly_constituencies table
    cursor.execute('''
        CREATE TABLE assembly_constituencies (
            ac_code TEXT PRIMARY KEY,
            ac_number INTEGER NOT NULL,
            ac_name TEXT NOT NULL,
            district TEXT
        )
    ''')
    
    # Create ac_local_body_mapping table
    cursor.execute('''
        CREATE TABLE ac_local_body_mapping (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ac_code TEXT NOT NULL,
            lb_code TEXT,
            lb_name TEXT NOT NULL,
            lb_type TEXT,
            wards_included TEXT,
            is_complete BOOLEAN,
            FOREIGN KEY (ac_code) REFERENCES assembly_constituencies(ac_code)
        )
    ''')
    
    # Create ward_ac_mapping table
    cursor.execute('''
        CREATE TABLE ward_ac_mapping (
            ward_code TEXT PRIMARY KEY,
            lb_code TEXT,
            ac_code TEXT NOT NULL,
            ward_number INTEGER,
            FOREIGN KEY (ac_code) REFERENCES assembly_constituencies(ac_code)
        )
    ''')
    
    conn.commit()
    print("Tables created successfully")


def populate_constituencies(conn, consolidated_data):
    """Populate assembly_constituencies table"""
    cursor = conn.cursor()
    
    # Get unique ACs
    acs = {}
    for ac in consolidated_data:
        ac_num = ac['ac_number']
        if ac_num not in acs:
            acs[ac_num] = {
                'ac_code': f"AC{ac_num:03d}",
                'ac_number': ac_num,
                'ac_name': ac['ac_name'],
                'district': ac.get('district', '')
            }
    
    # Insert
    for ac in acs.values():
        cursor.execute('''
            INSERT INTO assembly_constituencies (ac_code, ac_number, ac_name, district)
            VALUES (?, ?, ?, ?)
        ''', (ac['ac_code'], ac['ac_number'], ac['ac_name'], ac['district']))
    
    conn.commit()
    print(f"Inserted {len(acs)} assembly constituencies")
    return acs


def populate_ac_lb_mapping(conn, matched_df):
    """Populate ac_local_body_mapping table"""
    cursor = conn.cursor()
    count = 0
    
    for _, row in matched_df.iterrows():
        if not row['matched']:
            continue
        
        ac_code = f"AC{int(row['ac_number']):03d}"
        wards = row.get('wards', 'all')
        is_complete = str(wards).lower() in ['all', 'nan', '']
        
        cursor.execute('''
            INSERT INTO ac_local_body_mapping 
            (ac_code, lb_code, lb_name, lb_type, wards_included, is_complete)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (ac_code, row['lb_code'], row['wikipedia_name'], row['db_type'], 
              wards if not is_complete else 'all', is_complete))
        count += 1
    
    conn.commit()
    print(f"Inserted {count} AC-local body mappings")


def populate_ward_mapping(conn, matched_df):
    """Populate ward_ac_mapping table"""
    cursor = conn.cursor()
    count = 0
    
    # Get all wards from database
    all_wards = pd.read_sql_query('''
        SELECT ward_code, lb_code, ward_number FROM wards
    ''', conn)
    
    # Group wards by lb_code
    lb_wards = all_wards.groupby('lb_code').apply(
        lambda x: list(zip(x['ward_code'], x['ward_number']))
    ).to_dict()
    
    for _, row in matched_df.iterrows():
        if not row['matched'] or not row['lb_code']:
            continue
        
        ac_code = f"AC{int(row['ac_number']):03d}"
        lb_code = row['lb_code']
        wards_str = row.get('wards', 'all')
        
        # Get wards for this local body
        lb_ward_list = lb_wards.get(lb_code, [])
        
        if str(wards_str).lower() in ['all', 'nan', '', 'partial']:
            # All wards of this local body go to this AC
            for ward_code, ward_num in lb_ward_list:
                try:
                    cursor.execute('''
                        INSERT OR REPLACE INTO ward_ac_mapping 
                        (ward_code, lb_code, ac_code, ward_number)
                        VALUES (?, ?, ?, ?)
                    ''', (ward_code, lb_code, ac_code, ward_num))
                    count += 1
                except:
                    pass
        else:
            # Specific wards only
            specific_wards = parse_ward_range(wards_str)
            if specific_wards:
                for ward_code, ward_num in lb_ward_list:
                    if ward_num in specific_wards:
                        try:
                            cursor.execute('''
                                INSERT OR REPLACE INTO ward_ac_mapping 
                                (ward_code, lb_code, ac_code, ward_number)
                                VALUES (?, ?, ?, ?)
                            ''', (ward_code, lb_code, ac_code, ward_num))
                            count += 1
                        except:
                            pass
    
    conn.commit()
    print(f"Inserted {count} ward-AC mappings")


def main():
    print("="*70)
    print("Creating Final AC Mapping Tables")
    print("="*70)
    
    # Load data
    with open('data/ac_mapping_consolidated.json', 'r', encoding='utf-8') as f:
        consolidated = json.load(f)
    
    matched_df = pd.read_csv('data/ac_lb_matched.csv')
    
    print(f"\nLoaded {len(consolidated)} ACs")
    print(f"Loaded {len(matched_df)} matched local bodies")
    
    # Connect to database
    conn = sqlite3.connect('kerala_elections_2025.db')
    
    # Create tables
    create_tables(conn)
    
    # Populate
    print("\nPopulating tables...")
    populate_constituencies(conn, consolidated)
    populate_ac_lb_mapping(conn, matched_df)
    populate_ward_mapping(conn, matched_df)
    
    # Validate
    print("\n" + "="*70)
    print("VALIDATION")
    print("="*70)
    
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM assembly_constituencies")
    ac_count = cursor.fetchone()[0]
    print(f"Assembly constituencies: {ac_count}")
    
    cursor.execute("SELECT COUNT(*) FROM ac_local_body_mapping")
    lb_count = cursor.fetchone()[0]
    print(f"AC-Local body mappings: {lb_count}")
    
    cursor.execute("SELECT COUNT(*) FROM ward_ac_mapping")
    ward_count = cursor.fetchone()[0]
    print(f"Ward-AC mappings: {ward_count}")
    
    # Check for unmapped wards
    cursor.execute('''
        SELECT COUNT(DISTINCT ward_code) FROM wards
    ''')
    total_wards = cursor.fetchone()[0]
    
    coverage = ward_count / total_wards * 100 if total_wards > 0 else 0
    print(f"\nWard coverage: {ward_count}/{total_wards} ({coverage:.1f}%)")
    
    conn.close()
    print("\nDone!")


if __name__ == "__main__":
    main()
