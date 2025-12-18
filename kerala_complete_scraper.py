import requests
import json
import pandas as pd
import time
import sqlite3
from pathlib import Path
from typing import Dict, List, Tuple
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)

class KeralaElectionScraper:
    """
    Complete scraper for Kerala Local Body Election Results 2025
    """
    
    BASE_URL = "https://lbtrend.kerala.gov.in"
    DISTRICT_VIEW_URL = f"{BASE_URL}/includes/stateView2_ajax.php"
    WARD_VIEW_URL = f"{BASE_URL}/includes/lb_ajax2.php"
    
    DISTRICTS = {
        'D01001': 'THIRUVANANTHAPURAM',
        'D02001': 'KOLLAM',
        'D03001': 'PATHANAMTHITTA',
        'D04001': 'ALAPPUZHA',
        'D05001': 'KOTTAYAM',
        'D06001': 'IDUKKI',
        'D07001': 'ERNAKULAM',
        'D08001': 'THRISSUR',
        'D09001': 'PALAKKAD',
        'D10001': 'MALAPPURAM',
        'D11001': 'KOZHIKODE',
        'D12001': 'WAYANAD',
        'D13001': 'KANNUR',
        'D14001': 'KASARGOD'
    }
    
    LB_TYPES = {
        'P': 'Panchayat',
        'M': 'Municipality',
        'C': 'Corporation',
        'B': 'Block'
    }
    
    def __init__(self, db_path: str = "kerala_elections_2025.db"):
        self.db_path = db_path
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:146.0) Gecko/20100101 Firefox/146.0',
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
            'X-Requested-With': 'XMLHttpRequest',
            'Origin': self.BASE_URL,
            'Referer': f'{self.BASE_URL}/index.php'
        })
        self.init_database()
        
    def init_database(self):
        """Initialize SQLite database with proper schema"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Districts table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS districts (
                district_code TEXT PRIMARY KEY,
                district_name TEXT NOT NULL,
                district_number INTEGER
            )
        ''')
        
        # Local Bodies table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS local_bodies (
                lb_code TEXT PRIMARY KEY,
                lb_name TEXT NOT NULL,
                lb_type TEXT,
                district_code TEXT,
                total_wards INTEGER,
                FOREIGN KEY (district_code) REFERENCES districts(district_code)
            )
        ''')
        
        # Wards table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS wards (
                ward_code TEXT PRIMARY KEY,
                ward_name TEXT,
                ward_number INTEGER,
                lb_code TEXT,
                total_voters INTEGER,
                total_polled INTEGER,
                polling_percentage REAL,
                FOREIGN KEY (lb_code) REFERENCES local_bodies(lb_code)
            )
        ''')
        
        # Results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ward_code TEXT,
                party_code TEXT,
                party_name TEXT,
                candidate_name_malayalam TEXT,
                candidate_name_english TEXT,
                votes INTEGER,
                rank INTEGER,
                is_winner BOOLEAN,
                last_updated TEXT,
                FOREIGN KEY (ward_code) REFERENCES wards(ward_code)
            )
        ''')
        
        # Scraping progress table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scraping_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ward_code TEXT UNIQUE,
                status TEXT,
                scraped_at TEXT,
                error_message TEXT
            )
        ''')
        
        # Insert district data
        for code, name in self.DISTRICTS.items():
            district_num = int(code[1:3])
            cursor.execute('''
                INSERT OR IGNORE INTO districts (district_code, district_name, district_number)
                VALUES (?, ?, ?)
            ''', (code, name, district_num))
        
        conn.commit()
        conn.close()
        logging.info(f"Database initialized at {self.db_path}")
    
    def get_local_bodies(self, district_code: str, lb_type: str = 'P') -> Dict:
        """
        Get list of local bodies for a district
        
        Args:
            district_code: District code (e.g., 'D01001')
            lb_type: P=Panchayat, M=Municipality, C=Corporation, B=Block
            
        Returns:
            Dict with success status and data containing list of local bodies
        """
        payload = f'_p=dv&_l={lb_type}&_d={district_code}&_s=L'
        
        try:
            response = self.session.post(
                self.DISTRICT_VIEW_URL,
                data=payload,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            
            # Parse local bodies from payload
            # Format: [lb_code, lb_name, total_wards, ...]
            local_bodies = []
            if 'payload' in data:
                for item in data['payload']:
                    lb_info = {
                        'lb_code': item[0],
                        'lb_name': item[1],
                        'total_wards': int(item[2]) if len(item) > 2 else 0
                    }
                    local_bodies.append(lb_info)
            
            return {'success': True, 'data': local_bodies, 'raw': data}
            
        except Exception as e:
            logging.error(f"Error getting local bodies for {district_code}, type {lb_type}: {e}")
            return {'success': False, 'error': str(e)}
    
    def get_wards(self, lb_code: str, lb_type: str = 'P') -> Dict:
        """
        Get list of wards for a local body
        
        Args:
            lb_code: Local body code (e.g., 'G01014')
            lb_type: P=Panchayat, M=Municipality, C=Corporation
            
        Returns:
            Dict with success status and list of ward codes
        """
        payload = f'_p=wv&_w={lb_code}&_t={lb_type}&_s=L'
        
        try:
            response = self.session.post(
                self.WARD_VIEW_URL,
                data=payload,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            
            # Parse wards from payload
            wards = []
            if 'payload' in data:
                for item in data['payload']:
                    # Format is [ward_code, ... , ward_name (approx idx 5), ...]
                    # Index 5 identified as Ward Name (e.g., MAYAM)
                    ward_info = {
                        'ward_code': item[0] if len(item) > 0 else '',
                        'ward_name': item[5] if len(item) > 5 else ''
                    }
                    wards.append(ward_info)
            
            return {'success': True, 'data': wards, 'raw': data}
            
        except Exception as e:
            logging.error(f"Error getting wards for {lb_code}: {e}")
            return {'success': False, 'error': str(e)}
    
    def get_ward_results(self, ward_code: str, lb_type: str = 'P') -> Dict:
        """
        Get detailed results for a specific ward
        
        Args:
            ward_code: Ward code (e.g., 'G01014001')
            lb_type: P=Panchayat, M=Municipality, C=Corporation
        """
        payload = f'_p=can&_w={ward_code}&_t={lb_type}&_s=L'
        
        try:
            response = self.session.post(
                self.WARD_VIEW_URL,
                data=payload,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            
            return {'success': True, 'data': data}
            
        except Exception as e:
            logging.error(f"Error getting results for ward {ward_code}: {e}")
            return {'success': False, 'error': str(e)}
    
    def parse_ward_results(self, json_data: Dict) -> pd.DataFrame:
        """Parse ward results JSON to DataFrame"""
        if 'payload' not in json_data or not json_data['payload']:
            return pd.DataFrame()
        
        results = []
        for candidate in json_data['payload']:
            # Safely extract values, handling None cases
            votes = candidate[4] if len(candidate) > 4 and candidate[4] is not None else 0
            rank = candidate[5] if len(candidate) > 5 and candidate[5] is not None else 0
            
            result = {
                'party_code': candidate[0] if len(candidate) > 0 and candidate[0] else '',
                'party_number': candidate[1] if len(candidate) > 1 and candidate[1] is not None else 0,
                'candidate_name_english': candidate[2] if len(candidate) > 2 and candidate[2] else '',
                'candidate_name_malayalam': candidate[3] if len(candidate) > 3 and candidate[3] else '',
                'votes': int(votes) if votes else 0,
                'rank': int(rank) if rank else 0,
                'is_winner': (rank == 1) if rank else False
            }
            results.append(result)
        
        df = pd.DataFrame(results)
        
        if 'mdata' in json_data and json_data['mdata']:
            df['last_updated'] = json_data['mdata'].get('ut', '')
        else:
            df['last_updated'] = ''
        
        return df
    
    def save_local_body_to_db(self, lb_code: str, lb_name: str, lb_type: str, district_code: str, total_wards: int):
        """Save local body info to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO local_bodies (lb_code, lb_name, lb_type, district_code, total_wards)
            VALUES (?, ?, ?, ?, ?)
        ''', (lb_code, lb_name, lb_type, district_code, total_wards))
        
        conn.commit()
        conn.close()
    
    def save_ward_results_to_db(self, ward_code: str, df: pd.DataFrame):
        """Save ward results to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Delete existing results for this ward
        cursor.execute('DELETE FROM results WHERE ward_code = ?', (ward_code,))
        
        # Insert new results
        for _, row in df.iterrows():
            cursor.execute('''
                INSERT INTO results (
                    ward_code, party_code, candidate_name_malayalam,
                    candidate_name_english, votes, rank, is_winner, last_updated
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                ward_code,
                row['party_code'],
                row['candidate_name_malayalam'],
                row['candidate_name_english'],
                row['votes'],
                row['rank'],
                row['is_winner'],
                row.get('last_updated', '')
            ))
        
        # Update progress
        cursor.execute('''
            INSERT OR REPLACE INTO scraping_progress (ward_code, status, scraped_at, error_message)
            VALUES (?, 'completed', ?, NULL)
        ''', (ward_code, datetime.now().isoformat()))
        
        conn.commit()
        conn.close()
    
    def scrape_all_data(self, lb_types: List[str] = ['P', 'M', 'C']):
        """
        Scrape all election data
        
        Args:
            lb_types: List of local body types to scrape (P=Panchayat, M=Municipality, C=Corporation)
        """
        total_wards_scraped = 0
        
        for district_code, district_name in self.DISTRICTS.items():
            logging.info(f"\n{'='*70}")
            logging.info(f"DISTRICT: {district_name} ({district_code})")
            logging.info(f"{'='*70}")
            
            for lb_type in lb_types:
                logging.info(f"\n  Processing {self.LB_TYPES[lb_type]}s...")
                
                # Get all local bodies in this district
                lb_response = self.get_local_bodies(district_code, lb_type)
                
                if not lb_response['success']:
                    logging.warning(f"  Could not fetch {self.LB_TYPES[lb_type]}s for {district_name}")
                    continue
                
                local_bodies = lb_response['data']
                logging.info(f"  Found {len(local_bodies)} {self.LB_TYPES[lb_type]}s")
                
                for lb in local_bodies:
                    lb_code = lb['lb_code']
                    lb_name = lb['lb_name']
                    total_wards = lb['total_wards']
                    
                    logging.info(f"\n    {lb_name} ({lb_code}) - {total_wards} wards")
                    
                    # Save local body to DB
                    self.save_local_body_to_db(lb_code, lb_name, lb_type, district_code, total_wards)
                    
                    # Scrape each ward
                    for ward_num in range(1, total_wards + 1):
                        ward_code = f"{lb_code}{ward_num:03d}"
                        
                        result = self.get_ward_results(ward_code, lb_type)
                        
                        if result['success'] and 'payload' in result['data'] and result['data']['payload']:
                            df = self.parse_ward_results(result['data'])
                            
                            if not df.empty:
                                self.save_ward_results_to_db(ward_code, df)
                                total_wards_scraped += 1
                                winner = df[df['is_winner'] == True]
                                if not winner.empty:
                                    winner_party = winner.iloc[0]['party_code']
                                    winner_votes = winner.iloc[0]['votes']
                                    logging.info(f"      ✓ Ward {ward_num:02d}: {winner_party} won ({winner_votes} votes)")
                                else:
                                    logging.info(f"      ✓ Ward {ward_num:02d}: {len(df)} candidates")
                        else:
                            logging.warning(f"      ✗ Ward {ward_num:02d}: No data")
                        
                        time.sleep(0.3)  # Small delay between wards
                    
                    time.sleep(1)  # Delay between local bodies
                
                time.sleep(2)  # Delay between types
        
        logging.info(f"\n{'='*70}")
        logging.info(f"SCRAPING COMPLETE: {total_wards_scraped} wards scraped")
        logging.info(f"{'='*70}")
    
    def get_statistics(self) -> Dict:
        """Get scraping statistics"""
        conn = sqlite3.connect(self.db_path)
        
        stats = {
            'total_districts': pd.read_sql_query("SELECT COUNT(*) as count FROM districts", conn).iloc[0]['count'],
            'total_local_bodies': pd.read_sql_query("SELECT COUNT(*) as count FROM local_bodies", conn).iloc[0]['count'],
            'total_wards': pd.read_sql_query("SELECT COUNT(DISTINCT ward_code) as count FROM results", conn).iloc[0]['count'],
            'total_candidates': pd.read_sql_query("SELECT COUNT(*) as count FROM results", conn).iloc[0]['count'],
            'completed_wards': pd.read_sql_query("SELECT COUNT(*) as count FROM scraping_progress WHERE status='completed'", conn).iloc[0]['count']
        }
        
        conn.close()
        return stats
    
    def export_to_csv(self, output_dir: str = "data"):
        """Export all data to CSV files"""
        Path(output_dir).mkdir(exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        
        # Export districts
        pd.read_sql_query("SELECT * FROM districts", conn).to_csv(
            f"{output_dir}/districts.csv", index=False, encoding='utf-8-sig'
        )
        
        # Export local bodies
        pd.read_sql_query("SELECT * FROM local_bodies", conn).to_csv(
            f"{output_dir}/local_bodies.csv", index=False, encoding='utf-8-sig'
        )
        
        # Export complete results with all joins
        pd.read_sql_query("""
            SELECT 
                r.ward_code,
                r.party_code,
                r.candidate_name_malayalam,
                r.candidate_name_english,
                r.votes,
                r.rank,
                r.is_winner,
                r.last_updated,
                lb.lb_code,
                lb.lb_name,
                lb.lb_type,
                lb.district_code,
                d.district_name
            FROM results r
            LEFT JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
            LEFT JOIN districts d ON lb.district_code = d.district_code
            ORDER BY d.district_number, lb.lb_code, r.ward_code, r.rank
        """, conn).to_csv(
            f"{output_dir}/complete_results.csv", index=False, encoding='utf-8-sig'
        )
        
        # Export party-wise summary
        pd.read_sql_query("""
            SELECT 
                d.district_name,
                r.party_code,
                COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as seats_won,
                SUM(r.votes) as total_votes
            FROM results r
            LEFT JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
            LEFT JOIN districts d ON lb.district_code = d.district_code
            GROUP BY d.district_name, r.party_code
            ORDER BY d.district_name, seats_won DESC
        """, conn).to_csv(
            f"{output_dir}/party_summary.csv", index=False, encoding='utf-8-sig'
        )
        
        conn.close()
        logging.info(f"Data exported to {output_dir}/")


def main():
    """Main execution"""
    scraper = KeralaElectionScraper()
    
    # Test with a single ward first
    print("Testing with sample ward (Thiruvananthapuram - Amboori - Mayam)...")
    result = scraper.get_ward_results('G01014001', 'P')
    
    if result['success']:
        df = scraper.parse_ward_results(result['data'])
        print("\nSample Results:")
        print(df[['party_code', 'candidate_name_malayalam', 'votes', 'rank', 'is_winner']])
        print(f"\nWinner: {df[df['is_winner']==True]['party_code'].values[0]}")
    
    # Uncomment to run full scrape
    print("\n" + "="*70)
    print("To scrape all data, uncomment the following lines in the code:")
    print("  scraper.scrape_all_data(['P', 'M', 'C'])")
    print("  scraper.export_to_csv()")
    print("="*70)
    
    # scraper.scrape_all_data(['P', 'M', 'C'])  # Scrape Panchayats, Municipalities, Corporations
    # scraper.export_to_csv()
    # stats = scraper.get_statistics()
    # print(f"\nStatistics: {stats}")


if __name__ == "__main__":
    main()
