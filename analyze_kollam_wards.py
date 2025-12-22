# Helper script to map wards 51-56 to ACs based on user input
# AC Definitions from User:
# 117 Chavara: Maruthadi, Sakthikulangara, Meenathuchery, Kavanad, Vallikeezhu, Alattukavu, Kannimel
# 124 Kollam: 19 wards (names listed)
# 125 Eravipuram: 24 wards (names listed)

# Ward List from User (51-56):
# 51 THANGASSERY
# 52 THIRUMULLAVARAM
# 53 MULANKADAKAM
# 54 ALATTUKAVU -> Matches Chavara list!
# 55 KANNIMEL WEST -> Matches Chavara list (Kannimel)?
# 56 KANNIMEL -> Matches Chavara list (Kannimel)!

# Analysis:
# Chavara (117) contains: Alattukavu, Kannimel. Wards 54, 56 are definitely Chavara. Ward 55 (Kannimel West) likely Chavara too.
# Kollam (124) contains: "Kureepuzha West... Port Kollam". Thangassery (51)? Thirumullavaram (52)? Mulankadakam (53)?
# Let's check Kollam AC list for 51-53 names.
# Kollam list: Kureepuzha West, Kureepuzha, Neeravil, Anchalumoodu, Kadavoor, Mathilil, Thevally, Vadakkumbhagam, Uliyakovil East, Kadappakada, Koickal, Kallumthazham, Mundakkal, Pattathanam, Cantonment, Udayamarthandapuram, Thamarakkulam, Pallithottam, Port Kollam.
# Thangassery, Thirumullavaram, Mulankadakam are NOT in Kollam AC list above.

# Eravipuram (125) list: Asramam... Thekkevila.
# let's check strict matches.

ac_117_names = ["Maruthadi", "Sakthikulangara", "Meenathuchery", "Kavanad", "Vallikeezhu", "Alattukavu", "Kannimel"]
ac_124_names = ["Kureepuzha West", "Kureepuzha", "Neeravil", "Anchalumoodu", "Kadavoor", "Mathilil", "Thevally", "Vadakkumbhagam", "Uliyakovil East", "Kadappakada", "Koickal", "Kallumthazham", "Mundakkal", "Pattathanam", "Cantonment", "Udayamarthandapuram", "Thamarakkulam", "Pallithottam", "Port Kollam"]
ac_125_names = ["Asramam", "Uliyakovil", "Mangadu", "Arunoottimangalam", "Chathinamkulam", "Karicode", "College Division", "Palkulangara", "Ammannada", "Vadakkevila", "Pallimukku", "Ayathil", "Kilikollur", "Punthalathazham", "Palathara", "Manakkadu", "Kollurvila", "Kayyalakkal", "Valathungal", "Akkolil", "Thekkumbhagam", "Eravipuram", "Bharanikkavu", "Thekkevila"]

wards_51_56 = {
    51: "THANGASSERY",
    52: "THIRUMULLAVARAM",
    53: "MULANKADAKAM",
    54: "ALATTUKAVU",
    55: "KANNIMEL WEST",
    56: "KANNIMEL"
}

# 54 (Alattukavu) -> Chavara (117)
# 56 (Kannimel) -> Chavara (117)
# 55 (Kannimel West) -> Likely Chavara (117)
# 51, 52, 53?
# Thangassery is usually part of Kollam AC (historical).
# Thirumullavaram is near Thangassery.
# Mulankadakam.
# Wait, user said "Kollam Assembly constituency includes 19 wards...". 51, 52, 53 are NOT in that list of 19.
# The list of 19 covers specific names.
# Maybe 51-53 are in Chavara? Chavara list: Maruthadi, Sakthikulangara, Meenathuchery, Kavanad, Vallikeezhu, Alattukavu, Kannimel. Only 7 names.
# Wards 1-5 covered 5 of these?
# 1: Sakthikulangara Harbour (Sakthikulangara?)
# 2: Sakthikulangara
# 3: Meenathuchery
# 4: Kavanad
# 5: Vallikeezhu.
# So 1-5 matches 4 names from Chavara list using "Sakthikulangara" twice.
# Remaining Chavara names: Maruthadi, Alattukavu, Kannimel.
# Ward 54 is Alattukavu. Ward 56 is Kannimel.
# What about Maruthadi? Is it 51, 52, or 53? No.
# What about 51 Thangassery, 52 Thirumullavaram, 53 Mulankadakam?
# They must be in Kollam AC (124).
# Kollam AC list had 19 wards. The user listed 19 names.
# 6: Kureepuzha West
# 7: Kureepuzha
# 8: Neeravil
# 9: Anchalumoodu West (Anchalumoodu?)
# 10: Anchalumoodu East
# 11: Kadavoor
# 12: Mathilil
# 13: Thevally
# 14: Vadakkumbhagam (Listed in Kollam AC!) => Ward 14 is in Kollam AC?
# Wait, previous mapping said Ward 14 is in Eravipuram (125).
# User says: "Eravipuram... consists of ... Asramam (Ward 15?), Uliyakovil (16?), ...".
# Let's check Ward 14 name: VADAKKUMBHAGAM.
# User AC 124 (Kollam) list includes "Vadakkumbhagam".
# User AC 125 (Eravipuram) list starts with "Asramam". Ward 15 is ASRAMAM.
# So Ward 14 is definitely Kollam AC (124).
# My previous mapping had 124: 6-13, 16-19, 42-48.
# And 125: 14-15, 20-41.
# It seems Ward 14 should move to 124.

