import sqlite3
import pandas as pd

conn = sqlite3.connect('kerala_elections_2025.db')
c = conn.cursor()

print("Unmapped wards in Kollam Corporation (C02002):")
c.execute("""
    SELECT ward_number FROM wards 
    WHERE lb_code='C02002' 
    AND ward_code NOT IN (SELECT ward_code FROM ward_ac_mapping)
    ORDER BY CAST(ward_number AS INTEGER)
""")
wards = [row[0] for row in c.fetchall()]
print(wards)
print(f"Total: {len(wards)}")

conn.close()
