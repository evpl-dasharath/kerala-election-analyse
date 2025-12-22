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


## AC 10: Azhikode (Kannur)
URL: https://en.wikipedia.org/wiki/Azhikode_(State_Assembly_constituency)

### Raw Text:
Coordinates: 11°55′N 75°20′E﻿ / ﻿11.92°N 75.33°E﻿ / 11.92; 75.33

---

## AC 11: Kannur (Kannur)
URL: https://en.wikipedia.org/wiki/Kannur_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


KannurConstituency No. 11 for the Kerala Legislative AssemblySouth Bazar, the central commercial area of Kannur city.Constituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKannurEstablished1965Total electors1,73,961 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  Kadannappalli Ramachandran PartyCong(S)Alliance  LDFElected year2021Preceded byA. P. Abdullakutty
Kannur Legislative Assembly Constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India. It is also one of the seven state legislative assembly constituencies included in Kannur Lok Sabha constituency.[1] As of the 2021 Assembly elections, the current MLA is Kadannappalli Ramachandran of Cong(S). 


History[edit]
For the first election conducted to the Kerala Legislative Assembly in 1957, Kannur city had two Assembly constituencies - Cannanore-I and Cannanore-II. Following the 1965 delimitation, Cannanore-I Assembly constituency was renamed to Kannur while Cannanore-II was replaced by the newly formed Edakkad Assembly constituency.
In the 2008 delimitation of constituencies, a major portion of the erstwhile Kannur Assembly constituency was replaced by Azhikode Assembly constituency. Edakkad Assembly constituency became defunct in 2011. A major portion of the erstwhile Edakkad Assembly constituency is now a part of Kannur Assembly constituency. Currently, the Kannur Municipal Corporation has two assembly constituencies: Kannur and Azhikode.

Local self-governed segments[edit]
Kannur Assembly constituency is composed of the following local self-governed segments:[2]



Sl no.

Name

Local Body Type

Taluk


1

Kannur (40 wards out of the 55 wards)Wards
List
Wards14 - 53


Municipal corporation

Kannur


2

Munderi

Grama panchayat

Kannur

Members of Legislative Assembly[edit]
The following list contains all members of the Kerala Legislative Assembly who have represented the constituency:

As Cannanore-I[edit]


Election

Niyama
Sabha


Name

Party

Tenure


1957

1st

Kannan Chaliyoth



Communist Party of India

1957 – 1960


1960

2nd

R. Sankar



Indian National Congress

1960 – 1965

As Kannur[edit]


Election

Niyama
Sabha


Name

Party

Tenure


1967

3rd

E. Ahamed



Indian Union Muslim League

1967 – 1970


1970

4th

N. K. Kumaram



Independent

1970 – 1977


1977

5th

P. Bhaskaran



Bharatiya Lok Dal

1977 – 1980


1980

6th



Janata Party

1980 – 1982


1982

7th



Independent

1982 – 1987


1987

8th



Indian National Congress

1987 – 1991


1991

9th

N. Ramakrishnan

1991 – 1996


1996

10th

K. Sudhakaran

1996 – 2001


2001

11th

K. Sudhakaran

2001 – 2006


2006

12th

K. Sudhakaran

2006 – 2009


2009*

12th

A. P. Abdullakutty

2009 – 2011


2011

13th

2011 – 2016


2016

14th

Kadannappalli Ramachandran



Congress

2016 - 2021


2021

15th

Incumbent

*by-election

Election results[edit]
2021[edit]
There w

---

## AC 13: Thalassery (Kannur)
URL: https://en.wikipedia.org/wiki/Thalassery_(State_Assembly_constituency)

### Raw Text:
Coordinates: 11°45′55.28″N 75°27′32.84″E﻿ / ﻿11.7653556°N 75.4591222°E﻿ / 11.7653556; 75.4591222

---

## AC 16: Peravoor (Kannur)
URL: https://en.wikipedia.org/wiki/Peravoor_(State_Assembly_constituency)

### Raw Text:
Coordinates: 11°54′N 75°44′E﻿ / ﻿11.90°N 75.74°E﻿ / 11.90; 75.74

---

## AC 25: Balussery (Kozhikode)
URL: https://en.wikipedia.org/wiki/Balussery_(State_Assembly_constituency)

### Raw Text:
Coordinates: 11°26′N 75°49′E﻿ / ﻿11.44°N 75.82°E﻿ / 11.44; 75.82

---

## AC 26: Elathur (Kozhikode)
URL: https://en.wikipedia.org/wiki/Elathur_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


ElathurConstituency No. 26 for the Kerala Legislative AssemblyKorappuzha Bridge name board in Elathur Assembly constituencyConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKozhikodeEstablished2008Total electors2,03,267 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  A. K. Saseendran PartyNCP(SP)Alliance  LDFElected year2021
Elathur State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India. It is also one of the seven state legislative assembly constituencies included in Kozhikode Lok Sabha constituency.[1] As of the 2021 Assembly election, the current MLA is A. K. Saseendran of Nationalist Congress Party (Sharadchandra Pawar). 


