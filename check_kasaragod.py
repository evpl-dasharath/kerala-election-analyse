import sqlite3
import pandas as pd
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass

conn = sqlite3.connect('kerala_elections_2025.db')

# Get unmapped wards in Kasaragod
df = pd.read_sql_query("""
    SELECT lb.lb_code, lb.lb_name, lb.lb_type, COUNT(*) as unmapped_wards
    FROM wards w
    JOIN local_bodies lb ON w.lb_code = lb.lb_code
    LEFT JOIN ward_ac_mapping wam ON w.ward_code = wam.ward_code
    WHERE wam.ward_code IS NULL AND lb.district_code = 'D14001'
    GROUP BY w.lb_code, lb.lb_name, lb.lb_type
    ORDER BY unmapped_wards DESC
""", conn)

print("="*60)
print("Unmapped Wards in Kasaragod District")
print("="*60)
print(df.to_string(index=False))
print(f"\nTotal: {df['unmapped_wards'].sum()} wards in {len(df)} local bodies")

conn.close()
