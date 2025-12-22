"""
Scrape remaining AC pages and extract local body data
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

# Remaining ACs to process
PENDING_ACS = [
    (16, "Peravoor", "Kannur"),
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
    (80, "Kochi", "Ernakulam"),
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
    (124, "Kollam", "Kollam"),
    (125, "Eravipuram", "Kollam"),
    (126, "Chathannoor", "Kollam"),
    (128, "Attingal", "Thiruvananthapuram"),
    (132, "Kazhakootam", "Thiruvananthapuram"),
    (135, "Nemom", "Thiruvananthapuram"),
    (136, "Aruvikkara", "Thiruvananthapuram"),
    (139, "Kovalam", "Thiruvananthapuram"),
]

def get_wikipedia_url(ac_name):
    """Generate possible Wikipedia URLs for an AC"""
    # Clean name for URL
    name = ac_name.replace(" ", "_")
    return [
        f"https://en.wikipedia.org/wiki/{name}_Assembly_constituency",
        f"https://en.wikipedia.org/wiki/{name}_(State_Assembly_constituency)",
    ]

def extract_local_bodies(soup, ac_name):
    """Extract local body information from Wikipedia page"""
    content_div = soup.find('div', {'class': 'mw-parser-output'})
    if not content_div:
        return [], ""
    
    local_bodies = []
    raw_text = ""
    
    # Method 1: Find "Local self-governed segments" section
    headings = content_div.find_all(['h2', 'h3'])
    for heading in headings:
        heading_text = heading.get_text().lower()
        if 'local' in heading_text and ('segment' in heading_text or 'govern' in heading_text):
            # Found the section - get all content until next heading
            next_elem = heading.find_next_sibling()
            section_text = []
            
            while next_elem and next_elem.name not in ['h2', 'h3']:
                section_text.append(next_elem.get_text())
                
                # Look for tables
                if next_elem.name == 'table' and 'wikitable' in str(next_elem.get('class', [])):
                    rows = next_elem.find_all('tr')[1:]
                    for row in rows:
                        cells = row.find_all(['td', 'th'])
                        if len(cells) >= 2:
                            texts = [c.get_text(strip=True) for c in cells]
                            # Try to identify name and type
                            name = None
                            lb_type = None
                            taluk = None
                            
                            for i, text in enumerate(texts):
                                if not text or text.isdigit():
                                    continue
                                text_lower = text.lower()
                                if 'panchayat' in text_lower:
                                    lb_type = "Grama panchayat"
                                elif 'municipality' in text_lower and 'corporation' not in text_lower:
                                    lb_type = "Municipality"
                                elif 'corporation' in text_lower:
                                    lb_type = "Municipal Corporation"
                                elif lb_type is None and len(text) > 2 and not any(x in text_lower for x in ['ward', 'taluk', 'no.', 'sl']):
                                    name = text
                                elif 'taluk' in texts[i-1].lower() if i > 0 else False:
                                    taluk = text
                            
                            if name:
                                local_bodies.append({
                                    'name': name,
                                    'type': lb_type or 'Grama panchayat',
                                    'wards': 'all',
                                    'taluk': taluk or ''
                                })
                
                next_elem = next_elem.find_next_sibling()
            
            raw_text = '\n'.join(section_text)
            break
    
    return local_bodies, raw_text

def scrape_ac(ac_num, ac_name, district):
    """Scrape a single AC page"""
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    urls = get_wikipedia_url(ac_name)
    
    for url in urls:
        try:
            response = session.get(url, timeout=30)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                local_bodies, raw_text = extract_local_bodies(soup, ac_name)
                
                return {
                    'ac_number': ac_num,
                    'ac_name': ac_name,
                    'district': district,
                    'url': url,
                    'local_bodies': local_bodies,
                    'raw_text': raw_text[:2000] if raw_text else '',
                    'success': len(local_bodies) > 0
                }
        except Exception as e:
            continue
    
    return {
        'ac_number': ac_num,
        'ac_name': ac_name,
        'district': district,
        'url': '',
        'local_bodies': [],
        'raw_text': '',
        'success': False,
        'error': 'Page not found'
    }


def main():
    print("="*70)
    print("Scraping Remaining AC Pages")
    print("="*70)
    
    results = []
    success_count = 0
    
    for i, (ac_num, ac_name, district) in enumerate(PENDING_ACS, 1):
        print(f"\n[{i}/{len(PENDING_ACS)}] AC {ac_num}: {ac_name}...", end=" ")
        
        result = scrape_ac(ac_num, ac_name, district)
        results.append(result)
        
        if result['success']:
            success_count += 1
            print(f"OK ({len(result['local_bodies'])} local bodies)")
        else:
            print("NEEDS MANUAL")
        
        time.sleep(1)
    
    print(f"\n{'='*70}")
    print(f"SUMMARY")
    print(f"{'='*70}")
    print(f"Total: {len(PENDING_ACS)}")
    print(f"Success: {success_count}")
    print(f"Need manual: {len(PENDING_ACS) - success_count}")
    
    # Save results
    with open('data/pending_ac_scrape.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\nResults saved to data/pending_ac_scrape.json")
    
    # Show sample successful results
    successful = [r for r in results if r['success']]
    if successful:
        print(f"\nSample successful results:")
        for r in successful[:3]:
            print(f"\n{r['ac_number']}. {r['ac_name']}:")
            for lb in r['local_bodies'][:3]:
                print(f"   - {lb['name']} ({lb['type']})")
    
    # Show ones that need manual processing
    failed = [r for r in results if not r['success']]
    if failed:
        print(f"\nNeed manual processing:")
        for r in failed:
            print(f"   - AC {r['ac_number']}: {r['ac_name']}")


if __name__ == "__main__":
    main()
