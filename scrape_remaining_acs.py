"""
Enhanced AC scraper - fetches Wikipedia pages and extracts local body data
Uses requests with proper headers and more robust parsing
"""

import requests
from bs4 import BeautifulSoup
import json
import sys
import time
import re

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass

# Remaining ACs to scrape (34 total)
PENDING_ACS = [
    (25, "Balussery", "Kozhikode"),
    (28, "Kozhikode South", "Kozhikode"),
    (29, "Beypore", "Kozhikode"),
    (36, "Wandoor", "Malappuram"),
    (55, "Malampuzha", "Palakkad"),
    (60, "Alathur", "Palakkad"),
    (65, "Wadakkanchery", "Thrissur"),
    (66, "Ollur", "Thrissur"),
    (67, "Thrissur", "Thrissur"),
    (75, "Angamaly", "Ernakulam"),
    (76, "Aluva", "Ernakulam"),
    (81, "Thrippunithura", "Ernakulam"),
    (82, "Ernakulam", "Ernakulam"),
    (83, "Thrikkakara", "Ernakulam"),
    (93, "Pala", "Kottayam"),
    (102, "Aroor", "Alappuzha"),
    (104, "Alappuzha", "Alappuzha"),
    (105, "Ambalappuzha", "Alappuzha"),
    (113, "Aranmula", "Pathanamthitta"),
    (115, "Adoor", "Pathanamthitta"),
    (116, "Karunagapally", "Kollam"),
    (117, "Chavara", "Kollam"),
    (118, "Kunnathur", "Kollam"),
    (119, "Kottarakkara", "Kollam"),
    (121, "Punalur", "Kollam"),
    (122, "Chadayamangalam", "Kollam"),
    (123, "Kundara", "Kollam"),
    (125, "Eravipuram", "Kollam"),
    (126, "Chathannoor", "Kollam"),
    (128, "Attingal", "Thiruvananthapuram"),
    (132, "Kazhakootam", "Thiruvananthapuram"),
    (135, "Nemom", "Thiruvananthapuram"),
    (136, "Aruvikkara", "Thiruvananthapuram"),
    (139, "Kovalam", "Thiruvananthapuram"),
]


def get_session():
    """Create session with proper headers"""
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
    })
    return session


def get_wikipedia_urls(ac_name):
    """Generate possible Wikipedia URLs"""
    name = ac_name.replace(" ", "_")
    return [
        f"https://en.wikipedia.org/wiki/{name}_Assembly_constituency",
        f"https://en.wikipedia.org/wiki/{name}_(State_Assembly_constituency)",
        f"https://en.wikipedia.org/wiki/{name}_(Kerala_Assembly_constituency)",
    ]


