import sqlite3
import requests
import json

# Find local bodies with IND winners
conn = sqlite3.connect('kerala_elections_2025.db')
lbs = conn.execute("""
    SELECT DISTINCT substr(r.ward_code, 1, 6) as lb_code, lb.lb_name
    FROM results r
    JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
    WHERE r.party_code = 'IND' AND r.is_winner = 1
    LIMIT 3
""").fetchall()
conn.close()

print(f"\nFound {len(lbs)} local bodies with IND winners:\n")

for lb_code, lb_name in lbs:
    print(f"\n{'='*80}")
    print(f"Local Body: {lb_name} ({lb_code})")
    print('='*80)
    
    # Fetch API results
    response = requests.get(f'http://localhost:5000/api/local-bodies/{lb_code}/results')
    results = response.json()
    
    # Find IND entry
    ind_entry = next((r for r in results if r['party_code'] == 'IND'), None)
    
    if ind_entry:
        print(f"\nIND Results:")
        print(f"  Total seats_won: {ind_entry['seats_won']}")
        print(f"  Total votes: {ind_entry['total_votes']}")
        
        if 'attributed_to' in ind_entry and ind_entry['attributed_to']:
            print(f"\n  Attributed breakdown:")
            total_attributed_seats = 0
            total_attributed_votes = 0
            for alliance, data in ind_entry['attributed_to'].items():
                print(f"    {alliance}: {data['seats']} seats, {data['votes']} votes")
                total_attributed_seats += data['seats']
                total_attributed_votes += data['votes']
            
            unattributed_seats = ind_entry['seats_won'] - total_attributed_seats
            unattributed_votes = ind_entry['total_votes'] - total_attributed_votes
            
            print(f"\n  Unattributed (should go to OTH):")
            print(f"    Seats: {unattributed_seats} {'✅ (positive)' if unattributed_seats >= 0 else '❌ (NEGATIVE!)'}")
            print(f"    Votes: {unattributed_votes} {'✅ (positive)' if unattributed_votes >= 0 else '❌ (NEGATIVE!)'}")
        else:
            print(f"  No attributed INDs (all should go to OTH)")
    else:
        print("  No IND entry found")
