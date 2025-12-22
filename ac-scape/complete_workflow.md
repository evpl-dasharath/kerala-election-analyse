# Kerala Election Analysis - Complete Workflow

## 🎯 Project Goal
Build a comprehensive system to analyze Kerala Local Body Election 2025 results at ward level, mapped to Assembly Constituencies for 2026 legislative assembly planning.

## 📦 Complete File Structure

```
kerala-election-analysis/
├── scraper.py                      # Main election results scraper
├── ac_mapping_scraper.py          # Wikipedia AC mapping scraper
├── finalize_ward_mapping.py       # Ward-to-AC mapper
├── api.py                         # Flask REST API
├── requirements.txt               # Python dependencies
├── kerala_elections_2025.db       # SQLite database
├── data/                          # Exported data
│   ├── complete_results.csv
│   ├── party_summary.csv
│   ├── ac_aggregated_results.csv
│   └── ac_summary.csv
├── ac_mapping.csv                 # For review/editing
├── unmapped_wards.csv            # Wards needing manual mapping
└── frontend/                      # React UI
    └── src/App.js
```

## 🚀 Complete Workflow

### Phase 1: Setup (5 minutes)

```bash
# Install dependencies
pip install requests pandas flask flask-cors beautifulsoup4

# Verify SQLite is available
python -c "import sqlite3; print('SQLite ready!')"
```

### Phase 2: Scrape Election Results (2-4 hours)

```python
from scraper import KeralaElectionScraper

scraper = KeralaElectionScraper()

# Test with single ward
result = scraper.get_ward_results('G01014001', 'P')
print(scraper.parse_ward_results(result['data']))

# Scrape everything
scraper.scrape_all_data(['P', 'M', 'C'])  # Panchayats, Municipalities, Corporations
scraper.export_to_csv('data/')

# Check progress
stats = scraper.get_statistics()
print(f"Scraped {stats['total_wards']} wards")
```

**Expected Output:**
- ~17,000 wards scraped
- ~150,000+ candidate records
- Database size: ~50-100 MB

### Phase 3: Map to Assembly Constituencies (30 minutes + manual review)

```python
from ac_mapping_scraper import ACMappingScraper
from finalize_ward_mapping import WardACMapper

# Step 1: Scrape Wikipedia for AC-LB mappings
ac_scraper = ACMappingScraper()
ac_scraper.scrape_all_constituencies()  # ~10 minutes
ac_scraper.export_mapping('ac_mapping.csv')

# Step 2: MANUAL - Edit ac_mapping.csv
# - Fix NULL lb_codes
# - Verify ward ranges
# - Match names between Wikipedia and database

# Step 3: Reimport edited mappings (see AC Mapping Guide)

# Step 4: Create ward-level mappings
mapper = WardACMapper()
mapper.create_ward_level_mapping()

# Step 5: Validate
stats = mapper.validate_mapping()
print(f"Coverage: {stats['coverage_percentage']:.1f}%")

# Step 6: Export AC analysis
mapper.export_ac_aggregated_results()
mapper.export_ac_summary()
```

**Expected Output:**
- 140 Assembly Constituencies mapped
- ~16,000+ wards linked to ACs
- Coverage: 95%+ (some wards may need manual mapping)

### Phase 4: Start API Backend (2 minutes)

```bash
python api.py
```

API available at `http://localhost:5000`

**Test endpoints:**
```bash
curl http://localhost:5000/api/statistics
curl http://localhost:5000/api/districts
curl http://localhost:5000/api/analysis/party-performance
```

### Phase 5: Run Frontend (5 minutes)

```bash
# If you don't have a React app
npx create-react-app kerala-elections
cd kerala-elections
npm install recharts

# Copy the React component to src/App.js
# Start dev server
npm start
```

Open `http://localhost:3000`

## 📊 Key Database Tables

