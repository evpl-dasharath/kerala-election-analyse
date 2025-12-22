"""
Detailed test of a single AC page to understand Wikipedia structure
"""

import requests
from bs4 import BeautifulSoup
import re
import sys
import io

# Fix encoding for Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def test_single_constituency():
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    # Test with Manjeshwaram constituency
    url = "https://en.wikipedia.org/wiki/Manjeshwaram_(State_Assembly_constituency)"
    
    print("=" * 70)
    print(f"Testing: Manjeshwaram Assembly Constituency")
    print("=" * 70)
    
    response = session.get(url, timeout=30)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Get main content
    content_div = soup.find('div', {'class': 'mw-parser-output'})
    
    if content_div:
        # 1. Find all headings and their sections
        print("\n[HEADINGS FOUND]")
        headings = content_div.find_all(['h2', 'h3'])
        for h in headings:
            span = h.find('span', {'class': 'mw-headline'})
            if span:
                print(f"   * {span.get_text()}")
        
        # 2. Find all paragraphs with relevant keywords
        print("\n[RELEVANT PARAGRAPHS]")
        paragraphs = content_div.find_all('p')
        relevant_count = 0
        for p in paragraphs:
            text = p.get_text()
            keywords = ['panchayat', 'municipality', 'corporation', 'ward', 'consists', 'comprises', 'include', 'local']
            if any(kw in text.lower() for kw in keywords):
                relevant_count += 1
                print(f"\n   Paragraph {relevant_count}:")
                print(f"   {text[:400]}...")
                if relevant_count >= 3:
                    break
        
        # 3. Find all lists
        print("\n[LISTS FOUND]")
        lists = content_div.find_all(['ul', 'ol'])
        for i, lst in enumerate(lists[:5]):
            items = lst.find_all('li')
            if items:
                print(f"\n   List {i+1} ({len(items)} items):")
                for item in items[:5]:
                    print(f"      - {item.get_text()[:80]}")
        
        # 4. Find all tables
        print("\n[TABLES FOUND]")
        tables = content_div.find_all('table', {'class': 'wikitable'})
        for i, table in enumerate(tables):
            print(f"\n   Table {i+1}:")
            # Get headers
            headers = [th.get_text(strip=True) for th in table.find_all('th')]
            print(f"      Headers: {headers[:5]}")
            # Get first few rows
            rows = table.find_all('tr')[1:]  # Skip header
            for row in rows[:3]:
                cells = [td.get_text(strip=True)[:30] for td in row.find_all(['td', 'th'])]
                print(f"      Row: {cells}")
        
        # 5. Look for infobox
        print("\n[INFOBOX]")
        infobox = content_div.find('table', {'class': re.compile('infobox')})
        if infobox:
            rows = infobox.find_all('tr')
            for row in rows[:10]:
                header = row.find('th')
                data = row.find('td')
                if header and data:
                    print(f"   {header.get_text(strip=True)}: {data.get_text(strip=True)[:50]}")
        else:
            print("   No infobox found")
        
        # 6. Raw text extraction for AI
        print("\n" + "=" * 70)
        print("RAW TEXT FOR AI INTERPRETATION (first 2000 chars)")
        print("=" * 70)
        full_text = content_div.get_text()
        # Clean up whitespace
        full_text = ' '.join(full_text.split())
        print(full_text[:2000])


def test_list_all_constituencies():
    """List all 140 constituencies from main page"""
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    url = "https://en.wikipedia.org/wiki/Kerala_Legislative_Assembly"
    response = session.get(url, timeout=30)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    print("\n" + "=" * 70)
    print("ALL ASSEMBLY CONSTITUENCIES")
    print("=" * 70)
    
    # Find the table with constituencies
    tables = soup.find_all('table', {'class': 'wikitable'})
    
    constituencies = []
    for table in tables:
        # Look for sortable tables with constituency info
        rows = table.find_all('tr')
        for row in rows[1:]:  # Skip header
            cells = row.find_all(['td', 'th'])
            if len(cells) >= 3:
                # Check if there's a constituency link
                link = None
                name = None
                number = None
                district = None
                
                for i, cell in enumerate(cells[:4]):
                    cell_text = cell.get_text(strip=True)
                    cell_link = cell.find('a')
                    
                    # Check if it's a number
                    if cell_text.isdigit() and not number:
                        number = int(cell_text)
                    
                    # Check for constituency link
                    if cell_link:
                        href = cell_link.get('href', '')
                        if 'constituency' in href.lower():
                            name = cell_link.get_text(strip=True)
                            link = "https://en.wikipedia.org" + href
                        elif not district and i > 0:
                            district = cell_link.get_text(strip=True)
                
                if number and name and link:
                    constituencies.append({
                        'number': number,
                        'name': name,
                        'district': district,
                        'url': link
                    })
    
    # Remove duplicates
    seen = set()
    unique = []
    for c in constituencies:
        if c['number'] not in seen:
            seen.add(c['number'])
            unique.append(c)
    
    unique.sort(key=lambda x: x['number'])
    
    print(f"\nFound {len(unique)} unique constituencies:")
    for c in unique:
        district = c.get('district') or 'N/A'
        name = c.get('name') or 'Unknown'
        print(f"   {c['number']:3d}. {name:30s} | {district:20s}")
    
    return unique


if __name__ == "__main__":
    # First test single page
    test_single_constituency()
    
    # Then list all constituencies
    print("\n" + "=" * 70)
    constituencies = test_list_all_constituencies()
