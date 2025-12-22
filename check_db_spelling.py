import sqlite3

conn = sqlite3.connect('kerala_elections_2025.db')
c = conn.cursor()

# Check Alakode spelling in DB
c.execute("SELECT lb_code, lb_name FROM local_bodies WHERE lb_name LIKE '%lak%' AND district_code = 'D13001'")
print("Alakode variants:", c.fetchall())

# Check Pariyaram spelling in DB
c.execute("SELECT lb_code, lb_name FROM local_bodies WHERE lb_name LIKE '%ariy%' AND district_code = 'D13001'")
print("Pariyaram variants:", c.fetchall())

# Check Padiyoor spelling in DB
c.execute("SELECT lb_code, lb_name FROM local_bodies WHERE lb_name LIKE '%adiy%' AND district_code = 'D13001'")
print("Padiyoor variants:", c.fetchall())

conn.close()
