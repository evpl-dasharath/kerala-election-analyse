from kerala_complete_scraper import KeralaElectionScraper
import pandas as pd

def test_scraper():
    print("Initializing scraper...")
    scraper = KeralaElectionScraper()
    
    print("\n1. Testing Ward Result Fetching...")
    # Test with a known ward (Thiruvananthapuram - Ward 1)
    # G01014001 might be valid, let's try it
    ward_code = 'G01014001'
    result = scraper.get_ward_results(ward_code, 'P')
    
    if not result['success']:
        print(f"❌ Failed to fetch results for {ward_code}")
        return
        
    print("✅ Successfully fetched raw data")
    
    print("\n2. Testing Data Parsing...")
    try:
        df = scraper.parse_ward_results(result['data'])
        if df is not None and not df.empty:
            print("✅ Successfully parsed data into DataFrame")
            print("\nSample Data:")
            print(df[['candidate_name_english', 'party_code', 'votes', 'rank', 'is_winner']])
            
            print("\n3. Testing Database Storage...")
            scraper.save_ward_results_to_db(ward_code, df)
            print("✅ Successfully saved to database")
            
            # Verify reading back
            import sqlite3
            conn = sqlite3.connect('kerala_elections_2025.db')
            stored_count = pd.read_sql(f"SELECT COUNT(*) FROM results WHERE ward_code='{ward_code}'", conn).iloc[0,0]
            print(f"✅ Verified {stored_count} records in database")
            conn.close()
            
        else:
            print("❌ DataFrame is empty or None")
    except Exception as e:
        print(f"❌ Error during parsing/saving: {str(e)}")

if __name__ == "__main__":
    test_scraper()
