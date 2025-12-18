
import sqlite3
import time
import logging
from kerala_complete_scraper import KeralaElectionScraper

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

def populate_wards():
    scraper = KeralaElectionScraper()
    conn = sqlite3.connect(scraper.db_path)
    cursor = conn.cursor()
    
    # Get all Local Bodies
    cursor.execute("SELECT lb_code, lb_type, lb_name FROM local_bodies")
    local_bodies = cursor.fetchall()
    
    total_lbs = len(local_bodies)
    logging.info(f"Found {total_lbs} Local Bodies. Starting Ward Name population (Index 5)...")
    
    for i, (lb_code, lb_type, lb_name) in enumerate(local_bodies):
        try:
            # Fetch Ward List (includes Names)
            result = scraper.get_wards(lb_code, lb_type)
            
            # Use RAW payload to control extraction (Index 5 = Name)
            if result['success'] and 'payload' in result['raw']:
                items = result['raw']['payload']
                
                for item in items:
                    if len(item) > 5:
                        w_code = item[0]
                        w_name = item[5] # Index 5 is Name
                        
                        try:
                            w_num = int(w_code[-3:])
                        except:
                            w_num = 0
                            
                        # Update DB
                        cursor.execute('''
                            INSERT OR REPLACE INTO wards (ward_code, ward_name, ward_number, lb_code)
                            VALUES (?, ?, ?, ?)
                        ''', (w_code, w_name, w_num, lb_code))
                
                conn.commit()
                if i % 10 == 0:
                    logging.info(f"[{i+1}/{total_lbs}] Processed {lb_name} ({len(items)} wards)")
            else:
                logging.warning(f"Failed to fetch wards for {lb_name} ({lb_code})")
                
        except Exception as e:
            logging.error(f"Error processing {lb_code}: {e}")
            
        time.sleep(0.1) # Respectful delay
        
    conn.close()
    logging.info("Ward Name population COMPLETE.")

if __name__ == "__main__":
    populate_wards()
