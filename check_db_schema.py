import sqlite3

conn = sqlite3.connect('kerala_elections_2025.db')
cursor = conn.cursor()

# Get all tables
cursor.execute("SELECT name, sql FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()

print("=" * 60)
print("DATABASE SCHEMA - kerala_elections_2025.db")
print("=" * 60)

for table_name, table_sql in tables:
    print(f"\n📋 Table: {table_name}")
    print("-" * 40)
    print(table_sql)
    
    # Get row count
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cursor.fetchone()[0]
    print(f"Rows: {count}")

conn.close()
