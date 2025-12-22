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


## AC 83: Thrikkakara (Ernakulam)
URL: https://en.wikipedia.org/wiki/Thrikkakara_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


ThrikkakaraConstituency No. 83 for the Kerala Legislative AssemblyKochi Metro at Palarivattom in Thrikkakkara Assembly constituencyConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictErnakulamEstablished2008Total electors1,81,261 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  Uma Thomas Party INCAlliance  UDFElected year2022
Thrikkakara State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India. It is also one of the seven state legislative assembly constituencies included in Ernakulam Lok Sabha constituency.[1] After the 2022 by-election, Uma Thomas of INC became the MLA. 


Local self-governed segments[edit]
Thrikkakara Assembly constituency is composed of the following 22 wards of the Kochi Municipal Corporation (Edappally zone and Vyttila zone), and one municipality in Kanayannur Taluk:[2]

Map of Thrikkakara Assembly constituency

Wards of Kochi Municipal Corporation in Thrikkakara Assembly constituency


Ward no.

Name

Ward no.

Name

Ward no.

Name


35

Ponekkara

37

Edappally

38

Devankulangara


39

Karukapally

40

Mamangalam

41

Padivattom


42

Vennala

43

Palarivattom

44

Karanakkodam


45

Thammanam

46

Chakkaraparambu

47

Chalikkavattam


48

Ponnurunni East

49

Vyttila

50

Chambakkara


51

Poonithura

52

Vyttila Janata

53

Ponnurunni


54

Elamkulam

55

Giri Nagar

56

Panampilly Nagar


57

Kadavanthra











All of the above 22 wards are included in Kanayannur Taluk.


Other Local Bodies in Thrikkakara Assembly constituency


Sl no.

Name

Local Body Type

Taluk


1

Thrikkakkara

Municipality

Kanayannur

Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:



Election

NiyamaSabha

Name

Party

Tenure


2011

13th

Benny Behanan



Indian National Congress

2011–2016


2016

14th

P. T. Thomas

2016–2021


2021

15th

2021–2021


2022^

Uma Thomas[3]

2022-Incumbent

^2022 by-election

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2022 by-election[edit]

Kerala Assembly by election, 2022: Thrikkakara


Party

Candidate

Votes

%

±%




INC

Uma Thomas 

72,770 

53.76 

9.94 




CPI(M)

Jo Joseph

47,754

35.28

1.27




BJP

A. N. Radhakrishnan

12,957

9.57

6.13




NOTA

None of the Above

1,111

0.82




Majority

25,016

18.48




Turnout

135,349

68.75






INC hold

Swing






2016[edit]
There were 1,81,261 registered voters in the constituency for the 2016 Kerala Assembly election.[4]


2016 Kerala Legislative Assembly election: Thrikkakara


Party

Candidate

Votes

%

±%




INC

P. T. Thomas

61,268

45.42

10.46




CPI(M)

Sebastian Paul

49,455

36.55

0.32




BJP

S. Saji

21,247

15.70

10.66




NOTA

None of the above

1,275

0.94

−



---

## AC 93: Pala (Kottayam)
URL: https://en.wikipedia.org/wiki/Pala_(State_Assembly_constituency)

### Raw Text:
Coordinates: 9°42′58.72″N 76°36′35.60″E﻿ / ﻿9.7163111°N 76.6098889°E﻿ / 9.7163111; 76.6098889

---

## AC 102: Aroor (Alappuzha)
URL: https://en.wikipedia.org/wiki/Aroor_(State_Assembly_constituency)

### Raw Text:
Coordinates: 9°52′N 76°19′E﻿ / ﻿9.87°N 76.31°E﻿ / 9.87; 76.31

---

## AC 104: Alappuzha (Alappuzha)
URL: https://en.wikipedia.org/wiki/Alappuzha_(State_Assembly_constituency)

### Raw Text:
Coordinates: 9°31′N 76°20′E﻿ / ﻿9.51°N 76.34°E﻿ / 9.51; 76.34

---

## AC 105: Ambalappuzha (Alappuzha)
URL: https://en.wikipedia.org/wiki/Ambalappuzha_(State_Assembly_constituency)

### Raw Text:
Coordinates: 9°23′N 76°22′E﻿ / ﻿9.38°N 76.36°E﻿ / 9.38; 76.36

---

## AC 113: Aranmula (Pathanamthitta)
URL: https://en.wikipedia.org/wiki/Aranmula_(State_Assembly_constituency)

### Raw Text:
Coordinates: 9°20′N 76°41′E﻿ / ﻿9.33°N 76.69°E﻿ / 9.33; 76.69

---

## AC 115: Adoor (Pathanamthitta)
URL: https://en.wikipedia.org/wiki/Adoor_(State_Assembly_constituency)

