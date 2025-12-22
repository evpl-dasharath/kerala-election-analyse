
from consolidate_ac_mappings import MANUALLY_PROCESSED_MAPPINGS

print(f"Total entries: {len(MANUALLY_PROCESSED_MAPPINGS)}")
ac_counts = {}
for ac in MANUALLY_PROCESSED_MAPPINGS:
    num = ac['ac_number']
    if num in ac_counts:
        ac_counts[num].append(ac['ac_name'])
    else:
        ac_counts[num] = [ac['ac_name']]

duplicates = {k:v for k,v in ac_counts.items() if len(v) > 1}
if duplicates:
    print(f"Duplicate IDs: {duplicates}")

sorted_ids = sorted(ac_counts.keys())
print(f"IDs present: {sorted_ids}")
print(f"Missing IDs (1-140): {[i for i in range(1, 141) if i not in sorted_ids]}")
print(f"Extra IDs (>140): {[i for i in sorted_ids if i > 140]}")
