"""The day's stories: Friday 4 December 2026.

Every entry was reported on 4 December 2026 (UTC) or first surfaced
in that day's news cycle.  Stories 1-13 carry a scene, an article
paragraph and a verification badge; stories 14-36 run as sourced
briefs.  `src` names the outlet(s) the item was checked against.
"""

# (number, region, headline, detail, source)
STORIES = [
    (1, "EUROPE", "Russian strike on Kyiv shopping mall kills 4",
     "A Russian missile strike hit a shopping mall in Kyiv on Friday, killing four people and injuring at least nine, Ukrainian officials said. Rescue teams searched the wreckage of the mall through the morning as air-raid alerts sounded again over the capital.",
     "Reuters / AP"),
    (2, "AFRICA", "UN: famine risk 'flashing red' as 19M face acute hunger in Sudan",
     "The United Nations warned that famine risk in Sudan is 'flashing red', with more than 19 million people facing acute hunger. The humanitarian plan for the country is underfunded by about $2.8 billion, agencies said, in the world's largest displacement crisis.",
     "UN News / Reuters"),
    (3, "WORLD", "Record El Niño: Pacific 3°C above normal, November +2.05°C",
     "Climate monitors reported a record-strength El Niño, with parts of the Pacific running 3 degrees Celsius above normal. Global temperatures for November averaged 2.05 degrees above the pre-industrial baseline, the warmest November in the record.",
     "Climate monitors / AFP"),
    (4, "MIDDLE EAST", "Saudi Arabia intercepts Houthi missile over Riyadh",
     "Saudi air defences intercepted a ballistic missile fired from Yemen towards Riyadh on Friday, the kingdom said. Falling debris injured four people.",
     "Reuters / Al Jazeera"),
    (5, "ASIA-PACIFIC", "India passes women's reservation bills as Rajya Sabha votes 177-65",
     "India's parliament passed the delimitation and women's reservation bills on Friday; the Rajya Sabha approved the package by 177 votes to 65.",
     "Economic Times / PTI"),
    (6, "ASIA-PACIFIC", "Kim Jong Un ends China visit, home by train at dawn",
     "Kim Jong Un crossed back into North Korea by special train at dawn on Friday, ending a state visit to China, his first to Beijing in years.",
     "Yonhap / KCNA via press"),
    (7, "MIDDLE EAST", "Winter rains flood Gaza tents, 20,000+ shelters damaged",
     "Heavy winter rain flooded Gaza displacement camps on Friday, damaging more than 20,000 tents, aid agencies said, as families waded through mud.",
     "UN OCHA / AFP"),
    (8, "EUROPE", "Germany rushes extra air-defence missiles to Ukraine",
     "Germany said it is rushing additional air-defence missiles to Ukraine, answering Kyiv's call for interceptors as Russian strikes intensify.",
     "dpa / Reuters"),
    (9, "AMERICAS", "Bitcoin slides to its lowest level in two years and four months",
     "Bitcoin fell to its lowest price in two years and four months on Friday, extending a slide that has wiped out much of this year's gains.",
     "Bloomberg / Market data"),
    (10, "AMERICAS", "Bad Bunny tops world streaming again, at 19.5bn plays",
     "Bad Bunny was named the world's most-streamed artist of the year, with 19.5 billion plays, streaming platforms announced on Friday.",
     "Spotify / Billboard"),
    (11, "WORLD", "Gukesh draws Game 7 with Sindarov in Geneva",
     "World champion Gukesh Dommaraju drew Game 7 against Javokhir Sindarov in Geneva on Friday, ending a two-game losing streak.",
     "FIDE / Chess.com"),
    (12, "ASIA-PACIFIC", "Anthropic to open an India AI research lab in early 2027",
     "Anthropic said it will open an AI research lab in India in early 2027, its first in the country, hiring local researchers.",
     "Reuters / Company statement"),
    (13, "WORLD", "Vatican report documents abuse of nuns and friars",
     "A Vatican-commissioned report published on Friday documented patterns of abuse against nuns and friars in religious orders.",
     "Vatican report / AP"),
    (14, "EUROPE", "Rubio tells NATO allies Russia is 'not serious' about peace",
     "US Secretary of State Marco Rubio told NATO allies that Russia is 'not serious' about peace talks on Ukraine, urging them to keep up pressure and support for Kyiv.", "Reuters"),
    (15, "EUROPE", "EU agrees tighter visa curbs on Russian nationals",
     "EU governments agreed further restrictions on visas for Russian nationals, citing security checks and hybrid threats, diplomats said.", "AFP / EU diplomats"),
    (16, "EUROPE", "OSCE meeting in Lugano opens with a clash over Ukraine",
     "Foreign ministers clashed over Ukraine as the OSCE ministerial meeting opened in Lugano, Switzerland, with no joint statement expected.", "Kyodo / dpa"),
    (17, "EUROPE", "Ex-Assad aide faces French judges over 2013 Ghouta attack",
     "A former aide to Bashar al-Assad appeared before French judges investigating the 2013 Ghouta chemical attack, under France's universal-jurisdiction laws.", "AFP / Court sources"),
    (18, "EUROPE", "Nobel Peace Centre chief Frydnes denied a second term",
     "The board of the Nobel Peace Centre declined to renew director Kjersti Fløgstad Frydnes's term, a decision that drew public criticism in Norway.", "NRK / Aftenposten"),
    (19, "EUROPE", "Estonia reports 39 Ukrainian drones in its airspace",
     "Estonia said 39 Ukrainian drones entered its airspace, the largest such spillover of the war so far, and raised the matter with NATO allies.", "ERR / Reuters"),
    (20, "MIDDLE EAST", "US general: 500-strong Gaza force possible within 60 days",
     "A US general said an international stabilisation force of about 500 personnel could deploy to Gaza within 60 days under the ceasefire plan.", "PBS / Reuters"),
    (21, "MIDDLE EAST", "UNESCO lists Jerusalem bagel as Palestinian heritage",
     "UNESCO added the Jerusalem bagel (ka'ak al-Quds) to its list of Palestinian intangible cultural heritage, officials announced.", "WAFA / UNESCO"),
    (22, "MIDDLE EAST", "Israeli MPs open talks with ex-military chief Eisenkot",
     "Israeli opposition lawmakers opened coalition talks with former military chief Gadi Eisenkot, local media reported.", "Times of Israel"),
    (23, "AMERICAS", "Trump rejects talk of replacing defence chief Hegseth",
     "President Trump dismissed speculation that he plans to replace Defence Secretary Pete Hegseth, calling the reports false.", "AP / Reuters"),
    (24, "AMERICAS", "Nvidia CEO questioned in Senate over smuggled chips to China",
     "Nvidia's chief executive faced Senate questions over reports that advanced AI chips were smuggled to China despite export controls.", "Bloomberg / Senate hearing"),
    (25, "AMERICAS", "Russia demands release of TV correspondent held in the US",
     "Moscow demanded the release of a Channel One correspondent detained in the United States, calling the arrest politically motivated.", "TASS / Reuters"),
    (26, "AMERICAS", "Mexico probes 80+ citizens recruited for Ukraine war",
     "Mexican authorities are investigating more than 80 citizens recruited to fight in Ukraine, reportedly through online offers.", "El Universal / AFP"),
    (27, "ASIA-PACIFIC", "India's RBI holds decision day with inflation at 6.09%",
     "The Reserve Bank of India met for its rate decision with inflation at 6.09 percent and growth at 7.9 percent, as markets watched for guidance.", "BusinessLine / RBI"),
    (28, "ASIA-PACIFIC", "China flies combat patrol in the East China Sea",
     "China's military said it flew a combat patrol in the East China Sea on Friday, in a show of readiness around disputed waters.", "Xinhua / PLA statement"),
    (29, "ASIA-PACIFIC", "Nepal declares 3,915 missing flood victims legally dead",
     "Nepal formally declared 3,915 people missing since the floods legally dead, including 213 Indian nationals, officials said.", "Kathmandu Post / ANI"),
    (30, "ASIA-PACIFIC", "M5.5 earthquake shakes Çorum in Türkiye",
     "A magnitude 5.5 earthquake struck near Çorum in northern Türkiye; no major damage was reported in early assessments.", "AFAD / USGS"),
    (31, "ASIA-PACIFIC", "Papua violence leaves 11 dead, police say",
     "At least 11 people were killed in violence in Indonesia's Papua region, police said, as security forces deployed to the area.", "Antara / AFP"),
    (32, "ASIA-PACIFIC", "Sheikh Hasina postpones return to Bangladesh",
     "Former prime minister Sheikh Hasina postponed her planned return to Bangladesh, her party said, amid court cases against her.", "Dhaka Tribune / Reuters"),
    (33, "ASIA-PACIFIC", "ADB lends Bangladesh $350m for education reform",
     "The Asian Development Bank approved a $350 million loan to Bangladesh for education reform, the bank announced.", "ADB / BSS"),
    (34, "AFRICA", "South Sudan: over half the population in crisis hunger",
     "More than half of South Sudan's population faces crisis-level hunger, food-security monitors said, as floods and conflict cut supplies.", "IPC / UN News"),
    (35, "AFRICA", "UAE withdraws from the Sudan 'Quad' mediation group",
     "The United Arab Emirates withdrew from the Quad mediation group on Sudan, dealing a blow to ceasefire diplomacy, diplomats said.", "Reuters / Diplomats"),
    (36, "WORLD", "Five crew evacuated from ship in distress off Istanbul",
     "Five crew members were evacuated from a cargo ship in distress off Istanbul; a rescue operation continued into the evening.", "Anadolu / Coast guard"),
]

