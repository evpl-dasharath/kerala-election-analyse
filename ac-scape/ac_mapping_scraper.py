import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
import re
import time
import logging
from typing import List, Dict, Tuple

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class ACMappingScraper:
    """
    Scraper to build ward-to-Assembly Constituency mapping from Wikipedia
    """
    
    BASE_URL = "https://en.wikipedia.org"
    MAIN_PAGE = f"{BASE_URL}/wiki/Kerala_Legislative_Assembly"
    
    def __init__(self, db_path: str = "kerala_elections_2025.db"):
        self.db_path = db_path
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
    def get_all_constituencies(self) -> List[Dict]:
        """
        Scrape main Kerala Legislative Assembly page to get all 140 constituencies
        """
        logging.info("Fetching list of all Assembly Constituencies...")
        
        try:
            response = self.session.get(self.MAIN_PAGE, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            constituencies = []
            
            # Find the table with constituency list
            # Usually in a table with class "wikitable"
            tables = soup.find_all('table', {'class': 'wikitable'})
            
            for table in tables:
                rows = table.find_all('tr')[1:]  # Skip header
                
                for row in rows:
                    cells = row.find_all(['td', 'th'])
                    
                    if len(cells) >= 2:
                        # Usually: Number | Constituency Name | District | ...
                        ac_number_cell = cells[0]
                        ac_name_cell = cells[1]
                        
                        # Extract AC number
                        ac_number = ac_number_cell.get_text(strip=True)
                        
                        # Extract AC name and link
                        ac_link = ac_name_cell.find('a')
                        if ac_link:
                            ac_name = ac_link.get_text(strip=True)
                            ac_url = self.BASE_URL + ac_link.get('href')
                            
                            # Extract district if available
                            district = cells[2].get_text(strip=True) if len(cells) > 2 else ''
                            
                            constituencies.append({
                                'ac_number': ac_number,
                                'ac_name': ac_name,
                                'ac_url': ac_url,
                                'district': district
                            })
            
            logging.info(f"Found {len(constituencies)} constituencies")
            return constituencies
            
        except Exception as e:
            logging.error(f"Error fetching constituencies list: {e}")
            return []
    
    def parse_constituency_page(self, ac_url: str, ac_name: str) -> Dict:
        """
        Parse individual constituency page to extract local bodies and wards
        """
        logging.info(f"Parsing {ac_name}...")
        
        try:
            response = self.session.get(ac_url, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            result = {
                'ac_name': ac_name,
                'ac_url': ac_url,
                'local_bodies': [],
                'wards': []
            }
            
            # Look for sections about local bodies
            # Common patterns: "Local Self Governments", "Composition", "Panchayats", etc.
            
            # Strategy 1: Look for lists (ul/ol) containing local body names
            content_div = soup.find('div', {'class': 'mw-parser-output'})
            
            if content_div:
                # Find all list items
                all_text = content_div.get_text()
                
                # Look for patterns like:
                # "Panchayats: X, Y, Z"
                # "Municipalities: A, B"
                # "Wards 1-10 of Corporation"
                
                # Extract local body types
                panchayat_pattern = r'(?:Panchayats?|Grama Panchayats?)[:\s]+(.*?)(?:\n|\.)'
                municipality_pattern = r'(?:Municipalities|Municipality)[:\s]+(.*?)(?:\n|\.)'
                corporation_pattern = r'(?:Corporation|Corporations)[:\s]+(.*?)(?:\n|\.)'
                ward_pattern = r'[Ww]ards?\s+(\d+(?:\s*[-–]\s*\d+)?(?:\s*,\s*\d+(?:\s*[-–]\s*\d+)?)*)'
                
                # Find panchayats
                panchayat_matches = re.findall(panchayat_pattern, all_text, re.IGNORECASE)
                for match in panchayat_matches:
                    # Split by comma or 'and'
                    bodies = re.split(r'[,;]|\s+and\s+', match)
                    for body in bodies:
                        body = body.strip()
                        if body and len(body) > 2:
                            result['local_bodies'].append({
                                'name': body,
                                'type': 'Panchayat',
                                'wards': 'all'
                            })
                
                # Find municipalities
                municipality_matches = re.findall(municipality_pattern, all_text, re.IGNORECASE)
                for match in municipality_matches:
                    bodies = re.split(r'[,;]|\s+and\s+', match)
                    for body in bodies:
                        body = body.strip()
                        if body and len(body) > 2:
                            result['local_bodies'].append({
                                'name': body,
                                'type': 'Municipality',
                                'wards': 'all'
                            })
                
                # Find corporation wards
                corporation_matches = re.findall(corporation_pattern, all_text, re.IGNORECASE)
                ward_matches = re.findall(ward_pattern, all_text)
                
                if corporation_matches and ward_matches:
                    corp_name = corporation_matches[0].strip()
                    for ward_range in ward_matches:
                        result['local_bodies'].append({
                            'name': corp_name,
                            'type': 'Corporation',
                            'wards': ward_range
                        })
                
                # Strategy 2: Look for wikitable with local bodies
                tables = soup.find_all('table', {'class': 'wikitable'})
                for table in tables:
                    rows = table.find_all('tr')[1:]
                    for row in rows:
                        cells = row.find_all(['td', 'th'])
                        if len(cells) >= 2:
                            # Might be: Local Body | Type | Wards
                            lb_name = cells[0].get_text(strip=True)
                            lb_type = cells[1].get_text(strip=True) if len(cells) > 1 else 'Panchayat'
                            lb_wards = cells[2].get_text(strip=True) if len(cells) > 2 else 'all'
                            
                            if lb_name and len(lb_name) > 2:
                                result['local_bodies'].append({
                                    'name': lb_name,
                                    'type': lb_type,
                                    'wards': lb_wards
                                })
            
            return result
            
        except Exception as e:
            logging.error(f"Error parsing {ac_name}: {e}")
            return {'ac_name': ac_name, 'ac_url': ac_url, 'local_bodies': [], 'wards': []}
    
    def parse_ward_range(self, ward_str: str) -> List[int]:
        """
        Parse ward range string like "1-10" or "1,3,5-7" into list of ward numbers
        """
        if ward_str.lower() == 'all':
            return []  # Will need to get all wards from local body
        
        wards = []
        parts = re.split(r'[,;]', ward_str)
        
        for part in parts:
            part = part.strip()
            if '-' in part or '–' in part:
                # Range like "1-10"
                range_parts = re.split(r'[-–]', part)
                if len(range_parts) == 2:
                    try:
                        start = int(range_parts[0].strip())
                        end = int(range_parts[1].strip())
                        wards.extend(range(start, end + 1))
                    except ValueError:
                        pass
            else:
                # Single ward number
                try:
                    wards.append(int(part))
                except ValueError:
                    pass
        
        return sorted(set(wards))
    
    def match_local_body_to_code(self, lb_name: str, lb_type: str) -> str:
        """
        Match local body name from Wikipedia to code in database
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Try exact match first
        cursor.execute('''
            SELECT lb_code FROM local_bodies 
            WHERE LOWER(lb_name) = LOWER(?) AND lb_type = ?
        ''', (lb_name, lb_type[0]))  # P, M, or C
        
        result = cursor.fetchone()
        
        if not result:
            # Try partial match
            cursor.execute('''
                SELECT lb_code, lb_name FROM local_bodies 
                WHERE LOWER(lb_name) LIKE LOWER(?) AND lb_type = ?
            ''', (f'%{lb_name}%', lb_type[0]))
            
            result = cursor.fetchone()
        
        conn.close()
        
        return result[0] if result else None
    
    def create_ac_tables(self):
        """Create tables for assembly constituencies and mappings"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS assembly_constituencies (
                ac_code TEXT PRIMARY KEY,
                ac_number INTEGER,
                ac_name TEXT NOT NULL,
                district TEXT,
                wikipedia_url TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ward_ac_mapping (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ward_code TEXT,
                lb_code TEXT,
                ac_code TEXT,
                ward_number INTEGER,
                FOREIGN KEY (ac_code) REFERENCES assembly_constituencies(ac_code)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ac_local_body_mapping (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ac_code TEXT,
                lb_code TEXT,
                lb_name TEXT,
                lb_type TEXT,
                wards_included TEXT,
                is_complete BOOLEAN,
                FOREIGN KEY (ac_code) REFERENCES assembly_constituencies(ac_code)
            )
        ''')
        
        conn.commit()
        conn.close()
        logging.info("Assembly constituency tables created")
    
    def save_constituency_data(self, ac_data: Dict, parsed_data: Dict):
        """Save constituency and mapping data to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Generate AC code
        ac_code = f"AC{int(ac_data['ac_number']):03d}"
        
        # Insert AC info
        cursor.execute('''
            INSERT OR REPLACE INTO assembly_constituencies 
            (ac_code, ac_number, ac_name, district, wikipedia_url)
            VALUES (?, ?, ?, ?, ?)
        ''', (ac_code, int(ac_data['ac_number']), ac_data['ac_name'], 
              ac_data['district'], ac_data['ac_url']))
        
        # Insert local body mappings
        for lb in parsed_data['local_bodies']:
            lb_code = self.match_local_body_to_code(lb['name'], lb['type'])
            
            is_complete = lb['wards'].lower() == 'all'
            
            cursor.execute('''
                INSERT INTO ac_local_body_mapping 
                (ac_code, lb_code, lb_name, lb_type, wards_included, is_complete)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (ac_code, lb_code, lb['name'], lb['type'], lb['wards'], is_complete))
        
        conn.commit()
        conn.close()
    
    def scrape_all_constituencies(self):
        """Main method to scrape all constituencies"""
        self.create_ac_tables()
        
        # Get list of all constituencies
        constituencies = self.get_all_constituencies()
        
        if not constituencies:
            logging.error("Could not fetch constituencies list")
            return
        
        logging.info(f"Starting to scrape {len(constituencies)} constituencies...")
        
        for i, ac in enumerate(constituencies, 1):
            logging.info(f"\n[{i}/{len(constituencies)}] Processing {ac['ac_name']}...")
            
            # Parse constituency page
            parsed_data = self.parse_constituency_page(ac['ac_url'], ac['ac_name'])
            
            # Save to database
            self.save_constituency_data(ac, parsed_data)
            
            logging.info(f"  Found {len(parsed_data['local_bodies'])} local bodies")
            
            time.sleep(1)  # Be respectful to Wikipedia
        
        logging.info("\n✅ Scraping complete!")
    
    def export_mapping(self, output_file: str = "ac_mapping.csv"):
        """Export AC-Local Body mapping to CSV for review/editing"""
        conn = sqlite3.connect(self.db_path)
        
        df = pd.read_sql_query('''
            SELECT 
                ac.ac_number,
                ac.ac_name,
                ac.district,
                m.lb_code,
                m.lb_name,
                m.lb_type,
                m.wards_included,
                m.is_complete
            FROM ac_local_body_mapping m
            JOIN assembly_constituencies ac ON m.ac_code = ac.ac_code
            ORDER BY ac.ac_number, m.lb_name
        ''', conn)
        
        conn.close()
        
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        logging.info(f"Mapping exported to {output_file}")
        return df


def main():
    """Main execution"""
    scraper = ACMappingScraper()
    
    print("Kerala Assembly Constituency Mapping Scraper")
    print("=" * 60)
    print("\nThis will scrape Wikipedia to build AC-Ward mappings")
    print("Estimated time: ~10 minutes for 140 constituencies\n")
    
    choice = input("Start scraping? (y/n): ")
    
    if choice.lower() == 'y':
        scraper.scrape_all_constituencies()
        
        # Export for review
        df = scraper.export_mapping()
        print(f"\nMapping exported. Found mappings for {len(df)} local bodies")
        print("\n⚠️  IMPORTANT: Review ac_mapping.csv and manually add/correct:")
        print("  1. Missing local body codes (lb_code = NULL)")
        print("  2. Specific ward numbers for partial municipality/corporation wards")
        print("  3. Any mismatched names")
    else:
        print("Cancelled")


if __name__ == "__main__":
    main()
