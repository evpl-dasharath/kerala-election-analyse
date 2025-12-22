import sqlite3
import pandas as pd
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass

conn = sqlite3.connect('kerala_elections_2025.db')

# Get unmapped wards by district
query = """
    SELECT 
        CASE 
            WHEN lb.district_code = 'D01001' THEN 'Thiruvananthapuram'
            WHEN lb.district_code = 'D02001' THEN 'Kollam'
            WHEN lb.district_code = 'D03001' THEN 'Pathanamthitta'
            WHEN lb.district_code = 'D04001' THEN 'Alappuzha'
            WHEN lb.district_code = 'D05001' THEN 'Kottayam'
            WHEN lb.district_code = 'D06001' THEN 'Idukki'
            WHEN lb.district_code = 'D07001' THEN 'Ernakulam'
            WHEN lb.district_code = 'D08001' THEN 'Thrissur'
            WHEN lb.district_code = 'D09001' THEN 'Palakkad'
            WHEN lb.district_code = 'D10001' THEN 'Malappuram'
            WHEN lb.district_code = 'D11001' THEN 'Kozhikode'
            WHEN lb.district_code = 'D12001' THEN 'Wayanad'
            WHEN lb.district_code = 'D13001' THEN 'Kannur'
            WHEN lb.district_code = 'D14001' THEN 'Kasaragod'
            ELSE 'Unknown'
        END as district,
        COUNT(*) as unmapped_count,
        COUNT(DISTINCT w.lb_code) as unmapped_lbs
    FROM wards w
    JOIN local_bodies lb ON w.lb_code = lb.lb_code
    LEFT JOIN ward_ac_mapping wam ON w.ward_code = wam.ward_code
    WHERE wam.ward_code IS NULL
    GROUP BY lb.district_code
    ORDER BY unmapped_count DESC
"""

df = pd.read_sql_query(query, conn)
print("="*60)
print("Remaining Unmapped Wards by District")
print("="*60)
print(df.to_string(index=False))

print("\n\n" + "="*60)
print("Top 10 Unmapped Local Bodies")
print("="*60)
lb_query = """
    SELECT lb.lb_name, lb.lb_type, 
        CASE 
            WHEN lb.district_code = 'D01001' THEN 'TVM'
            WHEN lb.district_code = 'D02001' THEN 'KLM'
            WHEN lb.district_code = 'D03001' THEN 'PTA'
            WHEN lb.district_code = 'D04001' THEN 'ALPY'
            WHEN lb.district_code = 'D05001' THEN 'KTM'
            WHEN lb.district_code = 'D06001' THEN 'IDK'
            WHEN lb.district_code = 'D07001' THEN 'EKM'
            WHEN lb.district_code = 'D08001' THEN 'TCR'
            WHEN lb.district_code = 'D09001' THEN 'PKD'
            WHEN lb.district_code = 'D10001' THEN 'MLP'
            WHEN lb.district_code = 'D11001' THEN 'KKD'
            WHEN lb.district_code = 'D12001' THEN 'WYD'
            WHEN lb.district_code = 'D13001' THEN 'KNR'
            WHEN lb.district_code = 'D14001' THEN 'KSD'
        END as district,
        COUNT(*) as unmapped_wards
    FROM wards w
    JOIN local_bodies lb ON w.lb_code = lb.lb_code
    LEFT JOIN ward_ac_mapping wam ON w.ward_code = wam.ward_code
    WHERE wam.ward_code IS NULL
    GROUP BY w.lb_code, lb.lb_name, lb.lb_type, lb.district_code
    ORDER BY unmapped_wards DESC
    LIMIT 20
"""
lb_df = pd.read_sql_query(lb_query, conn)
print(lb_df.to_string(index=False))

conn.close()