def extract_local_bodies_from_page(soup):
    """Extract local bodies from Wikipedia page"""
    content = soup.find('div', {'class': 'mw-parser-output'})
    if not content:
        return [], ""
    
    local_bodies = []
    section_text = ""
    
    # Find "Local self-governed segments" section
    for heading in content.find_all(['h2', 'h3', 'h4']):
        heading_text = heading.get_text().lower()
        if 'local' in heading_text and ('segment' in heading_text or 'govern' in heading_text or 'self' in heading_text):
            # Found the section
            next_elem = heading.find_next_sibling()
            
            while next_elem and next_elem.name not in ['h2']:
                if next_elem.name == 'table':
                    # Parse table
                    for row in next_elem.find_all('tr')[1:]:  # Skip header
                        cells = row.find_all(['td', 'th'])
                        if len(cells) >= 2:
                            texts = [c.get_text(strip=True) for c in cells]
                            
                            # Extract name and type
                            name = None
                            lb_type = "Grama panchayat"  # Default
                            wards = "all"
                            
                            for text in texts:
                                text_lower = text.lower()
                                if 'municipality' in text_lower and 'corporation' not in text_lower:
                                    lb_type = "Municipality"
                                elif 'corporation' in text_lower:
                                    lb_type = "Municipal Corporation"
                                elif 'panchayat' in text_lower:
                                    lb_type = "Grama panchayat"
                                elif text and not text.isdigit() and len(text) > 2:
                                    # Check if it's not a type indicator
                                    if not any(x in text_lower for x in ['panchayat', 'municipality', 'corporation', 'taluk', 'ward', 'sl']):
                                        if name is None:
                                            name = text
                                
                                # Check for ward numbers
                                ward_match = re.search(r'ward[s]?\s*([\d\s,\-]+)', text_lower)
                                if ward_match:
                                    wards = ward_match.group(1).strip()
                            
                            if name:
                                local_bodies.append({
                                    'name': name,
                                    'type': lb_type,
                                    'wards': wards
                                })
                
                elif next_elem.name == 'p':
                    section_text += next_elem.get_text() + "\n"
                
                next_elem = next_elem.find_next_sibling()
            break
    
    # Also check for "Structure" section (some pages use this)
    if not local_bodies:
        for heading in content.find_all(['h2', 'h3']):
            if 'structure' in heading.get_text().lower():
                next_elem = heading.find_next_sibling()
                while next_elem and next_elem.name not in ['h2']:
                    if next_elem.name == 'table':
                        for row in next_elem.find_all('tr')[1:]:
                            cells = row.find_all(['td', 'th'])
                            if len(cells) >= 2:
                                texts = [c.get_text(strip=True) for c in cells]
                                name = texts[0] if texts[0] and not texts[0].isdigit() else (texts[1] if len(texts) > 1 else None)
                                if name and len(name) > 2:
                                    lb_type = "Grama panchayat"
                                    for t in texts:
                                        if 'municipality' in t.lower():
                                            lb_type = "Municipality"
                                        elif 'corporation' in t.lower():
                                            lb_type = "Municipal Corporation"
                                    local_bodies.append({'name': name, 'type': lb_type, 'wards': 'all'})
                    next_elem = next_elem.find_next_sibling()
                break
    
    return local_bodies, section_text


def scrape_ac(session, ac_num, ac_name, district):
    """Scrape a single AC"""
    urls = get_wikipedia_urls(ac_name)
    
    for url in urls:
        try:
            response = session.get(url, timeout=30)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                local_bodies, section_text = extract_local_bodies_from_page(soup)
                
                return {
                    'ac_number': ac_num,
                    'ac_name': ac_name,
                    'district': district,
                    'url': url,
                    'local_bodies': local_bodies,
                    'section_text': section_text[:1500],
                    'success': len(local_bodies) > 0
                }
        except Exception as e:
            continue
    
    return {
        'ac_number': ac_num,
        'ac_name': ac_name,
        'district': district,
        'local_bodies': [],
        'success': False
    }


def main():
    print("="*70)
    print("ENHANCED AC SCRAPER - Remaining 34 Constituencies")
    print("="*70)
    
    session = get_session()
    results = []
    success_count = 0
    
    for i, (ac_num, ac_name, district) in enumerate(PENDING_ACS, 1):
        print(f"[{i:2d}/34] AC {ac_num}: {ac_name}...", end=" ", flush=True)
        
        result = scrape_ac(session, ac_num, ac_name, district)
        results.append(result)
        
        if result['success']:
            success_count += 1
            print(f"OK ({len(result['local_bodies'])} local bodies)")
        else:
            print("MANUAL NEEDED")
        
        time.sleep(1.5)  # Respectful delay
    
    # Save results
    print(f"\n{'='*70}")
    print(f"RESULTS: {success_count}/{len(PENDING_ACS)} successful")
    print("="*70)
    
    with open('data/remaining_acs_scraped.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\nSaved to data/remaining_acs_scraped.json")
    
    # Show successful results
    successful = [r for r in results if r['success']]
    print(f"\nSuccessful extractions:")
    for r in successful:
        print(f"\n  AC {r['ac_number']}: {r['ac_name']}")
        for lb in r['local_bodies'][:5]:
            print(f"    - {lb['name']} ({lb['type']})")
    
    # Show failed
    failed = [r for r in results if not r['success']]
    if failed:
        print(f"\nNeed manual extraction ({len(failed)}):")
        for r in failed:
            print(f"  - AC {r['ac_number']}: {r['ac_name']}")


if __name__ == "__main__":
    main()
