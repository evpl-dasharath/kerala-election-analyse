# Helper script to map Kozhikode Corp wards 1-76 to ACs
# AC Definitions (from User):
# Elathur (AC 26): 1-5, 75. (Names: Elathur, Chettikulam, Eranjikkal, Puthur, Mokavur, Puthiyappa).
#   User List 2025:
#   1 Elathur -> Matches.
#   2 Chettikulam -> Matches.
#   3 Eranhikkal -> Matches.
#   4 Puthur -> Matches.
#   5 Mokavur -> Matches.
#   76 Puthiyappa -> User list has 76 Puthiyappa. Wiki/AC def says 75 Puthiyappa.
#   User list 75 is Puthiyangadi.
#   Wiki/AC def says 74 Puthiyangadi.
#   User list 74 is Edakkad.
#   Wiki/AC def says 73 Edakkad.
#   It seems wards shifted by +1 or +2 at the end? Or inserted?
#   AC Def for Elathur says "1-5, 75".
#   Based on names: 1-5 and 76 (Puthiyappa) should be Elathur.
#   What about 75 (Puthiyangadi)? AC Def Kozhikode North says "74 Puthiyangadi".
#   So 75 (Puthiyangadi) is likely Kozhikode North.

# Kozhikode North (AC 27): 6-21, 24-26, 62-74? (Wiki 6-21, 24-26, 62-74).
#   User List 2025 Names vs Wiki Numbers:
#   6-21: Kunduparamba... Chevayur. User list matches names 6-21 exactly.
#   24 Kudilthode, 25 Kottooli, 26 Parayanchery. User list matches 24-26 exactly.
#   62 Moonnalingal -> User 63 Moonnalingal. (Shift +1).
#   63 Thiruthiyad -> User 64 Thiruthiyad.
#   ...
#   74 Puthiyangadi -> User 75 Puthiyangadi.
#   Missing: Ward 62 in User List is "Mavoor Road". Wiki does not list Mavoor Road?
#   Wiki lists 62 Moonnalingal. User 62 Mavoor Road.
#   So Mavoor Road is inserted? Or renamed?
#   If 62 is Mavoor Road, and 63 is Moonnalingal (AC North has Moonnalingal).
#   So 63 is North.
#   AC North has 62-74 (Wiki).
#   User 62-75 seems to correspond to this block.
#   Let's check Ward 62 Mavoor Road. Mavoor Road usually North.
#   So likely 62-75 are North. (75 Puthiyangadi is North in wiki).
#   My previous Elathur had 75. But User 75 is Puthiyangadi (North).
#   User 76 is Puthiyappa (Elathur).
#   So Elathur: 1-5, 76.
#   North: 6-21, 24-26, 62-75.

# Kozhikode South (AC 28): 22-23, 27-39, 54-61.
#   User List 2025:
#   22 Kovoor -> Matches.
#   23 Nellikode -> Matches.
#   27 Puthiyara -> Matches.
#   ...
#   39 Meenchanda -> User 39 Meenchantha. Matches.
#   54 Kappakkal -> User 54 Mathottam.
#   Wait. Wiki 54 Kappakkal. User 54 Mathottam.
#   Wiki 53 Mathottam (Beypore AC). User 54 Mathottam.
#   So Mathottam moved from Beypore to South AC?
#   Or Ward numbers shifted?
#   User 53 Arakkinar (Wiki 52 Arakkinar - Beypore).
#   User 52 Nadivattam East (Wiki 51 Punjappadam? No Nadivattam East in Wiki).
#   User 51 Naduvattam (Wiki 50 Naduvattam - Beypore).
#   User 50 Marad (Wiki 49 Marad - Beypore).
#   User 49 Beypur (Wiki 48 Beypore - Beypore).
#   User 48 Beypur Port (Wiki 47 Beypore Port - Beypore).
#   User 47 Cheruvannur West (Wiki 46 - Beypore).
#   User 46 Cheruvannur East (Wiki 45 - Beypore).
#   User 45 Kundayithode (Wiki 44 - Beypore).
#   User 44 Kolathara (Wiki 43 - Beypore).
#   User 43 Nallalam (Wiki 42 - Beypore).
#   User 42 Areekkad (Wiki 41 - Beypore).
#   User 41 Areekkad North (Wiki 40 - Beypore).
#   So Beypore AC (29) starts at 40 (Wiki) / 41 (User)?
#   User 40 Thiruvannur. Wiki 39 Thiruvannur (South AC).
#   So Ward 40 Thiruvannur is South AC.
#   Wiki South AC: 39 Thiruvannur.
#   So User 40 is South.
#   User Beypore AC likely 41-53? Or 41-54?
#   User 54 Mathottam. Wiki 53 Mathottam (Beypore).
#   User 55 Payyanakkal. Wiki 55 Payyanakkal (South AC).
#   User 56 Nadinagar. Wiki 56 Chakkumkadavu (South AC).
#   User 57 Chakkumkadavu. (Shifted).
#   User 58 Mukhadar. Wiki 57 Mukhador (South AC).
#   User 59 Kuttichira. Wiki 58 Kuttichira (South AC).
#   User 60 Chalappuram. Wiki 59 Chalappuram (South AC).
#   User 61 Palayam. Wiki 60 Palayam (South AC).
#   Wiki 61 Valiyangadi (South AC). Missing in User List?
#   Wait, User 62 is Mavoor Road.
#   Is Valiyangadi merged or renamed? Or maybe 61 Palayam covers it?
#   Or maybe 60 Chalappuram covers it?
#   Actually User list has 61 Palayam.
#   Let's look at Beypore definition provided by user (at top of request):
#   "40 Areekad North, 41 Areekad... 53 Mathottam".
#   Wait, user provided AC definitions at TOP of request:
#   "Beypore Assembly constituency... 40 Areekad North... 53 Mathottam".
#   User List NUMBERS match names:
#   40 Thiruvannur (South AC in Wiki).
#   But AC definition says 40 Areekad North.
#   User List says 41 Areekad North.
#   User List says 40 Thiruvannur.
#   So AC definition numbers (40-53) DO NOT MATCH User List numbers (41-54?).
#   Let's match by NAME.

