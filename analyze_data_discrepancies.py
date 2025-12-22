import sqlite3
import json
import os
import sys

def analyze():
    print("======================================================================")
    print("ANALYZING DISCREPANCIES: Consolidated Mapping vs Official 2025 DB")
    print("======================================================================")

    # 1. Load Official DB Data
    if not os.path.exists('kerala_elections_2025.db'):
        print("Error: Database kerala_elections_2025.db not found!")
        return

    conn = sqlite3.connect('kerala_elections_2025.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT lb_code, lb_name, lb_type FROM local_bodies")
    db_rows = cursor.fetchall()
    conn.close()

    db_lbs = set()
    db_lb_names = set()
    for row in db_rows:
        # Normalize: Lower case, strip spaces
        norm_name = row[1].strip().lower()
        db_lbs.add(norm_name)
        db_lb_names.add(row[1])

    print(f"Official DB Local Bodies: {len(db_lbs)}")

    # 2. Load Consolidated JSON Mapping
    json_path = 'data/ac_mapping_consolidated.json'
    if not os.path.exists(json_path):
         # Try creating if strict path fails, though script should run from root
         json_path = 'ac_mapping_consolidated.json'
         
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found. Run consolidate_ac_mappings.py first.")
        return

    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    mapped_lbs_set = set()
    mapped_lbs_list = [] # (name, type, ac_number)

    count_mappings = 0
    if isinstance(data, dict):
        constituencies = data.get('constituencies', [])
    else:
        constituencies = data

    for ac in constituencies:
        ac_num = ac.get('ac_number')
        for lb in ac.get('local_bodies', []):
            name = lb.get('name')
            norm_name = name.strip().lower()
            
            # Special handling for Corporations in mappings (sometimes generic name)
            # Actually, let's keep it strict.
            
            mapped_lbs_set.add(norm_name)
            mapped_lbs_list.append({
                'name': name,
                'norm_name': norm_name,
                'type': lb.get('type'),
                'ac': ac_num
            })
            count_mappings += 1

    print(f"Mapped Local Bodies (Unique Names): {len(mapped_lbs_set)}")
    print(f"Total Mappings: {count_mappings}")

    # 3. Compare
    # Find items in Mapping that are NOT in DB
    
    # Fuzzy match helper? No, we want to find strict orphans to remove.
    # But we must handle simple spelling differences if they are valid matches.
    # Ideally, match_local_bodies.py already did fuzzy matching.
    # The ONES THAT REMAIN UNMATCHED are the candidates for removal.
    
    # However, create_ac_tables.py might have inserted everything.
    # Let's check strict discrepancies first.
    
    extras = []
    
    # We allow some fuzzy variations if we can confirm they exist. 
    # But here we want to identify the "Ghost" bodies.
    
    print("\n----------------------------------------------------------------------")
    print("POTENTIAL GHOST ENTRIES (In Mapping but NOT in 2025 DB)")
    print("----------------------------------------------------------------------")
    
    # We will exclude Corporations from this check because their names vary (Kochi vs Kochi Municipal Corporation)
    # listing strict misses.
    
    missing_count = 0
    for item in mapped_lbs_list:
        norm = item['norm_name']
        
        # Check if in DB
        if norm in db_lbs:
            continue
            
        # Check against db_lbs with slight fuzzy logic?
        # Let's just list them.
        
        # Filter common mismatches handled by matcher
        # If match_local_bodies.py found a match, it's valid?
        # But we are auditing the SOURCE.
        
        print(f"[AC {item['ac']}] {item['name']} ({item['type']})")
        missing_count += 1

    print("----------------------------------------------------------------------")
    print(f"Total Potential Ghosts: {missing_count}")
    print("----------------------------------------------------------------------")

if __name__ == "__main__":
    analyze()
