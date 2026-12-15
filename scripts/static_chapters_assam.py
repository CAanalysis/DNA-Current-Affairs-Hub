"""
Dedicated Assam Static Textbook Chapters (`Static_Assam` — APSC GS Paper V).
Organized cleanly into 6 separate subjects:
  1. Assam Static Polity (5 chapters)
  2. Assam Static Geography (3 chapters)
  3. Assam Static History (3 chapters)
  4. Assam Static Literature (3 chapters — Literature, Landmark Books & Authors)
  5. Assam Static Culture (2 chapters — Satra/Sattriya, Festivals, GI Crafts, Cinema)
  6. Assam Static Economy (2 chapters — Resources/Industry & Land/Welfare/Connectivity)
"""

ASSAM_STATIC_CHAPTERS = [
    # =========================================================================
    # 1. ASSAM POLITY & GOVERNANCE (5 Chapters)
    # =========================================================================
    {
        "id": "SA_POL_LEGISLATURE_HC",
        "subj": "Assam Static Polity",
        "pillar": "State Constitutional Machinery",
        "cluster": "Executive, Legislature & Gauhati High Court",
        "staticType": "institutions",
        "title": "Assam State Executive, Legislative Assembly (126 Seats), Cabinet & Gauhati High Court",
        "ncert": "M. Laxmikanth — Part IV (State Govt) · Assampedia · APSC GS Paper II & V",
        "keywords": ["assam legislative assembly", "assam assembly", "gauhati high court", "chief minister", "cabinet", "dispur", "advocate general", "speaker", "mlas", "apsc", "lokayukta"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "How Assam Is Governed Daily: Just as Parliament & Union Cabinet run India from New Delhi, Assam's 126-member unicameral Legislative Assembly and Council of Ministers run the state from Dispur (capital shifted from Shillong to Dispur in 1973 after Meghalaya became a full state in 1972!).",
                    "Why Gauhati High Court Is Unique in India: Established on 5 April 1948 as the High Court of Assam, it originally served ALL Seven Sister states. Even after Meghalaya, Manipur, and Tripura got their own High Courts in 2013, Gauhati High Court STILL holds the largest multi-state jurisdiction in India—serving FOUR states (Assam, Nagaland, Mizoram, and Arunachal Pradesh)!"
                ]
            },
            {
                "heading": "Constitutional Structure of Assam's Executive, Legislature & Judiciary",
                "bullets": [
                    "Assam Legislative Assembly (Art. 168–212): Unicameral (Assam had an upper Legislative Council from 1937 to 1947; 2013 proposal to revive Vidhan Parishad under Art. 169 remains pending). Total strength = 126 MLAs (Post-2023 ECI Delimitation: 19 ST seats [up from 16] and 9 SC seats [up from 8]). Parliament representation: 14 Lok Sabha seats + 7 Rajya Sabha seats.",
                    "Governor & Council of Ministers (Art. 153–167): Governor holds special discretionary duties in Assam under Sixth Schedule & Art. 371B. Chief Minister & Council of Ministers (Art. 163–164) are collectively responsible to Assam Assembly; capped by 91st Amendment at 15% of 126 = max 19 Ministers (including CM), min 12.",
                    "Advocate General of Assam (Art. 165): Highest law officer of the state (High Court Judge qualification; holds office during Governor's pleasure; right to speak in Assembly without voting under Art. 177).",
                    "Gauhati High Court (Art. 214–231): Principal Seat at Guwahati + 3 Permanent Benches at Kohima (Nagaland), Aizawl (Mizoram), and Itanagar (Arunachal Pradesh).",
                    "Key State Institutions: Assam Public Service Commission (APSC, est. 1937 under GOI Act 1935 — constitutional body under Art. 315), Assam State Election Commission (Art. 243K/ZA), Assam State Information Commission (RTI), and Assam Lokayukta."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — APSC Removal Rule: APSC Chairman & Members are APPOINTED by the Governor of Assam, but can be REMOVED ONLY BY THE PRESIDENT OF INDIA (NOT the Governor!) after Supreme Court inquiry!",
                    "Trap 2 — Post-2023 Delimitation Reservation: Retained total seats at 126 Assembly & 14 Lok Sabha, while raising Assembly ST seats to 19 (SC to 9) and Lok Sabha ST seats to 2 (Diphu & Kokrajhar) + SC 1 (Silchar)."
                ]
            }
        ]
    },
    {
        "id": "SA_POL_ACCORD_BORDERS",
        "subj": "Assam Static Polity",
        "pillar": "Identity, Citizenship & Federalism",
        "cluster": "Assam Accord, Section 6A & Borders",
        "staticType": "acts",
        "title": "Assam Accord (1985), Clause 6, Section 6A (Citizenship Act), NRC/CAA & Inter-State Borders",
        "ncert": "Assampedia · APSC GS Paper V Standard Reference · Assam SEBA Class 9–10 Pol. Science",
        "keywords": ["assam accord", "clause 6", "section 6a", "caa", "nrc", "border", "meghalaya", "nagaland", "arunachal", "mizoram", "ilp", "indigenous", "foreigner", "citizenship"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Assam Has a Unique Citizenship Cut-off Date: While the rest of India uses 19 July 1948 (Art. 6) for Partition migration, Assam absorbed waves of migration culminating in the 1971 Bangladesh Liberation War—sparking the 6-year Assam Agitation (1979–85) and the historic 1985 Accord balancing humanitarian accommodation with indigenous demographic survival.",
                    "Inner Line Permit (ILP): Under Bengal Eastern Frontier Regulation, 1873, ILP applies to Arunachal Pradesh, Nagaland, Mizoram, and Manipur—Assam does NOT have ILP, though its Sixth Schedule districts are CAA-exempt!"
                ]
            },
            {
                "heading": "Core Provisions of the Assam Accord & Judicial Milestones",
                "bullets": [
                    "Assam Accord (15 August 1985, signed between Centre, Assam Govt, AASU & AAGSP): Inserted Section 6A into Citizenship Act, 1955 with 3 tiers—(1) Pre-1 Jan 1966 entrants: full citizens; (2) 1 Jan 1966 – 24 March 1971 entrants: detected, disenfranchised for 10 years, then full citizenship; (3) Post-24 March 1971 entrants: to be detected and deported.",
                    "Supreme Court Constitution Bench on Section 6A (Oct 2024, 4:1 majority): UPHELD constitutional validity of Section 6A as a reasonable legislative compromise recognizing Assam's unique 1971 context.",
                    "Clause 6 of Assam Accord: Mandates 'constitutional, legislative and administrative safeguards' to protect, preserve, and promote the cultural, social, linguistic identity and heritage of the Assamese people (Justice Biplab Kumar Sarma Committee report, 2020).",
                    "CAA (2019) & Assam Exemptions: Fast-tracks citizenship for persecuted non-Muslim minorities from Pakistan, Bangladesh, and Afghanistan entering on/before 31 Dec 2014—EXEMPTS Sixth Schedule tribal areas of Assam (BTR, Karbi Anglong, Dima Hasao) and ILP states.",
                    "Inter-State Borders: Assam shares borders with 7 Indian states (all 6 NE sisters + West Bengal) and 2 countries (Bhutan & Bangladesh). Border MoUs signed with Meghalaya (2022, 6 of 12 disputed sectors) and Arunachal Pradesh (Namsai Declaration, 2022–23)."
                ]
            },
            {
                "heading": "Prelims Traps & APSC Mains Angle",
                "bullets": [
                    "Trap 1 — Exact Cut-off Date: Midnight of 24 March 1971 (25 March 1971 onwards = illegal migrants)—just before Operation Searchlight in East Pakistan.",
                    "Trap 2 — Foreigners Tribunals (FTs): Quasi-judicial bodies unique to Assam established under Foreigners (Tribunals) Order, 1964 (after SC struck down IMDT Act, 1983 in Sarbananda Sonowal case, 2005)."
                ]
            }
        ]
    },
    {
        "id": "SA_POL_SIXTH_SCHEDULE",
        "subj": "Assam Static Polity",
        "pillar": "Autonomous & Local Governance",
        "cluster": "Sixth Schedule ADCs (BTR, KAAC, DHAC)",
        "staticType": "articles",
        "title": "Sixth Schedule (Art. 244(2)) & Autonomous Councils (BTR, Karbi Anglong, Dima Hasao)",
        "ncert": "M. Laxmikanth — Ch. 41 (Scheduled & Tribal Areas) · Assam SEBA Political Science",
        "keywords": ["sixth schedule", "btc", "btr", "bodoland", "karbi", "dima hasao", "autonomous council", "article 244", "bordoloi", "fifth schedule", "tribal"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why the Sixth Schedule Exists: Recommended by the Gopinath Bordoloi Sub-Committee of the Constituent Assembly, it grants tribal communities of Northeast India substantial self-rule over their own land, forests, customary laws, and local courts so rapid integration doesn't erase tribal land ownership or culture.",
                    "Fifth Schedule vs. Sixth Schedule: Fifth Schedule (10 mainland states) creates an advisory Tribes Advisory Council under the Governor; Sixth Schedule (ONLY 4 NE states — AMTM: Assam, Meghalaya, Tripura, Mizoram) creates elected Autonomous District Councils (ADCs) with real LEGISLATIVE, EXECUTIVE, and JUDICIAL powers!"
                ]
            },
            {
                "heading": "Constitutional Provisions & Assam's Three ADCs",
                "bullets": [
                    "Constitutional Basis: Articles 244(2) and 275(1). Governor can organize/reorganize autonomous districts and alter boundaries/names.",
                    "Three Sixth Schedule ADCs in Assam: (1) Bodoland Territorial Council (BTC / BTR — created 2003, expanded via 2020 Bodo Peace Accord, 46 members: 40 elected + 6 nominated); (2) Karbi Anglong Autonomous Council (KAAC); (3) Dima Hasao Autonomous Council (DHAC — formerly North Cachar Hills).",
                    "Powers of ADCs: Make laws (with Governor's assent) on land allotment, non-reserved forests, canal water, jhum cultivation, village councils, inheritance, marriage, and social customs; collect land revenue & local taxes; run Village Courts for tribal disputes."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — AMTM Mnemonic: Sixth Schedule covers ONLY Assam, Meghalaya, Tripura, and Mizoram (NOT Arunachal, Nagaland, or Manipur!).",
                    "Trap 2 — Applicability of Acts: Acts of Parliament or Assam Assembly do NOT automatically apply to Sixth Schedule areas unless directed/modified by the Governor (or President for Central Acts as specified)."
                ]
            }
        ]
    },
    {
        "id": "SA_POL_LOCAL_STATUTORY",
        "subj": "Assam Static Polity",
        "pillar": "Autonomous & Local Governance",
        "cluster": "Panchayats, ULBs & Statutory Councils",
        "staticType": "acts",
        "title": "Assam Local Governance: Panchayati Raj (APRA 1994), ULBs (GMC) & Statutory Autonomous Councils",
        "ncert": "Assam Panchayat Act, 1994 · Assam Municipal Act · APSC GS Paper V Governance Notes",
        "keywords": ["assam panchayat", "gaon panchayat", "anchalik", "zilla parishad", "gmc", "guwahati municipal", "mising", "rabha hasong", "tiwa", "sonowal kachari", "deori", "moran", "matak", "kamatapur", "municipal", "co-district"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Assam's Dual Rural Governance Map: Unlike mainland states where Panchayats cover every village uniformly, Assam runs TWO parallel rural systems—Sixth Schedule ADCs (BTR, Karbi Anglong, Dima Hasao) where 73rd Amendment does NOT apply, AND the 3-tier Assam Panchayati Raj system covering the plains districts!",
                    "Why Statutory Autonomous Councils Exist: Major plains tribes & ethnic communities (Mising, Rabha, Tiwa, Sonowal Kachari, Deori, Moran, Matak, Kamatapur) live interspersed outside Sixth Schedule hills—so the Assam Assembly enacted state statutes creating Statutory Autonomous Councils for their cultural & developmental self-governance."
                ]
            },
            {
                "heading": "Panchayats, ULBs, Statutory Councils & Co-Districts",
                "bullets": [
                    "Assam Panchayat Act, 1994 (73rd Amendment): 3-tier system—(1) Gaon Panchayat (directly elected President & members; 2018 Amendment introduced educational qualification & 2-child norm), (2) Anchalik Panchayat (block), (3) Zilla Parishad (district). Assam mandates 50% WOMEN RESERVATION in Panchayats!",
                    "Urban Local Bodies: Guwahati Municipal Corporation (GMC, est. 1974 under GMC Act 1971, 60 wards; plus newer Municipal Corporations like Dibrugarh & Silchar) and Municipal Boards under Assam Municipal Act, 1956 (50% women quota).",
                    "Statutory (Non-Sixth Schedule) Autonomous Councils: Mising (MAC, HQ Gogamukh), Rabha Hasong (RHAC, Dudhnoi), Tiwa (TAC, Morigaon), Sonowal Kachari (SKAC, Dibrugarh), Deori (DAC), Thengal Kachari (TKAC), Bodo Kachari Welfare (BKWAC), Moran, Matak, and Kamatapur Autonomous Councils.",
                    "Co-Districts (Samajila): Assam replaced colonial Sub-Divisions with Co-Districts aligned to Assembly constituencies to decentralize DC-level revenue, magistrate, and welfare delivery."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Constitutional vs. Statutory Councils: Sixth Schedule ADCs (BTC, KAAC, DHAC) derive legislative & judicial powers from the CONSTITUTION (Art. 244(2)). Statutory Councils (MAC, RHAC, TAC, etc.) are created by STATE ACTS—they administer state development funds and CANNOT enact laws or run constitutional Village Courts!",
                    "Trap 2 — Assam State Finance Commission (Art. 243I/Y): Constituted every 5 years by the Governor to recommend state devolution to Panchayats & ULBs."
                ]
            }
        ]
    },
    {
        "id": "SA_POL_ART371B_NEC",
        "subj": "Assam Static Polity",
        "pillar": "Identity, Citizenship & Federalism",
        "cluster": "Special Provisions (Art. 371B / 244A) & NEC",
        "staticType": "articles",
        "title": "Special Constitutional Provisions for Assam & Northeast (Art. 371B, Art. 244A, NEC & DoNER)",
        "ncert": "M. Laxmikanth — Ch. 22 (Special Provisions for Some States) · APSC GS Paper V",
        "keywords": ["article 371b", "article 371", "article 244a", "autonomous state", "north eastern council", "nec", "doner", "special category", "asymmetric federalism", "northeast"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Asymmetric Federalism in Action: Treating Assam and Northeast states identically to mainland plains ignores tribal autonomy, international borders, and fragile hill ecology. Part XXI (Art. 371A–J) and Art. 244A embed custom constitutional safeguards inside the Union.",
                    "Regional Planning Engine (NEC & DoNER): Because NE states share interconnected rivers, corridors, and grids, NEC (Shillong) coordinates regional plans while Ministry of DoNER oversees Central funding (10% Gross Budgetary Support mandate across 50+ non-exempt Union Ministries!)."
                ]
            },
            {
                "heading": "Key Constitutional Articles & Regional Bodies",
                "bullets": [
                    "Article 371B (22nd Amendment Act, 1969): Empowers the President to provide for a SPECIAL COMMITTEE of the Assam Legislative Assembly consisting of MLAs elected from Assam's Tribal Areas (plus nominated MLAs) to safeguard tribal interests in state legislation.",
                    "Article 244A (22nd Amendment Act, 1969): Empowers Parliament to form an 'AUTONOMOUS STATE' comprising certain tribal areas WITHIN Assam with its own Legislature and Council of Ministers (used to form Meghalaya in 1970 before full statehood in 1972; still invoked by Karbi Anglong/Dima Hasao groups!).",
                    "Northeast Art. 371 Quick Table: Art. 371A = Nagaland (customary law/land); Art. 371B = Assam (Tribal Areas Assembly Committee); Art. 371C = Manipur (Hill Areas Committee); Art. 371F = Sikkim; Art. 371G = Mizoram; Art. 371H = Arunachal Pradesh (Governor's law & order duty).",
                    "North Eastern Council (NEC): STATUTORY body under NEC Act, 1971 (HQ Shillong). 8 member states (7 Sisters + Sikkim added in 2002!). Chaired by Union Home Minister (ex-officio), DoNER Minister as Vice-Chairman, plus Governors & CMs of all 8 states.",
                    "Ministry of DoNER (2004): Only region-specific Union Ministry; runs PM-DevINE and NESIDS."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — NEC Status & Chair: NEC is STATUTORY (NOT Constitutional!), includes Sikkim (8 states total), and is chaired by the UNION HOME MINISTER (not the PM!).",
                    "Trap 2 — 90:10 Funding Pattern: Assam & all 8 NE states receive Centrally Sponsored Schemes on a 90% Centre : 10% State grant ratio (vs. 60:40 for general states)."
                ]
            }
        ]
    },

    # =========================================================================
    # 2. ASSAM GEOGRAPHY & ECOLOGY (3 Chapters)
    # =========================================================================
    {
        "id": "SA_GEO_PHYSIOGRAPHY_CLIMATE",
        "subj": "Assam Static Geography",
        "pillar": "Physical Geography & Resources",
        "cluster": "Physiography, Climate, Soils & Minerals",
        "staticType": "places",
        "title": "Physiography, Climate, Soils, Forest Cover & Mineral Resources of Assam",
        "ncert": "Assam SEBA Class 9–10 Geography & Elective Geography (Geography of Assam) · Assampedia",
        "keywords": ["karbi plateau", "barail", "physio", "climate of assam", "bordoisila", "soil", "alluvial", "coal", "makum", "limestone", "forest cover", "hollong", "district", "barak valley"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Assam's 'T-Shaped' Geography: Covering 78,438 sq km (~2.39% of India's area), Assam acts as the geographic heart and transit corridor of Northeast India—connecting the mainland via the 22 km Siliguri Corridor ('Chicken's Neck') to all 6 neighbouring NE states.",
                    "Why 'Bordoisila' Storms Hit Every April: Just before the SW Monsoon arrives, intense spring heating over Assam's plains collides with cool moist air from the Bay of Bengal, sparking violent pre-monsoon thunderstorms called 'Bordoisila' (Assam's counterpart to Bengal's Kalbaisakhi)—crucial for early tea flush and Ahu paddy!"
                ]
            },
            {
                "heading": "Four Physiographic Divisions, Soils & Minerals",
                "bullets": [
                    "1. Brahmaputra Valley (~72% of Assam): ~720 km long, 80–100 km wide alluvial plain sloping gently northeast → southwest; dotted with granitic inselbergs (like Nilachal/Kamakhya Hill, Peacock Island/Umananda) and river islands (Majuli).",
                    "2. Barak Valley (Southern Assam — Cachar, Hailakandi, Sribhumi/Karimganj): Horseshoe-shaped fertile plain drained by the Barak River, separated from Brahmaputra Valley by the Karbi & North Cachar Hills.",
                    "3. Karbi Plateau (Karbi Anglong & West Karbi Anglong): Geologically a detached northeastern extension of the MEGHALAYA / DECCAN PENINSULAR PLATEAU (ancient Precambrian gneiss/granite, NOT Himalayan young fold mountains! Highest peak: Singhason ~1,360m).",
                    "4. North Cachar Hills / Barail Range (Dima Hasao): Young fold Himalayan offshoot acting as the watershed between Brahmaputra and Barak basins (Highest peak of Assam: Laike / Theipibung ~1,959m in Barail Range!).",
                    "Soils & Forests: New Alluvial (Khadar — fertile floodplains), Old Alluvial (Bhangar — ideal for TEA gardens on slightly elevated, well-drained acidic slopes!), Piedmont & Hill Lateritic soils. Forest types: Tropical Wet Evergreen (Upper Assam — Hollong, Nahor), Semi-Evergreen, Moist Deciduous (Sal in Lower Assam), and Riverine Grasslands.",
                    "Minerals: Crude Oil & Natural Gas (Upper Assam — Digboi, Naharkatiya, Moran, Lakwa, Geleki), Tertiary Coal (Makum/Margherita — Ledo, Tipong, high sulphur/calorific value), Limestone (Dima Hasao/Umrangso & Karbi Anglong — cement hubs), Sillimanite & Iron Ore (Goalpara/Dhubri)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Facts",
                "bullets": [
                    "Trap 1 — Karbi Plateau Geology: Karbi Anglong & Meghalaya Plateau belong to the ancient PENINSULAR INDIAN SHIELD (separated by Malda Gap), whereas Barail Range (Dima Hasao) is a Tertiary fold range!",
                    "Trap 2 — Assam's Borders: Touches 7 Indian states (West Bengal, Arunachal, Nagaland, Manipur, Mizoram, Tripura, Meghalaya) + 2 foreign countries (Bhutan & Bangladesh — NOT Myanmar or China!)."
                ]
            }
        ]
    },
    {
        "id": "SA_GEO_BRAHMAPUTRA_FLOODS",
        "subj": "Assam Static Geography",
        "pillar": "Drainage & Disasters",
        "cluster": "Brahmaputra & Barak Basins, Floods & Erosion",
        "staticType": "places",
        "title": "Brahmaputra & Barak River Systems, Flood & Erosion Dynamics & Disaster Resilience",
        "ncert": "Assam SEBA Class 9–10 Geography & Elective Geography · NCERT Class 11 Drainage",
        "keywords": ["brahmaputra", "barak", "assam flood", "erosion", "majuli", "subansiri", "manas river", "kopili", "embankment", "silt", "braided", "glof"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Assam Floods Almost Every Monsoon: Imagine pouring buckets of water down a steep mountain roof (Eastern Himalayas — highest rainfall on Earth!) into a narrow, flat, shallow gutter (Assam Valley, only 80–100 km wide!). The river decelerates sharply, drops massive Himalayan silt, raises its riverbed, splits into braided channels (forming islands like Majuli), and overflows the plains.",
                    "Why Erosion Is Assam's 'Silent Disaster': Floodwaters recede in weeks leaving fertile alluvium, but riverbank erosion PERMANENTLY swallows farmland and homes (>4.27 lakh hectares—over 7% of valley land—lost since 1954!)."
                ]
            },
            {
                "heading": "Drainage Geography & Multi-Layer Flood Management",
                "bullets": [
                    "Brahmaputra Course (~2,880 km total; ~916 km in India; ~640 km in Assam): Originates near Chemayungdung / Angsi Glacier (Tibet) as Yarlung Tsangpo → cuts syntaxial bend around Namcha Barwa into Arunachal as Siang/Dihang → joins Dibang & Lohit near Sadiya to become Brahmaputra → enters Bangladesh near Dhubri as Jamuna.",
                    "Major Tributaries in Assam: North Bank (snow+rain-fed, swift, heavy silt — Subansiri [largest!], Jia Bharali/Kameng, Manas, Pagladiya, Sankosh, Puthimari, Ranganadi); South Bank (rain-fed, meandering — Burhi Dihing, Dikhow, Disang, Dhansiri, Kopili, Kulsi, Krishnai, Jinjiram).",
                    "Barak River System: Originates in Manipur hills (Liyai), flows ~564 km through Cachar/Hailakandi/Sribhumi with tributaries Jiri, Sonai, Dhaleswari, Katakhal, Longai, bifurcating into Surma & Kushiyara in Bangladesh.",
                    "Modern Integrated Flood Strategy: Moving beyond ageing embankments to flood-cushion storage, Japanese Sabo check-dams for sediment trapping, wetland/beel rejuvenation (natural flood sponges), geo-tube anti-erosion works, and CWC/NESAC satellite early warning."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — 1950 Assam Earthquake (8.6 M): Raised the Brahmaputra riverbed by several feet via massive landslides—permanently escalating Assam's post-1950 flood & erosion crisis!",
                    "Trap 2 — Majuli Island: World's largest inhabited river island (India's 1st river-island district, 2016), bounded by Brahmaputra (south) and Kherkutia Xuti / Subansiri (north)."
                ]
            }
        ]
    },
    {
        "id": "SA_GEO_PARKS_WILDLIFE",
        "subj": "Assam Static Geography",
        "pillar": "Biodiversity & Conservation",
        "cluster": "National Parks, Wetlands & Endemic Wildlife",
        "staticType": "places",
        "title": "Assam Biodiversity: National Parks (Kaziranga to Sikhna Jwhwlao), Pobitora & Deepor Beel",
        "ncert": "Assam SEBA Class 9–10 Geography · Assam Forest Dept & Shankar IAS Environment",
        "keywords": ["kaziranga", "manas", "orang", "nameri", "dibru-saikhowa", "raimona", "dehing patkai", "sikhna", "pobitora", "deepor beel", "rhino", "gibbon", "golden langur", "wild duck", "feral horse", "wetland", "bird", "wildlife"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Meeting Point of Two Global Hotspots: Assam sits at the junction of the Eastern Himalaya and Indo-Burma biodiversity hotspots—combining tall Brahmaputra alluvial grasslands (ideal for One-Horned Rhinos) with tropical wet evergreen rainforests (Dehing Patkai — 'Amazon of the East') and floodplain beels.",
                    "Why Moderate Floods Help Kaziranga: Monsoon floods flush invasive water hyacinth, restock wetlands with fish, and deposit nutrient silt regenerating tall elephant grass—provided animals have unobstructed corridors across NH-715 into the Karbi Anglong highlands!"
                ]
            },
            {
                "heading": "Assam's National Parks, Sanctuaries & Ramsar Wetland",
                "bullets": [
                    "Kaziranga National Park (UNESCO WHS 1985; Tiger Reserve): Golaghat/Nagaon/Sonitpur/Biswanath. Hosts >2/3rd of the world's Greater One-Horned Rhinoceros (IUCN Vulnerable), Wild Water Buffalo, Eastern Swamp Deer (Barasingha), and high Royal Bengal Tiger density.",
                    "Manas National Park (UNESCO WHS 1985; Biosphere Reserve; Tiger & Elephant Reserve): BTR foothills along Manas River (bordering Bhutan's Royal Manas). Key sanctuary for Pygmy Hog (CR), Golden Langur (EN), Assam Roofed Turtle, and Hispid Hare.",
                    "Nameri (Sonitpur — State Bird White-Winged Wood Duck / Deo Hah & Golden Mahseer), Orang (Darrang/Sonitpur — 'Mini Kaziranga' on north bank), Dibru-Saikhowa (Tinsukia/Dibrugarh — Biosphere Reserve, Feral Horses & Gangetic River Dolphin).",
                    "Newest National Parks: Raimona (Kokrajhar/BTR — Golden Langur, transboundary with Bhutan), Dehing Patkai (Dibrugarh/Tinsukia — lowland rainforest, Hoolock Gibbon [India's ONLY ape!] & Clouded Leopard), and Sikhna Jwhwlao (Kokrajhar/Chirang, BTR).",
                    "Pobitora Wildlife Sanctuary (Morigaon — world's highest density of One-Horned Rhinos!) & Deepor Beel (Kamrup Metro — Assam's ONLY Ramsar Wetland, Guwahati's vital stormwater sink & Greater Adjutant Stork/Hargila habitat)."
                ]
            },
            {
                "heading": "Prelims Traps & State Symbols",
                "bullets": [
                    "Trap 1 — Assam State Symbols: Animal = One-Horned Rhino; Bird = White-Winged Wood Duck (Deo Hah); Tree = Hollong; Flower = Foxtail Orchid (Kopou Phul); Aquatic Animal = Gangetic River Dolphin (Xihu).",
                    "Trap 2 — Biosphere Reserves in Assam: ONLY TWO—Manas and Dibru-Saikhowa (Kaziranga is a UNESCO World Heritage Site & Tiger Reserve, NOT a Biosphere Reserve!)."
                ]
            }
        ]
    },

    # =========================================================================
    # 3. ASSAM HISTORY (3 Chapters — Ancient, Medieval Ahom & Modern British/Freedom)
    # =========================================================================
    {
        "id": "SA_HIS_ANCIENT_KAMARUPA",
        "subj": "Assam Static History",
        "pillar": "Ancient & Early Medieval Assam",
        "cluster": "Kamarupa Dynasties & Early Kingdoms",
        "staticType": "concepts",
        "title": "Ancient Kamarupa (Varman, Salastambha & Pala Dynasties), Pragjyotisha & Inscriptions",
        "ncert": "Assam SEBA Class 9–10 History · Edward Gait / S.L. Baruah (Comprehensive History of Assam)",
        "keywords": ["kamarupa", "pragjyotisha", "varman", "bhaskaravarman", "pushyavarman", "salastambha", "pala", "hiuen tsang", "xuanzang", "allahabad pillar", "narakasura", "bhagadatta", "koch", "chutia", "kachari"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "From Mythic Pragjyotisha to Historical Kamarupa: Ancient Assam appears in the Mahabharata (King Bhagadatta fighting at Kurukshetra) and Kalika Purana as Pragjyotisha ('City of Eastern Astrology'), while the first authentic epigraphic mention of 'Kamarupa' appears as a frontier kingdom in Samudragupta's 4th-century Allahabad Pillar Inscription!",
                    "Why Bhaskaravarman Is Iconic: Kamarupa's greatest ancient ruler (7th century CE) forged a historic alliance with Emperor Harshavardhana of Kannauj and welcomed Chinese pilgrim Xuanzang (Hiuen Tsang), whose travelogue *Si-Yu-Ki* gives the earliest eyewitness account of Assam's lush climate, culture, and tolerance!"
                ]
            },
            {
                "heading": "Three Major Dynasties of Kamarupa & Contemporaries",
                "bullets": [
                    "1. Varman Dynasty (c. 350–650 CE, Capital: Pragjyotishpura): Founded by Pushyavarman. Mahendravarman performed Ashvamedha sacrifices. Bhaskaravarman (last & greatest, unmarried — 'Kumara Raja') issued Dubi & Nidhanpur Copper Plate grants and attended Harsha's Prayag/Kannauj Assemblies.",
                    "2. Salastambha / Mlechchha Dynasty (c. 655–900 CE, Capital: Haruppeswara / Tezpur): Founded by Salastambha; Harjaravarman issued the famous Rock Inscription at Tezpur (regulating boat traffic on Brahmaputra!).",
                    "3. Pala Dynasty of Kamarupa (c. 900–1100 CE, Capital: Durjaya / Guwahati): Founded by Brahmapala (elected by people — distinct from Bengal's Palas!); Ratnapala & Dharmapala built temples (Madan Kamdev — 'Khajuraho of Assam'!).",
                    "Pre-Ahom / Contemporary Medieval Kingdoms: Chutia Kingdom (Upper Assam, Sadiya — Sati Sadhani), Dimasa-Kachari Kingdom (Dimapur → Maibang → Khaspur), and Koch Kingdom (Western Assam/Kamata — Biswa Singha, Nara Narayan & legendary general Chilarai / Sukladhwaj, patron of Sankardev!)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Epigraphs",
                "bullets": [
                    "Trap 1 — Earliest Epigraphic Record in Assam: Umachal Rock Inscription (5th century CE, Nilachal Hill, Guwahati) of Surendravarman (Mahendravarman), recording a cave temple for Balabhadra Swamin!",
                    "Trap 2 — Bakhtiyar Khalji's Defeat (1206 CE): Recorded in the Kanai-Boroxiboa Rock Inscription (North Guwahati) — Turkish invader Bakhtiyar Khalji's army was annihilated in Kamarupa!"
                ]
            }
        ]
    },
    {
        "id": "SA_HIS_MEDIEVAL_AHOM",
        "subj": "Assam Static History",
        "pillar": "Medieval Assam (1228–1826)",
        "cluster": "Ahom Kingdom, Paik System & Charaideo Moidams",
        "staticType": "concepts",
        "title": "Ahom Kingdom (1228–1826): Sukaphaa, Paik System, Battle of Saraighat (Lachit) & Moidams",
        "ncert": "Assam SEBA Class 9–10 History · S.L. Baruah · Assampedia",
        "keywords": ["ahom", "sukaphaa", "lachit", "saraighat", "moidam", "charaideo", "paik", "buranji", "rudra singha", "gadadhar", "joymoti", "moamoria", "yandabo", "borbarua", "borphukan"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Ahom Rule Lasted 600 Years (Outlasting Both Delhi Sultanate & Mughals!): Founder Chaolung Sukaphaa crossed the Patkai Hills from Mong Mao (Yunnan/Shan) in 1228 CE with ~9,000 followers and built 'Bor Asom' through assimilation and intermarriage rather than forced subjugation.",
                    "How the Paik System Worked Like Universal Civic Duty: Instead of heavy cash land taxes, every able-bodied non-noble male ('Paik', ages 15–50) was grouped into squads ('Gots' of 4, later 3) where 1 member served the state in rotation (farming royal fields, building roads/dams, or fighting wars) while the others tended his farm—letting the Ahoms mobilize a huge army overnight without a costly standing army!"
                ]
            },
            {
                "heading": "Administration, Iconic Rulers, Military & Monuments",
                "bullets": [
                    "Ahom Governance Hierarchy: King ('Swargadeo') advised by 3 Great Counsellors ('Patra Mantris' — Burhagohain, Borgohain, Borpatragohain [created by Suhungmung]). Pratap Singha (Susengphaa) created the posts of Borbarua (Head of Executive/Judiciary east of Kaliabor) and Borphukan (Viceroy of Lower Assam, HQ Guwahati), while Momai Tamuli Borbarua reorganized the Paik & Khel system.",
                    "Battle of Saraighat (1671): Legendary naval victory on the Brahmaputra led by Lachit Borphukan (under Swargadeo Chakradhwaj Singha/Udayaditya Singha) defeating Mughal Rajput general Ram Singh I—cemented Ahom sovereignty over Guwahati (followed by final Battle of Itakhuli, 1682!).",
                    "Golden Age — Rudra Singha (1696–1714): Built Rang Ghar precursor/Joysagar Tank/Sivasagar monuments, encouraged Sanskrit/Assamese art, and planned a pan-NE confederacy; Siva Singha & Queen Phuleswari/Ambika built Sivasagar Sivadol, Talatal Ghar, and Kareng Ghar.",
                    "Charaideo Moidams (UNESCO World Heritage Site, July 2024): Hemispherical earthen royal burial vaults ('Pyramids of Assam') in Charaideo (Sukaphaa's first permanent capital, 1253)—Northeast India's first Cultural WHS.",
                    "Decline: Moamoria Rebellion (1769–1805, Mayamara Vaishnava uprising against royal persecution) weakened the state → Burmese Invasions ('Manor Din', 1817–24) → Treaty of Yandabo (24 Feb 1826) ended Ahom rule."
                ]
            },
            {
                "heading": "Prelims Traps & Key Dates",
                "bullets": [
                    "Trap 1 — Asom Divas (2 December) vs. Lachit Divas (24 November): 2 Dec marks Sukaphaa's 1228 arrival; 24 Nov celebrates Lachit Borphukan's birth anniversary; Sati Joymoti Divas is 27 March.",
                    "Trap 2 — First Ahom King to Adopt Hindu Title 'Swarganarayan': Suhungmung (Dihingia Raja, 1497–1539), who also conducted the first census and annexed Chutia & Kachari territories!"
                ]
            }
        ]
    },
    {
        "id": "SA_HIS_MODERN_FREEDOM",
        "subj": "Assam Static History",
        "pillar": "Modern Assam & Freedom Movement",
        "cluster": "British Rule, Peasant Uprisings & Freedom Icons",
        "staticType": "concepts",
        "title": "Modern Assam (1826–1947): Treaty of Yandabo, Peasant Revolts & Freedom Struggle Icons",
        "ncert": "Assam SEBA Class 10 History (Partition of Bengal to Freedom in Assam) · Assampedia",
        "keywords": ["yandabo", "maniram dewan", "piyoli phukan", "phulaguri", "patharughat", "kanaklata", "kushal konwar", "gopinath bordoloi", "tarun ram phukan", "gomdhar konwar", "grouping plan", "freedom fighter", "1857"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "From 'Saviour' to Colonial Exploiter: The British entered Assam in 1824 claiming to rescue it from Burmese invasions, but after the Treaty of Yandabo (1826) annexed Assam for its lucrative Tea, Oil, Coal, and Timber—sparking fierce local resistance long before the 1857 Revolt!",
                    "Why Gopinath Bordoloi Is Called 'Lokapriya' & 'Architect of Modern Assam': In 1946, the British Cabinet Mission's 'Grouping Plan' proposed clubbing Assam into Muslim-majority Group C with Bengal—Bordoloi (backed by Mahatma Gandhi) fiercely fought and defeated the Grouping Plan, keeping Assam within India!"
                ]
            },
            {
                "heading": "Timeline of Resistance, Peasant Uprisings & National Movement",
                "bullets": [
                    "Early Rebellions & 1857: Gomdhar Konwar (1828, 1st revolt against British in Assam) & Piyoli Phukan (1830). In 1857, Maniram Dewan (Assam's 1st Indian tea planter!) & Piyoli Barua conspired to restore Kandarpeswar Singha—hanged publicly at Jorhat on 26 February 1858!",
                    "Agrarian / Peasant Uprisings (Rayat Mel): Phulaguri Dhawa (Oct 1861, Nagaon — 1st peasant uprising in Assam against poppy cultivation ban & proposed betel-nut tax); Patharughat Uprising ('Jallianwala Bagh of Assam', 28 January 1894, Darrang — 140+ unarmed peasants shot dead protesting 70–80% land revenue hike!); Lachima & Rangia revolts (1893–94).",
                    "Political Awakening: Jorhat Sarbajanik Sabha (1884, Jagannath Barooah — 1st political org of Assam), Assam Association (1903, Manik Chandra Barooah — merged into Assam Pradesh Congress Committee in 1921!).",
                    "Gandhian Era & Quit India (1942): Gandhi visited Assam 4 times (first in 1921); Pandu INC Session (1926, Guwahati). In 1942 Quit India Movement, 17-year-old Kanaklata Barua & Mukunda Kakati were martyred hoisting the tricolour at Gohpur Police Station (20 Sept 1942); Kushal Konwar was hanged in Jorhat Jail (15 June 1943 — ONLY martyr hanged in India during Quit India!) over the Sarupathar train derailment; Bhogeswari Phukanani martyred at Berhampur."
                ]
            },
            {
                "heading": "Prelims Traps & Key Milestones",
                "bullets": [
                    "Trap 1 — Assamese Language Restoration (1873): British imposed Bengali in Assam courts/schools in 1836; relentless struggle by Anandaram Dhekial Phukan & American Baptist Missionaries (Nathan Brown, Miles Bronson — *Orunodoi* 1846!) restored Assamese in 1873.",
                    "Trap 2 — Sylhet Referendum (July 1947): Separated Sylhet district into East Pakistan while Karimganj (now Sribhumi) remained in Assam."
                ]
            }
        ]
    },

    # =========================================================================
    # 4. ASSAM LITERATURE & BOOKS (3 Chapters — Dedicated Subject!)
    # =========================================================================
    {
        "id": "SA_LIT_EARLY_VAISHNAVA",
        "subj": "Assam Static Literature",
        "pillar": "Classical & Medieval Literature",
        "cluster": "Charyapada, Pre-Sankardeva, Vaishnavite & Buranjis",
        "staticType": "concepts",
        "title": "Early Assamese Literature (Charyapada, Madhava Kandali), Sankardeva–Madhavdeva & Buranjis",
        "ncert": "Maheswar Neog / Birinchi Kumar Barua (History of Assamese Literature) · Assam SEBA",
        "keywords": ["charyapada", "madhava kandali", "saptakanda ramayana", "kirtan ghosa", "naam ghosa", "buranji", "brajavali", "bhattadeva", "katha gita", "ankiya naat", "borgeet", "sankardev", "madhavdev", "hema saraswati"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Assamese Won 'Classical Language' Status (Oct 2024): Assamese possesses an unbroken literary pedigree stretching over 1,500 years—from 8th–12th century *Charyapada* mystic songs and the FIRST vernacular translation of Valmiki's Ramayana in North India (Madhava Kandali, 14th c.!), to India's earliest secular prose chronicles (*Buranjis*)!",
                    "What Made Bhattadeva Revolutionary: In the 16th century, when almost all Indian religious literature was written in verse, Bhattadeva ('Father of Assamese Prose') translated the Bhagavad Gita (*Katha Gita*) and Bhagavata (*Katha Bhagavata*) into lucid vernacular PROSE—centuries before prose became standard elsewhere in India!"
                ]
            },
            {
                "heading": "Milestone Books & Authors (Pre-Modern Canon)",
                "bullets": [
                    "Pre-Sankardeva Era (13th–15th c.): Hema Saraswati (*Prahlada Charita* — earliest dated Assamese narrative poem), Harihara Vipra, Kaviratna Saraswati, and Madhava Kandali (*Saptakanda Ramayana*, 14th c., patronized by Barahi king Mahamanikya — later completed by Sankardeva [Uttara Kanda] & Madhavdeva [Adi Kanda]!).",
                    "Srimanta Sankardeva (1449–1568): Masterpieces include *Kirtan Ghosa* (sacred anthology), *Dashama* (Bhagavata translation), *Gunamala* (pocket essence of Bhagavata composed in one night for Koch king Nara Narayan!), *Borgeets* (noble devotional songs), and 6 *Ankiya Naats* (*Chihnayatra* [1st play, 1468], *Patni Prasad*, *Kaliya Daman*, *Keli Gopal*, *Rukmini Haran*, *Parijat Haran*, *Ram Vijay*) written in Brajavali.",
                    "Sri Sri Madhavdeva (1489–1596): *Naam Ghosa* ('Hazari Ghosa' — 1,000 devotional verses), *Bhakti Ratnavali*, 157 *Borgeets*, and *Jhumuras* (short plays like *Chordhara*, *Pimpara Guchuwa*).",
                    "Ahom Era Secular Literature & Buranjis: *Buranjis* (literally 'a store that teaches the ignorant' in Tai-Ahom — objective historical chronicles initially in Tai-Ahom, later Assamese, e.g., *Deodhai Asam Buranji*, *Tungkhungia Buranji* by Srinath Duara Barbarua); *Hastividyarnava* (1734 illustrated treatise on elephants by Sukumar Barkaith, paintings by Dilbar & Dosai under Queen Ambika!)."
                ]
            },
            {
                "heading": "Prelims Traps & Landmark Firsts",
                "bullets": [
                    "Trap 1 — Father of Assamese Prose: Baikunthanatha Bhagavata Bhattacharya (Bhattadeva) — author of *Katha Gita* and *Katha Bhagavata*.",
                    "Trap 2 — Hastividyarnava: Commissioned by Ahom King Siva Singha & Queen Ambika (1734), authored by Sukumar Barkaith (NOT Sankardeva!)."
                ]
            }
        ]
    },
    {
        "id": "SA_LIT_JONAKI_MODERN",
        "subj": "Assam Static Literature",
        "pillar": "Modern Assamese Literature & Books",
        "cluster": "Orunodoi, Jonaki Era & Landmark Books",
        "staticType": "concepts",
        "title": "Orunodoi Era, Jonaki Romanticism (Bezbaroa Trinity) & Landmark Assamese Books",
        "ncert": "Birinchi Kumar Barua / Satyendranath Sarma · Assampedia Literature Compendium",
        "keywords": ["orunodoi", "jonaki", "bezbaroa", "lakshminath", "hemchandra barua", "hem kosha", "chandra kumar", "padmanath gohain", "rajani kanta", "miri jiyori", "banhi", "ramdhenu", "literature", "book"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "How a Tiny Magazine Saved a Language: When the British replaced Assamese with Bengali in 1836, the Baptist monthly *Orunodoi* (published from Sivasagar, 1846) and later *Jonaki* (published by Assamese students in Calcutta, 1889) ignited a literary renaissance—modernizing Assamese essays, short stories, novels, and romantic poetry!",
                    "Why 'Trimurti of Jonaki' Matters in Every APSC Paper: Lakshminath Bezbaroa, Chandra Kumar Agarwala, and Hemchandra Goswami formed the *Asamiya Bhasha Unnati Sadhini Sabha* (1888) and launched *Jonaki* (1889), ushering in modern Assamese literature."
                ]
            },
            {
                "heading": "Must-Know Authors & Landmark Books (APSC Direct Hits)",
                "bullets": [
                    "Orunodoi Era (1846–1889): *Orunodoi* (1st Assamese newspaper/magazine, 1846, Nathan Brown); Anandaram Dhekial Phukan (*A Few Remarks on the Assamese Language*); Gunabhiram Barua (*Ram-Navami* — 1st modern social play advocating widow remarriage, *Asam Buranji*); Hemchandra Barua (*Hem Kosha* — 1st etymological Assamese dictionary, 1900; *Kaniyar Kirtan* — satire against opium!).",
                    "Jonaki Era (1889–1930s): Lakshminath Bezbaroa ('Rasaraj' / 'Sahityarathi' — *Burhi Aair Sadhu*, *Kripabar Barbaruar Kakatar Topola*, *Mor Jivan Sowaran*, *O Mor Apunar Desh* [State Anthem!], *Banhi* magazine); Chandra Kumar Agarwala (*Pratima*, *Bon Kunwari* — 1st romantic poem); Hemchandra Goswami (*Priyatamar Chithi* — 1st Assamese sonnet!); Padmanath Gohain Baruah (*Bhanumati* — 1st Assamese novel, 1890; 1st President of Asam Sahitya Sabha, 1917!); Rajanikanta Bordoloi ('Upanyas Samrat' — *Miri Jiyori* [1st novel on tribal/Mising life!], *Manomati*).",
                    "Ramdhenu & Post-Independence Era: *Ramdhenu* magazine (1950s, ed. Birendra Kumar Bhattacharyya) birthed modern psychological realism; Syed Abdul Malik (*Aghari Atmar Kahini*, *Surujmukhir Swapna*); Navakanta Barua (*Kokadeutar Har*); Jogesh Das (*Dawar Aru Nai*); Birinchi Kumar Barua (*Jivanar Batat*, *Seuji Patar Kahini*)."
                ]
            },
            {
                "heading": "Prelims Traps — Famous 'Firsts' in Assamese Books",
                "bullets": [
                    "First Printed Assamese Book: *Dharmapustak* (Bible translation by Atmaram Sarma, Serampore, 1813); First Assamese Dictionary: Miles Bronson's (1867), First Etymological Dictionary: *Hem Kosha* (Hemchandra Barua, 1900).",
                    "First Assamese Novel: *Bhanumati* (Padmanath Gohain Baruah, 1890); First Modern Play: *Ram-Navami* (Gunabhiram Barua, 1857); First Assamese Sonnet: *Priyatamar Chithi* (Hemchandra Goswami)."
                ]
            }
        ]
    },
    {
        "id": "SA_LIT_ICONS_SABHAS",
        "subj": "Assam Static Literature",
        "pillar": "Literary Laureates & Institutions",
        "cluster": "Jnanpith, Sahitya Akademi & Literary Bodies",
        "staticType": "institutions",
        "title": "Jnanpith & Sahitya Akademi Laureates of Assam, Homen Borgohain, Classical Language & Sahitya Sabhas",
        "ncert": "Sahitya Akademi / Asam Sahitya Sabha & Bodo Sahitya Sabha Archives · Assampedia",
        "keywords": ["jnanpith", "sahitya akademi", "birendra kumar bhattacharyya", "mamoni raisom", "indira goswami", "nilmani phookan", "homen borgohain", "bhabendra nath saikia", "sahitya sabha", "bodo sahitya", "classical language", "author", "poet", "litterateur"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Assam's Literary Laureates as Social Conscience: Assam's greatest modern writers didn't write in ivory towers—Birendra Kumar Bhattacharyya chronicled the 1942 Quit India struggle, Mamoni Raisom Goswami gave voice to marginalized widows and mediated peace, Homen Borgohain combined fearless journalism with existential fiction, and Nilmani Phookan elevated Assamese poetry to global symbolism.",
                    "Role of Sahitya Sabhas: Asam Sahitya Sabha (est. 1917) and Bodo Sahitya Sabha (est. 1952) are grassroots cultural parliaments shaping language policy, dictionary publishing, and literary unity across Assam."
                ]
            },
            {
                "heading": "Jnanpith Winners, Modern Masters & Literary Bodies",
                "bullets": [
                    "Three Jnanpith Awardees from Assam: (1) Birendra Kumar Bhattacharyya (1979 — *Mrityunjay*, 1st Assamese Jnanpith; also *Iyaruingam* — Sahitya Akademi 1961 on Tangkhul Naga life!); (2) Mamoni Raisom Goswami / Indira Goswami (2000 — *Mamore Dhora Tarowal* [Sahitya Akademi 1982], *Dantal Hatir Uye Khowa Howda*, *Chinnamastar Manuhjon*); (3) Nilmani Phookan (56th Jnanpith, 2021 — *Kobita* [Sahitya Akademi 1981], modernist imagery poet).",
                    "Other Pillars Frequently in News: Homen Borgohain (1932–2021 — *Pita Putra* [Sahitya Akademi 1978], *Halodhiya Choraye Baodhan Khai*, *Matsyagandha*, *Astarag*, former Asam Sahitya Sabha President); Bhabendra Nath Saikia (*Sringkhal* [Sahitya Akademi 1976], *Sandhyarag*, *Agnisnaan*); Jatindra Nath Duwara (1st Sahitya Akademi winner in Assamese, 1955 for *Bon Phul*!); Nalinibala Devi (1st woman President of Asam Sahitya Sabha, 1954; *Alakananda*).",
                    "Bodo Literature & Sahitya Sabhas: Asam Sahitya Sabha (founded Dec 1917 at Sivasagar; 1st President Padmanath Gohain Baruah; HQ Chandrakanta Handique Bhawan, Jorhat). Bodo Sahitya Sabha (founded 16 Nov 1952 at Basugaon; 1st President Joybhadra Hagjer; Bodo added to 8th Schedule via 92nd Amendment, 2003!).",
                    "Assamese Classical Language Recognition (3 October 2024): Union Cabinet conferred Classical Language status on Assamese (alongside Bengali, Marathi, Pali, Prakrit), opening Centre of Excellence funding & global academic chairs."
                ]
            },
            {
                "heading": "Prelims Traps & High-Yield Pairs",
                "bullets": [
                    "Trap 1 — First Sahitya Akademi Award in Assamese: Jatindra Nath Duwara (*Bon Phul*, 1955) — NOT Lakshminath Bezbaroa!",
                    "Trap 2 — Three Jnanpith Awardees: Birendra Kumar Bhattacharyya (1979), Mamoni Raisom Goswami (2000), and Nilmani Phookan (2021) — remember their exact award years & books!"
                ]
            }
        ]
    },

    # =========================================================================
    # 5. ASSAM ART & CULTURE (2 Chapters)
    # =========================================================================
    {
        "id": "SA_CUL_SATRA_CINEMA",
        "subj": "Assam Static Culture",
        "pillar": "Vaishnavite Heritage & Performing Arts",
        "cluster": "Satras, Sattriya, Cinema & Theatre",
        "staticType": "concepts",
        "title": "Neo-Vaishnavism (Satra, Namghar, Bhaona, Sattriya), Assam Cinema & Mobile Theatre",
        "ncert": "Assam SEBA History & Culture · Nitin Singhania (Sattriya) · Assampedia",
        "keywords": ["satra", "namghar", "bhaona", "sattriya", "sankardev", "madhavdev", "joymoti", "jyoti prasad", "bhupen hazarika", "bishnu rabha", "cinema", "film", "theatre", "bhramyaman", "zubeen"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Namghar as Assam's Original Community Hall: Founded by Srimanta Sankardeva, the village Namghar wasn't merely a temple—it served as prayer hall, theatre stage (*Bhaona*), panchayat dispute-resolution forum, and community library open to all castes and tribes!",
                    "Assam's Pioneering Cinema & Mobile Theatre: Assam made its first talkie (*Joymoti*, 1935 by Jyoti Prasad Agarwala) just 4 years after India's first talkie (*Alam Ara*, 1931!), and invented India's unique *Bhramyaman* (Mobile Theatre, 1963 by Achyut Lahkar — Nataraj Theatre, Pathsala!) touring entire villages with dual revolving stages!"
                ]
            },
            {
                "heading": "Core Performing Arts & Cultural Landmarks",
                "bullets": [
                    "Satra & Four Samhatis: Monastic centres preserving Neo-Vaishnavite arts (e.g., Barpeta, Bordowa/Batadrava [Sankardeva's birthplace!], and Majuli's Auniati, Kamalabari, Dakhinpat, Samaguri [famous for Mukha/Mask-making!]). Post-Sankardeva split into 4 Samhatis: Brahma, Purusha, Nika, and Kala.",
                    "Sattriya Dance: Introduced by Sankardeva in 15th c. as part of *Ankiya Naat*; recognized by Sangeet Natak Akademi as India's 8th Classical Dance on 15 November 2000; accompanied by *Khol* (drum), *Bhortal* (cymbals), and *Borgeet*.",
                    "Pioneers of Assamese Cinema & Music: Jyoti Prasad Agarwala ('Rupkonwar' — *Joymoti* 1935, *Indramalati* 1939, *Jyoti Sangeet*; Silpi Divas 17 Jan); Bishnu Prasad Rabha ('Kalaguru' — *Rabha Sangeet*, revolutionary artist; Rabha Divas 20 June); Dr. Bhupen Hazarika ('Sudhakantha', Dadasaheb Phalke 1992, Bharat Ratna 2019 — *Bistirna Parore*, *Manuhe Manuhar Babe*); Jahnu Barua (*Halodhiya Choraye Baodhan Khai* — National Award Best Feature Film 1988!)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Facts",
                "bullets": [
                    "Trap 1 — Sattriya Recognition Year: 15 November 2000 (by Sangeet Natak Akademi) — latest addition to India's 8 Classical Dances.",
                    "Trap 2 — Father of Assam Mobile Theatre: Achyut Lahkar (Nataraj Theatre, Pathsala, 1963)."
                ]
            }
        ]
    },
    {
        "id": "SA_CUL_FESTIVALS_GI",
        "subj": "Assam Static Culture",
        "pillar": "Folk, Tribal & Craft Heritage",
        "cluster": "Bihu, Tribal Festivals & Assam GI Crafts",
        "staticType": "acts",
        "title": "Bihu, Tribal Festivals (Bagurumba, Ali-Aye-Ligang, Jhumoir) & Assam GI Crafts (Muga, Gamosa, Bell Metal)",
        "ncert": "Assampedia Cultural Compendium · DPIIT GI Registry (Assam)",
        "keywords": ["bihu", "bodo", "bagurumba", "mising", "ali aye ligang", "karbi", "rongker", "jhumoir", "tea tribe", "gamosa", "muga", "sualkuchi", "jaapi", "bell metal", "sarthebari", "majuli mask", "gi tag", "festival", "craft"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Bihu Mirrors the Agricultural Calendar: Assam's 3 Bihus aren't tied to any single religion—they celebrate the rice cycle! Bohag/Rongali Bihu (mid-April) welcomes spring sowing & New Year; Kati/Kongali Bihu (mid-Oct) lights earthen lamps (*Akash Banti*) praying for ripening paddy during lean months; Magh/Bhogali Bihu (mid-Jan) feasts around *Meji* bonfires after the winter harvest!",
                    "Why Muga Silk Is Called 'Golden Silk of Assam': Produced by the semi-domesticated silkworm *Antheraea assamensis* feeding on Som & Soalu trees, Muga's natural golden sheen actually grows BRIGHTER with every wash—Assam's 1st GI Tag product (2007)!"
                ]
            },
            {
                "heading": "Tribal Festivals & Assam's Major GI-Tagged Treasures",
                "bullets": [
                    "Major Tribal & Community Festivals: Bodo — *Bwisagu* (spring) & *Bagurumba* ('Butterfly Dance', performed with Kham, Sifung, Serja) + *Kherai* (Bathouism); Mising — *Ali-Aye-Ligang* (1st Wednesday of Fagun, spring sowing dance *Gumrag*); Karbi — *Rongker* (community well-being) & *Chomangkan* (ancestral ritual); Tiwa — *Jonbeel Mela* (Morigaon — Asia's iconic living BARTER trade fair!) & *Wansuwa*; Dimasa — *Bushu Dima*; Rabha — *Baikho*; Deori — *Bisu*; Tea Tribes — *Karam Puja* & *Jhumoir* dance.",
                    "Assam's Signature GI Tags (30+ items!): Muga Silk of Assam (1st GI, 2007 — Sualkuchi 'Manchester of Assam'), Assam Orthodox Tea, Assam Karbi Anglong Ginger, Tezpur Litchi, Joha Rice, Boka Chaul (magic mud rice eaten without cooking!), Kaji Nemu (State Fruit!), Judima (Dimasa rice wine — 1st traditional brew of NE to get GI!), Asomiya Gamosa, Majuli Mask-making & Manuscript Painting, Assam Jaapi, Sarthebari Bell Metal Craft, Asharikandi Terracotta, Bodo Dokhona/Aronai/Eri Silk/Kham/Sifung."
                ]
            },
            {
                "heading": "Prelims Traps & State Symbols",
                "bullets": [
                    "Trap 1 — Assam State Fruit: Kaji Nemu (GI-tagged aromatic Assam lemon, declared State Fruit in 2024!).",
                    "Trap 2 — Jonbeel Mela (Tiwa Community, Morigaon): Held right after Magh Bihu under the Gobha King—famous for continuing ancient BARTER exchange between hill and plains communities!"
                ]
            }
        ]
    },

    # =========================================================================
    # 6. ASSAM ECONOMY & GOVERNANCE (2 Chapters)
    # =========================================================================
    {
        "id": "SA_ECO_TEA_OIL_CHIPS",
        "subj": "Assam Static Economy",
        "pillar": "Resources, Industry & Agriculture",
        "cluster": "Tea, Hydrocarbons, Bamboo & Semiconductors",
        "staticType": "concepts",
        "title": "Assam Economy Core: Tea Industry, 4 Oil Refineries, Bamboo Bio-Ethanol & Jagiroad Semiconductors",
        "ncert": "Economic Survey of Assam · Assam SEBA Class 10 Economics · APSC GS Paper V",
        "keywords": ["assam tea", "digboi", "numaligarh", "nrl", "refinery", "jagiroad", "semiconductor", "bamboo", "advantage assam", "oil", "gas", "silk", "agriculture", "paddy", "mustard", "gsdp"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Assam's 200-Year Industrial Evolution: In 1823, Robert Bruce discovered indigenous tea (*Camellia sinensis var. assamica*) via Singpho chief Bisa Gam; in 1901, Digboi became Asia's oldest operating oil refinery. Today, Assam is pivoting from primary commodities (tea/crude oil) into high-tech manufacturing (Tata's ₹27,000 Cr Semiconductor OSAT plant at Jagiroad and India's 1st bamboo 2G bio-ethanol refinery at Numaligarh!)."
                ]
            },
            {
                "heading": "Key Economic Sectors & Industrial Milestones",
                "bullets": [
                    "Tea Industry: Assam produces >50% of India's total tea (~650+ million kg/yr) across Upper Assam, Barak Valley, and North Bank; Guwahati Tea Auction Centre (GTAC, est. 1970) is one of the world's largest CTC tea auction hubs; Small Tea Growers (STGs) now contribute ~50% of production.",
                    "Hydrocarbons & 4 Refineries of Assam: (1) Digboi (IOCL, 1901 — Asia's oldest); (2) Guwahati/Noonmati (IOCL, 1962 — India's 1st public-sector refinery!); (3) Bongaigaon (IOCL, 1974); (4) Numaligarh Refinery Limited (NRL, 1999 — 'Assam Accord Refinery', now running India's 1st bamboo-based 2G bio-ethanol plant with Finland's Chempolis!).",
                    "Tata Electronics OSAT Plant (Jagiroad, Morigaon): ₹27,000 Cr greenfield semiconductor assembly & testing facility (capacity ~48 million chips/day for automotive, EV, telecom, AI) — positioning Assam in India's Semiconductor Mission.",
                    "Agriculture & Allied: Rice (Sali, Ahu, Boro), Mustard, Arecanut, Bamboo, Eri/Muga/Pat Silk (Sualkuchi), and Dairy/Fishery initiatives (APART — World Bank-assisted agribusiness transformation)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Facts",
                "bullets": [
                    "Trap 1 — Assam Accord Refinery: Numaligarh Refinery Limited (NRL, Golaghat) was established specifically to fulfill the Assam Accord (1985)!",
                    "Trap 2 — Tocklai Tea Research Institute (Jorhat, est. 1911): World's oldest and largest tea research institute!"
                ]
            }
        ]
    },
    {
        "id": "SA_ECO_LAND_WELFARE_INFRA",
        "subj": "Assam Static Economy",
        "pillar": "Land Governance, Connectivity & Welfare",
        "cluster": "Basundhara, e-Khazna, Act East Infra & Schemes",
        "staticType": "acts",
        "title": "Assam Land Reforms (Basundhara / e-Khazna), Act East Connectivity & Flagship State Welfare Schemes",
        "ncert": "Assam Land & Revenue Regulation, 1886 · Economic Survey of Assam · APSC GS Paper V",
        "keywords": ["basundhara", "khazna", "land revenue", "orunodoi", "nijut moina", "gunotsav", "amrit brikshya", "doloo", "airport", "bogibeel", "dhola sadiya", "nw-2", "assam budget", "welfare", "scheme"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Mission Basundhara & e-Khazna Transform Everyday Life: Historically, mutations, converting Periodic Patta (Eksoniya) to permanent Myadi Patta, and paying land revenue ('khazna') took years of visits to circle offices. Mission Basundhara & mandatory e-Khazna put land records, boundary demarcation, and tax receipts directly online—curbing middlemen and protecting indigenous land rights.",
                    "Targeted Human Capital Schemes: Orunodoi puts cash directly into the bank account of the female head of household, while Nijut Moina pays monthly stipends to girls from Class 11 through PG—simultaneously fighting child marriage and raising female higher-education enrolment!"
                ]
            },
            {
                "heading": "Land Governance, Strategic Infra & Welfare Pillars",
                "bullets": [
                    "Land Revenue Architecture: Governed by Assam Land and Revenue Regulation, 1886 (Chapter X protects Tribal Belts & Blocks!). Mission Basundhara (1.0, 2.0, 3.0) settles Myadi Patta for indigenous landless families, non-cadastral (NC) villages, tea-tribe/ex-tea-garden communities, and public institutions; e-Khazna digitizes land revenue payments.",
                    "Act East Connectivity & Bridges: National Waterway-2 (Brahmaputra: Sadiya–Dhubri, 891 km — Pandu multimodal terminal); Bhupen Hazarika Setu (Dhola–Sadiya, 9.15 km on Lohit); Bogibeel Bridge (4.94 km — India's longest rail-cum-road bridge!); Dhubri–Phulbari Bridge (under construction, ~19 km); Guwahati Lokpriya Gopinath Bordoloi International Airport (new terminal) & proposed Doloo Greenfield Airport (Cachar, Barak Valley).",
                    "Flagship Assam Welfare Schemes: Orunodoi (monthly DBT to women-headed families for nutrition/healthcare), Nijut Moina (monthly education stipends for girls — ₹1,000 HS, ₹1,250 UG, ₹2,500 PG), Gunotsav (statewide school quality grading), Amrit Brikshya Andolan (mass commercial tree plantation), Swanirbhar Naari (direct handloom procurement from weavers), and Mukhya Mantri Atmanirbhar Asom Abhijan (youth entrepreneurship seed support)."
                ]
            },
            {
                "heading": "Prelims Traps & APSC Mains Angle",
                "bullets": [
                    "Trap 1 — Tribal Belts & Blocks: Protected under Chapter X of the Assam Land and Revenue Regulation, 1886 (inserted in 1947) restricting land transfer to non-notified classes.",
                    "Trap 2 — National Waterway-2 vs. NW-16: NW-2 is the Brahmaputra (Sadiya–Dhubri, 891 km); NW-16 is the Barak River (Lakhipur–Bhanga, 121 km)!"
                ]
            }
        ]
    },
]