#   **Beypore AC Names**: Areekad North, Areekad, Nallalam, Kolathara, Kundayithodu, Cheruvannur East, Cheruvannur West, Beypore Port, Beypore, Marad, Naduvattam, Punjappadam, Arakkinar, Mathottam.
#   User List:
#   41 Areekkad North
#   42 Areekkad
#   43 Nallalam
#   ...
#   54 Mathottam.
#   So Beypore AC is **41-54**.

#   **Kozhikode South AC Names**: Kovoor, Nellikode, Puthiyara, Kuthiravattom, Pottammal, Kommery, Kuttiyilthazham, Pokkunnu, Kinassery, Mankavu, Azhchavattom, Kallayi, Panniyankara, Meenchanda, Thiruvannur, Kappakkal, Payyanakkal, Chakkumkadavu, Mukhador, Kuttichira, Chalappuram, Palayam, Valiyangadi.
#   User List:
#   22 Kovoor ... 39 Meenchantha (22-39). Matches.
#   40 Thiruvannur. Matches.
#   54 Mathottam (Beypore).
#   55 Payyanakkal. Matches.
#   56 Nadinagar. (Is this Kappakkal? Or Valiyangadi?). Wiki had Kappakkal at 54. User list has Nadinagar at 56.
#   57 Chakkumkadavu. Matches.
#   58 Mukhadar. Matches.
#   59 Kuttichira. Matches.
#   60 Chalappuram. Matches.
#   61 Palayam. Matches.
#   User 62 is Mavoor Road (North?).
#   So South is 22-23, 27-40, 55-61?
#   What about Kappakkal? And Valiyangadi?
#   User list missing "Kappakkal" and "Valiyangadi".
#   User list has "Nadinagar" (56). Maybe Nadinagar is Kappakkal?
#   User list 40 is Thiruvannur.
#   So South is 22-23, 27-40, 55-61.

#   **Kozhikode North Names**: Kunduparamba... Chevayur (6-21). Kudilthode... Parayanchery (24-26). Moonnalingal... Puthiyangadi (62-74 Wiki).
#   User List:
#   6-21 (North).
#   24-26 (North).
#   62 Mavoor Road. (New).
#   63 Moonnalingal...
#   75 Puthiyangadi.
#   So North is 6-21, 24-26, 62-75.

#   **Elathur Names**: Elathur... Mokavur, Puthiyappa.
#   User List:
#   1-5.
#   76 Puthiyappa.
#   So Elathur is 1-5, 76.

# Summary of Mapping:
# Elathur (26): 1-5, 76.
# North (27): 6-21, 24-26, 62-75.
# South (28): 22-23, 27-40, 55-61. (Wait, 27 overlaps with North? No, North is 24-26 gaps. South starts 27?
#   North: 24, 25, 26. (Kudilthode, Kottooli, Parayanchery).
#   South: 27 Puthiyara.
#   So 27 is South.
#   22-23 South.
#   24-26 North.
#   27-40 South.
#   55-61 South.
# Beypore (29): 41-54.

# Let's verify overlaps.
# 1-5 (Elathur)
# 6-21 (North)
# 22-23 (South)
# 24-26 (North)
# 27-40 (South)
# 41-54 (Beypore)
# 55-61 (South)
# 62-75 (North)
# 76 (Elathur)
# All wards covered! 1-76.

