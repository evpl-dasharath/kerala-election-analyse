# Task: Extract Local Body Mappings from Wikipedia Text

For each Assembly Constituency below, extract the local self-governed segments (panchayats, municipalities, corporations) from the raw Wikipedia text.

## Output Format
Return a JSON array with this structure for each AC:
```json
{
  "ac_number": 10,
  "ac_name": "Azhikode",
  "local_bodies": [
    {"name": "Kannur Municipal Corporation", "type": "Municipal Corporation", "wards": "1-13, 54-55"},
    {"name": "Azhikode", "type": "Grama panchayat", "wards": "all"},
    ...
  ]
}
```

## Important Notes:
1. For split municipal corporations/municipalities, include the specific ward numbers
2. "wards": "all" means the entire local body is in this AC
3. Look for sections like "Local self-governed segments", "Composition", or similar
4. Include the taluk if mentioned

---


## AC 55: Malampuzha (Palakkad)
URL: https://en.wikipedia.org/wiki/Malampuzha_(State_Assembly_constituency)

### Raw Text:
Coordinates: 10°53′N 76°41′E﻿ / ﻿10.88°N 76.68°E﻿ / 10.88; 76.68

---

## AC 60: Alathur (Palakkad)
URL: https://en.wikipedia.org/wiki/Alathur_(State_Assembly_constituency)

### Raw Text:
Coordinates: 10°39′N 76°33′E﻿ / ﻿10.65°N 76.55°E﻿ / 10.65; 76.55

---

## AC 65: Wadakkanchery (Thrissur)
URL: https://en.wikipedia.org/wiki/Wadakkanchery_(State_Assembly_constituency)

### Raw Text:
Coordinates: 10°40′N 76°15′E﻿ / ﻿10.66°N 76.25°E﻿ / 10.66; 76.25

---

## AC 66: Ollur (Thrissur)
URL: https://en.wikipedia.org/wiki/Ollur_(State_Assembly_constituency)

### Raw Text:
Coordinates: 10°29′N 76°14′E﻿ / ﻿10.49°N 76.24°E﻿ / 10.49; 76.24

---

## AC 67: Thrissur (Thrissur)
URL: https://en.wikipedia.org/wiki/Thrissur_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


ThrissurConstituency No. 67 for the Kerala Legislative AssemblyGovernment Engineering College, Thrissur, the second-oldest Government Engineering College in the state.Constituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictThrissurEstablished1957Total electors1,72,358 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  P. Balachandran PartyCPIAlliance  LDFElected year2021
Thrissur is one of the 140 state legislative assembly constituencies in Kerala. It is also one of the seven state legislative assembly constituencies included in Thrissur Lok Sabha constituency.[1] As of the 2021 Assembly elections, the current MLA is P. Balachandran of CPI. 


Local self-governed segments[edit]
Thrissur Assembly constituency is composed of the following 41 wards of the Thrissur Municipal Corporation:[2]



Ward no.

Name

Ward no.

Name

Ward no.

Name


1

Punkunnam

2

Kuttankulangara

3

Patturaikkal


4

Viyyoor

5

Peringavu

6

Ramavarmapuram


7

Kuttumukku

8

Villadam

9

Cherur


10

Mukkattukara

11

Gandhinagar

12

Chembukkavu


13

Kizhakkumpattukara

14

Paravattani

15

Ollukkara


16

Nettissery

19

Krishnapuram

20

Kalathodu


21

Nadathara

22

Chelakkottukara

23

Mission Quarters


27

Kuttanellur

33

Chiyyaram North

34

Kannamkulangara


35

Pallikulam

36

Thekkinkadu

37

Kottappuram


38

Poothole

39

Kokkala

40

Vadookkara


45

Karyattukara

46

Chettupuzha

47

Pullazhi


48

Olarikara

49

Elthuruth

50

Laloor


51

Aranattukara

52

Kanattukara

53

