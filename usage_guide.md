# Kerala Election Analysis System - Complete Guide

## 📋 Overview

This system scrapes, stores, and analyzes Kerala Local Body Election 2025 results at the ward level to help with 2026 legislative assembly planning.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install requests pandas flask flask-cors
```

### 2. Run the Scraper

```python
from scraper import KeralaElectionScraper

# Initialize scraper
scraper = KeralaElectionScraper()

# Test with a single ward
result = scraper.get_ward_results('G01014001', 'P')
df = scraper.parse_ward_results(result['data'])
print(df)

# Scrape all panchayats, municipalities, and corporations
scraper.scrape_all_data(['P', 'M', 'C'])

# Export to CSV
scraper.export_to_csv('data/')

# Get statistics
stats = scraper.get_statistics()
print(stats)
```

### 3. Start the API Backend

```bash
python api.py
```

The API will run on `http://localhost:5000`

### 4. Run the Frontend

For React frontend:
```bash
# Create a new React app if you don't have one
npx create-react-app kerala-elections
cd kerala-elections

# Copy the React component code into src/App.js
# Install chart dependencies
npm install recharts

# Start the development server
npm start
```

## 📊 Database Schema

### Tables Created

1. **districts** - All 14 districts in Kerala
2. **local_bodies** - Panchayats, Municipalities, Corporations
3. **wards** - Individual wards in each local body
4. **results** - Candidate-wise results for each ward
5. **scraping_progress** - Track scraping status

## 🔌 API Endpoints

### Get All Districts
```
GET /api/districts
```

### Get Local Bodies for a District
```
GET /api/districts/{district_code}/local-bodies?type=P
```
Types: P (Panchayat), M (Municipality), C (Corporation)

### Get Results for a Local Body
```
GET /api/local-bodies/{lb_code}/results
```

### Get Ward Results
```
GET /api/wards/{ward_code}/results
```

### Get Party Performance
```
GET /api/analysis/party-performance
```

### Get District Summary
```
GET /api/analysis/district-summary/{district_code}
```

### Search
```
GET /api/search?q=amboori
```

### Statistics
```
GET /api/statistics
```

## 📁 File Structure

```
kerala-election-analysis/
├── scraper.py              # Main scraper
├── api.py                  # Flask backend API
├── requirements.txt        # Python dependencies
├── kerala_elections_2025.db  # SQLite database
├── data/                   # Exported CSV files
│   ├── districts.csv
│   ├── local_bodies.csv
│   ├── complete_results.csv
│   └── party_summary.csv
├── scraper.log            # Scraping logs
└── frontend/              # React frontend
    └── src/
        └── App.js
```

## 🗺️ Next Steps: Assembly Constituency Mapping

### Step 1: Create Assembly Constituencies Table

```python
import sqlite3

conn = sqlite3.connect('kerala_elections_2025.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS assembly_constituencies (
        ac_code TEXT PRIMARY KEY,
        ac_name TEXT NOT NULL,
        ac_number INTEGER,
        district_code TEXT,
        FOREIGN KEY (district_code) REFERENCES districts(district_code)
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS ward_ac_mapping (
        ward_code TEXT PRIMARY KEY,
        ac_code TEXT,
        FOREIGN KEY (ward_code) REFERENCES wards(ward_code),
        FOREIGN KEY (ac_code) REFERENCES assembly_constituencies(ac_code)
    )
''')

conn.commit()
conn.close()
```

### Step 2: Load Assembly Constituency Data

You'll need to create a mapping file (CSV) like:

```csv
ward_code,ac_code,ac_name
G01014001,AC001,Thiruvananthapuram
G01014002,AC001,Thiruvananthapuram
...
```

### Step 3: Aggregate Results by Assembly Constituency

