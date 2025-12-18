
import logging
from kerala_complete_scraper import KeralaElectionScraper

logging.basicConfig(level=logging.INFO)

def check_structure():
    scraper = KeralaElectionScraper()
    # Check G01014 (Thiruvananthapuram Corp where data looked wrong)
    lb_code = 'G01014'
    lb_type = 'C' # Corporation
    
    print(f"Fetching raw wards for {lb_code}...")
    result = scraper.get_wards(lb_code, lb_type)
    
    if result['success'] and 'payload' in result['raw']:
        items = result['raw']['payload']
        if len(items) > 0:
            print(f"Found {len(items)} items. First item structure:")
            print(items[0])
            print("---")
            # Try to guess columns
            for i, val in enumerate(items[0]):
                print(f"Index {i}: {val}")
        else:
            print("Payload is empty")
    else:
        print("Failed to fetch:", result)

if __name__ == "__main__":
    check_structure()
