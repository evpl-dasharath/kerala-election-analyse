import json

data = json.load(open('data/ac_mapping_consolidated.json', encoding='utf-8'))

# Check for Alakode duplicates
print("Alakode entries:")
for ac in data:
    for lb in ac.get('local_bodies', []):
        if 'lakode' in lb['name'].lower():
            print(f"  AC {ac['ac_number']} ({ac['ac_name']}): {lb['name']}")

# Check for Pariyaram duplicates
print("\nPariyaram entries:")
for ac in data:
    for lb in ac.get('local_bodies', []):
        if 'ariyar' in lb['name'].lower():
            print(f"  AC {ac['ac_number']} ({ac['ac_name']}): {lb['name']}")

# Check for Padiyoor duplicates
print("\nPadiyoor entries:")
for ac in data:
    for lb in ac.get('local_bodies', []):
        if 'adiyoor' in lb['name'].lower() or 'adiyur' in lb['name'].lower():
            print(f"  AC {ac['ac_number']} ({ac['ac_name']}): {lb['name']}")
