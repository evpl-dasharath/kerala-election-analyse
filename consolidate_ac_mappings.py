"""
Consolidated AC to Local Body Mappings
Combines: initial scrape + AI processed + browser extracted data
"""

import json
import pandas as pd
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass

# ============================================================
# AI/BROWSER PROCESSED MAPPINGS (for ACs that failed auto-scrape)
# ============================================================

MANUALLY_PROCESSED_MAPPINGS = [
    # From AI interpretation
    {
        "ac_number": 10, "ac_name": "Azhikode", "district": "Kannur",
        "local_bodies": [
            {"name": "Kannur Municipal Corporation", "type": "Municipal Corporation", "wards": "1-13,54-55"},
            {"name": "Azhikode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chirakkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Narath", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pappinisseri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Valappattanam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 11, "ac_name": "Kannur", "district": "Kannur",
        "local_bodies": [
            {"name": "Kannur Municipal Corporation", "type": "Municipal Corporation", "wards": "14-56"},
            {"name": "Munderi", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 13, "ac_name": "Thalassery", "district": "Kannur",
        "local_bodies": [
            {"name": "Thalassery", "type": "Municipality", "wards": "all"},
            {"name": "Chokli", "type": "Grama panchayat", "wards": "all"},
            {"name": "Eranholi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kadirur", "type": "Grama panchayat", "wards": "all"},
            {"name": "New Mahe", "type": "Grama panchayat", "wards": "all"},
            {"name": "Panniyannur", "type": "Grama panchayat", "wards": "all"},
        ]
    },
    {
        "ac_number": 16, "ac_name": "Peravoor", "district": "Kannur",
        "local_bodies": [
            {"name": "Iritty", "type": "Municipality", "wards": "all"},
            {"name": "Aralam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ayyankunnu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kanichar", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kelakam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kottiyoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Muzhakkunnu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Payam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Peravoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 26, "ac_name": "Elathur", "district": "Kozhikode",
        "local_bodies": [
            {"name": "Kozhikode Municipal Corporation", "type": "Municipal Corporation", "wards": "1-5,76"},
            {"name": "Chelannur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kakkodi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kakkur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuruvattur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nanmanda", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thalakkulathur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 27, "ac_name": "Kozhikode North", "district": "Kozhikode",
        "local_bodies": [
            {"name": "Kozhikode Municipal Corporation", "type": "Municipal Corporation", "wards": "6-21,24-26,62-75"}
        ]
    },
    # Browser extracted
    {
        "ac_number": 72, "ac_name": "Chalakudy", "district": "Thrissur",
        "local_bodies": [
            {"name": "Chalakudy", "type": "Municipality", "wards": "all"},
            {"name": "Meloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kadukutty", "type": "Grama panchayat", "wards": "all"},
            {"name": "Koratty", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pariyaram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kodassery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Athirappilly", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 68, "ac_name": "Nattika", "district": "Thrissur",
        "local_bodies": [
            {"name": "Valappad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nattika", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thalikulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thanniam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Anthikkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chazhur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Cherpu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Paralam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Avinissery", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 71, "ac_name": "Puthukkad", "district": "Thrissur",
        "local_bodies": [
            {"name": "Puthukkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kodakara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Alagappanagar", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mattathur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nenmenikkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Parappukkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Trikkur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Varantarappilly", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 67, "ac_name": "Thrissur", "district": "Thrissur",
        "local_bodies": [
            {"name": "Thrissur Municipal Corporation", "type": "Municipal Corporation", 
             "wards": "1-16,19-23,27,33-40,45-53"}
        ]
    },
    {
        "ac_number": 80, "ac_name": "Kochi", "district": "Ernakulam",
        "local_bodies": [
            {"name": "Kochi Municipal Corporation", "type": "Municipal Corporation", "wards": "1-12,21-28"},
            {"name": "Kumbalangi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chellanam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 82, "ac_name": "Ernakulam", "district": "Ernakulam",
        "local_bodies": [
            {"name": "Kochi Municipal Corporation", "type": "Municipal Corporation", 
             "wards": "29-34,36,58-74"},
            {"name": "Cheranallur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 104, "ac_name": "Alappuzha", "district": "Alappuzha",
        "local_bodies": [
            {"name": "Alappuzha", "type": "Municipality", "wards": "partial"},
            {"name": "Aryad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mannancherry", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mararikulam North", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mararikulam South", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 124, "ac_name": "Kollam", "district": "Kollam",
        "local_bodies": [
            {"name": "Kollam Municipal Corporation", "type": "Municipal Corporation", "wards": "6-14,17-20,43-48"},
            {"name": "Panayam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thrikkaruva", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 128, "ac_name": "Attingal", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Attingal", "type": "Municipality", "wards": "all"},
            {"name": "Karavaram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kilimanoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nagaroor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pazhayakunnummel", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pulimath", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vakkom", "type": "Grama panchayat", "wards": "all"},
            {"name": "Cherunniyoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Manamboor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ottoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 134, "ac_name": "Thiruvananthapuram", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Thiruvananthapuram Municipal Corporation", "type": "Municipal Corporation",
             "wards": "39-40,48-51,70-71,76-86,88-90"}
        ]
    },
    # User-provided data
    {
        "ac_number": 25, "ac_name": "Balussery", "district": "Kozhikode",
        "local_bodies": [
            {"name": "Atholi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Balussery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kayanna", "type": "Grama panchayat", "wards": "all"},
            {"name": "Koorachundu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kottur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Naduvannur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ulliyeri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Panangad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Unnikulam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 28, "ac_name": "Kozhikode South", "district": "Kozhikode",
        "local_bodies": [
            {"name": "Kozhikode Municipal Corporation", "type": "Municipal Corporation", 
             "wards": "22-23,27-40,55-61"}
        ]
    },
    {
        "ac_number": 29, "ac_name": "Beypore", "district": "Kozhikode",
        "local_bodies": [
            {"name": "Kozhikode Municipal Corporation", "type": "Municipal Corporation", "wards": "41-54"},
            {"name": "Feroke", "type": "Municipality", "wards": "all"},
            {"name": "Ramanattukara", "type": "Municipality", "wards": "all"},
            {"name": "Kadalundi", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 36, "ac_name": "Wandoor", "district": "Malappuram",
        "local_bodies": [
            {"name": "Wandoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mampad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thiruvali", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chokkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kalikavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karuvarakundu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thuvvoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Porur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 55, "ac_name": "Malampuzha", "district": "Palakkad",
        "local_bodies": [
            {"name": "Akathethara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Elappully", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kodumba", "type": "Grama panchayat", "wards": "all"},
            {"name": "Malampuzha", "type": "Grama panchayat", "wards": "all"},
            {"name": "Marutharode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mundur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Puthupariyaram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pudussery", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    # Batch 2 - User provided
    {
        "ac_number": 60, "ac_name": "Alathur", "district": "Palakkad",
        "local_bodies": [
            {"name": "Alathur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Erimayur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kizhakkanchery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuzhalmannam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Melarcode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thenkurissi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vandazhi", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 64, "ac_name": "Manalur", "district": "Thrissur",
        "local_bodies": [
            {"name": "Arimpur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Manalur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Guruvayur", "type": "Municipality", "wards": "all"},
            {"name": "Elavally", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mullassery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vadanappally", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pavaratty", "type": "Grama panchayat", "wards": "all"},
            {"name": "Venkitangu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Choondal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kandanassery", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 65, "ac_name": "Wadakkanchery", "district": "Thrissur",
        "local_bodies": [
            {"name": "Wadakkanchery", "type": "Municipality", "wards": "all"},
            {"name": "Thekkumkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Adat", "type": "Grama panchayat", "wards": "all"},
            {"name": "Avanur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kaiparamba", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kolazhy", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mulakunnathukavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Tholur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 66, "ac_name": "Ollur", "district": "Thrissur",
        "local_bodies": [
            {"name": "Thrissur Municipal Corporation", "type": "Municipal Corporation", "wards": "17-18,24-26,28-32,41-44"},
            {"name": "Madakkathara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nadathara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pananchery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Puthur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vallachira", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 75, "ac_name": "Angamaly", "district": "Ernakulam",
        "local_bodies": [
            {"name": "Angamaly", "type": "Municipality", "wards": "all"},
            {"name": "Ayyampuzha", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kalady", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karukutty", "type": "Grama panchayat", "wards": "all"},
            {"name": "Malayattoor-Neeleeswaram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Manjapra", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mookkannoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Parakkadavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thuravoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 76, "ac_name": "Aluva", "district": "Ernakulam",
        "local_bodies": [
            {"name": "Aluva", "type": "Municipality", "wards": "all"},
            {"name": "Chengamanad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Choornikkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edathala", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kanjoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Keezhmad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nedumbassery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Sreemoolanagaram", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 81, "ac_name": "Thrippunithura", "district": "Ernakulam",
        "local_bodies": [
            {"name": "Kochi Municipal Corporation", "type": "Municipal Corporation", "wards": "13-20"},
            {"name": "Thrippunithura", "type": "Municipality", "wards": "all"},
            {"name": "Maradu", "type": "Municipality", "wards": "all"},
            {"name": "Kumbalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Udayamperoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 83, "ac_name": "Thrikkakara", "district": "Ernakulam",
        "local_bodies": [
            {"name": "Kochi Municipal Corporation", "type": "Municipal Corporation", "wards": "35,37-57"},
            {"name": "Thrikkakkara", "type": "Municipality", "wards": "all"}
        ]
    },
    {
        "ac_number": 93, "ac_name": "Pala", "district": "Kottayam",
        "local_bodies": [
            {"name": "Pala", "type": "Municipality", "wards": "all"},
            {"name": "Bharananganam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kadanad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kozhuvanal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Meenachil", "type": "Grama panchayat", "wards": "all"},
            {"name": "Melukavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Moonilavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mutholy", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ramapuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thalanadu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thalappalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Elikkulam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 102, "ac_name": "Aroor", "district": "Alappuzha",
        "local_bodies": [
            {"name": "Arookutty", "type": "Grama panchayat", "wards": "all"},
            {"name": "Aroor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chennam-Pallippuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ezhupunna", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kodamthuruth", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuthiathode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Panavally", "type": "Grama panchayat", "wards": "all"},
            {"name": "Perumbalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thycattussery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thuravoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 105, "ac_name": "Ambalappuzha", "district": "Alappuzha",
        "local_bodies": [
            {"name": "Alappuzha", "type": "Municipality", "wards": "20-44"},
            {"name": "Ambalappuzha North", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ambalappuzha South", "type": "Grama panchayat", "wards": "all"},
            {"name": "Punnapra North", "type": "Grama panchayat", "wards": "all"},
            {"name": "Punnapra South", "type": "Grama panchayat", "wards": "all"},
            {"name": "Purakkad", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 113, "ac_name": "Aranmula", "district": "Pathanamthitta",
        "local_bodies": [
            {"name": "Pathanamthitta", "type": "Municipality", "wards": "all"},
            {"name": "Aranmula", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chenneerkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Elanthoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kozhencherry", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kulanada", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mallappuzhassery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mezhuveli", "type": "Grama panchayat", "wards": "all"},
            {"name": "Naranganam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Omalloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Eraviperoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Koipuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thottapuzhassery", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 115, "ac_name": "Adoor", "district": "Pathanamthitta",
        "local_bodies": [
            {"name": "Adoor", "type": "Municipality", "wards": "all"},
            {"name": "Pandalam", "type": "Municipality", "wards": "all"},
            {"name": "Pandalam Thekkekara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kodumon", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ezhamkulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Erathu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pallickal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kadampanad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thumpamon", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 116, "ac_name": "Karunagapally", "district": "Kollam",
        "local_bodies": [
            {"name": "Karunagappally", "type": "Grama panchayat", "wards": "all"},
            {"name": "Alappad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Clappana", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kulasekharapuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Oachira", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thazhava", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thodiyoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 117, "ac_name": "Chavara", "district": "Kollam",
        "local_bodies": [
            {"name": "Kollam Municipal Corporation", "type": "Municipal Corporation", "wards": "1-5,49-56"},
            {"name": "Chavara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Neendakara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Panmana", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thekkumbhagom", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thevalakkara", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 118, "ac_name": "Kunnathur", "district": "Kollam",
        "local_bodies": [
            {"name": "East Kallada", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mundrothuruth", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kunnathur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mynagappally", "type": "Grama panchayat", "wards": "all"},
            {"name": "Poruvazhy", "type": "Grama panchayat", "wards": "all"},
            {"name": "Sasthamcotta", "type": "Grama panchayat", "wards": "all"},
            {"name": "Sooranad North", "type": "Grama panchayat", "wards": "all"},
            {"name": "Sooranad South", "type": "Grama panchayat", "wards": "all"},
            {"name": "West Kallada", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pavithreswaram", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 119, "ac_name": "Kottarakkara", "district": "Kollam",
        "local_bodies": [
            {"name": "Kottarakkara", "type": "Municipality", "wards": "all"},
            {"name": "Ezhukone", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kareepra", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kulakkada", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mylom", "type": "Grama panchayat", "wards": "all"},
            {"name": "Neduvathoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ummannoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Veliyam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 120, "ac_name": "Pathanapuram", "district": "Kollam",
        "local_bodies": [
            {"name": "Melila", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vettikkavala", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pathanapuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pattazhy", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pattazhy Vadakkekara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Piravanthoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vilakkudy", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thalavoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 121, "ac_name": "Punalur", "district": "Kollam",
        "local_bodies": [
            {"name": "Punalur", "type": "Municipality", "wards": "all"},
            {"name": "Anchal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ariyankavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edamulakkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Eroor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karavaloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kulathupuzha", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thenmala", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 122, "ac_name": "Chadayamangalam", "district": "Kollam",
        "local_bodies": [
            {"name": "Alayamon", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chadayamangalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chithara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Elamad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ittiva", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kadakkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nilamel", "type": "Grama panchayat", "wards": "all"},
            {"name": "Velinalloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kummil", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 123, "ac_name": "Kundara", "district": "Kollam",
        "local_bodies": [
            {"name": "Elampalloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kottamkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kundara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nedumpana", "type": "Grama panchayat", "wards": "all"},
            {"name": "Perayam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Perinad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thrikkovilvattom", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 125, "ac_name": "Eravipuram", "district": "Kollam",
        "local_bodies": [
            {"name": "Kollam Municipal Corporation", "type": "Municipal Corporation", "wards": "15-16,21-42"},
            {"name": "Mayyanad", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 126, "ac_name": "Chathannoor", "district": "Kollam",
        "local_bodies": [
            {"name": "Paravur", "type": "Municipality", "wards": "all"},
            {"name": "Chathannoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Adichanalloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chirakkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Poothakkulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kalluvathukkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pooyappally", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    # Final 4 TVM ACs
    {
        "ac_number": 132, "ac_name": "Kazhakootam", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Thiruvananthapuram Municipal Corporation", "type": "Municipal Corporation", "wards": "1-13,30-33,91-101"},
        ]
    },
    {
        "ac_number": 135, "ac_name": "Nemom", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Thiruvananthapuram Municipal Corporation", "type": "Municipal Corporation", "wards": "43,45-47,52-63,68-69,72-75"}
        ]
    },
    {
        "ac_number": 136, "ac_name": "Aruvikkara", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Aruvikkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Aryanad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Tholicode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vithura", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuttichal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Poovachal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vellanad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Uzhamalackal", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 139, "ac_name": "Kovalam", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Thiruvananthapuram Municipal Corporation", "type": "Municipal Corporation", "wards": "64-67"},
            {"name": "Balaramapuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kalliyoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kanjiramkulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karumkulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kottukal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Poovar", "type": "Grama panchayat", "wards": "all"},
        ]
    },
    # Missing ACs identified from unmapped wards
    {
        "ac_number": 44, "ac_name": "Tanur", "district": "Malappuram",
        "local_bodies": [
            {"name": "Tanur", "type": "Municipality", "wards": "all"},
            {"name": "Thanoor", "type": "Municipality", "wards": "all"},
            {"name": "Ozhur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ponmundam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thanalur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Niramaruthur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Cheriyamundam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Muthuvallur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 7, "ac_name": "Kalliasseri", "district": "Kannur",
        "local_bodies": [
            {"name": "Kalliasseri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ezhome", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kadannappally-Panapuzha", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kannapuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kunhimangalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mattool", "type": "Grama panchayat", "wards": "all"},
            {"name": "Madayi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pattuvam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 15, "ac_name": "Kuthuparamba", "district": "Kannur",
        "local_bodies": [
            {"name": "Koothuparamba", "type": "Municipality", "wards": "all"},
            {"name": "Panoor", "type": "Municipality", "wards": "all"},
            {"name": "Kunnothuparamba", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mokeri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pattiam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thripangottoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kottayam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    # Malappuram ACs from official government data (malappuram.nic.in)
    {
        "ac_number": 33, "ac_name": "Kondotty", "district": "Malappuram",
        "local_bodies": [
            {"name": "Vazhayoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vazhakkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Cheekode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pulikkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Cherukavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kondotty", "type": "Municipality", "wards": "all"},
        ]
    },
    {
        "ac_number": 34, "ac_name": "Ernad", "district": "Malappuram",
        "local_bodies": [
            {"name": "Keezhuparamba", "type": "Grama panchayat", "wards": "all"},
            {"name": "Urungattiri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chaliyar", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edavanna", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kavanur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Areacode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuzhimanna", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 35, "ac_name": "Nilambur", "district": "Malappuram",
        "local_bodies": [
            {"name": "Nilambur", "type": "Municipality", "wards": "all"},
            {"name": "Vazhikkadavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Moothedam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edakkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pothukal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chungathara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karulai", "type": "Grama panchayat", "wards": "all"},
            {"name": "Amarambalam", "type": "Grama panchayat", "wards": "all"}
        ]
    },

    {
        "ac_number": 37, "ac_name": "Manjeri", "district": "Malappuram",
        "local_bodies": [
            {"name": "Manjeri", "type": "Municipality", "wards": "all"},
            {"name": "Thrikkalangode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pandikkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Keezhattur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edappatta", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 38, "ac_name": "Perinthalmanna", "district": "Malappuram",
        "local_bodies": [
            {"name": "Perinthalmanna", "type": "Municipality", "wards": "all"},
            {"name": "Melattur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vettathur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thazhekode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Aliparambu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pulamanthol", "type": "Grama panchayat", "wards": "all"},
            {"name": "Elamkulam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 39, "ac_name": "Mankada", "district": "Malappuram",
        "local_bodies": [
            {"name": "Koottilangadi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mankada", "type": "Grama panchayat", "wards": "all"},
            {"name": "Makkaraparamba", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuruva", "type": "Grama panchayat", "wards": "all"},
            {"name": "Puzhakkattiri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Angadipuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Moorkanad", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 40, "ac_name": "Malappuram", "district": "Malappuram",
        "local_bodies": [
            {"name": "Malappuram", "type": "Municipality", "wards": "all"},
            {"name": "Morayur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pulpatta", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pookkottur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Anakkayam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kodur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 41, "ac_name": "Vengara", "district": "Malappuram",
        "local_bodies": [
            {"name": "Abdu Rahiman Nagar", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kannamangalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Oorakam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vengara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Parappur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Othukkungal", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 42, "ac_name": "Vallikkunnu", "district": "Malappuram",
        "local_bodies": [
            {"name": "Chelembra", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pallikkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Peruvallur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thenhipalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vallikkunnu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Munniyur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 49, "ac_name": "Thrithala", "district": "Palakkad",
        "local_bodies": [
            {"name": "Paruthur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thrithala", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pattithara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kappoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thirumittakode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nagalassery", "type": "Grama panchayat", "wards": "all"},
            {"name": "Anakkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chalissery", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 43, "ac_name": "Tirurangadi", "district": "Malappuram",
        "local_bodies": [
            {"name": "Parappanangadi", "type": "Municipality", "wards": "all"},
            {"name": "Tirurangadi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nannambra", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thennala", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edarikkode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Perumanna Clari", "type": "Grama panchayat", "wards": "all"}
        ]
    },

    {
        "ac_number": 45, "ac_name": "Tirur", "district": "Malappuram",
        "local_bodies": [
            {"name": "Tirur", "type": "Municipality", "wards": "all"},
            {"name": "Valavannur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kalpakancheri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vettom", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thalakkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thirunavaya", "type": "Grama panchayat", "wards": "all"},
            {"name": "Athavanad", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 46, "ac_name": "Kottakkal", "district": "Malappuram",
        "local_bodies": [
            {"name": "Kottakkal", "type": "Municipality", "wards": "all"},
            {"name": "Ponmala", "type": "Grama panchayat", "wards": "all"},
            {"name": "Marakkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edayur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Valancheri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Irimbiliyam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuttippuram", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 47, "ac_name": "Thavanur", "district": "Malappuram",
        "local_bodies": [
            {"name": "Mangalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Triprangode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thavanur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kalady", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vattamkulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edappal", "type": "Municipality", "wards": "all"},
            {"name": "Purathur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 48, "ac_name": "Ponnani", "district": "Malappuram",
        "local_bodies": [
            {"name": "Ponnani", "type": "Municipality", "wards": "all"},
            {"name": "Marancheri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Alamcode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nannamukku", "type": "Grama panchayat", "wards": "all"},
            {"name": "Perumpadappu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Veliyamcode", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    # Kasaragod ACs from official Wikipedia data
    {
        "ac_number": 1, "ac_name": "Manjeshwar", "district": "Kasaragod",
        "local_bodies": [
            {"name": "Enmakaje", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kumbla", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mangalpady", "type": "Grama panchayat", "wards": "all"},
            {"name": "Manjeshwar", "type": "Grama panchayat", "wards": "all"},
            {"name": "Meenja", "type": "Grama panchayat", "wards": "all"},
            {"name": "Paivalike", "type": "Grama panchayat", "wards": "all"},
            {"name": "Puthige", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vorkady", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 2, "ac_name": "Kasaragod", "district": "Kasaragod",
        "local_bodies": [
            {"name": "Kasaragod", "type": "Municipality", "wards": "all"},
            {"name": "Mogral-Puthur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Madhur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chengala", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karadka", "type": "Grama panchayat", "wards": "all"},
            {"name": "Badiyadka", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kumbadaje", "type": "Grama panchayat", "wards": "all"},
            {"name": "Bellur", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 5, "ac_name": "Thrikaripur", "district": "Kasaragod",
        "local_bodies": [
            {"name": "Nileshwaram", "type": "Municipality", "wards": "all"},
            {"name": "Cheruvathur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Padne", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pilicode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thrikaripur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Valiyaparamba", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kayyur-Cheemeni", "type": "Grama panchayat", "wards": "all"},
            {"name": "East Eleri", "type": "Grama panchayat", "wards": "all"},
            {"name": "West Eleri", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 3, "ac_name": "Udma", "district": "Kasaragod",
        "local_bodies": [
            {"name": "Bedadka", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chemnad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Delampady", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuttikole", "type": "Grama panchayat", "wards": "all"},
            {"name": "Muliyar", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pallikkara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pullur-Periya", "type": "Grama panchayat", "wards": "all"},
            {"name": "Udma", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 4, "ac_name": "Kanhangad", "district": "Kasaragod",
        "local_bodies": [
            {"name": "Kanhangad", "type": "Municipality", "wards": "all"},
            {"name": "Ajanur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Madikai", "type": "Grama panchayat", "wards": "all"},
            {"name": "Balal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kallar", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kinanoor-Karindalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kodom-Bellur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Panathady", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 86, "ac_name": "Muvattupuzha", "district": "Ernakulam",
        "local_bodies": [
            {"name": "Muvattupuzha", "type": "Municipality", "wards": "all"},
            {"name": "Arakuzha", "type": "Grama panchayat", "wards": "all"},
            {"name": "Avoly", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ayavana", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kalloorkkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Manjalloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Marady", "type": "Grama panchayat", "wards": "all"},
            {"name": "Paipra", "type": "Grama panchayat", "wards": "all"},
            {"name": "Palakkuzha", "type": "Grama panchayat", "wards": "all"},
            {"name": "Valakom", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pothanikkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Paingottoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 88, "ac_name": "Devikulam", "district": "Idukki",
        "local_bodies": [
            {"name": "Devikulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Marayoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Munnar", "type": "Grama panchayat", "wards": "all"},
            {"name": "Adimali", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vellathooval", "type": "Grama panchayat", "wards": "all"},
            {"name": "Baisonvalley", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pallivasal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kanthalloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vattavada", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chinnakanal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mankulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edamalakudy", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    # Kannur ACs from official government data
    {
        "ac_number": 6, "ac_name": "Payyannur", "district": "Kannur",
        "local_bodies": [
            {"name": "Payyannur", "type": "Municipality", "wards": "all"},
            {"name": "Cheruthazham", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ramanthali", "type": "Grama panchayat", "wards": "all"},
            {"name": "Cherupuzha", "type": "Grama panchayat", "wards": "all"},
            {"name": "Eramam-Kuttoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kankol-Alappadamba", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karivelloor-Peralam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Peringome-Vayakkara", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 8, "ac_name": "Thaliparamba", "district": "Kannur",
        "local_bodies": [
            {"name": "Thaliparamba", "type": "Municipality", "wards": "all"},
            {"name": "Anthoor", "type": "Municipality", "wards": "all"},
            {"name": "Pariyaram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chapparappadavu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chengalai", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kolacheri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kurumathoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kuttiattur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mayyil", "type": "Grama panchayat", "wards": "all"},
            {"name": "Naduvil", "type": "Grama panchayat", "wards": "all"},
            {"name": "Payyavoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Udayagiri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Malappattam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 9, "ac_name": "Irikkur", "district": "Kannur",
        "local_bodies": [
            {"name": "Sreekandapuram", "type": "Municipality", "wards": "all"},
            {"name": "Alakode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Alakkode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Eruvessi", "type": "Grama panchayat", "wards": "all"},
            {"name": "Irikkoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ulikkal", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 14, "ac_name": "Mattanur", "district": "Kannur",
        "local_bodies": [
            {"name": "Malur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Keezhallur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kolayad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Koodali", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chittariparamba", "type": "Grama panchayat", "wards": "all"},
            {"name": "Padiyoor Kalliad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thillankeri", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mangattidom", "type": "Grama panchayat", "wards": "all"}
        ]
    },

    # TVM District - Official Government Data
    {
        "ac_number": 127, "ac_name": "Varkala", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Varkala", "type": "Municipality", "wards": "all"},
            {"name": "Pallikkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chemmaruthy", "type": "Grama panchayat", "wards": "all"},
            {"name": "Edava", "type": "Grama panchayat", "wards": "all"},
            {"name": "Elakamon", "type": "Grama panchayat", "wards": "all"},
            {"name": "Madavoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Navaikulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pallickal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vettoor", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 129, "ac_name": "Chirayinkeezhu", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Anjuthengu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Azhoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chirayinkeezhu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kadakkavoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mudakkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kadinamkulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Mangalapuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kizhuvilam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 130, "ac_name": "Nedumangad", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Nedumangad", "type": "Municipality", "wards": "all"},
            {"name": "Manikkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karakulam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Andoorkonam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pothencode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vembayam", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 131, "ac_name": "Vamanapuram", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Nellanad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pullampara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vamanapuram", "type": "Grama panchayat", "wards": "all"},
            {"name": "Anad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kallara", "type": "Grama panchayat", "wards": "all"},
            {"name": "Nanniyode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Panavoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pangode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Peringamala", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 133, "ac_name": "Vattiyoorkavu", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Thiruvananthapuram Municipal Corporation", "type": "Municipal Corporation", "wards": "14-29,34-38,41-42,44,87"},
        ]
    },
    {
        "ac_number": 137, "ac_name": "Parassala", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Amboori", "type": "Grama panchayat", "wards": "all"},
            {"name": "Aryancode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kallikkad", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kollayil", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kunnathukal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Ottasekharamangalam", "type": "Grama panchayat", "wards": "all"},
            {"name": "Parassala", "type": "Grama panchayat", "wards": "all"},
            {"name": "Perumkadavila", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vellarada", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 138, "ac_name": "Kattakkada", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Kattakkada", "type": "Grama panchayat", "wards": "all"},
            {"name": "Malayinkeezhu", "type": "Grama panchayat", "wards": "all"},
            {"name": "Maranalloor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Pallichal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vilappil", "type": "Grama panchayat", "wards": "all"},
            {"name": "Vilavoorkal", "type": "Grama panchayat", "wards": "all"}
        ]
    },
    {
        "ac_number": 140, "ac_name": "Neyyattinkara", "district": "Thiruvananthapuram",
        "local_bodies": [
            {"name": "Neyyattinkara", "type": "Municipality", "wards": "all"},
            {"name": "Athiyannur", "type": "Grama panchayat", "wards": "all"},
            {"name": "Chenkal", "type": "Grama panchayat", "wards": "all"},
            {"name": "Karode", "type": "Grama panchayat", "wards": "all"},
            {"name": "Kulathoor", "type": "Grama panchayat", "wards": "all"},
            {"name": "Thirupuram", "type": "Grama panchayat", "wards": "all"}
        ]
    }
]


def load_scraped_data():
    """Load the auto-scraped data"""
    try:
        with open('data/ac_local_body_complete.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {'constituencies': []}


def consolidate_all_data():
    """Consolidate all AC mapping data"""
    
    # Load auto-scraped data
    scraped = load_scraped_data()
    
    # Get AC numbers that were manually processed
    manual_ac_nums = {m['ac_number'] for m in MANUALLY_PROCESSED_MAPPINGS}
    
    all_mappings = []
    
    # Add scraped data (for ACs not in manual list)
    for ac in scraped.get('constituencies', []):
        if int(ac['ac_number']) not in manual_ac_nums and ac.get('success'):
            all_mappings.append(ac)
    
    # Add manually processed data
    all_mappings.extend(MANUALLY_PROCESSED_MAPPINGS)
    
    # Sort by AC number
    all_mappings.sort(key=lambda x: x['ac_number'])
    
    return all_mappings


def export_to_csv(mappings, output_file='data/ac_mapping_consolidated.csv'):
    """Export to flattened CSV"""
    rows = []
    for ac in mappings:
        for lb in ac.get('local_bodies', []):
            rows.append({
                'ac_number': ac['ac_number'],
                'ac_name': ac['ac_name'],
                'district': ac.get('district', ''),
                'lb_name': lb.get('name', ''),
                'lb_type': lb.get('type', ''),
                'wards': lb.get('wards', 'all')
            })
    
    df = pd.DataFrame(rows)
    df.to_csv(output_file, index=False, encoding='utf-8-sig')
    return df


def main():
    print("="*70)
    print("Consolidating AC Mapping Data")
    print("="*70)
    
    # Consolidate
    all_mappings = consolidate_all_data()
    
    # Stats
    total_acs = len(all_mappings)
    total_lbs = sum(len(ac.get('local_bodies', [])) for ac in all_mappings)
    
    print(f"\nTotal ACs with data: {total_acs}/140")
    print(f"Total local body mappings: {total_lbs}")
    
    # Export
    df = export_to_csv(all_mappings)
    print(f"\nExported to data/ac_mapping_consolidated.csv")
    print(f"Rows: {len(df)}")
    
    # Save JSON
    with open('data/ac_mapping_consolidated.json', 'w', encoding='utf-8') as f:
        json.dump(all_mappings, f, indent=2, ensure_ascii=False)
    print(f"Exported to data/ac_mapping_consolidated.json")
    
    # Show coverage by district
    print("\n" + "="*70)
    print("Coverage by District")
    print("="*70)
    
    coverage = df.groupby('district').agg({
        'ac_number': 'nunique',
        'lb_name': 'count'
    }).rename(columns={'ac_number': 'ACs', 'lb_name': 'Local Bodies'})
    print(coverage)
    
    # Show missing ACs
    has_data = {ac['ac_number'] for ac in all_mappings}
    missing = [i for i in range(1, 141) if i not in has_data]
    
    print(f"\n" + "="*70)
    print(f"Missing ACs ({len(missing)}):")
    print("="*70)
    for ac_num in missing:
        print(f"  - AC {ac_num}")


if __name__ == "__main__":
    main()
