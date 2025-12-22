import pandas as pd
import sqlite3
import re
from typing import List

class WardACMapper:
    """
    Finalize ward-to-AC mapping from local body mappings
    """
    
    def __init__(self, db_path: str = "kerala_elections_2025.db"):
        self.db_path = db_path
    
    def parse_ward_range(self, ward_str: str) -> List[int]:
        """Parse ward range string like "1-10" or "1,3,5-7" into list"""
        if not ward_str or ward_str.lower() in ['all', 'nan', 'none']:
            return []
        
        wards = []
        parts = re.split(r'[,;]', str(ward_str))
        
        for part in parts:
            part = part.strip()
            if '-' in part or '–' in part:
                range_parts = re.split(r'[-–]', part)
                if len(range_parts) == 2:
                    try:
                        start = int(range_parts[0].strip())
                        end = int(range_parts[1].strip())
                        wards.extend(range(start, end + 1))
                    except ValueError:
                        pass
            else:
                try:
                    wards.append(int(part))
                except ValueError:
                    pass
        
        return sorted(set(wards))
    
    def get_all_wards_for_lb(self, lb_code: str) -> List[str]:
        """Get all ward codes for a local body from results table"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT DISTINCT ward_code 
            FROM results 
            WHERE substr(ward_code, 1, 6) = ?
            ORDER BY ward_code
        ''', [lb_code])
        
        wards = [row[0] for row in cursor.fetchall()]
        conn.close()
        
        return wards
    
    def create_ward_level_mapping(self):
        """Create final ward-to-AC mapping from local body mappings"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Clear existing ward mappings
        cursor.execute('DELETE FROM ward_ac_mapping')
        
        # Get all AC-LB mappings
        cursor.execute('''
            SELECT 
                m.ac_code,
                m.lb_code,
                m.lb_name,
                m.wards_included,
                m.is_complete,
                ac.ac_name
            FROM ac_local_body_mapping m
            JOIN assembly_constituencies ac ON m.ac_code = ac.ac_code
            WHERE m.lb_code IS NOT NULL
            ORDER BY m.ac_code, m.lb_code
        ''')
        
        mappings = cursor.fetchall()
        total_wards_mapped = 0
        
        for ac_code, lb_code, lb_name, wards_str, is_complete, ac_name in mappings:
            if is_complete:
                # Map all wards of this local body to this AC
                all_wards = self.get_all_wards_for_lb(lb_code)
                
                for ward_code in all_wards:
                    # Extract ward number from ward code (last 3 digits)
                    ward_num = int(ward_code[-3:])
                    
                    cursor.execute('''
                        INSERT INTO ward_ac_mapping (ward_code, lb_code, ac_code, ward_number)
                        VALUES (?, ?, ?, ?)
                    ''', (ward_code, lb_code, ac_code, ward_num))
                    total_wards_mapped += 1
                
                print(f"✓ {ac_name}: Mapped all {len(all_wards)} wards of {lb_name}")
                
            else:
                # Map specific wards only
                ward_numbers = self.parse_ward_range(wards_str)
                
                if ward_numbers:
                    for ward_num in ward_numbers:
                        ward_code = f"{lb_code}{ward_num:03d}"
                        
                        cursor.execute('''
                            INSERT INTO ward_ac_mapping (ward_code, lb_code, ac_code, ward_number)
                            VALUES (?, ?, ?, ?)
                        ''', (ward_code, lb_code, ac_code, ward_num))
                        total_wards_mapped += 1
                    
                    print(f"✓ {ac_name}: Mapped wards {wards_str} of {lb_name}")
                else:
                    print(f"⚠️  {ac_name}: Could not parse ward range '{wards_str}' for {lb_name}")
        
        conn.commit()
        conn.close()
        
        print(f"\n✅ Total wards mapped: {total_wards_mapped}")
    
    def get_unmapped_wards(self) -> pd.DataFrame:
        """Find wards that haven't been mapped to any AC"""
        conn = sqlite3.connect(self.db_path)
        
        unmapped = pd.read_sql_query('''
            SELECT DISTINCT
                r.ward_code,
                lb.lb_name,
                lb.lb_type,
                d.district_name
            FROM results r
            LEFT JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
            LEFT JOIN districts d ON lb.district_code = d.district_code
            LEFT JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
            WHERE wm.ward_code IS NULL
            ORDER BY d.district_name, lb.lb_name, r.ward_code
        ''', conn)
        
        conn.close()
        return unmapped
    
    def validate_mapping(self) -> Dict:
        """Validate the AC mapping"""
        conn = sqlite3.connect(self.db_path)
        
        stats = {}
        
        # Total wards in results
        stats['total_wards_in_db'] = pd.read_sql_query(
            'SELECT COUNT(DISTINCT ward_code) as count FROM results', conn
        ).iloc[0]['count']
        
        # Mapped wards
        stats['total_wards_mapped'] = pd.read_sql_query(
            'SELECT COUNT(DISTINCT ward_code) as count FROM ward_ac_mapping', conn
        ).iloc[0]['count']
        
        # Unmapped wards
        stats['unmapped_wards'] = stats['total_wards_in_db'] - stats['total_wards_mapped']
        
        # Mapping coverage
        stats['coverage_percentage'] = (stats['total_wards_mapped'] / stats['total_wards_in_db'] * 100) if stats['total_wards_in_db'] > 0 else 0
        
        # ACs with mappings
        stats['acs_with_mappings'] = pd.read_sql_query(
            'SELECT COUNT(DISTINCT ac_code) as count FROM ward_ac_mapping', conn
        ).iloc[0]['count']
        
        conn.close()
        return stats
    
    def export_ac_aggregated_results(self, output_file: str = "ac_aggregated_results.csv"):
        """Export aggregated results by Assembly Constituency"""
        conn = sqlite3.connect(self.db_path)
        
        ac_results = pd.read_sql_query('''
            SELECT 
                ac.ac_number,
                ac.ac_name,
                ac.district,
                r.party_code,
                COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as wards_won,
                SUM(r.votes) as total_votes,
                COUNT(DISTINCT r.ward_code) as total_wards_contested,
                ROUND(SUM(r.votes) * 100.0 / SUM(SUM(r.votes)) OVER (PARTITION BY ac.ac_code), 2) as vote_share_percentage
            FROM results r
            JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
            JOIN assembly_constituencies ac ON wm.ac_code = ac.ac_code
            GROUP BY ac.ac_number, ac.ac_name, r.party_code
            ORDER BY ac.ac_number, total_votes DESC
        ''', conn)
        
        conn.close()
        
        ac_results.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"\n✅ AC aggregated results exported to {output_file}")
        return ac_results
    
    def export_ac_summary(self, output_file: str = "ac_summary.csv"):
        """Export AC-wise summary showing leading party"""
        conn = sqlite3.connect(self.db_path)
        
        # Get leading party in each AC based on wards won
        ac_summary = pd.read_sql_query('''
            WITH ac_party_stats AS (
                SELECT 
                    ac.ac_code,
                    ac.ac_number,
                    ac.ac_name,
                    ac.district,
                    r.party_code,
                    COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as wards_won,
                    SUM(r.votes) as total_votes,
                    COUNT(DISTINCT r.ward_code) as total_wards
                FROM results r
                JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
                JOIN assembly_constituencies ac ON wm.ac_code = ac.ac_code
                GROUP BY ac.ac_code, r.party_code
            ),
            ranked AS (
                SELECT 
                    *,
                    ROW_NUMBER() OVER (PARTITION BY ac_code ORDER BY wards_won DESC, total_votes DESC) as rank
                FROM ac_party_stats
            )
            SELECT 
                ac_number,
                ac_name,
                district,
                party_code as leading_party,
                wards_won as leading_party_wards,
                total_votes as leading_party_votes,
                total_wards
            FROM ranked
            WHERE rank = 1
            ORDER BY ac_number
        ''', conn)
        
        conn.close()
        
        ac_summary.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"✅ AC summary exported to {output_file}")
        return ac_summary


