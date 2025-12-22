"""
AI-processed local body mappings for failed constituencies
Based on manual interpretation of Wikipedia page content
"""

# These are the manually interpreted results from Wikipedia pages
# for constituencies that failed automatic parsing

AI_PROCESSED_MAPPINGS = [
    {
        "ac_number": 10,
        "ac_name": "Azhikode",
        "district": "Kannur",
        "local_bodies": [
            {"name": "Kannur Municipal Corporation", "type": "Municipal Corporation", "wards": "1-13,54-55", "taluk": "Kannur"},
            {"name": "Azhikode", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Chirakkal", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Narath", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Pappinisseri", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Valappattanam", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"}
        ]
    },
    {
        "ac_number": 11,
        "ac_name": "Kannur",
        "district": "Kannur",
        "local_bodies": [
            {"name": "Kannur Municipal Corporation", "type": "Municipal Corporation", "wards": "14-53", "taluk": "Kannur"},
            {"name": "Munderi", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"}
        ]
    },
    {
        "ac_number": 13,
        "ac_name": "Thalassery",
        "district": "Kannur",
        "local_bodies": [
            {"name": "Thalassery", "type": "Municipality", "wards": "all", "taluk": "Thalassery"},
            {"name": "Chokli", "type": "Grama panchayat", "wards": "all", "taluk": "Thalassery"},
            {"name": "Eranholi", "type": "Grama panchayat", "wards": "all", "taluk": "Thalassery"},
            {"name": "Kadirur", "type": "Grama panchayat", "wards": "all", "taluk": "Thalassery"},
            {"name": "New Mahe", "type": "Grama panchayat", "wards": "all", "taluk": "Thalassery"},
            {"name": "Panniyannur", "type": "Grama panchayat", "wards": "all", "taluk": "Thalassery"}
        ]
    },
    {
        "ac_number": 26,
        "ac_name": "Elathur",
        "district": "Kozhikode",
        "local_bodies": [
            {"name": "Kozhikode Municipal Corporation", "type": "Municipal Corporation", "wards": "1-5,75", "taluk": "Kozhikode"},
            {"name": "Chelannur", "type": "Grama panchayat", "wards": "all", "taluk": "Kozhikode"},
            {"name": "Kakkodi", "type": "Grama panchayat", "wards": "all", "taluk": "Kozhikode"},
            {"name": "Kakkur", "type": "Grama panchayat", "wards": "all", "taluk": "Kozhikode"},
            {"name": "Kuruvattur", "type": "Grama panchayat", "wards": "all", "taluk": "Kozhikode"},
            {"name": "Nanmanda", "type": "Grama panchayat", "wards": "all", "taluk": "Kozhikode"},
            {"name": "Thalakkulathur", "type": "Grama panchayat", "wards": "all", "taluk": "Kozhikode"}
        ]
    },
    {
        "ac_number": 27,
        "ac_name": "Kozhikode North",
        "district": "Kozhikode",
        "local_bodies": [
            {"name": "Kozhikode Municipal Corporation", "type": "Municipal Corporation", "wards": "6-21", "taluk": "Kozhikode"}
        ]
    },
    # Browser-extracted data
    {
        "ac_number": 16,
        "ac_name": "Peravoor",
        "district": "Kannur",
        "local_bodies": [
            {"name": "Iritty", "type": "Municipality", "wards": "all", "taluk": "Kannur"},
            {"name": "Aralam", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Ayyankunnu", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Kanichar", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Kelakam", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Kottiyoor", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Muzhakkunnu", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Payam", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"},
            {"name": "Peravoor", "type": "Grama panchayat", "wards": "all", "taluk": "Kannur"}
        ]
    },
    {
        "ac_number": 80,
        "ac_name": "Kochi",
        "district": "Ernakulam",
        "local_bodies": [
            {"name": "Kochi Municipal Corporation", "type": "Municipal Corporation", "wards": "1-12,21-28", "taluk": "Kochi"},
            {"name": "Kumbalangi", "type": "Grama panchayat", "wards": "all", "taluk": "Kochi"},
            {"name": "Chellanam", "type": "Grama panchayat", "wards": "all", "taluk": "Kochi"}
        ]
    },
    {
        "ac_number": 124,
        "ac_name": "Kollam",
        "district": "Kollam",
        "local_bodies": [
            {"name": "Kollam Municipal Corporation", "type": "Municipal Corporation", "wards": "1-19", "taluk": "Kollam"},
            {"name": "Panayam", "type": "Grama panchayat", "wards": "all", "taluk": "Kollam"},
            {"name": "Thrikkaruva", "type": "Grama panchayat", "wards": "all", "taluk": "Kollam"}
        ]
    }
]

# Remaining constituencies - need browser extraction
PENDING_ACS = [
    25,  # Balussery
    28,  # Kozhikode South
    29,  # Beypore
    36,  # Wandoor
    55,  # Malampuzha
    60,  # Alathur
    65,  # Wadakkanchery
    66,  # Ollur
    67,  # Thrissur
    75,  # Angamaly
    76,  # Aluva
    81,  # Thrippunithura
    82,  # Ernakulam
    83,  # Thrikkakara
    93,  # Pala
    102, # Aroor
    104, # Alappuzha
    105, # Ambalappuzha
    113, # Aranmula
    115, # Adoor
    116, # Karunagapally
    117, # Chavara
    118, # Kunnathur
    119, # Kottarakkara
    121, # Punalur
    122, # Chadayamangalam
    123, # Kundara
    125, # Eravipuram
    126, # Chathannoor
    128, # Attingal
    132, # Kazhakootam
    135, # Nemom
    136, # Aruvikkara
    139, # Kovalam
]

if __name__ == "__main__":
    import json
    
    print("AI-Processed Local Body Mappings")
    print("="*60)
    print(f"\nProcessed: {len(AI_PROCESSED_MAPPINGS)} constituencies")
    print(f"Pending: {len(PENDING_ACS)} constituencies")
    
    # Save processed mappings
    with open('data/ai_processed_mappings.json', 'w', encoding='utf-8') as f:
        json.dump(AI_PROCESSED_MAPPINGS, f, indent=2, ensure_ascii=False)
    
    print("\nSaved to data/ai_processed_mappings.json")
    
    # Show sample
    print("\nSample processed data:")
    for ac in AI_PROCESSED_MAPPINGS[:3]:
        print(f"\n{ac['ac_number']}. {ac['ac_name']}:")
        for lb in ac['local_bodies'][:3]:
            wards_info = f" (wards: {lb['wards']})" if lb['wards'] != 'all' else ''
            print(f"   - {lb['name']} ({lb['type']}){wards_info}")
