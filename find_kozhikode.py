import sqlite3
import pandas as pd

conn = sqlite3.connect('kerala_elections_2025.db')
c = conn.cursor()

print("Corporations in Kozhikode (D11001):")
c.execute("SELECT lb_code, lb_name, lb_type FROM local_bodies WHERE district_code='D11001' AND lb_type='C'")
print(c.fetchall())

print("\nAll LBs named like Kozhik%:")
c.execute("SELECT lb_code, lb_name, lb_type FROM local_bodies WHERE lb_name LIKE '%ozhik%'")
print(c.fetchall())

conn.close()