Local self-governed segments[edit]
Elathur Assembly constituency is composed of the following six wards of the Kozhikode Municipal Corporation (Elathur) in Kozhikode Taluk, and 6 Gram Panchayats in the same Taluk:[2]


Wards of Kozhikode Municipal Corporation in Elathur Constituency


Ward no.

Name

Ward no.

Name

Ward no.

Name


1

Elathur

2

Chettikulam

3

Eranjikkal


4

Puthur

5

Mokavur

75

Puthiyappa



Other Local Bodies in Elathur Constituency


Name

Local Body Type

Taluk


Chelannur

Grama panchayat

Kozhikode


Kakkodi

Grama panchayat

Kozhikode


Kakkur

Grama panchayat

Kozhikode


Kuruvattur

Grama panchayat

Kozhikode


Nanmanda

Grama panchayat

Kozhikode


Thalakkulathur

Grama panchayat

Kozhikode

Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:
Key
  NCP-SP



Election

Niyama
Sabha


Member

Party

Tenure


2011

13th

A. K. Saseendran



NCP-SP

2011 – 2016


2016

14th

2016 - 2021


2021

15th

Incumbent

Election results[edit]
2021[edit]
There were 2,03,267 registered voters in the constituency for the 2021 election.[3]


2021 Kerala Legislative Assembly election: Elathur


Party

Candidate

Votes

%

±%




NCP-SP

A. K. Saseendran 

83,639 

50.89 

2.24 




DCK

Sulfikar Mayoori

45,137

27.46

−




BJP

T. P. Jayachandran Master

32,010

19.48

0.96




WPOI

Tahir Mokandi

2,000

0.73

−




NOTA

None of the above

986

0.48

−




Independent

P. K. Radhakrishnan

580

0.35

−


Margin of victory

38,502

23.43

4.93


Turnout

1,64,350

80.85

2.43




NCP-SP hold

Swing

2.24




2016[edit]
There were 1,88,528 registered voters in the constituency for the 2016 election.[4]


2016 Kerala Legislative Assembly election: Elathur


Party

Candidate

Votes

%

±%




NCP

A. K. Saseendran

76,387

48.65

1.49




JD(U)

Kishen Chand

47,450

30.15

−




BJP

Rajan Nair

29,070

18.52

9.63




Independent

Krishnan

1,724

1.10

−




BSP

Raghu

1,142

0.73






NOTA

None of the above

986

0.63

−




Independent

Useffali P. M.

367

0.23

−


Margin of victory

29,057

18.50

7.56


Turnout

1,57,006

---

## AC 27: Kozhikode North (Kozhikode)
URL: https://en.wikipedia.org/wiki/Kozhikode_North_(State_Assembly_constituency)

### Raw Text:
Kerala state legislative assembly constituency in southern India


Kozhikode NorthConstituency No. 27 for the Kerala Legislative AssemblyGovernment Medical College, Kozhikode is located in Kozhikode North Assembly constituencyConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKozhikodeEstablished2008Total electors1,80,909 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  Thottathil Ravindran PartyCPI(M)Alliance  LDFElected year2021
Kozhikode North State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India.  It is also one of the seven state legislative assembly constituencies included in Kozhikode Lok Sabha constituency. It is a Thiyyar dominated constituency. Electoral history indicates that the constituency has predominantly elected Thiyyar candidates, reflecting its Thiyyar majority demographic, with political parties often fielding candidates from the community in consideration of electoral dynamics.[1][2] As of the 2021 Assembly elections, the current MLA is Thottathil Ravindran of CPI(M).
Kozhikode North Assembly constituency was established by the 2008 delimitation. Before, it was known as Calicut-I from 1957 to 2008. 


Local self-governed segments[edit]
Kozhikode North Assembly constituency is composed of the following wards of the Kozhikode Municipal Corporation:[3]



Ward no.

Name

Ward no.

Name


6

Kunduparamba

7

Karuvissery


8

Malaparamba

9

Thadambattuthazham


10

Vengery

11

Maalikadavu


12

Paropady

13

Civil Station


14

Chevarambalam

15

Vellimadukunnu(Silver Hills)


16

Moozhikkal

17

Chelavoor


18

Mayanad

19

Medical College South


20

Medical College

21

Chevayur


24

Kudilthode

25

Kottooli


26

Parayanchery

62

Moonnalingal


63

Thiruthiyad

64

Eranhipalam


65

Nadakkavu

66

Vellayil


67

Thoppayil

68

Chakkorathkulam


69

Karaparamba

70

East Hill


71

Athanikkal

72

West Hill


73

Edakkad

74

Puthiyangadi

Members of the Legislative Assembly[edit]
Calicut-I[edit]


Election

NiyamaSabha

