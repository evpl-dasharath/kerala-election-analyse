"""
Parse Urban Local Body (Municipality/Corporation) to Assembly Constituency mappings for Kerala.

This script:
1. Reads the urban constituencies mapping CSV
2. Filters for Kerala (State Code = 32)
3. Creates ward-level mapping to ACs
4. Exports clean mapping file
"""

import pandas as pd
from pathlib import Path
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Constants
STATE_CODE_KERALA = 32
RAW_DATA_FILE = Path(__file__).parent.parent / "raw" / "constituencies_mapping_urban.16Dec2025.csv" / "constituencies_mapping_urban.16Dec2025.csv"
OUTPUT_DIR = Path(__file__).parent.parent / "data"

def load_and_filter_kerala_data():
    """Load CSV and filter for Kerala state."""
    
    logger.info(f"Loading urban mapping data from: {RAW_DATA_FILE}")
    
    # Read CSV
    df = pd.read_csv(RAW_DATA_FILE, low_memory=False)
    
    logger.info(f"Total rows in file: {len(df):,}")
    logger.info(f"Columns: {list(df.columns)}")
    
    # Filter for Kerala
    kerala_df = df[df['State Code'] == STATE_CODE_KERALA].copy()
    logger.info(f"Kerala rows: {len(kerala_df):,}")
    
    return kerala_df

def analyze_data(df):
    """Print analysis of the mapping data."""
    
    logger.info("\n" + "="*60)
    logger.info("DATA ANALYSIS - KERALA URBAN LOCAL BODIES")
    logger.info("="*60)
    
    # Unique Assembly Constituencies
    if 'Assembly Constituency Name' in df.columns:
        acs = df['Assembly Constituency Name'].dropna().unique()
        logger.info(f"\nUnique Assembly Constituencies: {len(acs)}")
        for ac in sorted(acs)[:15]:
            logger.info(f"  - {ac}")
        if len(acs) > 15:
            logger.info(f"  ... and {len(acs) - 15} more")
    
    # Unique Urban Local Bodies
    if 'Urban Localbody Name' in df.columns:
        lbs = df['Urban Localbody Name'].dropna().unique()
        logger.info(f"\nUnique Urban Local Bodies: {len(lbs)}")
        for lb in sorted(lbs)[:15]:
            logger.info(f"  - {lb}")
        if len(lbs) > 15:
            logger.info(f"  ... and {len(lbs) - 15} more")
    
    # Local body types
    if 'Localbody Type' in df.columns:
        types = df['Localbody Type'].value_counts()
        logger.info(f"\nLocal Body Types:")
        print(types.to_string())
    
    # Districts
    if 'District Name' in df.columns:
        districts = df['District Name'].dropna().unique()
        logger.info(f"\nDistricts: {len(districts)}")
        for d in sorted(districts):
            logger.info(f"  - {d}")
    
    # Wards per AC
    if 'Ward Name' in df.columns:
        wards = df['Ward Name'].dropna().unique()
        logger.info(f"\nTotal Wards: {len(wards)}")
    
    # Sample data
    cols_to_show = ['Assembly Constituency Name', 'District Name', 'Urban Localbody Name', 'Ward Name', 'Localbody Type']
    cols_available = [c for c in cols_to_show if c in df.columns]
    logger.info("\nSample Data (first 10 rows):")
    print(df[cols_available].head(10).to_string())

def create_mappings(df):
    """Create various mapping summaries."""
    
    # 1. AC to Urban Local Body mapping
    if 'Urban Localbody Name' in df.columns and 'Assembly Constituency Name' in df.columns:
        ac_lb_mapping = df.groupby(['Assembly Constituency Name', 'Urban Localbody Name']).agg({
            'Ward Name': 'nunique',
            'District Name': 'first',
            'Localbody Type': 'first'
        }).reset_index()
        ac_lb_mapping.columns = ['Assembly Constituency', 'Urban Local Body', 'Ward Count', 'District', 'LB Type']
        ac_lb_mapping = ac_lb_mapping.sort_values(['Assembly Constituency', 'Urban Local Body'])
        
        output_path = OUTPUT_DIR / "kerala_ac_urban_localbody_mapping.csv"
        ac_lb_mapping.to_csv(output_path, index=False)
        logger.info(f"\nExported AC-Urban LB mapping to: {output_path}")
        
        print("\n" + "="*60)
        print("AC to Urban Local Body Mapping")
        print("="*60)
        print(ac_lb_mapping.to_string(index=False))
    
    # 2. Summary by AC
    if 'Assembly Constituency Name' in df.columns:
        ac_summary = df.groupby('Assembly Constituency Name').agg({
            'Urban Localbody Name': 'nunique',
            'Ward Name': 'nunique',
            'District Name': 'first'
        }).reset_index()
        ac_summary.columns = ['Assembly Constituency', 'Urban Local Bodies', 'Total Wards', 'District']
        ac_summary = ac_summary.sort_values('Assembly Constituency')
        
        summary_path = OUTPUT_DIR / "kerala_ac_urban_lb_summary.csv"
        ac_summary.to_csv(summary_path, index=False)
        logger.info(f"Exported AC summary to: {summary_path}")
        
        print("\n" + "="*60)
        print("SUMMARY: Assembly Constituencies with Urban Local Body counts")
        print("="*60)
        print(ac_summary.to_string(index=False))
    
    # 3. Export detailed ward mapping
    cols_to_export = [
        'Parliament Constituency Name',
        'Assembly Constituency Code', 'Assembly Constituency ECI Code', 'Assembly Constituency Name',
        'District Code', 'District Name',
        'Ward Code', 'Ward Name',
        'Urban Localbody Code', 'Urban Localbody Name', 'Localbody Type'
    ]
    cols_available = [c for c in cols_to_export if c in df.columns]
    
    ward_mapping = df[cols_available].drop_duplicates()
    ward_mapping = ward_mapping.sort_values(['Assembly Constituency Name', 'Urban Localbody Name', 'Ward Name'])
    
    ward_path = OUTPUT_DIR / "kerala_ac_urban_ward_mapping.csv"
    ward_mapping.to_csv(ward_path, index=False)
    logger.info(f"Exported ward-level mapping to: {ward_path}")

def main():
    """Main function to run the parsing pipeline."""
    
    logger.info("Starting Kerala Urban Local Body to AC Mapping Parser")
    logger.info("="*60)
    
    # Load and filter Kerala data
    kerala_df = load_and_filter_kerala_data()
    
    if len(kerala_df) == 0:
        logger.warning("No Kerala data found in the urban mapping file!")
        return
    
    # Analyze the data
    analyze_data(kerala_df)
    
    # Create mappings
    create_mappings(kerala_df)
    
    logger.info("\nDone!")

if __name__ == "__main__":
    main()
