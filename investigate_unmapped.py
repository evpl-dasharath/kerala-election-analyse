"""
Investigate unmapped local bodies and try to match them to ACs
"""

import sqlite3
import pandas as pd
import json
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass


def get_unmapped_local_bodies(db_path='kerala_elections_2025.db'):
    """Get list of unmapped local bodies"""
    conn = sqlite3.connect(db_path)
    
    # Get all wards
    all_wards = pd.read_sql_query('''
        SELECT w.ward_code, w.lb_code, lb.lb_name, lb.lb_type, lb.district_code
        FROM wards w
        JOIN local_bodies lb ON w.lb_code = lb.lb_code
    ''', conn)
    
    # Get mapped wards
    mapped = pd.read_sql_query('SELECT ward_code FROM ward_ac_mapping', conn)
    mapped_codes = set(mapped['ward_code'])
    
    # Find unmapped
    unmapped = all_wards[~all_wards['ward_code'].isin(mapped_codes)]
    
    # Group by local body
    lb_summary = unmapped.groupby(['lb_code', 'lb_name', 'lb_type', 'district_code']).size().reset_index(name='unmapped_wards')
    
    # Get total wards per LB
    total_wards = all_wards.groupby('lb_code').size().to_dict()
    lb_summary['total_wards'] = lb_summary['lb_code'].map(total_wards)
    lb_summary['fully_unmapped'] = lb_summary['unmapped_wards'] == lb_summary['total_wards']
    
    conn.close()
    return lb_summary


def load_consolidated_mappings():
    """Load our consolidated AC mappings"""
    with open('data/ac_mapping_consolidated.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def find_potential_matches(unmapped_lb_name, consolidated_data):
    """Find potential AC matches for an unmapped local body based on name similarity"""
    unmapped_lower = unmapped_lb_name.lower().strip()
    
    matches = []
    for ac in consolidated_data:
        for lb in ac.get('local_bodies', []):
            lb_name = lb.get('name', '').lower().strip()
            # Check for exact or partial match
            if unmapped_lower in lb_name or lb_name in unmapped_lower:
                matches.append({
                    'ac_number': ac['ac_number'],
                    'ac_name': ac['ac_name'],
                    'wikipedia_lb_name': lb['name'],
                    'lb_type': lb.get('type', '')
                })
    return matches


def main():
    print("="*70)
    print("Investigating Unmapped Local Bodies")
    print("="*70)
    
    # Get unmapped local bodies
    unmapped_lbs = get_unmapped_local_bodies()
    consolidated = load_consolidated_mappings()
    
    fully_unmapped = unmapped_lbs[unmapped_lbs['fully_unmapped']]
    partially_unmapped = unmapped_lbs[~unmapped_lbs['fully_unmapped']]
    
    print(f"\nFully unmapped local bodies: {len(fully_unmapped)}")
    print(f"Partially unmapped (corp/muni): {len(partially_unmapped)}")
    
    # Investigate fully unmapped - find potential AC matches
    print(f"\n{'='*70}")
    print("Potential Matches for Fully Unmapped Local Bodies")
    print("="*70)
    
    found_matches = []
    no_matches = []
    
    for _, row in fully_unmapped.iterrows():
        matches = find_potential_matches(row['lb_name'], consolidated)
        if matches:
            found_matches.append({
                'db_lb_code': row['lb_code'],
                'db_lb_name': row['lb_name'],
                'db_lb_type': row['lb_type'],
                'district': row['district_code'],
                'unmapped_wards': row['unmapped_wards'],
                'matches': matches
            })
        else:
            no_matches.append(row)
    
    print(f"\nFound potential matches for: {len(found_matches)} local bodies")
    for item in found_matches[:15]:
        print(f"\n  {item['db_lb_name']} ({item['unmapped_wards']} wards)")
        for match in item['matches'][:3]:
            print(f"    -> AC {match['ac_number']}: {match['ac_name']} - {match['wikipedia_lb_name']}")
    
    print(f"\n{'='*70}")
    print(f"No Matches Found: {len(no_matches)} local bodies")
    print("(These may be new local bodies not in Wikipedia)")
    print("="*70)
    
    for row in no_matches:
        district_name = {
            'D01001': 'TVM', 'D02001': 'Kollam', 'D03001': 'Pathanamthitta',
            'D04001': 'Alappuzha', 'D05001': 'Kottayam', 'D06001': 'Idukki',
            'D07001': 'Ernakulam', 'D08001': 'Thrissur', 'D09001': 'Palakkad',
            'D10001': 'Malappuram', 'D11001': 'Kozhikode', 'D12001': 'Wayanad',
            'D13001': 'Kannur', 'D14001': 'Kasaragod'
        }.get(str(row['district_code']), str(row['district_code']))
        print(f"  {str(row['lb_name']):30s} | {district_name:15s} | {row['unmapped_wards']} wards")
    
    # Save potential matches for review
    if found_matches:
        with open('data/potential_lb_matches.json', 'w', encoding='utf-8') as f:
            json.dump(found_matches, f, indent=2, ensure_ascii=False)
        print(f"\nSaved potential matches to data/potential_lb_matches.json")
    
    # Show corporation gaps
    print(f"\n{'='*70}")
    print("Corporation/Municipality Ward Gaps")
    print("="*70)
    
    for _, row in partially_unmapped.iterrows():
        print(f"  {row['lb_name']:30s} | {row['unmapped_wards']}/{row['total_wards']} wards unmapped")


if __name__ == "__main__":
    main()
