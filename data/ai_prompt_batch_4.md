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


## AC 119: Kottarakkara (Kollam)
URL: https://en.wikipedia.org/wiki/Kottarakkara_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


KottarakkaraConstituency No. 119 for the Kerala Legislative AssemblyPulamon Junction in Kottarakara townConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1957Total electors2,00,586 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  K. N. Balagopal PartyCPI(M)Alliance  LDFElected year2021 Kerala Legislative Assembly election
Kottarakara or Kottarakkara is a legislative assembly constituency in Kollam district of Kerala, India. It is one among the 11 assembly constituencies in Kollam district. As of the 2016 assembly elections, the current MLA is K N Balagopal of CPI(M).[1]


Structure[edit]
As per the recent changes on Assembly constituency delimitations, Kottarakara Assembly constituency consists of the municipality of Kottarakkara and seven neighbouring panchayaths including Ezhukone, Kareepra, Kulakkada, Mylom, Neduvathoor, Veliyam and Ummannoor.[2][3]

Municipalities: Kottarakara
Panchayaths: Ezhukone, Kareepra, Kulakkada, Mylom, Neduvathoor, Ummannoor,Veliyam
Neighbourhood towns: Thrikkannamangal, Kunnicode, Valakom, Odanavattam
Electoral history[edit]
Travancore-Cochin Legislative Assembly Elections[edit]


Year

Winner

Party

Vote Margin

Coalition


1951

Krishnan Nair

Socialist

3,526

NA[4]


1954

B. B. Pandarathil

RSP

6,586

LDF[5]


Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:



Election

NiyamaSabha

Member

Party

Tenure


1957

1st

E. Chandrasekharan Nair



CPI

1957–1960


1960

2nd

D. Damodaran Potti



PSP

1960–1965


1967

3rd

E. Chandrasekharan Nair



CPI

1967–1970


1970*

C. Achutha Menon

1970


1970

4th

Kottara Gopalakrishnan



INC

1970–1977


1977

5th

R. Balakrishna Pillai



KEC

1977–1980


1980

6th

1980–1982


1982

7th

1982–1987


1987

8th

1987–1991


1991

9th



INC

1991–1996


1996

10th



KC(B)

1996–2001


2001

11th

2001–2006


2006

12th

P. Aisha Potty



CPI(M)

2006–2011


2011

13th

2011–2016


2016

14th

2016-2021


2021

15th

K. N. Balagopal

Incumbent

*by-election

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 2,00,587 registered voters in the constituency for the 2021 Kerala Assembly election.[6]


2021 Kerala Legislative Assembly election: Kottarakkara


Party

Candidate

Votes

%

±%




CPI(M)

K. N. Balagopal 

68,770 

45.98 

9.46 




INC

R. Resmi

57,956

38.75

11.64




BJP

Vayakkal Soman

21,223

14.19

1.80




NOTA

None of the above

574

0.38






Independent

Mathews K. Lukose

136

0.09

−




Independent

Lal Viswan

103

0.07




Margin of victory

10,814

7.23

21.10


Turnout

1,49,552

74.56

0.48




CPI(M) hold

Swing

9.46




2016[edit]
There were 2,00,527 registered voters in the constituency for the 2016 Ke

---

## AC 121: Punalur (Kollam)
URL: https://en.wikipedia.org/wiki/Punalur_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


PunalurConstituency No. 121 for the Kerala Legislative AssemblyPunalur KSRTC Bus StationConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1957Total electors1,46251 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  P. S. Supal PartyCPIAlliance  LDFElected year2021
Punalur is a legislative assembly constituency in Kollam district of Kerala, India. It is one among the 11 assembly constituencies in Kollam district.[1] The current MLA is P. S. Supal of CPI. 


Structure[edit]
As per the recent changes[when?] in Assembly constituency delimitations, Punalur Assembly constituency consists of the municipality of Punalur and seven neighbouring panchayaths including Anchal, Ariyankavu, Edamulakkal, Eroor, Karavaloor, Kulathupuzha and Thenmala in Punalur taluk.[2][3]

Electoral history[edit]
Punalur Assembly constituency was carved out from Pathanapuram Assembly constituency in 1954.