### Raw Text:
Coordinates: 9°10′N 76°44′E﻿ / ﻿9.16°N 76.73°E﻿ / 9.16; 76.73

---

## AC 116: Karunagapally (Kollam)
URL: https://en.wikipedia.org/wiki/Karunagappally_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


KarunagappallyConstituency No. 116 for the Kerala Legislative AssemblyKarunagappally town in Karunagappally Assembly constituencyConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamLok Sabha constituencyAlappuzhaEstablished1957Total electors2,13,993 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  C. R. Mahesh Party INCAlliance  UDFElected year2021
Karunagappally State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala in southern India. It is also one of the seven state legislative assembly constituencies included in Alappuzha Lok Sabha constituency.[1] As of the 2021 assembly elections, the current MLA is C. R. Mahesh of Indian National Congress. 


Structure[edit]
Karunagappally Assembly constituency was formed in 1951. As per the recent changes on Assembly constituency delimitations, the Assembly constituency consists of Karunagappally municipality and six panchayaths from Karunagappally taluk including Alappad, Clappana, Kulasekharapuram, Oachira, Thazhava and Thodiyoor.[2]

Major institutions in the constituency[edit]
Municipality: 1 (Karunagappally)
Panchayaths: 6 (Alappad, Clappana, Kulasekharapuram, Oachira, Thazhava and Thodiyoor)
Railway stations: 2 (Karunagappalli, Oachira)
Government hospitals: 4 (Chest Disease Hospital (TB) in Karunagappally, Govt. Taluk Hospital in Karunagappally, Community Health Center in Mynagapally, Community Health Center in Oachira)
Members of the Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:



Election

Niyama
Sabha


Name

Party

Tenure


1957

1st

P. Kunjukrishnan



Indian National Congress

1957 – 1960


1960

2nd

Baby John



Independent

1960 – 1965


1967

3rd

1967 – 1970


1970

4th



Revolutionary Socialist Party

1970 – 1977


1977

5th

B. M. Sheriff



Communist Party of India

1977 – 1980


1980

6th

1980 – 1982


1982

7th

T. V. Vijayarajan



Independent

1982 – 1987


1987

8th

P. S. Sreenivasan



Communist Party of India

1987 – 1991


1991

9th

1991 – 1996


1996

10th

E. Chandrasekharan Nair

1996 – 2001


2001

11th

A. N. Rajan Babu



Janathipathiya Samrakshana Samithy

2001 – 2006


2006

12th

C. Divakaran



Communist Party of India

2006 – 2011


2011

13th

2011 – 2016


2016

14th

R. Ramachandran



Communist Party of India

2016 - 2021


2021

15th

C. R. Mahesh



Indian National Congress

Incumbent

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 2,13,993 registered voters in the constituency for the 2021 Kerala Assembly election.


2021 Kerala Legislative Assembly election: Karunagappally


Party

Candidate

Votes

%

±%




INC

C. R. Mahesh 

94,225 

54.38 

12.41 




CPI

R. Ramachandran

65,017

37.52

5.54

---

## AC 117: Chavara (Kollam)
URL: https://en.wikipedia.org/wiki/Chavara_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


ChavaraConstituency No. 117 for the Kerala Legislative AssemblyThe coast at Chavara as seen from Kovilthottam LighthouseConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1977Total electors1,75,280 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  Sujith Vijayan Pillai 
Chavara State Assembly constituency is a legislative assembly constituency in Kollam district of Kerala, India. It is one of the eleven Assembly constituencies in Kollam district.[1]


Structure[edit]
As per the recent changes on Assembly constituency delimitations, Chavara Assembly constituency consists of the seven wards from Kollam Municipal Corporation (Maruthadi, Sakthikulangara, Meenathuchery, Kavanad, Vallikeezhu, Alattukavu, Kannimel) and five neighbouring panchayaths including Chavara, Neendakara, Panmana, Chavara Thekkumbhagom and Thevalakkara.[2][3]

Members of Legislative Assembly[edit]
Travancore-Cochin[edit]


Year

Winner

Party

Vote Margin


1951

N. Sreekantan Nair



Revolutionary Socialist Party

8,181[4]


1954

Baby John

2,175[5]

Kerala[edit]
The following list contains all members of Kerala legislative Assembly who have represented the constituency:



Election

Niyama Sabha

Member

Party

Tenure


1977

5th

Baby John



Revolutionary Socialist Party

1977 – 1980


1980

6th

1980 – 1982


1982

7th

1982 – 1987


1987

8th

1987 – 1991


1991

9th

1991 – 1996


1996

10th

1996 – 2001


2001

11th

Shibu Baby John



Revolutionary Socialist Party

