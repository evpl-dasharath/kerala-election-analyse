"""
Test different constituency pages to find the best data sources
"""

import requests
from bs4 import BeautifulSoup
import re
import sys
import io

# Fix encoding for Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def analyze_constituency_page(url, name):
    """Analyze a constituency Wikipedia page in detail"""
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    print(f"\n{'='*70}")
    print(f"Analyzing: {name}")
    print(f"URL: {url}")
    print('='*70)
    
    try:
        response = session.get(url, timeout=30)
        soup = BeautifulSoup(response.content, 'html.parser')
        content_div = soup.find('div', {'class': 'mw-parser-output'})
        
        if not content_div:
            print("No content found!")
            return
        
        # Get full text
        full_text = content_div.get_text()
        
        # Look for local body related content
        keywords = ['panchayat', 'municipality', 'corporation', 'block', 'taluk', 'local body', 
                   'gram panchayat', 'comprises', 'consists of', 'wards', 'divisions']
        
        # Check if any keywords exist
        found_keywords = []
        for kw in keywords:
            if kw.lower() in full_text.lower():
                found_keywords.append(kw)
        
        print(f"\nKeywords found in page: {found_keywords}")
        
        # Extract paragraphs
        paragraphs = content_div.find_all('p')
        relevant_paras = []
        for p in paragraphs:
            text = p.get_text()
            if len(text) > 50:  # Skip very short paragraphs
                for kw in keywords:
                    if kw.lower() in text.lower():
                        relevant_paras.append(text)
                        break
        
        print(f"\nRelevant paragraphs found: {len(relevant_paras)}")
        for i, para in enumerate(relevant_paras[:3]):
            print(f"\n--- Paragraph {i+1} ---")
            print(para[:500])
        
        # Look for infobox
        infobox = content_div.find('table', {'class': re.compile('infobox')})
        if infobox:
            print("\n--- INFOBOX DATA ---")
            rows = infobox.find_all('tr')
            for row in rows:
                th = row.find('th')
                td = row.find('td')
                if th and td:
                    label = th.get_text(strip=True)
                    value = td.get_text(strip=True)
                    # Check for relevant labels
                    if any(kw in label.lower() for kw in ['district', 'local', 'panchayat', 'block', 'taluk', 'state']):
                        print(f"  {label}: {value[:100]}")
        
        # Look for geographic subdivision info
        print("\n--- SEARCHING FOR LOCAL BODY INFO ---")
        
        # Pattern 1: "consists of X panchayats"
        pattern1 = re.findall(r'consists?\s+of\s+([^.]+(?:panchayat|municipality|corporation)[^.]*)', 
                             full_text, re.IGNORECASE)
        if pattern1:
            print("Pattern 'consists of': ", pattern1[:2])
        
        # Pattern 2: "comprises X, Y, Z"
        pattern2 = re.findall(r'comprises?\s+([^.]+(?:panchayat|municipality|ward)[^.]*)', 
                             full_text, re.IGNORECASE)
        if pattern2:
            print("Pattern 'comprises': ", pattern2[:2])
        
        # Pattern 3: Look for bullet lists with local bodies
        lists = content_div.find_all(['ul', 'ol'])
        lb_items = []
        for lst in lists:
            items = lst.find_all('li')
            for item in items:
                text = item.get_text().lower()
                if any(kw in text for kw in ['panchayat', 'municipality', 'corporation']):
                    lb_items.append(item.get_text(strip=True))
        
        if lb_items:
            print("\nLocal bodies from lists:")
            for item in lb_items[:10]:
                print(f"  - {item[:100]}")
        
        return {
            'name': name,
            'has_data': len(relevant_paras) > 0 or len(lb_items) > 0,
            'paragraphs': relevant_paras,
            'list_items': lb_items
        }
        
    except Exception as e:
        print(f"Error: {e}")
        return None


# Test multiple constituencies
test_urls = [
    ("https://en.wikipedia.org/wiki/Manjeshwaram_(State_Assembly_constituency)", "Manjeshwaram"),
    ("https://en.wikipedia.org/wiki/Kasaragod_(State_Assembly_constituency)", "Kasaragod"),
    ("https://en.wikipedia.org/wiki/Thiruvananthapuram_(State_Assembly_constituency)", "Thiruvananthapuram"),
    ("https://en.wikipedia.org/wiki/Attingal_(State_Assembly_constituency)", "Attingal"),
    ("https://en.wikipedia.org/wiki/Kozhikode_South_(State_Assembly_constituency)", "Kozhikode South"),
]

print("Testing multiple constituency pages to find local body information...")
print("This will help us understand what data is available on Wikipedia.\n")

results = []
for url, name in test_urls:
    result = analyze_constituency_page(url, name)
    if result:
        results.append(result)

print("\n" + "="*70)
print("SUMMARY")
print("="*70)
for r in results:
    status = "HAS DATA" if r.get('has_data') else "NO DATA"
    print(f"{r['name']:30s} | {status}")

print("\n" + "="*70)
print("RECOMMENDATION")
print("="*70)
print("""
Based on this analysis, we may need to:
1. Try an alternative source for AC-to-local body mapping
2. Use AI to interpret the available text
3. Find official Kerala government sources with this data
4. Manually create the mapping using Election Commission data
""")