### Election Data Tables
- **districts** (14 rows) - Kerala's 14 districts
- **local_bodies** (~1000 rows) - All panchayats/municipalities/corporations
- **wards** (~17,000 rows) - Ward information
- **results** (~150,000 rows) - Candidate-wise results

### Mapping Tables
- **assembly_constituencies** (140 rows) - All ACs
- **ac_local_body_mapping** (~1000 rows) - AC to local body mappings
- **ward_ac_mapping** (~17,000 rows) - Ward to AC mappings

## 🔍 Sample Analysis Queries

### 1. Party Performance Statewide
```sql
SELECT 
    party_code,
    COUNT(CASE WHEN is_winner = 1 THEN 1 END) as seats_won,
    SUM(votes) as total_votes,
    ROUND(SUM(votes) * 100.0 / (SELECT SUM(votes) FROM results), 2) as vote_share
FROM results
GROUP BY party_code
ORDER BY seats_won DESC;
```

### 2. District-wise Summary
```sql
SELECT 
    d.district_name,
    r.party_code,
    COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as wards_won
FROM results r
JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
JOIN districts d ON lb.district_code = d.district_code
GROUP BY d.district_name, r.party_code
ORDER BY d.district_name, wards_won DESC;
```

### 3. AC-level Leading Party
```sql
WITH ac_stats AS (
    SELECT 
        ac.ac_name,
        r.party_code,
        COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as wards_won,
        SUM(r.votes) as votes
    FROM results r
    JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
    JOIN assembly_constituencies ac ON wm.ac_code = ac.ac_code
    GROUP BY ac.ac_name, r.party_code
)
SELECT 
    ac_name,
    party_code,
    wards_won,
    votes
FROM (
    SELECT 
        *,
        ROW_NUMBER() OVER (PARTITION BY ac_name ORDER BY wards_won DESC) as rank
    FROM ac_stats
)
WHERE rank = 1
ORDER BY ac_name;
```

### 4. Close Constituencies (Swing Seats)
```sql
WITH party_ranks AS (
    SELECT 
        wm.ac_code,
        r.party_code,
        COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as wards_won,
        ROW_NUMBER() OVER (PARTITION BY wm.ac_code ORDER BY COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) DESC) as rank
    FROM results r
    JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
    GROUP BY wm.ac_code, r.party_code
)
SELECT 
    ac.ac_name,
    ac.district,
    p1.party_code as first_party,
    p1.wards_won as first_wards,
    p2.party_code as second_party,
    p2.wards_won as second_wards,
    (p1.wards_won - p2.wards_won) as margin
FROM party_ranks p1
JOIN party_ranks p2 ON p1.ac_code = p2.ac_code AND p1.rank = 1 AND p2.rank = 2
JOIN assembly_constituencies ac ON p1.ac_code = ac.ac_code
WHERE (p1.wards_won - p2.wards_won) < 10
ORDER BY margin;
```

## 📈 Analysis Use Cases

### 1. Constituency Strength Mapping
- Identify strong constituencies for each party
- Find constituencies with consistent voting patterns
- Map urban vs rural voting preferences

### 2. Vote Swing Analysis (when historical data added)
```python
# Compare 2025 local body vs 2021 assembly results
# Identify constituencies with major swings
# Predict 2026 assembly outcomes
```

### 3. Strategic Planning
- Resource allocation for 2026 campaigns
- Identify winnable seats
- Focus areas for voter outreach
- Coalition dynamics analysis

### 4. Demographic Correlation
```python
# Link with census data
# Correlate with literacy, urban/rural, religious composition
# Understand voting patterns by demographics
```

## 🎓 Adding Historical Data

### Step 1: Create Historical Tables
```sql
CREATE TABLE results_2020 AS SELECT * FROM results WHERE 1=0;
CREATE TABLE results_2015 AS SELECT * FROM results WHERE 1=0;
CREATE TABLE assembly_results_2021 (
    ac_code TEXT,
    party_code TEXT,
    candidate_name TEXT,
    votes INTEGER,
    is_winner BOOLEAN
);
```