Ayyanthole


54

Civil Station

55

Puthurkkara





Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:
Key
  Independent   INC   BLD   NDP   CPI   CPI(M)



Election

Niyama
Sabha


Member

Party

Tenure


1957

1st

A. R. Menon

Ind.



1957 – 1960


1960

2nd

T. A. Dharmaja Iyer

INC



1960 – 1965


1967

3rd

K. Sekharan Nair

CPI(M)



1967 – 1970


1970

4th

Joseph Mundassery

Ind.



1970 - 1972


1972*

P. A. Antony

INC



1972 - 1977


1977

5th

K. J. George

BLD



1977 – 1980


1980

6th

M. K. Kannan

CPI(M)



1980 – 1982


1982

7th

Therambil Ramakrishnan

NDP



1982 – 1987


1987

8th

E. K. Menon

CPI(M)



1987 – 1991


1991

9th

Therambil Ramakrishnan

INC



1991 – 1996


1996

10th

1996 – 2001


2001

11th

2001 – 2006


2006

12th

2006 – 2011


2011

13th

2011 – 2016


2016

14th

V. S. Sunil Kumar

CPI



2016 – 2021


2021

15th

P. Balachandran

2021- Present


*by-election
Election results[edit]
2021[edit]

2021 Kerala Legislative Assembly election: Thrissur


Party

Candidate

Votes

%

±%




CPI

P. Balachandran 

44,263 

34.25 

7.94 




INC

Padmaja Venugopal

43,317

33.52

3.18




BJP

Suresh Gopi

40,457

31.30

11.84




NOTA

None of the above

712

0.56






Independent

Ajith Menon Ponnemkattil

252

0.19

−




IGP

Thris

---

## AC 75: Angamaly (Ernakulam)
URL: https://en.wikipedia.org/wiki/Angamaly_(State_Assembly_constituency)

### Raw Text:
Coordinates: 10°12′N 76°23′E﻿ / ﻿10.20°N 76.38°E﻿ / 10.20; 76.38

---

## AC 76: Aluva (Ernakulam)
URL: https://en.wikipedia.org/wiki/Aluva_(State_Assembly_constituency)

### Raw Text:
Coordinates: 10°06′N 76°20′E﻿ / ﻿10.10°N 76.34°E﻿ / 10.10; 76.34

---

## AC 80: Kochi (Ernakulam)
URL: https://en.wikipedia.org/wiki/Kochi_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


KochiConstituency No. 80 for the Kerala Legislative AssemblyMarine Drive, KochiConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictErnakulamEstablished2008Total electors1,71,380 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  K. J. Maxi PartyCPI(M)Alliance  LDFElected year2016
Kochi State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India.  It is also one of the seven state legislative assembly constituencies included in Ernakulam Lok Sabha constituency.[1] As of the 2016 assembly elections, the current MLA is Maxi of CPI(M). 


Local self-governed segments[edit]
Kochi Assembly constituency is composed of the following 20 wards of the Kochi Municipal Corporation (Fort Kochi zone and Mattancherry zone), and two Gram Panchayats in Kochi taluk:[2]


Wards of Kochi Municipal Corporation in Kochi Assembly constituency


Ward no.

Name

Ward no.

Name

Ward no.

Name


1

Fort Kochi

2

Kalvathy

3

Earavely


4

Karippalam

5

Mattancherry

6

Kochangadi


7

Cheralayi

8

Panayapilly

9

Chakkamadom


10

Karuvelippady

11

Thoppumpady

12

Tharebhagam


21

Pullardesam

22

Mundamveli

23

Manassery


24

Mulamkuzhi

25

Chullikkal

26

Nazareth


27

Fort Kochi Veli

28

Amaravathy





All of the above 20 wards are included in Kochi taluk.


Other Local Bodies in Kochi Assembly constituency


Sl no.

Name

Local Body Type

Taluk


1

Kumbalangi

