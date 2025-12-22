
# Analysis of Kozhikode Corporation Mappings
# Total Wards: 75 (assumed)
# Mapped:
# AC 26 Elathur: 1-5, 75. (6 wards)
# AC 27 Kozhikode North: 6-21. (16 wards)
# AC 28 Kozhikode South: 22-23, 27-39, 54-61. (2 + 13 + 8 = 23 wards)
# AC 29 Beypore: 40-53. (14 wards)
# Total Mapped: 6 + 16 + 23 + 14 = 59 wards.
# Total Wards: Is it 75?
# Unmapped (Gaps):
# 24, 25, 26.
# 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74.
# Total Gaps: 3 + 13 = 16 wards.
# My check_remaining_gaps.py said "17 wards" unmapped.
# 16 vs 17? Maybe 75 is missing? No, 75 is in Elathur.
# Maybe ward 0? No.
# Maybe total wards is 76?
# Or maybe there's a ward like "22A"?
# Let's check unmapped ward numbers in DB.

import sqlite3
import pandas as pd

conn = sqlite3.connect('kerala_elections_2025.db')
c = conn.cursor()

lb_code = 'C11005'
print(f"Checking unmapped wards for {lb_code} (Kozhikkode):")

c.execute(f"""
    SELECT ward_number FROM wards 
    WHERE lb_code='{lb_code}' 
    AND ward_code NOT IN (SELECT ward_code FROM ward_ac_mapping)
    ORDER BY CAST(ward_number AS INTEGER)
""")
wards = [row[0] for row in c.fetchall()]
print(f"Unmapped Wards: {wards}")
print(f"Total: {len(wards)}")

conn.close()
