"""
Database Matching Script
Matches local body names from Wikipedia to lb_code in the database
Uses fuzzy matching for name variations
"""

import sqlite3
import json
import pandas as pd
from difflib import SequenceMatcher
import sys
import re

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass


def load_consolidated_data():
    """Load consolidated AC mapping data"""
    with open('data/ac_mapping_consolidated.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def get_db_local_bodies(db_path='kerala_elections_2025.db'):
    """Get all local bodies from database"""
    conn = sqlite3.connect(db_path)
    df = pd.read_sql_query('''
        SELECT lb_code, lb_name, lb_type, district_code 
        FROM local_bodies
    ''', conn)
    conn.close()
    return df


def normalize_name(name):
    """Normalize local body name for matching"""
    if not name:
        return ""
    name = name.lower().strip()
    # Remove common suffixes
    name = re.sub(r'\s*(grama\s*)?panchayat$', '', name)
    name = re.sub(r'\s*municipality$', '', name)
    name = re.sub(r'\s*municipal\s*corporation$', '', name)
    name = re.sub(r'\s*corporation$', '', name)
    # Normalize spaces
    name = re.sub(r'\s+', ' ', name)
    return name.strip()


def similarity_score(str1, str2):
    """Calculate similarity between two strings"""
    return SequenceMatcher(None, str1.lower(), str2.lower()).ratio()


def get_lb_type_code(lb_type):
    """Convert local body type to database code"""
    lb_type_lower = lb_type.lower() if lb_type else ''
    if 'corporation' in lb_type_lower:
        return 'C'
    elif 'municipality' in lb_type_lower:
        return 'M'
    else:
        return 'P'  # Panchayat


def get_district_code(district_name):
    """Convert district name to district code"""
    district_map = {
        'thiruvananthapuram': 'D01001',
        'kollam': 'D02001',
        'pathanamthitta': 'D03001',
        'alappuzha': 'D04001',
        'kottayam': 'D05001',
        'idukki': 'D06001',
        'ernakulam': 'D07001',
        'thrissur': 'D08001',
        'palakkad': 'D09001',
        'malappuram': 'D10001',
        'kozhikode': 'D11001',
        'wayanad': 'D12001',
        'kannur': 'D13001',
        'kasaragod': 'D14001'
    }
    if not district_name:
        return None
    return district_map.get(district_name.lower().strip())


def match_local_body(lb_name, lb_type, db_local_bodies, district=None, threshold=0.75):
    """Match a local body name to database entries, considering district"""
    normalized = normalize_name(lb_name)
    lb_type_code = get_lb_type_code(lb_type)
    district_code = get_district_code(district) if district else None
    
    best_match = None
    best_score = 0
    
    for _, row in db_local_bodies.iterrows():
        db_name = normalize_name(row['lb_name'])
        db_name_raw = row['lb_name'].lower().strip()
        input_name_raw = lb_name.lower().strip()
        
        # First check for raw exact match (before normalization) - highest priority
        if input_name_raw == db_name_raw:
            score = 1.2  # Highest possible score for exact raw match
            if district_code and row['district_code'] == district_code:
                score = 1.3
        else:
            # Score based on name similarity
            score = similarity_score(normalized, db_name)
            
            # Bonus for matching type
            if row['lb_type'] == lb_type_code:
                score += 0.05
            
            # Significant bonus for matching district - this is key!
            if district_code and row['district_code'] == district_code:
                score += 0.15
            
            # Exact normalized match bonus
            if normalized == db_name:
                score = 1.0
                # If exact match in same district, it's perfect
                if district_code and row['district_code'] == district_code:
                    score = 1.1
        
        if score > best_score:
            best_score = score
            best_match = row
    
    # Clamp score to 1.0 for reporting
    report_score = min(best_score, 1.0)
    
    if best_score >= threshold:
        return {
            'lb_code': best_match['lb_code'],
            'db_name': best_match['lb_name'],
            'lb_type': best_match['lb_type'],
            'score': report_score,
            'matched': True
        }
    else:
        return {
            'lb_code': None,
            'db_name': None,
            'lb_type': None,
            'score': report_score,
            'matched': False
        }


def match_all_local_bodies():
    """Match all local bodies from consolidated data to database"""
    print("="*70)
    print("Database Matching - Local Body Names to lb_code")
    print("="*70)
    
    # Load data
    ac_data = load_consolidated_data()
    db_lbs = get_db_local_bodies()
    
    print(f"\nLoaded {len(ac_data)} ACs from consolidated data")
    print(f"Loaded {len(db_lbs)} local bodies from database")
    
    # Match each local body
    matched_results = []
    unmatched = []
    
    for ac in ac_data:
        district = ac.get('district', '')
        for lb in ac.get('local_bodies', []):
            result = match_local_body(lb['name'], lb.get('type', ''), db_lbs, district=district)
            
            row = {
                'ac_number': ac['ac_number'],
                'ac_name': ac['ac_name'],
                'district': ac.get('district', ''),
                'wikipedia_name': lb['name'],
                'wikipedia_type': lb.get('type', ''),
                'wards': lb.get('wards', 'all'),
                'lb_code': result['lb_code'],
                'db_name': result['db_name'],
                'db_type': result['lb_type'],
                'match_score': round(result['score'], 3),
                'matched': result['matched']
            }
            matched_results.append(row)
            
            if not result['matched']:
                unmatched.append(row)
    
    # Convert to DataFrame
    df = pd.DataFrame(matched_results)
    
    # Stats
    total = len(df)
    matched = df['matched'].sum()
    
    print(f"\n{'='*70}")
    print(f"MATCHING RESULTS")
    print(f"{'='*70}")
    print(f"Total local bodies: {total}")
    print(f"Matched: {matched} ({matched*100/total:.1f}%)")
    print(f"Unmatched: {total - matched} ({(total-matched)*100/total:.1f}%)")
    
    # Export matched
    df.to_csv('data/ac_lb_matched.csv', index=False, encoding='utf-8-sig')
    print(f"\nExported to data/ac_lb_matched.csv")
    
    # Export unmatched for review
    if unmatched:
        unmatched_df = pd.DataFrame(unmatched)
        unmatched_df.to_csv('data/ac_lb_unmatched.csv', index=False, encoding='utf-8-sig')
        print(f"Unmatched exported to data/ac_lb_unmatched.csv")
        
        print(f"\nSample unmatched:")
        for row in unmatched[:10]:
            print(f"  {row['wikipedia_name']} ({row['wikipedia_type']}) - score: {row['match_score']}")
    
    # Show match quality distribution
    print(f"\n{'='*70}")
    print(f"Match Quality Distribution")
    print(f"{'='*70}")
    
    bins = [(1.0, 1.0), (0.9, 0.99), (0.8, 0.89), (0.75, 0.79), (0, 0.74)]
    for low, high in bins:
        count = len(df[(df['match_score'] >= low) & (df['match_score'] <= high)])
        label = f"{low:.0%}-{high:.0%}" if low < 1.0 else "100%"
        print(f"  {label}: {count}")
    
    return df


if __name__ == "__main__":
    match_all_local_bodies()