Travancore-Cochin Legislative Assembly Elections[edit]


Year

Winner

Party

Vote Margin

Coalition


1954

P. Gopalan

CPI

3,417

Left[4]

Members of the Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:



Election

NiyamaSabha

Member

Party

Tenure


1957

1st

P. Gopalan

CPI



1957–1960


1960

2nd

K. Krishna Pillai

1960–1965


1967

3rd

M. N. Govindan Nair

1967–1970


1970

4th

K. Krishna Pillai

1970–1977


1977

5th

P. K. Sreenivasan

1977–1980


1980

6th

1980–1982


1982

7th

M. Sam Oommen

KC(J)



1982–1984


1984*

V. Surendran Pillai

1984 –1987


1987

8th

J. Chitharanjan

CPI



1987–1991


1991

9th

Punalur Madhu

INC



1991–1996


1996

10th

P. K. Sreenivasan

CPI



1996


1996*

P. S. Supal

1996–2001


2001

11th

2001–2006


2006

12th

K. Raju

2006–2011


2011

13th

2011–2016


2016

14th

2016-2021


2021

15th

P. S. Supal

Incumbent

*by-election

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 2,05,830 registered voters in the constituency for the 2021 Kerala Assembly election.[5]


2021 Kerala Legislative Assembly election: Punalur


Party

Candidate

Votes

%

±%




CPI

P. S. Supal 

80,428 

54.99 

1.86 




IUML

Abdurahman Randathani

43,371

29.66

3.95




BJP

Ayoor Murali

20,069

13.72






NOTA

None of the above

688

0.47






Independent

Shibu M. Scaria

617

0.42

−




SUCI(C)

K. Mahesh

407

0.28

0.49




Independent

Thenmala Nagarajan

264

0.18




Margin of victory

37,057

25.33

2.09


Turnout

1,46,251

71.05

0.45




CPI hold

Swing

1.86




2016[edit]
There were 2,04,628 registered voters in the constituency for the 2016 Kerala Assembly election.[6]


2016 Kerala Legislative Assembly election: Punalur


Party

Candidate

Votes

%

±%




CPI

K. Raju

82,136

56.85

2.33




IUM

---

## AC 122: Chadayamangalam (Kollam)
URL: https://en.wikipedia.org/wiki/Chadayamangalam_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


ChadayamangalamConstituency No. 122 for the Kerala Legislative AssemblyJatayu Park in Chadayamangalam Assembly constituencyConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1957Total electors1,96,733 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  J. Chinchu Rani PartyCPIAlliance  LDFElected year2021
Chadayamangalam is a legislative assembly constituency in the southeast of Kollam district in Kerala, India. It is one among the evening assembly constituencies in the district.[1] As of the 2021 assembly elections, the current MLA is J. Chinchu Rani of CPI. 


Structure[edit]
As per the recent changes on Assembly constituency delimitations, Chadayamangalam Assembly constituency consists of Alayamon Panchayat in Punalur Taluk and Chadayamangalam, Chithara, Elamad, Ittiva, Kadakkal, Nilamel and Velinalloor Panchayats in Kottarakkara Taluk.[2][3]

Electoral history[edit]
Travancore-Cochin Legislative Assembly Elections[edit]


Year

Winner

Party

Vote Margin

Coalition


1951

Kesava Pillai



Indian National Congress

1,703

Right


Kochukunju



Praja Socialist Party

642

NA[4]


1954

V. Gangadharan



Praja Socialist Party

9,634

NA[5]

Members of the Legislative Assembly[edit]
The following list contains all members of Kerala legislative assembly who have represented the constituency:



Election

NiyamaSabha

Member

Party

Tenure


1957

1st

Veliyam Bhargavan



Communist Party of India

1957–1960


1960

2nd

1960–1965


1967

3rd

D. D. Potti



Samyukta Socialist Party

1967–1970


1970

4th

M. N. Govindan Nair



Communist Party of India

1970–1977


1977

5th

E. Chandrasekharan Nair

1977–1980


1980

6th

1980–1982


1982

7th

K. R. Chandramohan

