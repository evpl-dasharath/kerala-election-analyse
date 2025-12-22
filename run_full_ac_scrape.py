"""
Run full AC to Ward mapping scrape for all 140 constituencies
"""

import sys
import io
import os

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from ac_ward_mapping_scraper import ACWardMappingScraper

def main():
    print("="*70)
    print("FULL AC -> WARD MAPPING SCRAPE")
    print("Scraping all 140 Assembly Constituencies")
    print("="*70)
    
    scraper = ACWardMappingScraper()
    
    # Run full scrape
    scraper.scrape_all(limit=None, delay=1.0)  # 1 second delay between requests
    
    # Export results
    os.makedirs("data", exist_ok=True)
    scraper.export_results("data/ac_local_body_complete.json")
    
    print("\n" + "="*70)
    print("DONE!")
    print("="*70)
    print("""
Output files:
1. data/ac_local_body_complete.json - Full data with raw text for failed pages
2. data/ac_local_body_complete.csv - Flattened CSV of successful mappings

Next steps:
1. Review the failed constituencies
2. Use AI to process raw text for those without tables
3. Match local body names to database codes
    """)

if __name__ == "__main__":
    main()
