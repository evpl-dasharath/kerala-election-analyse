# Assembly Constituency Mapping Guide

## Overview

This process maps ward-level election results to Assembly Constituencies (ACs) by scraping Wikipedia pages for each of Kerala's 140 ACs.

## Process Flow

```
Wikipedia Pages → AC-Local Body Mapping → Ward-Level Mapping → Analysis
```

## Step-by-Step Instructions

### Step 1: Install Additional Dependency

```bash
pip install beautifulsoup4
```

### Step 2: Scrape AC Mappings from Wikipedia

```python
from ac_mapping_scraper import ACMappingScraper

scraper = ACMappingScraper()
scraper.scrape_all_constituencies()
```

This will:
- Visit https://en.wikipedia.org/wiki/Kerala_Legislative_Assembly
- Extract all 140 constituency links
- Visit each constituency page
- Extract local bodies and ward information
- Save to database tables

**Time:** ~10-15 minutes (1 second delay between pages)

### Step 3: Review and Edit Mappings

The scraper will create `ac_mapping.csv` with columns:
- `ac_number`: Assembly Constituency number (1-140)
- `ac_name`: Name of AC
- `district`: District name
- `lb_code`: Local body code from your database (may be NULL)
- `lb_name`: Local body name from Wikipedia
- `lb_type`: Panchayat/Municipality/Corporation
- `wards_included`: "all" or specific ward numbers
- `is_complete`: TRUE if all wards, FALSE if partial

**Manual Review Needed:**

1. **Fix NULL lb_codes**: Match Wikipedia names to your database
   ```csv
   Example:
   Wikipedia Name: "Amboori Grama Panchayat"
   Database Name: "Amboori"
   Action: Add lb_code = "G01014"
   ```

2. **Verify Partial Wards**: For municipalities/corporations
   ```csv
   Example from Manjeshwar:
   lb_name: "Kasaragod Municipality"
   wards_included: "1-18"  (not all 40 wards)
   ```

3. **Handle Name Mismatches**: 
   - Wikipedia might use official names
   - Your database might have shortened names
   - Use fuzzy matching or manual lookup

### Step 4: Import Edited Mappings

After editing `ac_mapping.csv`, import it back:

```python
import pandas as pd
import sqlite3

# Read edited CSV
df = pd.read_csv('ac_mapping.csv')

# Update database
conn = sqlite3.connect('kerala_elections_2025.db')
cursor = conn.cursor()

# Clear and reimport
cursor.execute('DELETE FROM ac_local_body_mapping')

for _, row in df.iterrows():
    if pd.notna(row['lb_code']):  # Only import rows with valid lb_code
        cursor.execute('''
            INSERT INTO ac_local_body_mapping 
            (ac_code, lb_code, lb_name, lb_type, wards_included, is_complete)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            f"AC{int(row['ac_number']):03d}",
            row['lb_code'],
            row['lb_name'],
            row['lb_type'][0],  # P/M/C
            row['wards_included'],
            row['is_complete']
        ))

conn.commit()
conn.close()
```

### Step 5: Create Ward-Level Mapping

```python
from finalize_ward_mapping import WardACMapper

mapper = WardACMapper()

# Create final ward-to-AC mapping
mapper.create_ward_level_mapping()

# Validate
stats = mapper.validate_mapping()
print(stats)

# Find unmapped wards
unmapped = mapper.get_unmapped_wards()
print(f"Unmapped wards: {len(unmapped)}")

# Export for analysis
mapper.export_ac_aggregated_results()
mapper.export_ac_summary()
```

### Step 6: Analyze Results

Now you can query AC-level aggregated results:

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect('kerala_elections_2025.db')

# Get party performance by AC
ac_results = pd.read_sql_query('''
    SELECT 
        ac.ac_name,
        r.party_code,
        COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as wards_won,
        SUM(r.votes) as total_votes
    FROM results r
    JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
    JOIN assembly_constituencies ac ON wm.ac_code = ac.ac_code
    GROUP BY ac.ac_name, r.party_code
    ORDER BY ac.ac_name, wards_won DESC
''', conn)

