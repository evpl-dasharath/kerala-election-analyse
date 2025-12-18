"""
Parse and consolidate Rural Local Body to Assembly Constituency mappings for Kerala.

This script:
1. Reads all CSV files from raw/constituencies_mapping_pri.Oct2022/
2. Filters for Kerala (State Code = 32)
3. Consolidates data, removing duplicates
4. Exports clean mapping file

Data shows rural local bodies fully mapped to Assembly Constituencies
(all wards of each local body belong to the AC).
"""

import pandas as pd
from pathlib import Path
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Constants
STATE_CODE_KERALA = 32
RAW_DATA_DIR = Path(__file__).parent.parent / "raw" / "constituencies_mapping_pri.Oct2022"
OUTPUT_DIR = Path(__file__).parent.parent / "data"

def load_and_filter_kerala_data():
    """Load all CSV files and filter for Kerala state."""
    
    csv_files = list(RAW_DATA_DIR.glob("*.csv"))
    logger.info(f"Found {len(csv_files)} CSV files to process")
    
    all_data = []
    
    for csv_file in csv_files:
        logger.info(f"Processing: {csv_file.name}")
        
        # Read CSV
        df = pd.read_csv(csv_file, low_memory=False)
        
        # Filter for Kerala
        kerala_df = df[df['State Code'] == STATE_CODE_KERALA].copy()
        
        logger.info(f"  - Total rows: {len(df):,} | Kerala rows: {len(kerala_df):,}")
        all_data.append(kerala_df)
    
    # Combine all Kerala data
    combined_df = pd.concat(all_data, ignore_index=True)
    logger.info(f"\nCombined Kerala rows (before dedup): {len(combined_df):,}")
    
    return combined_df

def consolidate_mapping(df):
    """Consolidate the mapping data, removing duplicates."""
    
    # Key columns for AC to Local Body mapping
    key_columns = [
        'Assembly Constituency Code',
        'Assembly Constituency ECI Code', 
        'Assembly Constituency Name',
        'District Code',
        'District Name',
        'Rural Localbody Code',
        'Rural LocalbodyName'
    ]
    
    # Check available columns
    available_cols = [col for col in key_columns if col in df.columns]
    logger.info(f"Available key columns: {available_cols}")
    
    # Print column info
    logger.info(f"\nAll columns in data: {list(df.columns)}")
    
    # Drop duplicates based on key columns
    deduped_df = df.drop_duplicates(subset=available_cols)
    logger.info(f"After deduplication: {len(deduped_df):,} unique rows")
    
    # Sort by Assembly Constituency and Local Body
    if 'Assembly Constituency Name' in deduped_df.columns:
        deduped_df = deduped_df.sort_values(
            ['Assembly Constituency Name', 'Rural LocalbodyName'],
            na_position='last'
        )
    
    return deduped_df

def analyze_data(df):
    """Print analysis of the mapping data."""
    
    logger.info("\n" + "="*60)
    logger.info("DATA ANALYSIS")
    logger.info("="*60)
    
    # Unique Assembly Constituencies
    if 'Assembly Constituency Name' in df.columns:
        acs = df['Assembly Constituency Name'].dropna().unique()
        logger.info(f"\nUnique Assembly Constituencies: {len(acs)}")
        for ac in sorted(acs)[:10]:
            logger.info(f"  - {ac}")
        if len(acs) > 10:
            logger.info(f"  ... and {len(acs) - 10} more")
    
    # Unique Rural Local Bodies
    if 'Rural LocalbodyName' in df.columns:
        lbs = df['Rural LocalbodyName'].dropna().unique()
        logger.info(f"\nUnique Rural Local Bodies: {len(lbs)}")
    
    # Districts
    if 'District Name' in df.columns:
        districts = df['District Name'].dropna().unique()
        logger.info(f"\nDistricts: {len(districts)}")
        for d in sorted(districts):
            logger.info(f"  - {d}")
    
    # Sample data
    logger.info("\nSample Data (first 5 rows):")
    print(df[['Assembly Constituency Name', 'District Name', 'Rural LocalbodyName']].head(10).to_string())

def main():
    """Main function to run the parsing pipeline."""
    
    logger.info("Starting Kerala Rural Local Body to AC Mapping Parser")
    logger.info("="*60)
    
    # Load and filter Kerala data
    kerala_df = load_and_filter_kerala_data()
    
    # Consolidate mapping
    mapping_df = consolidate_mapping(kerala_df)
    
    # Analyze the data
    analyze_data(mapping_df)
    
    # Export to CSV
    output_path = OUTPUT_DIR / "kerala_ac_rural_localbody_mapping.csv"
    mapping_df.to_csv(output_path, index=False)
    logger.info(f"\nExported mapping to: {output_path}")
    
    # Also create a summary of AC to Local Body count
    if 'Assembly Constituency Name' in mapping_df.columns and 'Rural LocalbodyName' in mapping_df.columns:
        summary = mapping_df.groupby('Assembly Constituency Name').agg({
            'Rural LocalbodyName': 'nunique',
            'District Name': 'first'
        }).reset_index()
        summary.columns = ['Assembly Constituency', 'Rural Local Bodies Count', 'District']
        summary = summary.sort_values('Assembly Constituency')
        
        summary_path = OUTPUT_DIR / "kerala_ac_rural_lb_summary.csv"
        summary.to_csv(summary_path, index=False)
        logger.info(f"Exported summary to: {summary_path}")
        
        print("\n" + "="*60)
        print("SUMMARY: Assembly Constituencies with Rural Local Body counts")
        print("="*60)
        print(summary.to_string(index=False))
    
    logger.info("\nDone!")

if __name__ == "__main__":
    main()
