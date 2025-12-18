"""
Full Kerala Election Data Scraper with Resume Capability
Skips already scraped wards and continues from where it left off.
"""
from kerala_complete_scraper import KeralaElectionScraper
import sqlite3
import time
import sys

def get_scraped_wards(db_path):
    """Get set of ward codes already scraped"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT ward_code FROM results")
    scraped = {row[0] for row in cursor.fetchall()}
    conn.close()
    return scraped

def main():
    print("=" * 60)
    print("Kerala Local Body Elections 2025 - Resume Scraper")
    print("=" * 60)
    sys.stdout.flush()
    
    scraper = KeralaElectionScraper()
    
    # Get already scraped wards
    scraped_wards = get_scraped_wards(scraper.db_path)
    print(f"\n✅ Found {len(scraped_wards)} wards already in database - will skip these")
    print("-" * 60)
    sys.stdout.flush()
    
    start_time = time.time()
    total_wards_scraped = 0
    skipped_count = 0
    
    lb_types = ['P', 'M', 'C']
    lb_type_names = {'P': 'Panchayat', 'M': 'Municipality', 'C': 'Corporation'}
    
    for district_code, district_name in scraper.DISTRICTS.items():
        print(f"\n{'='*60}")
        print(f"DISTRICT: {district_name} ({district_code})")
        print(f"{'='*60}")
        sys.stdout.flush()
        
        for lb_type in lb_types:
            print(f"\n  Processing {lb_type_names[lb_type]}s...")
            sys.stdout.flush()
            
            lb_response = scraper.get_local_bodies(district_code, lb_type)
            
            if not lb_response['success']:
                print(f"  ⚠️ Could not fetch {lb_type_names[lb_type]}s for {district_name}")
                continue
            
            local_bodies = lb_response['data']
            print(f"  Found {len(local_bodies)} {lb_type_names[lb_type]}s")
            sys.stdout.flush()
            
            for lb in local_bodies:
                lb_code = lb['lb_code']
                lb_name = lb['lb_name']
                total_wards = lb['total_wards']
                
                # Check how many wards are already scraped for this LB
                lb_scraped = sum(1 for w in range(1, total_wards + 1) 
                                if f"{lb_code}{w:03d}" in scraped_wards)
                
                if lb_scraped == total_wards:
                    skipped_count += total_wards
                    print(f"    ⏭️ {lb_name} - all {total_wards} wards already scraped")
                    sys.stdout.flush()
                    continue
                
                print(f"\n    📍 {lb_name} ({lb_code}) - {total_wards} wards ({lb_scraped} already done)")
                sys.stdout.flush()
                
                scraper.save_local_body_to_db(lb_code, lb_name, lb_type, district_code, total_wards)
                
                for ward_num in range(1, total_wards + 1):
                    ward_code = f"{lb_code}{ward_num:03d}"
                    
                    # Skip if already scraped
                    if ward_code in scraped_wards:
                        continue
                    
                    result = scraper.get_ward_results(ward_code, lb_type)
                    
                    if result['success'] and 'payload' in result['data'] and result['data']['payload']:
                        df = scraper.parse_ward_results(result['data'])
                        
                        if not df.empty:
                            scraper.save_ward_results_to_db(ward_code, df)
                            total_wards_scraped += 1
                            winner = df[df['is_winner'] == True]
                            if not winner.empty:
                                winner_party = winner.iloc[0]['party_code']
                                print(f"      ✅ Ward {ward_num:02d}: {winner_party}")
                            else:
                                print(f"      ✅ Ward {ward_num:02d}: {len(df)} candidates")
                            sys.stdout.flush()
                    else:
                        print(f"      ❌ Ward {ward_num:02d}: No data")
                        sys.stdout.flush()
                    
                    time.sleep(0.3)
                
                time.sleep(1)
            
            time.sleep(2)
    
    elapsed = time.time() - start_time
    hours, remainder = divmod(elapsed, 3600)
    minutes, seconds = divmod(remainder, 60)
    
    print("\n" + "=" * 60)
    print(f"SCRAPING COMPLETE!")
    print(f"Time elapsed: {int(hours)}h {int(minutes)}m {int(seconds)}s")
    print(f"New wards scraped: {total_wards_scraped}")
    print(f"Wards skipped (already done): {skipped_count}")
    print("=" * 60)
    
    print("\nExporting data to CSV files...")
    scraper.export_to_csv('data/')
    print("✅ Export complete! Check the 'data/' folder.")

if __name__ == "__main__":
    main()