# Let's look at 51, 52, 53.
# Thangassery, Thirumullavaram, Mulankadakam.
# Are they in Kollam AC list?
# "Port Kollam" (Ward 48) is there.
# "Pallithottam" (Ward ?) is there.
# "Thamarakkulam" (Ward 47) is there.
# "Udayamarthandapuram" (Ward 46) is there.
# "Cantonment" (Ward 45) is there.
# "Pattathanam" (Ward 44) is there.
# "Mundakkal" (Ward 43) is there.
# "Kallumthazham" (Ward 20? No, 20 is Kallumthazham).
# Ward 20 is KALLUMTHAZHAM.
# User AC 124 list includes "Kallumthazham".
# My previous mapping 125 had 20-41. So Ward 20 should be in 124?
# Wait, Ward 20 is Kallumthazham. User detailed list says Ward 20 is Kallumthazham.
# User AC 124 list says "Kallumthazham" is in Kollam AC.
# User AC 125 list (Eravipuram) does NOT list Kallumthazham.
# So Ward 20 is Kollam AC (124).

# It seems I need to re-map Kollam Corp based on names provided.
# I will create a definitive mapping based on the provided list.

# Wards:
# 1-5: Chavara (Sacthikulangara etc) -> Matches 117.
# 6-13: Kollam AC names?
# 6: Kureepuzha West (Kollam AC has Kureepuzha West) -> 124.
# 7: Kureepuzha (Kollam AC has Kureepuzha) -> 124.
# ...
# 13: Thevally (Kollam AC has Thevally) -> 124.
# 14: Vadakkumbhagam (Kollam AC has Vadakkumbhagam) -> 124.
# 15: Asramam (Eravipuram has Asramam) -> 125.
# 16: Uliyakovil (Eravipuram has Uliyakovil) -> 125.
# Wait, my previous mapping had 16-19 in Kollam AC.
# Ward 16 Uliyakovil -> Eravipuram list has "Uliyakovil". Kollam AC list has "Uliyakovil East".
# Ward 17 Uliyakovil East. Matches Kollam AC "Uliyakovil East". So 17 is 124.
# Ward 18 Kadappakada. Kollam AC has "Kadappakada". So 18 is 124.
# Ward 19 Koyikkal (Koickal). Kollam AC has "Koickal". So 19 is 124.
# Ward 20 Kallumthazham. Kollam AC has "Kallumthazham". So 20 is 124.
# Ward 21 Mangadu. Eravipuram has "Mangadu". So 21 is 125.
# Ward 22 Arunnoottimangalam. Eravipuram has "Arunoottimangalam". So 22 is 125.
# Ward 23 Chathinamkulam. Eravipuram has "Chathinamkulam". So 23 is 125.
# ...
# Ward 40 Eravipuram. Eravipuram has "Eravipuram". So 40 is 125.
# Ward 41 Bharanikkavu. Eravipuram has "Bharanikkavu". So 41 is 125.
# Ward 42 Thekkevila. Eravipuram has "Thekkevila". So 42 is 125.
# Ward 43 Mundakkal. Kollam AC has "Mundakkal". So 43 is 124.
# Ward 44 Pattathanam. Kollam AC has "Pattathanam". So 44 is 124.
# ...
# Ward 48 Port. Kollam AC has "Port Kollam". So 48 is 124.
# Ward 49 Kaikulangara.
# Ward 50 Cutchery.
# Ward 51 Thangassery.
# Ward 52 Thirumullavaram.
# Ward 53 Mulankadakam.
# Ward 54 Alattukavu. Chavara has "Alattukavu". So 54 is 117.
# Ward 55 Kannimel West. Chavara has "Kannimel".
# Ward 56 Kannimel. Chavara has "Kannimel".
# What about 49-53?
# AC 117 list has "Maruthadi". Which ward is Maruthadi? Not in 1-56 names?
# Maybe "Kaikulangara" (49) or "Cutchery" (50) or "Thangassery" (51) etc.
# Wiki for Kollam AC says "Pallithottam" (Ward ?).
# Wiki for Chavara says "Maruthadi".
# Let's search for "Maruthadi ward number Kollam corporation". Usually Ward 4 or 5?
# Wait, Ward 4 is Kavanad. Ward 5 is Vallikeezhu.
# Let's verify 49-53.
# 49 Kaikulangara. 50 Cutchery. 51 Thangassery. 52 Thirumullavaram. 53 Mulankadakam.
# Kollam AC includes: "Thamarakkulam, Pallithottam and Port Kollam".
# Ward 47 is Thamarakkulam. Ward 48 is Port.
# Where is Pallithottam?
# Missing from ward names 1-56?
# Ah, maybe one of 49-53 IS Pallithottam?
# Actually, Kollam AC usually covers the coastal belt near port. Thangassery is there.
# Thirumullavaram is north of Thangassery.
# Mulankadakam is near Thirumullavaram.
# If 54 is Chavara, usually wards are contiguous.
# Chavara is North. Kollam is Central/South. Eravipuram is South/East.
# Wards 1-5 are North (Chavara).
# 54, 55, 56 are Alattukavu, Kannimel - likely North (Chavara).
# So 54-56 are Chavara (117).
# 42 is Thekkevila (Eravipuram).
# 43 Mundakkal (Kollam).
# 49-53: Kaikulangara, Cutchery, Thangassery, Thirumullavaram, Mulankadakam.
# These match "Kollam West" area. Cutchery is downtown.
# These seem to trigger Kollam AC (124).
# Let's assume 43-53 are Kollam AC (124).
# And 54-56 are Chavara (117).
# Checking 49-50: "Wards No.1 to 5 & 49, 50 of Kollam" -> User text says 49, 50 are CHAVARA (117).
# "117 CHAVARA LAC ... Wards No.1 to 5 & 49, 50 of Kollam".
# OK, so 49 (Kaikulangara) and 50 (Cutchery) are Chavara (117).
# What about 51, 52, 53?
# Thangassery, Thirumullavaram, Mulankadakam.
# If 49, 50 are Chavara, and 54, 55, 56 are Chavara (Alattukavu, Kannimel), then 51-53 sandwiched between them are likely Chavara too?
# Or maybe Kollam AC?
# If Kollam AC has 19 wards.
# 6-13 (8 wards).
# 14 (Vadakkumbhagam). (1 ward).
# 17-20 (Uliyakovil East, Kadappakada, Koickal, Kallumthazham). (4 wards).
# 43-48 (Mundakkal... Port). (6 wards).
# Total: 8+1+4+6 = 19 wards. MATCHES EXACTLY!
# So Kollam AC (124) is exactly: 6-14, 17-20, 43-48.
# Wait, is 14 inclusive? 6,7,8,9,10,11,12,13 = 8.
# 14 = 1.
# 17,18,19,20 = 4.
# 43,44,45,46,47,48 = 6.
# Total 19.
# This leaves:
# 1-5 (Chavara).
# 15, 16 (Eravipuram? Asramam, Uliyakovil). YES.
# 21-42 (Eravipuram). 21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42.
# Total 22 wards.
# Eravipuram has 24 wards?
# Missing 2 wards from 21-42 count? 22 wards.
# Plus 15, 16 = 24 wards. MATCHES EXACTLY!
# So Eravipuram (125) is: 15-16, 21-42.
# Chavara (117) is: 1-5, 49-56.
# Let's check Chavara count.
# 1-5 = 5 wards.
# 49-56 = 8 wards.
# Total 13 wards.
# User text said "seven wards...". But maybe that was old text?
# "I can only find 50 from the wiki... there are 56 in 2025".
# If 49, 50 are Chavara (explicitly stated).
# And 54, 56 are Chavara names (Alattukavu, Kannimel).
# Then 49-56 is the logical block for Chavara.

# SUMMARY:
# 117 Chavara: 1-5, 49-56.
# 124 Kollam: 6-14, 17-20, 43-48.
# 125 Eravipuram: 15-16, 21-42.

