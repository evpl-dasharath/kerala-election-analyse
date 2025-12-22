import sqlite3

conn = sqlite3.connect('kerala_elections_2025.db')

# Fix the spelling mismatch: KASARAGOD -> Kasargod to match districts table
conn.execute("UPDATE assembly_constituencies SET district = 'Kasargod' WHERE LOWER(district) = 'kasaragod'")
conn.commit()
print(f"Updated {conn.total_changes} rows")

# Verify
mismatches = conn.execute('''
    SELECT DISTINCT ac.district as ac_district, d.district_name as db_district
    FROM assembly_constituencies ac
    LEFT JOIN districts d ON LOWER(ac.district) = LOWER(d.district_name)
    WHERE d.district_name IS NULL
''').fetchall()
print(f"Remaining mismatches: {mismatches}")

conn.close()