Grama panchayat

Kochi


2

Chellanam

Grama panchayat

Kochi

Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented Kochi Assembly constituency during the period of various assemblies:[3]



Election

Niyama
Sabha


Name

Party

Tenure


2011

13th

Dominic Presentation



Indian National Congress

2011 – 2016


2016

14th

K. J. Maxi



Communist Party of India

2016 - 2021


2021

15th

Incumbent


Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 	1,81,842 registered voters in the constituency for the 2021 election.[4]


2021 Kerala Legislative Assembly election: Kochi


Party

Candidate

Votes

%

±%




CPI(M)

K. J. Maxi 

54,632 

42.45 

+3.75 




INC

Tony Chammany

40,553

31.51

−6.31




Twenty 20 Party

Shiny Antony

19,676

15.29

New




BJP

C. G. Rajagopal

10,991

8.54

−3.73




NOTA

None of the above

474

0.37

−


Margin of victory

14,079

10.94

+10.06


Turnout

1,28,703

70.78

−1.55




CPI(M) hold

Swing

+3.75




2016[edit]
There were 	1,71,356 registered voters in the constituency for the 2016 election.[5]


2016 Kerala Legislative Assembly election: Kochi


Party

Candidate

Votes

%

±%




CPI(M)

K. J. Maxi

47,967

38.70%

0.96




INC

Dominic Presentation

46,881

37.82%

15.57




BJP

Praveen Damodara Prabhu

15,212

---

## AC 81: Thrippunithura (Ernakulam)
URL: https://en.wikipedia.org/wiki/Thrippunithura_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


ThrippunithuraConstituency No. 81 for the Kerala Legislative AssemblyHill Palace, TripunithuraConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictErnakulamEstablished1965Total electors1,98,425 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  K. Babu Party INCAlliance  UDFElected year2021
Thrippunithura State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India.  It is also one of the seven state legislative assembly constituencies included in Ernakulam Lok Sabha constituency.[1] As of the 2021 Assembly elections, the current MLA is K. Babu of Indian National Congress. 


Local self-governed segments[edit]
Thrippunithura Assembly constituency is composed of the following eight wards of the Kochi Municipal Corporation (Palluruthy zone) in Kochi Taluk, and two Municipalities and two Gram Panchayats in Kanayannur Taluk:[2]


Wards of Kochi Municipal Corporation in Thrippunithura Assembly constituency


Ward no.

Name

Ward no.

Name

Ward no.

Name


13

Kadebhagam

14

Thazhuppu

15

Edakochi North


16

Edakochi South

17

Perumbadappu

18

Konam


19

Palluruthy-Kacheripady

20

Nambyapuram






All of the above eight wards are included in Kochi Taluk.

Other Local Bodies in Thrippunithura Assembly constituency


Sl no.

Name

Local Body Type

Taluk


1

Thrippunithura

Municipality

Kanayannur


2

Maradu

Municipality

Kanayannur


3

Kumbalam

Grama panchayat

Kanayannur


4

Udayamperoor

Grama panchayat

Kanayannur

Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:
Key
  Independent   INC   CPI(M)



Election

Niyama
Sabha


Member

Party

Tenure


1967

3rd

T. K. Ramakrishnan

CPI(M)



1967 – 1970


1970

4th

Paul P. Mani

INC



1970 – 1977


1977

5th

T. K. Ramakrishnan

CPI(M)



1977 – 1980


1980

6th

1980 – 1982


1982

7th

K. G. R. Kartha

NDP



1982 – 1987


1987

8th

V. Viswanatha Menon

CPI(M)



1987 – 1991


1991

9th

K. Babu

INC



1991 – 1996


1996

10th

1996 – 2001


2001

11th

2001 – 2006


2006

12th

2006 – 2011


2011

13th

2011 – 2016


2016

14th

M. Swaraj

CPI(M)



2016 - 2021


2021

15th

K. Babu

INC