### Step 2: Import Historical CSVs
```python
import pandas as pd

# Import 2020 local body results
df_2020 = pd.read_csv('2020_results.csv')
df_2020.to_sql('results_2020', conn, if_exists='append', index=False)

# Import 2021 assembly results
df_2021 = pd.read_csv('2021_assembly_results.csv')
df_2021.to_sql('assembly_results_2021', conn, if_exists='append', index=False)
```

### Step 3: Swing Analysis
```python
swing_analysis = pd.read_sql_query('''
    SELECT 
        ac.ac_name,
        r2025.party_code,
        SUM(r2025.votes) as votes_2025,
        a2021.votes as votes_2021,
        SUM(r2025.votes) - a2021.votes as vote_change,
        ROUND((SUM(r2025.votes) - a2021.votes) * 100.0 / a2021.votes, 2) as swing_pct
    FROM results r2025
    JOIN ward_ac_mapping wm ON r2025.ward_code = wm.ward_code
    JOIN assembly_constituencies ac ON wm.ac_code = ac.ac_code
    LEFT JOIN assembly_results_2021 a2021 
        ON ac.ac_code = a2021.ac_code 
        AND r2025.party_code = a2021.party_code
    GROUP BY ac.ac_name, r2025.party_code
    ORDER BY ABS(swing_pct) DESC
''', conn)
```

## 🔧 Troubleshooting

### Scraper Issues
```python
# Check scraping progress
conn = sqlite3.connect('kerala_elections_2025.db')
progress = pd.read_sql_query('''
    SELECT status, COUNT(*) as count 
    FROM scraping_progress 
    GROUP BY status
''', conn)
print(progress)

# Resume failed scraping
failed = pd.read_sql_query('''
    SELECT ward_code FROM scraping_progress 
    WHERE status = 'failed'
''', conn)
for ward in failed['ward_code']:
    # Retry scraping
    pass
```

### Mapping Issues
```python
# Find unmapped wards
unmapped = mapper.get_unmapped_wards()
print(f"Unmapped: {len(unmapped)}")
unmapped.to_csv('needs_manual_mapping.csv')
```

### API Issues
```bash
# Check if port is in use
lsof -i :5000

# Use different port
python api.py --port 5001
```

## 📝 Maintenance

### Regular Backups
```bash
# Backup database
cp kerala_elections_2025.db backup_$(date +%Y%m%d).db

# Export all data
python -c "from scraper import KeralaElectionScraper; s = KeralaElectionScraper(); s.export_to_csv('backups/')"
```

### Data Updates
If results are updated on the website:
```python
# Re-scrape specific districts
scraper.scrape_district_panchayats('D01001', 'THIRUVANANTHAPURAM')

# Or re-scrape everything
scraper.scrape_all_data(['P', 'M', 'C'])
```

## 🎯 Next Steps

1. **Complete AC Mapping** - Manually fix remaining unmapped wards
2. **Import Historical Data** - Add 2020, 2015 local body + 2021, 2016 assembly results
3. **Build Advanced Analytics** - Swing analysis, predictive models
4. **Enhanced Visualization** - Maps, interactive charts, trend analysis
5. **Reporting Tools** - Generate constituency-wise reports for planning

## 📞 Quick Reference

**Start Scraping:**
```bash
python -c "from scraper import KeralaElectionScraper; s = KeralaElectionScraper(); s.scrape_all_data(['P'])"
```

**Start API:**
```bash
python api.py
```

**Export Data:**
```bash
python -c "from scraper import KeralaElectionScraper; s = KeralaElectionScraper(); s.export_to_csv()"
```

**Create Mappings:**
```bash
python -c "from finalize_ward_mapping import WardACMapper; m = WardACMapper(); m.create_ward_level_mapping(); m.export_ac_summary()"
```