1982–1984


1987

8th

1987–1991


1991

9th

1991–1996


1996

10th

R. Latha Devi

1996–2001


2001

11th

Prayar Gopalakrishnan



Indian National Congress

2001–2006


2006

12th

Mullakara Ratnakaran



Communist Party of India

2006–2011


2011

13th

2011–2016


2016

14th

2016 - 2021


2021

15th

J. Chinchu Rani

Incumbent

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 1,97,285 registered voters in the constituency for the 2021 Kerala Assembly election.[6]


2021 Kerala Legislative Assembly election: Chadayamangalam


Party

Candidate

Votes

%

±%




CPI

J. Chinchu Rani 

67,252 

45.69 

3.41 




INC

M.M.Naseer

53,574

36.40

2.41




BJP

Vishnu Pattathanam

22,238

15.11

1. 84




SDPI

Sharafath Mallam

1,879

1.28

0.28




NOTA

None of the above

685

0.47

0.01




WPOI

Archana Prajith

605

0.41

0.07




BSP

Lalu

406

0.28






Anna DHRM

Ratheesh Kadakkal

280

0.19






Independent

Shibu.K.Chadayamangalam

258

0.18




Margin of victory

13,678

9.29

5.82


Turnout

1,47,177

74.60

0.82




CPI hold

Swing

3.41




---

## AC 123: Kundara (Kollam)
URL: https://en.wikipedia.org/wiki/Kundara_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


KundaraConstituency No. 123 for the Kerala Legislative AssemblyKollam Technopark in KundaraConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1967Total electors2,00,163 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  P. C. Vishnunath Party INCAlliance  UDFElected year2021
Kundara is a legislative assembly constituency in Kollam district of Kerala, India. It is one among the 11 assembly constituencies in Kollam district.[1] As of the 2021 Assembly elections, the current MLA is P. C. Vishnunath of the INC. 


History[edit]
The constituency was previously named Perinad Assembly constituency. In 1957, it was dissolved and Thrikkadavoor Assembly constituency was established. During the election of 1960, Thrikkadavur was a two-member constituency.[2] In 1967, Kundara Assembly constituency was formed by dissolving Thrikkadavur. After the general assembly election held in 1967, P. K. Sukumaran of CPI(M) became the first elected member from Kundara Assembly constituency.[3][4]
Kadavoor Sivadasan and J. Mercykutty Amma were ministers in the state cabinet while representing the constituency.

Structure[edit]
As per the recent changes on Assembly constituency delimitations, Kundara Assembly constituency consists of seven panchayaths from Kollam taluk including Elampalloor, Kottamkara, Kundara, Nedumpana, Perayam,  Perinad and Thrikkovilvattom.[5][6]
In 2021, 47.8% of the voters were males and 52.2% females. The Scheduled Caste voters comprise 13.45% of the vote base.

Major institutions in the constituency[edit]
Railway stations: 4 (Kundara, Kundara East, Perinad, Chandanattop)
Medical college hospital: 1 (Azeezia Medical College, Meeyannoor)
Government hospitals: 1 (Govt. Taluk Hospital, Kundara)
Technopark, Kollam
Members of the Legislative Assembly[edit]


Election

NiyamaSabha

Member

Party

Tenure


1967

3rd

Dr. P. K. Sukumaran



Communist Party of India

1967–1970


1970

4th

A. A. Rahim



Indian National Congress

1970–1977


1977

5th

1977–1980


1980

6th

V. V. Joseph



Communist Party of India

1980–1982


1982

7th

Thoppil Ravi



Indian National Congress

1982–1984


1987

8th

J. Mercykutty Amma



Communist Party of India|

1987–1991


1991

9th

Alphonsa John



Indian National Congress

1991–1996


1996

10th

J. Mercykutty Amma



Communist Party of India

1996–2001


2001

11th

Kadavoor Sivadasan



Indian National Congress

2001–2006


2006

12th

M. A. Baby



Communist Party of India

2006–2011


2011

13th

2011–2016


2016

14th

J. Mercykutty Amma

2016 - 2021


2021

15th

P. C. Vishnunadh



