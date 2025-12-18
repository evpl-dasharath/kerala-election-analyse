# Kerala Election Analysis System

A comprehensive system for scraping, storing, and analyzing Kerala Local Body Election 2025 results.

## 🚀 Setup

1. **Create Conda Environment**
   ```bash
   conda create -n kerala_election python=3.10
   conda activate kerala_election
   conda install requests pandas flask flask-cors
   ```

2. **Run Scraper**
   ```bash
   python kerala_complete_scraper.py
   ```

3. **Start API Backend**
   ```bash
   python flask_api_backend.py
   ```

4. **Start Frontend**
   (Instructions coming soon - React Setup)

## 📁 Project Structure
- `kerala_complete_scraper.py`: Main data collection script
- `flask_api_backend.py`: REST API for serving data
- `data/`: Directory for exported CSVs (auto-created)
- `kerala_elections_2025.db`: SQLite database (auto-created)
