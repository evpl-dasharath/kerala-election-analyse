import sqlite3
import pandas as pd

conn = sqlite3.connect('kerala_elections_2025.db')
c = conn.cursor()

print("Checking Kollam Corporation spellings:")
c.execute("SELECT lb_code, lb_name, lb_type FROM local_bodies WHERE district_code='D02001' AND lb_name LIKE '%ollam%'")
print(c.fetchall())

print("\nChecking Kummil spellings:")
c.execute("SELECT lb_code, lb_name, lb_type FROM local_bodies WHERE district_code='D02001' AND lb_name LIKE '%ummil%'")
print(c.fetchall())

conn.close()