Indian National Congress

Incumbent

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 2,05,947 registered voters in the constituency for the 2021 Kerala Legislative Assembly election.[7]


2021 Keral

---

## AC 124: Kollam (Kollam)
URL: https://en.wikipedia.org/wiki/Kollam_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


KollamConstituency No. 124 for the Kerala Legislative AssemblyChinnakkada in Kollam cityConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1951Total electors1,76,041 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  Mukesh PartyCPI(M)Alliance  LDFElected year2021
Kollam Assembly constituency is a legislative assembly constituency in the South Indian state of Kerala. It is one among the 11 assembly constituencies in Kollam district.[1] As of the 2021 assembly elections, the current MLA is Mukesh of CPI(M). 


Structure[edit]
Famous Malayalam cinema actor Mukesh is the current elected member from Kollam Assembly constituency
Kollam Assembly constituency includes 19 wards of Kollam City Corporation (Kureepuzha West, Kureepuzha, Neeravil, Anchalumoodu, Kadavoor, Mathilil, Thevally, Vadakkumbhagam, Uliyakovil East, Kadappakada, Koickal, Kallumthazham, Mundakkal, Pattathanam, Cantonment, Udayamarthandapuram, Thamarakkulam, Pallithottam and Port Kollam) along with the neighbouring panchayaths of Panayam and Thrikkaruva, as per the recent changes on Assembly constituency delimitations.[2][3]

Major institutions[edit]
Assembly constituencies in Kollam district
Corporations: 1 (Kollam)
Panchayaths: 2 (Panayam; Thrikkaruva)
Railway stations: 1 (Kollam Junction)
Bus stations: 3 (Kollam KSRTC Bus Station; Andamukkam City Bus Stand; Tangasseri Bus Terminal)
Government hospitals: 2 (Govt. District Hospital, Kollam; Community Health Center in Thrikkadavoor)[4]
RTOs: 1 (Kollam city)
Electoral history[edit]
Travancore-Cochin Legislative Assembly[edit]


Year

Name

Party

Vote Margin

Coalition


1951

T. K. Divakaran

RSP

2,349

Left[5]


1954

T. K. Divakaran

RSP

6,175

Left[6]

Members of the Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:



Election

NiyamaSabha

Name

Party

Tenure


1957

1st

C. Mohammed Ibrahimkutty



Indian National Congress

1957 – 1960[7]


1960

2nd

1960 – 1965[8]


1965

3rd

Henry Austin



Indian National Congress

1965 – 1967[9]


1967

3rd

T. K. Divakaran



Independent

1967 – 1970[10]


1970

4th



Revolutionary Socialist Party

1970 – 1977[11]


1977

5th

Thyagarajan

1977 – 1980[12]


1980

6th

Kadavoor Sivadasan



Revolutionary Socialist Party

1980 – 1982[13]


1982

7th



Revolutionary Socialist Party

1982 – 1984


1987

8th

Babu Divakaran

1987 – 1991[14]


1991

9th

Kadavoor Sivadasan



Indian National Congress

1991 – 1996[15]


1996

10th

Babu Divakaran



Revolutionary Socialist Party

1996 – 2001[16]


2001

11th



Revolutionary Socialist Party

2001 – 2006[17]


2006

12th

P. K. Gurudasan



Communist Party of India

2006 – 2011[18]


2011

13th

2011 – 2016[19]


2016

14th

Mukesh

2016 - 2021[20]


2021

15th

2021 - 2026[21]


Election results[edit]
Percentage change (±%) 

---

## AC 125: Eravipuram (Kollam)
URL: https://en.wikipedia.org/wiki/Eravipuram_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


EravipuramConstituency No. 125 for the Kerala Legislative AssemblyEravipuram constituency in Kollam districtConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1957Total electors1,70,253 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  M. Noushad PartyCPI(M)Alliance  LDFElected year2016
Eravipuram is a legislative assembly constituency in the southern coastal area of Kollam district in Kerala, India. It is one among the eleven Assembly constituencies in the district.[1] As of the 2016 assembly elections, the current MLA is M. Noushad of CPI(M). 


