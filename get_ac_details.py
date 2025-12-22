import json

with open('data/ac_local_body_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

targets = [33, 64]
for ac in data['constituencies']:
    if ac['ac_number'] in targets:
        print(f"AC {ac['ac_number']} ({ac['ac_name']}):")
        for lb in ac['local_bodies']:
            print(f"  - {lb['name']} ({lb['type']})")
