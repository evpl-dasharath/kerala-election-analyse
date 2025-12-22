"""
Explore alternative sources for AC-to-Local Body mapping
"""

import requests
from bs4 import BeautifulSoup
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def test_sec_kerala():
    """Test SEC Kerala website for AC mapping data"""
    print("="*70)
    print("Testing SEC Kerala Website")
    print("="*70)
    
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    # This is the same base URL used in the main scraper
    base_url = "https://lsgelection.kerala.gov.in"
    
    # Try to find any page that might have AC mapping
    urls_to_try = [
        f"{base_url}/lbelection/",
        f"{base_url}/lbelection/district",
        f"{base_url}/lbelection/assembly",
    ]
    
    for url in urls_to_try:
        try:
            print(f"\nTrying: {url}")
            response = session.get(url, timeout=15)
            print(f"  Status: {response.status_code}")
            if response.status_code == 200:
                print(f"  Size: {len(response.content)} bytes")
        except Exception as e:
            print(f"  Error: {e}")


def test_lsgd_kerala():
    """Test LSGD Kerala website"""
    print("\n" + "="*70)
    print("Testing LSGD Kerala Website")
    print("="*70)
    
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    urls = [
        "https://lsgd.kerala.gov.in/",
        "https://lsgd.kerala.gov.in/panchayat-directory",
    ]
    
    for url in urls:
        try:
            print(f"\nTrying: {url}")
            response = session.get(url, timeout=15)
            print(f"  Status: {response.status_code}")
        except Exception as e:
            print(f"  Error: {e}")


def analyze_our_data():
    """Analyze what we already have in our database for clues"""
    import sqlite3
    
    print("\n" + "="*70)
    print("Analyzing Our Database for AC Clues")
    print("="*70)
    
    conn = sqlite3.connect('kerala_elections_2025.db')
    cursor = conn.cursor()
    
    # Check if we have taluk or block info in local_bodies
    cursor.execute("PRAGMA table_info(local_bodies)")
    columns = cursor.fetchall()
    print(f"\nLocal Bodies table columns: {[c[1] for c in columns]}")
    
    # Sample local body names to see if they contain location hints
    cursor.execute("""
        SELECT lb_code, lb_name, lb_type, district_code 
        FROM local_bodies 
        LIMIT 20
    """)
    print("\nSample local bodies:")
    for row in cursor.fetchall():
        print(f"  {row}")
    
    # Check ward table structure
    cursor.execute("PRAGMA table_info(wards)")
    columns = cursor.fetchall()
    print(f"\nWards table columns: {[c[1] for c in columns]}")
    
    # Sample wards
    cursor.execute("""
        SELECT ward_code, ward_name, lb_code 
        FROM wards 
        LIMIT 10
    """)
    print("\nSample wards:")
    for row in cursor.fetchall():
        print(f"  {row}")
    
    conn.close()


def propose_solution():
    """Propose the best approach"""
    print("\n" + "="*70)
    print("PROPOSED SOLUTION")
    print("="*70)
    
    print("""
Given the limited data on Wikipedia, here are the options:

OPTION 1: Use Kerala Delimitation Commission Data
----------------------------------------------
- The Delimitation Commission publishes official AC-to-polling booth mappings
- These can be cross-referenced with local body data
- Requires manual lookup or finding the official PDF

OPTION 2: Use AI to Build the Mapping
--------------------------------------
- Scrape all 140 AC Wikipedia pages for raw text
- Use AI (like Gemini/GPT) to interpret and extract local bodies
- AI can handle inconsistent formats and fuzzy matching
- This is your suggested approach!

OPTION 3: Geographic Approach  
------------------------------
- Use geographic boundaries (taluk/block) which are more reliably documented
- Map: AC -> Taluk -> Local Bodies
- Requires taluk data which we may not have

OPTION 4: Reverse Engineering from Voter Lists
----------------------------------------------
- Each polling booth has an AC assignment
- Polling booths are within wards
- Can trace: Booth -> Ward -> Local Body -> AC

RECOMMENDED: OPTION 2 (AI Interpretation)
-----------------------------------------
Steps:
1. Scrape all 140 AC pages and save raw text
2. Use AI to extract: panchayats, municipalities, corporations
3. Fuzzy match extracted names to our database
4. Human review for corrections
5. Final mapping stored in database
    """)


if __name__ == "__main__":
    test_sec_kerala()
    test_lsgd_kerala()
    analyze_our_data()
    propose_solution()
