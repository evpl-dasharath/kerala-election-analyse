"""
Parse Constituency Coverage data to get complete AC list for Kerala.

This file shows which entities (Districts, Localbodies, SubDistricts, Villages)
are fully or partly covered by each Assembly Constituency.
"""

import pandas as pd
from pathlib import Path
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Constants
STATE_CODE_KERALA = 32
RAW_DATA_FILE = Path(__file__).parent.parent / "raw" / "constituency_coverage.16Dec2025.csv" / "constituency_coverage.16Dec2025.csv"
OUTPUT_DIR = Path(__file__).parent.parent / "data"

def load_and_filter_kerala_data():
    """Load CSV and filter for Kerala state."""
    
    logger.info(f"Loading constituency coverage data from: {RAW_DATA_FILE}")
    
    # Read CSV
    df = pd.read_csv(RAW_DATA_FILE, low_memory=False)
    
    logger.info(f"Total rows in file: {len(df):,}")
    logger.info(f"Columns: {list(df.columns)}")
    
    # Filter for Kerala
    kerala_df = df[df['State Code'] == STATE_CODE_KERALA].copy()
    logger.info(f"Kerala rows: {len(kerala_df):,}")
    
    return kerala_df

def analyze_data(df):
    """Print comprehensive analysis."""
    
    logger.info("\n" + "="*60)
    logger.info("DATA ANALYSIS - KERALA CONSTITUENCY COVERAGE")
    logger.info("="*60)
    
    # Unique Assembly Constituencies
    if 'Assembly Constituency Name' in df.columns:
        acs = df['Assembly Constituency Name'].dropna().unique()
        logger.info(f"\nUnique Assembly Constituencies: {len(acs)}")
        
        # Print all ACs
        for i, ac in enumerate(sorted(acs), 1):
            logger.info(f"  {i:3d}. {ac}")
    
    # Entity Types
    if 'Entity Type' in df.columns:
        entity_types = df['Entity Type'].value_counts()
        logger.info(f"\nEntity Types:")
        print(entity_types.to_string())
    
    # Coverage Types
    if 'Coverage Type' in df.columns:
        coverage_types = df['Coverage Type'].value_counts()
        logger.info(f"\nCoverage Types:")
        print(coverage_types.to_string())
    
    # Districts covered per AC
    if 'Entity Type' in df.columns and 'Assembly Constituency Name' in df.columns:
        district_coverage = df[df['Entity Type'] == 'District'].groupby('Assembly Constituency Name').agg({
            'Entity Name': lambda x: ', '.join(x.unique()),
            'Coverage Type': 'first'
        }).reset_index()
        logger.info(f"\nDistrict coverage per AC:")
        print(district_coverage.to_string(index=False))

def create_ac_master_list(df):
    """Create master list of all Kerala ACs with their coverage info."""
    
    # Filter for localbody entities
    localbodies = df[df['Entity Type'] == 'Localbody'].copy()
    
    # Create AC to Local Body mapping
    ac_lb_mapping = localbodies.groupby('Assembly Constituency Name').agg({
        'Entity Name': lambda x: list(x.unique()),
        'Coverage Type': lambda x: list(x.unique())
    }).reset_index()
    ac_lb_mapping.columns = ['Assembly Constituency', 'Local Bodies', 'Coverage Types']
    ac_lb_mapping['Local Body Count'] = ac_lb_mapping['Local Bodies'].apply(len)
    
    # Get all unique ACs
    all_acs = df['Assembly Constituency Name'].dropna().unique()
    
    logger.info(f"\n\nTotal unique Kerala ACs in coverage data: {len(all_acs)}")
    
    # Create comprehensive AC list
    ac_list = pd.DataFrame({'Assembly Constituency': sorted(all_acs)})
    ac_list['AC Number'] = range(1, len(ac_list) + 1)
    
    # Export
    output_path = OUTPUT_DIR / "kerala_all_acs.csv"
    ac_list.to_csv(output_path, index=False)
    logger.info(f"Exported all AC list to: {output_path}")
    
    # Create AC to Localbody detailed mapping
    output_path2 = OUTPUT_DIR / "kerala_ac_localbody_coverage.csv"
    
    # Flatten the mapping
    coverage_rows = []
    for _, row in localbodies.iterrows():
        coverage_rows.append({
            'Parliament Constituency': row.get('Parliament Constituency Name', ''),
            'Assembly Constituency Code': row.get('Assembly Constituency Code', ''),
            'Assembly Constituency': row.get('Assembly Constituency Name', ''),
            'Entity Type': row.get('Entity Type', ''),
            'Entity Code': row.get('Entity Code', ''),
            'Entity Name': row.get('Entity Name', ''),
            'Coverage Type': row.get('Coverage Type', '')
        })
    
    coverage_df = pd.DataFrame(coverage_rows)
    coverage_df = coverage_df.sort_values(['Assembly Constituency', 'Entity Name'])
    coverage_df.to_csv(output_path2, index=False)
    logger.info(f"Exported AC-Localbody coverage to: {output_path2}")
    
    # Summary
    print("\n" + "="*60)
    print("AC TO LOCAL BODY COVERAGE SUMMARY")
    print("="*60)
    
    summary = coverage_df.groupby('Assembly Constituency').agg({
        'Entity Name': 'count',
        'Coverage Type': lambda x: ', '.join(x.unique())
    }).reset_index()
    summary.columns = ['Assembly Constituency', 'Local Body Count', 'Coverage Types']
    summary = summary.sort_values('Assembly Constituency')
    print(summary.to_string(index=False))
    
    return ac_list

def main():
    """Main function."""
    
    logger.info("Starting Kerala Constituency Coverage Parser")
    logger.info("="*60)
    
    # Load and filter Kerala data
    kerala_df = load_and_filter_kerala_data()
    
    if len(kerala_df) == 0:
        logger.warning("No Kerala data found!")
        return
    
    # Analyze the data
    analyze_data(kerala_df)
    
    # Create master lists
    ac_list = create_ac_master_list(kerala_df)
    
    logger.info("\nDone!")

if __name__ == "__main__":
    main()