```python
import pandas as pd
import sqlite3

conn = sqlite3.connect('kerala_elections_2025.db')

# Get assembly-wise aggregated results
ac_results = pd.read_sql_query('''
    SELECT 
        ac.ac_name,
        ac.ac_code,
        r.party_code,
        SUM(r.votes) as total_votes,
        COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as wards_won,
        COUNT(DISTINCT r.ward_code) as total_wards
    FROM results r
    JOIN ward_ac_mapping wm ON r.ward_code = wm.ward_code
    JOIN assembly_constituencies ac ON wm.ac_code = ac.ac_code
    GROUP BY ac.ac_name, r.party_code
    ORDER BY ac.ac_name, total_votes DESC
''', conn)

conn.close()
print(ac_results)
```

## 📈 Historical Data Comparison

### Adding 2020 Election Data

1. Create historical tables:
```python
cursor.execute('''
    CREATE TABLE IF NOT EXISTS results_2020 (
        -- Same schema as results table
    )
''')
```

2. Import historical CSV data
3. Compare trends:
```python
# Vote swing analysis
swing = pd.read_sql_query('''
    SELECT 
        r2025.ward_code,
        r2025.party_code,
        r2025.votes as votes_2025,
        r2020.votes as votes_2020,
        r2025.votes - r2020.votes as vote_change,
        ((r2025.votes - r2020.votes) * 100.0 / r2020.votes) as swing_percentage
    FROM results r2025
    LEFT JOIN results_2020 r2020 
        ON r2025.ward_code = r2020.ward_code 
        AND r2025.party_code = r2020.party_code
''', conn)
```

## 🎯 Analysis Features to Build

1. **Vote Swing Analysis** - Track party gains/losses
2. **Constituency Strength** - Identify strong/weak areas
3. **Voter Turnout Patterns** - Analyze engagement
4. **Demographic Correlation** - Link with census data
5. **Predictive Modeling** - Forecast 2026 assembly results

## 🔧 Troubleshooting

### Scraper Issues

1. **Session Expired**: The scraper maintains a session. If you get errors, restart the scraper.
2. **Rate Limiting**: Adjust sleep timers in the code if you're being rate-limited.
3. **Missing Data**: Some wards might not have data yet. Check the scraping_progress table.

### Database Issues

```python
# Check what's been scraped
conn = sqlite3.connect('kerala_elections_2025.db')
progress = pd.read_sql_query('SELECT * FROM scraping_progress', conn)
print(progress)
```

### API Not Starting

```bash
# Check if port 5000 is in use
lsof -i :5000

# Or use a different port
python api.py --port 5001
```

## 📝 Sample Queries

### Find strongholds for a party
```sql
SELECT 
    d.district_name,
    lb.lb_name,
    COUNT(*) as wards_won
FROM results r
JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
JOIN districts d ON lb.district_code = d.district_code
WHERE r.party_code = 'LDF' AND r.is_winner = 1
GROUP BY d.district_name, lb.lb_name
ORDER BY wards_won DESC
LIMIT 20;
```

### Vote share by district
```sql
SELECT 
    d.district_name,
    r.party_code,
    SUM(r.votes) as total_votes,
    (SUM(r.votes) * 100.0 / (SELECT SUM(votes) FROM results r2 
        JOIN local_bodies lb2 ON substr(r2.ward_code, 1, 6) = lb2.lb_code 
        WHERE lb2.district_code = d.district_code)) as vote_share
FROM results r
JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
JOIN districts d ON lb.district_code = d.district_code
GROUP BY d.district_name, r.party_code
ORDER BY d.district_name, total_votes DESC;
```

## 🚨 Important Notes

1. **Respect the Server**: The scraper includes delays between requests. Don't remove them.
2. **Data Accuracy**: Always verify critical data against official sources.
3. **Backup**: Regularly backup your SQLite database.
4. **Ethics**: This data is for legitimate political analysis only.

## 📞 Support

For issues or questions:
- Check the scraper.log file for errors
- Verify your database schema
- Test with a single ward before full scraping
