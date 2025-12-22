import sqlite3
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass

conn = sqlite3.connect('kerala_elections_2025.db')
cursor = conn.cursor()

# Get counts
cursor.execute("SELECT COUNT(*) FROM assembly_constituencies")
ac_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM ac_local_body_mapping")
lb_mapping_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM ward_ac_mapping")
ward_mapping_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM wards")
total_wards = cursor.fetchone()[0]

coverage = (ward_mapping_count / total_wards * 100) if total_wards > 0 else 0

print(f"Assembly Constituencies: {ac_count}")
print(f"AC-LB Mappings: {lb_mapping_count}")
print(f"Ward-AC Mappings: {ward_mapping_count}/{total_wards} ({coverage:.1f}%)")

conn.close()