Member

Party

Tenure


1957

1st

O. T. Sharada Krishnan



Indian National Congress

1957 – 1960


1960

2nd

1960 – 1965


1967

3rd

P. C. R. Nair



Communist Party of India

1967 – 1970


1970

4th

P. V. Sankaranarayanan



Indian National Congress

1970 – 1977


1977

5th

K. Chandrasekhara Kurup



Communist Party of India

1977 – 1980


1980

6th

1980 – 1982


1982

7th

1982 – 1987


1987

8th

M. Dasan

1987 – 1991


1991

9th

A. Sujanapal



Indian National Congress

1991 – 1996


1996

10th

M. Dasan



Communist Party of India

1996 – 2001


2001

11th

A. Sujanapal



Indian National Congress

2001 – 2006


2006

12th

A. Pradeepkumar



Communist Party of India

2006 – 2011

Kozhikode North[edit]


Election

NiyamaSabha

Member

Party

Tenure


2011

13th

A. Pradeepkumar



Communist Party of India

2011 – 2016


2016

14th

2016 – 2021


2021

15th

Thottathil Ravi

---

## AC 28: Kozhikode South (Kozhikode)
URL: https://en.wikipedia.org/wiki/Kozhikode_South_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


Kozhikode SouthConstituency No. 28 for the Kerala Legislative AssemblyKozhikode BeachConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKozhikodeEstablished2008Total electors1,57,275 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  Ahamed Devarkovil PartyINLAlliance  LDFElected year2021
Kozhikode South State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India.  It is also one of the seven state legislative assembly constituencies included in Kozhikode Lok Sabha constituency.[1] As of the 2021 Assembly elections, the current MLA is Ahamed Devarkovil of INL.
Kozhikode South constituency was established by the 2008 delimitation. Before, it was known as Calicut-II from 1957 to 2008. 


Local self-governed segments[edit]
Kozhikode South Assembly constituency is composed of the following wards of the Kozhikode Municipal Corporation:[2]



Ward no.

Name

Ward no.

Name


22

Kovoor

23

Nellikode


27

Puthiyara

28

Kuthiravattom


29

Pottammal

30

Kommery


31

Kuttiyilthazham

32

Pokkunnu


33

Kinassery

34

Mankavu


35

Azhchavattom

36

Kallayi


37

Panniyankara

38

Meenchanda


39

Thiruvannur

54

Kappakkal


55

Payyanakkal

56

Chakkumkadavu


57

Mukhador

58

Kuttichira


59

Chalappuram

60

Palayam


61

Valiyangadi

-

-

Members of the Legislative Assembly[edit]
Calicut-II[edit]


Election

NiyamaSabha

Member

Party

Tenure


1957

1st

P. Kumaran



Indian National Congress

1957 – 1960


1960

2nd

1960 – 1965


1967

3rd

P. M. Aboobacker



Indian Union Muslim League

1967 – 1970


1970

4th

Kalpally Madhava Menon



Indian National Congress

1970 – 1977


1977

5th

P. M. Aboobacker



Muslim League

1977 – 1980


1980

6th

1980 – 1982


1982

7th

1982 – 1987


1987

8th

C. P. Kunhu



Communist Party of India

1987 – 1991


1991

9th

M. K. Muneer



Indian Union Muslim League

1991 – 1996


1996

10th

Elamaram Kareem



Communist Party of India

1996 – 2001


2001

11th

T. P. M. Zahir



Indian Union Muslim League

2001 – 2006


2006

12th

P. M. A. Salam



Indian National League

2006 – 2011

Kozhikode South[edit]


Election

NiyamaSabha

Member

Party

Tenure


2011

13th

M. K. Muneer



Indian Union Muslim League

2011 – 2016


2016

14th

2016-2021


2021

15th

Ahamed Devarkovil



Indian National League

Incumbent



Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 1,57,275 registered voters in the constituency for the 2021 election.[3]


2021 Kerala Legislative Assembly election: Kozhikode South


Party

Candidate

Votes

%

±%




INL

Ahamed Devarkovil 

52,557 

44.15% 

6.49 




IUML

Noorbeena Rasheed

40,098

33.68%

9.45




BJP

Navya Haridas

24,873

20.89%

4.33




NOTA

None of the above

603

0.51%

0.17




Independent


---

## AC 29: Beypore (Kozhikode)
URL: https://en.wikipedia.org/wiki/Beypore_(State_Assembly_constituency)

### Raw Text:
Coordinates: 11°10′N 75°48′E﻿ / ﻿11.17°N 75.80°E﻿ / 11.17; 75.80

---

## AC 36: Wandoor (Malappuram)
URL: https://en.wikipedia.org/wiki/Wandoor_(State_Assembly_constituency)

### Raw Text:
Coordinates: 11°12′N 76°14′E﻿ / ﻿11.20°N 76.23°E﻿ / 11.20; 76.23

---