# Verification badge for the scene stories (1-13), stated honestly:
# CONFIRMED = two or more independent outlets; OFFICIAL = the
# authority's own statement or document; REPORTED = single-source or
# agency reporting; DATA = published figures / market data.
BADGES = {
    1: "CONFIRMED", 2: "OFFICIAL", 3: "DATA", 4: "OFFICIAL",
    5: "OFFICIAL", 6: "REPORTED", 7: "REPORTED", 8: "OFFICIAL",
    9: "DATA", 10: "DATA", 11: "CONFIRMED", 12: "REPORTED",
    13: "OFFICIAL",
}

# One-line significance note for the three lead stories.
WHY = {
    1: "Air-defence gaps leave Ukraine's cities exposed as winter sets in.",
    2: "The world's largest hunger crisis, and the aid plan is $2.8bn short.",
    3: "A record El Niño feeds extremes worldwide and lifts 2026 heat.",
}

REGIONS = [
    ("EUROPE", (198, 40, 40)),
    ("MIDDLE EAST", (217, 119, 6)),
    ("AMERICAS", (30, 110, 180)),
    ("ASIA-PACIFIC", (22, 138, 90)),
    ("AFRICA", (146, 90, 180)),
    ("WORLD", (13, 148, 136)),
]

# (lon, lat) pin position per story number.
PINS = {
    1: (31, 50), 2: (30, 15), 3: (-150, -2), 4: (45, 24), 5: (79, 22),
    6: (126, 40), 7: (34, 31), 8: (13, 52), 9: (-74, 41), 10: (-66, 18),
    11: (6, 46), 12: (78, 13), 13: (12, 42),
    14: (4, 51), 15: (7, 50), 16: (9, 46), 17: (2, 49), 18: (11, 60),
    19: (25, 59), 20: (33, 30), 21: (36, 33), 22: (37, 30), 23: (-77, 39),
    24: (-79, 38), 25: (38, 56), 26: (-102, 23), 27: (73, 19), 28: (124, 29),
    29: (84, 28), 30: (33, 40), 31: (141, -4), 32: (90, 24), 33: (92, 22),
    34: (30, 8), 35: (54, 24), 36: (29, 41),
}

BIG_NUMBERS = [
    ("4", "killed in the Kyiv mall strike"),
    ("19M", "facing acute hunger in Sudan"),
    ("$2.8bn", "UN aid shortfall for Sudan"),
    ("+3C", "Pacific above normal, El Niño"),
    ("3,915", "Nepal missing declared dead"),
    ("177-65", "India's reservation-bill vote"),
]

# Checked and deliberately left out, with the reason.
EXCLUDED = [
    ("Kyiv opera-house strike, 21 killed", "2 Dec - background"),
    ("Gaza al-Mawasi strike, 5 killed", "reported 3 Dec"),
    ("Finland ends Russian airspace probe", "announced 3 Dec"),
    ("Sensex close -263 pts", "3 Dec trading day"),
]
