"""
Test script to verify AC Mapping Scraper
Tests on a few AC pages to see what data we can extract
"""

import requests
from bs4 import BeautifulSoup
import sqlite3
import re
import json

class ACScraperTest:
    BASE_URL = "https://en.wikipedia.org"
    MAIN_PAGE = f"{BASE_URL}/wiki/Kerala_Legislative_Assembly"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def test_main_page(self):
        """Test fetching the main Kerala Legislative Assembly page"""
        print("=" * 60)
        print("TEST 1: Fetching Main Kerala Legislative Assembly Page")
        print("=" * 60)
        
        try:
            response = self.session.get(self.MAIN_PAGE, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            print(f"✅ Page fetched successfully ({len(response.content)} bytes)")
            
            # Find tables
            tables = soup.find_all('table', {'class': 'wikitable'})
            print(f"📋 Found {len(tables)} wikitables")
            
            # Try to find constituency links
            constituencies = []
            for table in tables:
                rows = table.find_all('tr')[1:]  # Skip header
                for row in rows:
                    cells = row.find_all(['td', 'th'])
                    if len(cells) >= 2:
                        # Look for constituency link
                        for cell in cells[:3]:  # Check first 3 cells
                            link = cell.find('a')
                            if link and 'Assembly_constituency' in str(link.get('href', '')):
                                constituencies.append({
                                    'name': link.get_text(strip=True),
                                    'url': self.BASE_URL + link.get('href')
                                })
                                break
            
            print(f"🏛️ Found {len(constituencies)} constituency links with 'Assembly_constituency' pattern")
            
            # Also try broader search
            all_links = soup.find_all('a', href=re.compile(r'/wiki/.*constituency', re.I))
            print(f"🔗 Found {len(all_links)} links matching 'constituency' pattern")
            
            if constituencies:
                print("\n📍 First 5 constituencies found:")
                for i, ac in enumerate(constituencies[:5], 1):
                    print(f"   {i}. {ac['name']}")
                    print(f"      URL: {ac['url']}")
            
            return constituencies
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return []
    
    def test_constituency_page(self, url, name):
        """Test parsing a single constituency page"""
        print(f"\n{'=' * 60}")
        print(f"TEST 2: Parsing Constituency Page - {name}")
        print("=" * 60)
        
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            print(f"✅ Page fetched successfully")
            
            result = {
                'name': name,
                'url': url,
                'local_bodies': [],
                'raw_text_samples': []
            }
            
            # Get main content
            content_div = soup.find('div', {'class': 'mw-parser-output'})
            
            if content_div:
                all_text = content_div.get_text()
                
                # Look for relevant sections
                patterns_to_find = [
                    (r'(?:Panchayats?|Grama Panchayats?)[:\s]+(.*?)(?:\n|\.)', 'Panchayat'),
                    (r'(?:Municipalities?|Municipality)[:\s]+(.*?)(?:\n|\.)', 'Municipality'),
                    (r'(?:Corporations?)[:\s]+(.*?)(?:\n|\.)', 'Corporation'),
                    (r'(?:Local\s*(?:Self\s*)?(?:Government|Bodies))[:\s]+(.*?)(?:\n|\.)', 'Local Bodies'),
                    (r'(?:Composition|Comprises?|Consists?\s*of)[:\s]+(.*?)(?:\n|\.)', 'Composition'),
                ]
                
                print("\n🔍 Pattern Matches Found:")
                for pattern, label in patterns_to_find:
                    matches = re.findall(pattern, all_text, re.IGNORECASE)
                    if matches:
                        print(f"\n   📌 {label}:")
                        for match in matches[:3]:  # Show first 3
                            clean_match = ' '.join(match.split())[:200]  # Clean whitespace
                            print(f"      → {clean_match}")
                            result['local_bodies'].append({
                                'type': label,
                                'raw_text': clean_match
                            })
                
                # Look for tables that might contain local body info
                tables = content_div.find_all('table', {'class': 'wikitable'})
                if tables:
                    print(f"\n📋 Found {len(tables)} tables in content")
                    for i, table in enumerate(tables[:2]):  # Check first 2 tables
                        headers = [th.get_text(strip=True) for th in table.find_all('th')[:5]]
                        print(f"   Table {i+1} headers: {headers}")
                
                # Look for lists (ul/ol) that might contain local bodies
                lists = content_div.find_all(['ul', 'ol'])
                relevant_lists = []
                keywords = ['panchayat', 'municipality', 'corporation', 'ward', 'division']
                
                for lst in lists:
                    list_text = lst.get_text().lower()
                    if any(kw in list_text for kw in keywords):
                        items = [li.get_text(strip=True)[:100] for li in lst.find_all('li')[:10]]
                        if items:
                            relevant_lists.append(items)
                
                if relevant_lists:
                    print(f"\n📝 Found {len(relevant_lists)} relevant lists:")
                    for i, items in enumerate(relevant_lists[:2]):
                        print(f"   List {i+1}: {items[:5]}")
                
                # Extract a text sample for AI interpretation
                # Look for paragraphs mentioning relevant terms
                paragraphs = content_div.find_all('p')
                for p in paragraphs:
                    p_text = p.get_text()
                    if any(kw in p_text.lower() for kw in ['panchayat', 'municipality', 'corporation', 'ward', 'comprises', 'consists']):
                        result['raw_text_samples'].append(p_text[:500])
                
                if result['raw_text_samples']:
                    print(f"\n📄 Relevant text samples for AI interpretation:")
                    for i, sample in enumerate(result['raw_text_samples'][:2]):
                        print(f"\n   Sample {i+1}:")
                        print(f"   {sample[:300]}...")
            
            return result
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def get_db_local_bodies_sample(self):
        """Get sample local bodies from database for comparison"""
        print(f"\n{'=' * 60}")
        print("DATABASE: Sample Local Bodies")
        print("=" * 60)
        
        try:
            conn = sqlite3.connect('kerala_elections_2025.db')
            cursor = conn.cursor()
            
            # Get sample by type
            for lb_type, label in [('P', 'Panchayats'), ('M', 'Municipalities'), ('C', 'Corporations')]:
                cursor.execute('''
                    SELECT lb_code, lb_name, district_code 
                    FROM local_bodies 
                    WHERE lb_type = ? 
                    LIMIT 10
                ''', (lb_type,))
                
                results = cursor.fetchall()
                print(f"\n📍 Sample {label} ({len(results)} shown):")
                for code, name, district in results:
                    print(f"   {code}: {name} (District: {district})")
            
            # Get counts
            cursor.execute("SELECT lb_type, COUNT(*) FROM local_bodies GROUP BY lb_type")
            counts = cursor.fetchall()
            print(f"\n📊 Local Body Counts:")
            for lb_type, count in counts:
                type_name = {'P': 'Panchayats', 'M': 'Municipalities', 'C': 'Corporations'}.get(lb_type, lb_type)
                print(f"   {type_name}: {count}")
            
            conn.close()
            
        except Exception as e:
            print(f"❌ Database error: {e}")


def main():
    tester = ACScraperTest()
    
    print("\n" + "🧪 " * 20)
    print("AC MAPPING SCRAPER TEST")
    print("🧪 " * 20 + "\n")
    
    # Test 1: Main page
    constituencies = tester.test_main_page()
    
    # Test 2: Parse first constituency if found
    if constituencies:
        first_ac = constituencies[0]
        result = tester.test_constituency_page(first_ac['url'], first_ac['name'])
        
        if result:
            print(f"\n{'=' * 60}")
            print("SUMMARY: What we extracted")
            print("=" * 60)
            print(f"Local bodies found: {len(result['local_bodies'])}")
            print(f"Text samples for AI: {len(result['raw_text_samples'])}")
    
    # Show database sample for comparison
    tester.get_db_local_bodies_sample()
    
    print(f"\n{'=' * 60}")
    print("NEXT STEPS")
    print("=" * 60)
    print("""
Based on this test, we can determine:
1. What data Wikipedia pages consistently provide
2. How different the naming is from our database
3. Whether we need AI interpretation for:
   - Name matching (Wikipedia → Database)
   - Ward range extraction
   - Handling partial mappings
    """)


if __name__ == "__main__":
    main()