Structure[edit]
As per the recent changes on Assembly constituency delimitations, Eravipuram Assembly constituency consists of the 24 wards from Kollam Municipal Corporation (Asramam, Uliyakovil, Mangadu, Arunoottimangalam, Chathinamkulam, Karicode, College Division, Palkulangara, Ammannada, Vadakkevila, Pallimukku, Ayathil, Kilikollur, Punthalathazham, Palathara, Manakkadu, Kollurvila, Kayyalakkal, Valathungal, Akkolil, Thekkumbhagam, Eravipuram, Bharanikkavu, Thekkevila) and neighbouring Mayyanad panchayath in Kollam Taluk.[2][3]

Members of Legislative Assembly[edit]
Travancore-Cochin[edit]


Year

Winner

Party

Vote Margin

Coalition


1951

C. Kesavan



Indian National Congress

774

Right[4]


1954

Chandrasekharan



Revolutionary Socialist Party

762

Left


Sukumaran



Communist Party of India

10,935

Left[5]

Kerala[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:



Election

NiyamaSabha

Member

Party

Tenure


1957

1st

P. Ravindran



Communist Party of India

1957 – 1960


1960

2nd

1960 – 1965


1967

3rd

R. S. Unni



Independent

1967 – 1970


1970

4th



Revolutionary Socialist Party

1970 – 1977


1977

5th

1977 – 1980


1980

6th

1980 – 1982


1982

7th

1982 – 1984


1987

8th

V. P. Ramakrishnna Pillai

1987 – 1991


1991

9th

P. K. K. Bava



Indian Union Muslim League

1991 – 1996


1996

10th

V. P. Ramakrishnna Pillai



Revolutionary Socialist Party

1996 – 2001


2001

11th

A. A. Aziz

2001 – 2006


2006

12th

2006 – 2011


2011

13th

2011 – 2016


2016

14th

M. Noushad



Communist Party of India

2016 - 2021


2021

15th

Incumbent

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2016[edit]
There were 1,70,253 registered voters in the constituency for the 2016 Kerala Assembly election.[6]


2016 Kerala Legislative Assembly election: Eravipuram


Party

Candidate

Votes

%

±%




CPI(M)

M. Noushad 

65,392 

52.33 

 




RSP

A. A. Azeez

36,589

29.28

19.72




BDJS

Akkavila Satheek

19,714

15.77






SDPI

Ayathil Razak

988

0.79






NOTA

None of the above

950

0.76






PDP

Muhammed Ismail

643

0.51






Independent

Manoj

463

0.37






SUCI(C)

Vinod B.

232


---

## AC 126: Chathannoor (Kollam)
URL: https://en.wikipedia.org/wiki/Chathannoor_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


ChathannoorConstituency No. 126 for the Kerala Legislative AssemblyParavur Town in Chathannoor constituencyConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictKollamEstablished1965Total electors1,84,661 (2021)[1]ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  G. S. Jayalal PartyCPIAlliance  LDFElected year2016
Chathannoor or Chathannur is a legislative assembly constituency in Kollam district of Kerala, India. As of the 2021 assembly elections, the current MLA is G. S. Jayalal of CPI. 


History[edit]
The constituency was previously known as Paravur Assembly constituency. It was temporarily merged with Varkala Assembly constituency in 1957. Because of the merger, Varkala Assembly constituency became a two-member constituency during the legislative assembly election of 1957 and interim election of 1960.[2][3] Later in 1967, the new constituency was carved out of Varkala and was named as Chathannoor Assembly constituency. The MLA office was shifted from Paravur to Chathannoor. In 1967, P. Ravindran of CPI became the first elected member from Chathannoor Assembly constituency.[4][5]

Structure[edit]
As per the recent changes on Assembly constituency delimitations, Chathannoor Assembly constituency consists of Paravur municipal town and six neighbouring panchayaths including Chathannoor, Adichanalloor, Chirakkara, Poothakkulam, Kalluvathukkal, Pooyappally.[6][7]

Major institutions[edit]
Municipalities: one (Paravur)
Panchayaths: five (Chathannoor, Adichanalloor, Poothakkulam, Kalluvathukkal, Pooyappally)
Railway stations: one (Paravur railway station)
Bus stations: two (Chathannoor KSRTC Bus Station, Paravur Municipal Bus Station)
Public Sector Undertaking : one
( Chathanoor)

Medical college hospital: one (Kollam Government Medical College, Parippally)
Government hospitals: two (Government MCH, Govt. Taluk Hospital, Paravur)
Private hospitals: three (Azeezia Medical College Meeyannoor, Kollam KIMS Sithara Jn, Holy Cross Hospital Kottiyam)
Members of Legislative Assembly[edit]
Paravur Assembly Constituency: Travancore-Cochin Legislative Assembly Elections[edit]


Year

Winner

Party

Vote Margin

Coalition


1951

P. Ravindran

Independent

7,790

Left[8]


1954

P. Ravindran

CPI

3,878

Left[9]

Kerala[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:



Election

Member

Party


1965

Thankappan Pillai



Independent


1967

P. Ravindran



Communist Party of India


1970


1977

J. Chitharanjan


1980


1982

C. V. Padmarajan



Indian National Congress


1987

P. Ravindran



Communist Party of India


1991

C. V. Padmarajan



Indian National Congress


1996

P. Ravindran



Communist Party of India


1998*

N. Anirudhan


2001

G. Prathapavarma Thampan



Indian National Congress


2006

N. Anirudhan



Communist Party of India


2011

G. S. Jayalal


2016


2021



---

## AC 128: Attingal (Thiruvananthapuram)
URL: https://en.wikipedia.org/wiki/Attingal_(State_Assembly_constituency)

### Raw Text:


---

## AC 132: Kazhakootam (Thiruvananthapuram)
URL: https://en.wikipedia.org/wiki/Kazhakootam_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


KazhakootamConstituency No. 132 for the Kerala Legislative AssemblyTechnopark at Kazhakootam is first and largest Information Technology park in India.Constituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictThiruvananthapuramEstablished1965Total electors1,81,771 (2016)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  Kadakampally Surendran PartyCPI(M)Alliance  LDFElected year2021
Kazhakootam is one of the 140 state legislative assembly constituencies in Kerala in southern India. It is also one of the seven state legislative assembly constituencies included in Thiruvananthapuram Lok Sabha constituency.[1] As of the 2021 assembly elections, the current MLA is Kadakampally Surendran of CPI(M). 


Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented the constituency:[2]



Election

Name

Party


1965

N. Lakshmanan



Indian National Congress


1967

M. H. Sahib



Indian Union Muslim League


1970

P. Neelakandan



Samyukta Socialist Party


1977

Thalekunnil Basheer



Indian National Congress


1977

A. K. Antony


1980

M. M. Hassan



Indian National Congress (Urs)


1982



Independent


1987

Nabeesa Ummal


1991

M. V. Raghavan



Communist Party of India (Marxist)


1996

Kadakampally Surendran



Communist Party of India (Marxist)


2001

M. A. Vaheed



Independent politician


2006



Indian National Congress


2011


2016

Kadakampally Surendran



Communist Party of India (Marxist)


2021

Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediately previous election.

2021[edit]

2021 Kerala Legislative Assembly election: Kazhakootam


Party

Candidate

Votes

%

±%




CPI(M)

Kadakampally Surendran 

63,690 

46.04 

9.48 




BJP

Shobha Surendran

40,193

29.06

2.84




INC

S.S Lal

33,995

23.85

4.97




NOTA

None of the above

668

0.48






BSP

Kochumani

1899

0.27

1.12




Independent

V. Sasikumaran Nair

199

0.09






Independent

Lalumon

22

0.08






Independent

Syamlal

21

0.06






Independent

Adv. Sen A. G.

20

0.05




Margin of victory

23,497

17.0




Turnout

420








CPI(M) hold

Swing






2016[edit]
There were 1,81,771 registered voters in the constituency for the 2016 Kerala Assembly election.[3]


2016 Kerala Legislative Assembly election: Kazhakootam


Party

Candidate

Votes

%

±%




CPI(M)

Kadakampally Surendran

50,079

37.38

7.00




BJP

V. Muraleedharan

42,732

31.90

25.04




INC

M. A. Vaheed

38,602

28.82

17.56




NOTA

None of the above

822

0.61






BSP

Kochumani

496

0.37

0.25




Independent

N. A. Vahid

412

0.31






Independent

Aneesh

370

0.28






Independent

Surendran Pillai

108

0.08






Independent

Manimekhala

84

0.06

0.15




Independent

Sasikala

83

0.06






Independent

Murukan A.

59

0.04






Indepe

---

## AC 135: Nemom (Thiruvananthapuram)
URL: https://en.wikipedia.org/wiki/Nemom_(State_Assembly_constituency)

### Raw Text:
Constituency of the Kerala legislative assembly in India


NemomConstituency No. 135 for the Kerala Legislative AssemblyConstituency detailsCountryIndiaRegionSouth IndiaStateKeralaDistrictThiruvananthapuramEstablished1957Total electors2,04,240 (2021)ReservationNoneMember of Legislative Assembly15th Kerala Legislative AssemblyIncumbent  V. Sivankutty PartyCPI(M)Alliance  LDFElected year2021
Nemom State assembly constituency is one of the 140 state legislative assembly constituencies in Kerala. It is also one of the seven state legislative assembly constituencies included in Thiruvananthapuram Lok Sabha constituency.[1] As of the 2021 Assembly elections, the current MLA is V. Sivankutty of CPI(M). 


Local self-governed segments[edit]
Nemom is composed of 22 wards of the Thiruvananthapuram Municipal Corporation.
The wards are:[2]

Thirumala
Thirikkannapuram
Punnakkamugal
Poojappura
Mudavanmugal
Estate
Nemom
Ponnumangalam
Melamcode
Pappanamcode
Karamana
Nedumcaud
Kaladi
Karumom
Punchakkari
Poonkulam
Vellar
Thiruvallam
Ambalathara
Attukal
Kalippankulam
Kamaleswaram
Members of Legislative Assembly[edit]
The following list contains all members of Kerala Legislative Assembly who have represented Nemom Assembly constituency during the period of various assemblies:[3]



Election

Name

Political party


1957

M. Sadasivan



Communist Party of India


1960

P. Viswambharan



Praja Socialist Party


1967

M. Sadasivan



Communist Party of India (Marxist)


1970

G. Kuttapan



Praja Socialist Party


1977

S. Varadarajan Nair



Indian National Congress


1980

E. Ramesan Nair


1982

K. Karunakaran


1987

V. J. Thankappan



Communist Party of India (Marxist)


1991


1996

Venganoor P. Bhaskaran[4]


2001

N. Sakthan



Indian National Congress


2006


Major boundary changes


2011

V. Sivankutty



Communist Party of India (Marxist)


2016

O. Rajagopal



Bharatiya Janata Party


2021

V. Sivankutty



Communist Party of India (Marxist)



Election results[edit]
Percentage change (±%) denotes the change in the number of votes from the immediate previous election.

2021[edit]
There were 2,04,240 registered voters in Nemom Assembly constituency for the 2021 Kerala Assembly election.


2021 Kerala Legislative  Assembly election: Nemom


Party

Candidate

Votes

%

±%




CPI(M)

V. Sivankutty 

55,837 

38.24 

3.15 




BJP

Kummanam Rajasekharan

51,888

35.54

11.92




INC

K. Muraleedharan

36,524

25.10

15.40




NOTA

None of the above

756

0.53

0.09


Majority

3,949

2.76

3.31


Turnout

1,42,578

69.81

4.43




CPI(M) gain from BJP

Swing






2016[edit]
There were 1,92,459 registered voters in Nemom Assembly constituency for the 2016 Kerala Assembly election.[5]


2016 Kerala Legislative Assembly election: Nemom


Party

Candidate

Votes

%

±%




BJP

O. Rajagopal 

67,813 

47.46 

9.97 




CPI(M)

V. Sivankutty

59,142

41.39

1.60




JD(U)

V. Surendran Pillai[6]

13,860

9.70

7.68




NOTA

None of the Above

884

0.62

N/A


---
