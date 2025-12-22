"""
Validate AC Ward Mapping - Identify Unmapped Wards
Checks for wards in the database that are not mapped to any AC
"""

import sqlite3
import pandas as pd
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass


def validate_ward_mapping(db_path='kerala_elections_2025.db'):
    """Validate ward mapping coverage"""
    conn = sqlite3.connect(db_path)
    
    print("="*70)
    print("AC Ward Mapping Validation")
    print("="*70)
    
    # Get all wards from database
    all_wards = pd.read_sql_query('''
        SELECT w.ward_code, w.ward_name, w.ward_number, w.lb_code, 
               lb.lb_name, lb.lb_type, lb.district_code
        FROM wards w
        JOIN local_bodies lb ON w.lb_code = lb.lb_code
    ''', conn)
    
    # Get mapped wards
    mapped_wards = pd.read_sql_query('''
        SELECT ward_code, ac_code FROM ward_ac_mapping
    ''', conn)
    
    total_wards = len(all_wards)
    mapped_count = len(mapped_wards)
    
    print(f"\nTotal wards in database: {total_wards}")
    print(f"Mapped to ACs: {mapped_count}")
    print(f"Coverage: {mapped_count/total_wards*100:.1f}%")
    
    # Find unmapped wards
    mapped_ward_codes = set(mapped_wards['ward_code'])
    all_ward_codes = set(all_wards['ward_code'])
    unmapped_codes = all_ward_codes - mapped_ward_codes
    
    unmapped_count = len(unmapped_codes)
    print(f"\nUnmapped wards: {unmapped_count}")
    
    if unmapped_count > 0:
        unmapped_df = all_wards[all_wards['ward_code'].isin(unmapped_codes)].copy()
        
        # Group by local body
        print(f"\n{'='*70}")
        print("Unmapped Wards by Local Body")
        print("="*70)
        
        lb_summary = unmapped_df.groupby(['lb_code', 'lb_name', 'lb_type', 'district_code']).size().reset_index(name='unmapped_count')
        lb_summary = lb_summary.sort_values('unmapped_count', ascending=False)
        
        for _, row in lb_summary.head(20).iterrows():
            lb_type_name = {'P': 'Panchayat', 'M': 'Municipality', 'C': 'Corporation'}.get(row['lb_type'], row['lb_type'])
            print(f"  {row['lb_name']:30s} ({lb_type_name:12s}) | {row['district_code']:3s} | {row['unmapped_count']} wards")
        
        if len(lb_summary) > 20:
            print(f"  ... and {len(lb_summary) - 20} more local bodies")
        
        # Save unmapped wards to CSV
        unmapped_df.to_csv('data/unmapped_wards.csv', index=False, encoding='utf-8-sig')
        print(f"\nFull list saved to data/unmapped_wards.csv")
        
        # Check if these are entire local bodies or partial
        print(f"\n{'='*70}")
        print("Analysis of Unmapped Local Bodies")
        print("="*70)
        
        # Get total wards per local body
        lb_totals = all_wards.groupby('lb_code').size().to_dict()
        lb_unmapped = unmapped_df.groupby('lb_code').size().to_dict()
        
        fully_unmapped = []
        partially_unmapped = []
        
        for lb_code, unmapped in lb_unmapped.items():
            total = lb_totals.get(lb_code, 0)
            if unmapped == total:
                fully_unmapped.append((lb_code, unmapped))
            else:
                partially_unmapped.append((lb_code, unmapped, total))
        
        print(f"\nFully unmapped local bodies: {len(fully_unmapped)}")
        if fully_unmapped:
            for lb_code, count in fully_unmapped[:10]:
                lb_info = all_wards[all_wards['lb_code'] == lb_code].iloc[0]
                print(f"  - {lb_info['lb_name']} ({count} wards)")
        
        print(f"\nPartially unmapped local bodies: {len(partially_unmapped)}")
        if partially_unmapped:
            for lb_code, unmapped, total in partially_unmapped[:10]:
                lb_info = all_wards[all_wards['lb_code'] == lb_code].iloc[0]
                print(f"  - {lb_info['lb_name']}: {unmapped}/{total} wards unmapped")
    
    else:
        print("\n✅ All wards are mapped to ACs!")
    
    conn.close()
    
    return unmapped_count


if __name__ == "__main__":
    validate_ward_mapping()
