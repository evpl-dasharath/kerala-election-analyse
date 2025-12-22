import sqlite3

conn = sqlite3.connect('kerala_elections_2025.db')
c = conn.cursor()

# Check West Eleri spelling
c.execute("SELECT lb_code, lb_name FROM local_bodies WHERE district_code='D14001' AND lb_name LIKE '%leri%'")
print("Eleri variants:", c.fetchall())

# Check all Kasaragod LBs we added
names = ['Kasaragod', 'Madhur', 'Chengala', 'Badiadka', 'Mogralputhur', 'Karadka', 'Kumbadaje', 'Bellur', 'West Eleri']
for name in names:
    c.execute("SELECT lb_code, lb_name FROM local_bodies WHERE district_code='D14001' AND lb_name LIKE ?", (f'%{name}%',))
    result = c.fetchall()
    print(f"{name}: {result}")

conn.close()