Incumbent

Election results[edit]
2021[edit]
There were 2,11,581 registered voters in the constituency for the 2021 Kerala Assembly election.[3]


2021 Kerala Legislative Assembly election: Thripunithura


Party

Candidate

Votes

%

±%




INC

K. Babu 

66,875 

42.14 

4.50 




CPI(M)

M. Swaraj

64,883

41.51

0.98




BJP

K. S. Radhakrishnan

23,756

15.20

4.09




NOTA

None of the above

1,099

0.70

−




SS

Arun Babu

232

0.15

−




Independent

Rajesh Pairoad

201

0.13

−




SUCI(C)

C. B. Asokan

173

0.11

0.01




Independent

K. P. Ayappen

88

0.06

−


Margin of victory

1232

0.23

2.66


Turnout

1,56,307


---

## AC 82: Ernakulam (Ernakulam)
URL: https://en.wikipedia.org/wiki/Ernakulam_(State_assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


ErnakulamConstituency No. 82 for the Kerala Legislative AssemblyThe Jawaharlal Nehru Stadium Link Road at KaloorConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictErnakulamEstablished1957Total electors1,64,534 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  T. J. Vinod Party INCAlliance  UDFElected year2021
Ernakulam State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India. It is also one of the seven state legislative assembly constituencies included in Ernakulam Lok Sabha constituency.[1] As of the 2021 assembly elections, the current MLA is T. J. Vinod of INC. 


Local self-governed segments[edit]
Ernakulam Assembly constituency is composed of the following 24 wards of the Kochi Municipal Corporation (Ernakulam zone and Vaduthala zone), and 1 Gram Panchayat in Kanayannur Taluk:[2]


Wards of Kochi Municipal Corporation in Ernakulam Assembly constituency


Ward no.

Name

Ward no.

Name

Ward no.

Name


29

Island North

30

Island South

31

Vaduthala West


32

Vaduthala East

33

Elamakkara North

34

Puthukkalavattam


36

Kunnumpuram

58

Konthuruthy

59

Thevara


60

Perumanur

61

Ravipuram

62

Ernakulam South


63

Gandhi Nagar

64

Kathrikadavu

65

Kaloor South


66

Ernakulam Central

67

Ernakulam North

68

Ayyappankavu


69

Thrikkanarvattom

70

Kaloor North

71

Elamakkara South


72

Pottakuzhy

73

Pachalam

74

Thattazham


Wards 29 and 30 are included in Kochi Taluk, while the remaining 22 wards in the constituency are parts of Kanayannur Taluk.


Other Local Bodies in Ernakulam Assembly constituency


Name

Local Body Type

Taluk


Cheranallur

Grama panchayat

Kanayannur

Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented Ernakulam Assembly constituency during the period of various assemblies:[3]
Key
  INC   LDF



Election

NiyamaSabha

Member

Party

Tenure


1957

1st

A. L. Jacob



INC

1957 – 1960


1960

2nd

1960 – 1965


1967

3rd

Alexander Parambithara

1967 – 1970


1970

4th

A. L. Jacob

1970 – 1977


1977

5th

1977 – 1980


1980

6th

1980 – 1982


1982

7th

1982 – 1987


1987

8th

M. K. Sanu



Independent (supported by LDF)

1987 – 1991


1991

9th

George Eden



INC

1991 – 1996


1996

10th

1996 – 1998


1998*

Sebastian Paul



Independent (supported by LDF)

1998 - 2001


2001

11th

K. V. Thomas



INC

2001 – 2006


2006

12th

2006 – 2009


2009*

Dominic Presentation

2009 - 2011


2011

13th

Hibi Eden

2011 – 2016


2016

14th

2016 - 2019


* 2019

T. J. Vinod

2019 - 2021


2021

15th

Incumbent

* by-election
Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 1,64,534 registered voters in Ernakulam Assembly constituency for the 2021 K

---