conn.close()
print(ac_results)
```

## Common Issues and Solutions

### Issue 1: Many NULL lb_codes

**Cause:** Wikipedia uses different naming conventions

**Solution:** Create a name mapping file:

```python
# name_mappings.py
MAPPINGS = {
    'Amboori Grama Panchayat': 'Amboori',
    'Thiruvananthapuram Corporation': 'Thiruvananthapuram',
    # ... add more mappings
}

# Apply mappings
for wiki_name, db_name in MAPPINGS.items():
    # Update lb_code in CSV
    pass
```

### Issue 2: Partial Ward Ranges

**Cause:** Some municipalities/corporations split across multiple ACs

**Example:**
- Kasaragod Municipality has 40 wards
- Manjeshwar AC includes wards 1-18
- Kasaragod AC includes wards 19-40

**Solution:** Ensure wards_included is correct:
```csv
ac_name,lb_name,wards_included
Manjeshwar,Kasaragod Municipality,1-18
Kasaragod,Kasaragod Municipality,19-40
```

### Issue 3: Wikipedia Parsing Errors

**Cause:** Different page formats across constituencies

**Solution:** Manual verification for problematic ACs:

```python
# For specific ACs, add manual mappings
manual_mappings = {
    'AC001': {
        'local_bodies': [
            {'name': 'Parassala', 'type': 'P', 'wards': 'all'},
            # ... more
        ]
    }
}
```

## Validation Checklist

Before finalizing:

- [ ] All 140 ACs have at least one local body mapped
- [ ] Total mapped wards ≈ Total wards in results table
- [ ] No duplicate ward mappings (one ward → one AC only)
- [ ] Urban areas with partial wards correctly split
- [ ] ac_summary.csv shows realistic vote distributions

## Output Files

After completion:

1. **ac_mapping.csv**: AC-to-Local Body mappings (for review/edit)
2. **ac_aggregated_results.csv**: Party-wise results for each AC
3. **ac_summary.csv**: Leading party in each AC
4. **unmapped_wards.csv**: Wards not yet mapped (if any)

## Next Steps: 2026 Assembly Analysis

With AC mappings complete, you can now:

1. **Compare with 2021 Assembly Results**
   - Import 2021 assembly election results
   - Compare local body voting patterns with assembly results
   - Identify swing constituencies

2. **Predict 2026 Outcomes**
   - Analyze vote swings from local body elections
   - Factor in national/state political trends
   - Build predictive models

3. **Strategic Planning**
   - Identify weak/strong constituencies
   - Plan campaign focus areas
   - Resource allocation

## Sample Queries for Planning

### Find swing constituencies (close margins in local bodies):

```sql
SELECT 
    ac.ac_name,
    MAX(wards_won) - MIN(wards_won) as margin
FROM (
    SELECT 
        wm.ac_code,
        r.party_code,
        COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as wards_won
    FROM results r
    JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
    WHERE r.party_code IN ('LDF', 'UDF', 'NDA')
    GROUP BY wm.ac_code, r.party_code
) party_stats
JOIN assembly_constituencies ac ON party_stats.ac_code = ac.ac_code
GROUP BY ac.ac_name
HAVING margin < 10
ORDER BY margin;
```

### Identify LDF-strong constituencies:

```sql
SELECT 
    ac.ac_name,
    ac.district,
    SUM(CASE WHEN r.party_code LIKE 'CPI%' AND r.is_winner = 1 THEN 1 ELSE 0 END) as ldf_wards,
    COUNT(DISTINCT r.ward_code) as total_wards,
    ROUND(SUM(CASE WHEN r.party_code LIKE 'CPI%' AND r.is_winner = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(DISTINCT r.ward_code), 1) as ldf_percentage
FROM results r
JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
JOIN assembly_constituencies ac ON wm.ac_code = ac.ac_code
GROUP BY ac.ac_name
HAVING ldf_percentage > 60
ORDER BY ldf_percentage DESC;
```
