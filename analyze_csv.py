import pandas as pd

try:
    df = pd.read_csv('data/ac_mapping_consolidated.csv')
    print(f"Total rows: {len(df)}")
    print(f"Unique AC Numbers: {df['ac_number'].nunique()}")
    print(f"Unique AC Names: {df['ac_name'].nunique()}")

    # Check for duplicate names (different IDs)
    name_counts = df.groupby('ac_name')['ac_number'].nunique()
    dupe_names = name_counts[name_counts > 1]
    if not dupe_names.empty:
        print("\nDuplicate AC Names (mapped to multiple IDs):")
        print(dupe_names)
        for name in dupe_names.index:
            print(f"  {name}: {df[df['ac_name'] == name]['ac_number'].unique()}")

    # Check for duplicate IDs (different names?)
    # (The script logic prevents this for Manual vs Scraped, but if Manual has duplicates...)
    # We checked Manual duplicates earlier.
    
    # Check for missing IDs in 1-140
    present_ids = set(df['ac_number'].unique())
    missing = [i for i in range(1, 141) if i not in present_ids]
    if missing:
        print(f"\nMissing AC IDs (1-140): {missing}")
    
    extra = [i for i in present_ids if i > 140]
    if extra:
        print(f"\nExtra AC IDs (>140): {extra}")

except Exception as e:
    print(e)