def main():
    """Main execution"""
    mapper = WardACMapper()
    
    print("Ward-to-AC Mapping Finalizer")
    print("=" * 60)
    
    print("\nStep 1: Creating ward-level mappings...")
    mapper.create_ward_level_mapping()
    
    print("\nStep 2: Validating mapping...")
    stats = mapper.validate_mapping()
    print(f"\nMapping Statistics:")
    print(f"  Total wards in database: {stats['total_wards_in_db']}")
    print(f"  Wards mapped to ACs: {stats['total_wards_mapped']}")
    print(f"  Unmapped wards: {stats['unmapped_wards']}")
    print(f"  Coverage: {stats['coverage_percentage']:.1f}%")
    print(f"  ACs with mappings: {stats['acs_with_mappings']}/140")
    
    if stats['unmapped_wards'] > 0:
        print("\nStep 3: Finding unmapped wards...")
        unmapped = mapper.get_unmapped_wards()
        unmapped.to_csv('unmapped_wards.csv', index=False, encoding='utf-8-sig')
        print(f"  ⚠️  {len(unmapped)} unmapped wards saved to unmapped_wards.csv")
        print("  Review this file and update ac_local_body_mapping table manually")
    
    print("\nStep 4: Exporting AC-level analysis...")
    mapper.export_ac_aggregated_results()
    mapper.export_ac_summary()
    
    print("\n✅ Done! Check the exported CSV files for analysis.")


if __name__ == "__main__":
    main()