2001 – 2006


2006

12th

N. K. Premchandran



Revolutionary Socialist Party

2006 – 2011


2011

13th

Shibu Baby John

2011 – 2016


2016

14th

N. Vijayan Pillai



Communist Party of India

2016 – 2020[a]


2021

15th

Dr. Sujith Vijayanpillai



Left Democratic Front

Incumbent

KRSP(B) is a splinter group of RSP.
CMP(A) later merged with CPI(M).
Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2016[edit]
There were 1,75,916 registered voters in the constituency for the 2016 Kerala Assembly election.[6]


2016 Kerala Legislative Assembly election: Chavara


Party

Candidate

Votes

%

±%




Communist Marxist Party (Aravindakshan)

N. Vijayan Pillai 

64,666 

46.80 

 




RSP

Shibu Baby John

58,477

42.32

4.02




BJP

M. Sunil

10,276

7.44

5.85




PDP

Shahul Thengumthara

1,439

1.04

−




SDPI

Ansar Thevalakkara

1,106

0.80






NOTA

None of the above

667

0.48






Independent

Shibu

427

0.31






BSP

Thevalakkara Manoj

403

0.29






Independent

Abu Muhammed

228

0.16






Independent

Anillumar Kallambalam

162

0.12






Independent

Chellapan

121

0.09






SS

V. Subash

427

0.31






Independent

Karamkode Balakrishnan

93

0.07




Margin of victory

6,189

4.48




Turnout

1,38,186

78.55

1.04




CMP gain from RSP

Swing






2011[edit]
There were 

---

## AC 118: Kunnathur (Kollam)
URL: https://en.wikipedia.org/wiki/Kunnathur,_Kerala_Assembly_constituency

### Raw Text:
Constituency of the Kerala legislative assembly in India


KunnathurConstituency No. 118 for the Kerala Legislative AssemblySasthamcotta Lake in Kunnathur Assembly constituencyConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1957Total electors2,08,541 (2021)ReservationSCMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  Kovoor Kunjumon PartyRSP(L)AllianceLDFElected year2021
Kunnathur is the only legislative assembly constituency reserved for the Scheduled Castes in Kollam district of Kerala, India. It is one of the 11 assembly constituencies in the district.[1] As of the 2021 Assembly elections, the current MLA is Kovoor Kunjumon of RSP(L). 


Structure[edit]
As per the recent changes on Assembly constituency delimitations, Kunnathur Assembly constituency consists of East Kallada, Munroe Island, Kunnathur, Mynagappally, Poruvazhy, Sasthamcotta, Sooranad North, Sooranad South, West Kallada and Pavithreswaram panchayats in Kollam district.[2][3]

Electoral history[edit]
Kunnathur Assembly constituency was a two-member constituency until 1965. It officially became an constituency reserved for the Scheduled Castes in the 1967 Kerala State Assembly election.[4]

Travancore-Cochin Legislative Assembly Elections[edit]


Election

Name

Party

Vote Margin


1951

Aadichan



Indian National Congress

5,316


1951

Madhavan Unnithan

6,247[5]


1954

P. R. Madhavan Pillai



Communist Party of India

5,778


1954

K. S. Krishna Sastri



Revolutionary Socialist Party

5,566[6]

Members of the Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:



Election

Niyama
Sabha


Name

Party

Tenure


1957

1st

P. R. Madhavan Pillai



Communist Party of India

1957–1960


R. Govindan


1960

2nd

G. Chandrasekhara Pillai



Indian National Congress

1960–1965


P. C. Adichan



Communist Party of India


1967

3rd

K. C. S. Sastri



Indian National Congress

1967–1970


1970

4th

Sathyapalan



Revolutionary Socialist Party

1970–1977


1977

5th

Kallada Narayanan

1977–1980


1980

6th

1980–1982


1982

7th

M. Kottarakuzhi Sukumaran



Indian National Congress

1982–1987


1987

8th

T. Nanu



Revolutionary Socialist Party

1987–1991


1991

9th

1991–1996


1996

10th

1996–2001


2001

11th

Kovoor Kunjumon

2001–2006


2006

12th

2006–2011


2011

13th

2011–2016


2016

14th



Independent

2016 - 2021


2021

15th

Incumbent

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2016[edit]
There were 2,08,541 registered voters in the constituency for the 2016 Kerala Assembly election.[7]


2016 Kerala Legislative Assembly election: Kunnathur


Party

Candidate

Votes

%

±%




RSP(L)

Kovoor Kunjumon 

75,725 

47.38 

 




RSP

Ullas Kovur

55,196

34.54

15.43




BDJS

Thazhava Sahadevan

21,742

13.61






SDPI

Thulaseedharan Pal

---
