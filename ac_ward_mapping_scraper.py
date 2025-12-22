"""
Assembly Constituency to Ward Mapping Scraper
Scrapes Wikipedia for AC -> Local Body mappings using actual links from the table
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
import time
import json
import sys
import os
import re
from typing import List, Dict, Optional

# Fix encoding for Windows
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass


class ACWardMappingScraper:
    """Scraper to build Assembly Constituency to Local Body mapping"""
    
    BASE_URL = "https://en.wikipedia.org"
    MAIN_PAGE = f"{BASE_URL}/wiki/Kerala_Legislative_Assembly"
    
    def __init__(self, db_path: str = "kerala_elections_2025.db"):
        self.db_path = db_path
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.constituencies = []
        self.all_mappings = []
    
    def get_constituencies_from_main_page(self) -> List[Dict]:
        """
        Scrape the main Kerala Legislative Assembly page to get all constituency links
        from the 'Current members' table
        """
        print("="*70)
        print("Step 1: Fetching constituency links from main page")
        print("="*70)
        
        try:
            response = self.session.get(self.MAIN_PAGE, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            constituencies = []
            
            # Find all tables
            tables = soup.find_all('table', {'class': 'wikitable'})
            
            for table in tables:
                # Check if this is the Current members table
                # It should have columns like: District, No., Constituency, Name, Party, Alliance
                headers = [th.get_text(strip=True).lower() for th in table.find_all('th')]
                
                if 'constituency' in headers and ('no.' in headers or 'no' in headers):
                    print(f"Found constituency table with {len(table.find_all('tr'))-1} rows")
                    
                    rows = table.find_all('tr')[1:]  # Skip header
                    current_district = None
                    
                    for row in rows:
                        cells = row.find_all(['td', 'th'])
                        
                        if len(cells) >= 3:
                            # Parse each cell
                            for i, cell in enumerate(cells):
                                cell_text = cell.get_text(strip=True)
                                
                                # Check for district (usually spans multiple rows)
                                if cell.get('rowspan') and not cell_text.isdigit():
                                    current_district = cell_text
                                
                                # Check for constituency number
                                if cell_text.isdigit():
                                    ac_number = int(cell_text)
                                    
                                    # Next cell should be constituency name with link
                                    if i + 1 < len(cells):
                                        constituency_cell = cells[i + 1]
                                        link = constituency_cell.find('a')
                                        
                                        if link:
                                            href = link.get('href', '')
                                            name = link.get_text(strip=True)
                                            
                                            # Only add if it looks like a constituency link
                                            if href.startswith('/wiki/') and name:
                                                constituencies.append({
                                                    'number': ac_number,
                                                    'name': name,
                                                    'url': self.BASE_URL + href,
                                                    'district': current_district
                                                })
                                    break
            
            # Remove duplicates based on number
            seen = set()
            unique = []
            for c in constituencies:
                if c['number'] not in seen:
                    seen.add(c['number'])
                    unique.append(c)
            
            unique.sort(key=lambda x: x['number'])
            self.constituencies = unique
            
            print(f"\nFound {len(unique)} unique constituencies")
            
            # Show first 5
            print("\nFirst 5 constituencies:")
            for c in unique[:5]:
                print(f"  {c['number']:3d}. {c['name']:25s} | {c['district']:15s} | {c['url'][-50:]}")
            
            return unique
            
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def scrape_constituency_page(self, ac: Dict) -> Dict:
        """
        Scrape individual constituency page for local body information
        """
        result = {
            'ac_number': ac['number'],
            'ac_name': ac['name'],
            'district': ac['district'],
            'url': ac['url'],
            'local_bodies': [],
            'raw_text': None,
            'success': False
        }
        
        try:
            response = self.session.get(ac['url'], timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            content_div = soup.find('div', {'class': 'mw-parser-output'})
            
            if not content_div:
                return result
            
            # Method 1: Look for "Local self-governed segments" table
            # Find the table after a heading containing "Local" and "segment"
            headings = content_div.find_all(['h2', 'h3'])
            
            for heading in headings:
                heading_text = heading.get_text().lower()
                if 'local' in heading_text and ('segment' in heading_text or 'govern' in heading_text or 'body' in heading_text):
                    # Found the section, now find the table after it
                    next_element = heading.find_next_sibling()
                    
                    while next_element:
                        if next_element.name == 'table' and 'wikitable' in next_element.get('class', []):
                            # Found the table!
                            rows = next_element.find_all('tr')[1:]  # Skip header
                            
                            for row in rows:
                                cells = row.find_all(['td', 'th'])
                                if len(cells) >= 3:
                                    # Usually: Sl no | Name | Status | Taluk
                                    sl_no = cells[0].get_text(strip=True)
                                    name = cells[1].get_text(strip=True)
                                    status = cells[2].get_text(strip=True)
                                    taluk = cells[3].get_text(strip=True) if len(cells) > 3 else ''
                                    
                                    if name and status:
                                        result['local_bodies'].append({
                                            'sl_no': sl_no,
                                            'name': name,
                                            'type': status,
                                            'taluk': taluk
                                        })
                            
                            result['success'] = True
                            break
                        
                        elif next_element.name in ['h2', 'h3']:
                            # Reached next section
                            break
                        
                        next_element = next_element.find_next_sibling()
            
            # Method 2: If no table found, look for any wikitable with local body info
            if not result['local_bodies']:
                tables = content_div.find_all('table', {'class': 'wikitable'})
                
                for table in tables:
                    # Check headers
                    headers = [th.get_text(strip=True).lower() for th in table.find_all('th')]
                    
                    if any('name' in h for h in headers) and any('panchayat' in h or 'status' in h or 'municipality' in h for h in headers):
                        rows = table.find_all('tr')[1:]
                        
                        for row in rows:
                            cells = row.find_all(['td', 'th'])
                            if len(cells) >= 2:
                                # Try to extract name and type
                                texts = [c.get_text(strip=True) for c in cells]
                                
                                # Find name (usually longest text that's not a number)
                                name = None
                                lb_type = None
                                
                                for text in texts:
                                    if text and not text.isdigit():
                                        if 'panchayat' in text.lower() or 'municipality' in text.lower() or 'corporation' in text.lower():
                                            lb_type = text
                                        elif len(text) > 2 and not lb_type:
                                            name = text
                                
                                if name:
                                    result['local_bodies'].append({
                                        'name': name,
                                        'type': lb_type or 'Unknown',
                                        'taluk': ''
                                    })
                        
                        if result['local_bodies']:
                            result['success'] = True
                            break
            
            # Store raw text for AI processing if needed
            if not result['local_bodies']:
                result['raw_text'] = content_div.get_text()[:3000]
            
            return result
            
        except Exception as e:
            result['error'] = str(e)
            return result
    
    def scrape_all(self, limit: int = None, delay: float = 1.0):
        """Scrape all constituency pages"""
        
        # First get all constituency links
        if not self.constituencies:
            self.get_constituencies_from_main_page()
        
        if not self.constituencies:
            print("No constituencies found!")
            return
        
        constituencies_to_scrape = self.constituencies[:limit] if limit else self.constituencies
        
        print(f"\n{'='*70}")
        print(f"Step 2: Scraping {len(constituencies_to_scrape)} constituency pages")
        print("="*70)
        
        success_count = 0
        failed = []
        
        for i, ac in enumerate(constituencies_to_scrape, 1):
            print(f"\n[{i}/{len(constituencies_to_scrape)}] {ac['name']}...", end=" ")
            
            result = self.scrape_constituency_page(ac)
            self.all_mappings.append(result)
            
            if result['success']:
                success_count += 1
                print(f"OK ({len(result['local_bodies'])} local bodies)")
            else:
                failed.append(ac['name'])
                print("NO TABLE FOUND")
            
            time.sleep(delay)
        
        print(f"\n{'='*70}")
        print("SUMMARY")
        print("="*70)
        print(f"Total: {len(constituencies_to_scrape)}")
        print(f"Success: {success_count}")
        print(f"Failed: {len(failed)}")
        
        if failed:
            print(f"\nFailed constituencies (need AI processing):")
            for name in failed[:10]:
                print(f"  - {name}")
            if len(failed) > 10:
                print(f"  ... and {len(failed) - 10} more")
    
    def export_results(self, output_file: str = "ac_local_body_raw.json"):
        """Export all scraped data to JSON for review/AI processing"""
        
        output = {
            'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S'),
            'total_constituencies': len(self.all_mappings),
            'successful': sum(1 for m in self.all_mappings if m['success']),
            'constituencies': self.all_mappings
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)
        
        print(f"\nResults exported to {output_file}")
        
        # Also create a flattened CSV for easy review
        rows = []
        for ac in self.all_mappings:
            if ac['local_bodies']:
                for lb in ac['local_bodies']:
                    rows.append({
                        'ac_number': ac['ac_number'],
                        'ac_name': ac['ac_name'],
                        'district': ac['district'],
                        'lb_name': lb.get('name', ''),
                        'lb_type': lb.get('type', ''),
                        'taluk': lb.get('taluk', '')
                    })
        
        if rows:
            df = pd.DataFrame(rows)
            csv_file = output_file.replace('.json', '.csv')
            df.to_csv(csv_file, index=False, encoding='utf-8-sig')
            print(f"CSV export: {csv_file} ({len(rows)} rows)")
        
        return output


def main():
    print("\n" + "="*70)
    print("AC -> WARD MAPPING SCRAPER")
    print("="*70)
    
    scraper = ACWardMappingScraper()
    
    # Test with first 5 constituencies
    print("\nTesting with first 5 constituencies...")
    scraper.scrape_all(limit=5, delay=1.5)
    
    # Show sample results
    print("\n" + "="*70)
    print("SAMPLE RESULTS")
    print("="*70)
    
    for mapping in scraper.all_mappings[:3]:
        print(f"\n{mapping['ac_number']}. {mapping['ac_name']} ({mapping['district']})")
        if mapping['local_bodies']:
            for lb in mapping['local_bodies'][:5]:
                print(f"   - {lb['name']} ({lb['type']})")
        else:
            print("   [No local bodies found - needs AI processing]")
    
    # Export
    scraper.export_results("test_ac_mapping.json")
    
    print("\n" + "="*70)
    print("NEXT STEPS")
    print("="*70)
    print("""
If this test looks good, run the full scrape:
  scraper.scrape_all()  # All 140 constituencies
  scraper.export_results('ac_local_body_complete.json')

For constituencies without tables, we'll need:
  1. AI interpretation of raw text
  2. Manual verification
    """)


if __name__ == "__main__":
    main()
