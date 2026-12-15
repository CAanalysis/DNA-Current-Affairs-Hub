#!/usr/bin/env python3
"""
Build Static_DNA dataset (`static_data.js`) automatically from `data.js`.

Extracts evergreen static portions (Constitutional Articles, Acts, Schemes,
Institutions, Geography/Ecology, Science & Tech concepts, History & Assam Static)
from all National & Assam Current Affairs topics, consolidates recurring concepts
with `In News N×` frequency counts, attaches NCERT / Assam SEBA textbook chapters,
and builds two-way `CA <-> Static` links.
"""

from __future__ import annotations

import datetime
import json
import re
from pathlib import Path
from typing import Any

REPO_DIR = Path(__file__).resolve().parent.parent
DATA_JS_PATH = REPO_DIR / "data.js"
STATIC_JS_PATH = REPO_DIR / "static_data.js"
INDEX_HTML_PATH = REPO_DIR / "index.html"

STATIC_SUBJECT_DEFS = [
    {"key": "Static Polity", "label": "Polity & Constitution"},
    {"key": "Static Economy", "label": "Economy"},
    {"key": "Static Geography", "label": "Geography & Environment"},
    {"key": "Static IR", "label": "IR & Global Bodies"},
    {"key": "Static SciTech", "label": "Science & Tech"},
    {"key": "Static History", "label": "History & Culture"},
    {"key": "Assam Static", "label": "Assam Static (GS V)"},
]

STATIC_TYPE_LABELS = {
    "articles": "Articles & Amendments",
    "acts": "Acts & Schemes",
    "institutions": "Institutions & Bodies",
    "places": "Places, Rivers & Ecology",
    "concepts": "Concepts & Tech",
}

STATIC_EXPLANATIONS = {
    "subjects": {
        "Static Polity": {
            "summary": "Core Constitutional Articles, Amendments, Acts, Federalism, Judiciary, and Governance concepts triggered by 2026 Current Affairs.",
            "points": [
                "Consolidates recurring Prelims & Mains static polity concepts directly linked to news events.",
                "Maps each static concept to NCERT Indian Constitution at Work / Laxmikanth themes and shows every linked CA topic."
            ]
        },
        "Static Economy": {
            "summary": "Monetary policy tools (RBI), Fiscal architecture, Agriculture/MSP, Infrastructure, Trade & Growth concepts extracted from CA.",
            "points": [
                "Separates evergreen economic mechanisms from daily data prints for crisp revision.",
                "Covers RBI instruments, banking regulation, taxation, energy transition, and human capital."
            ]
        },
        "Static Geography": {
            "summary": "Climatology, Physiography, Disasters, Biodiversity, Wetlands, Species & Environmental Conventions extracted from CA.",
            "points": [
                "Groups recurring Ramsar sites, national parks, IUCN species, rivers, and climate treaties into evergreen revision cards.",
                "Links directly to NCERT Class 11–12 Physical Geography & Environment chapters."
            ]
        },
        "Static IR": {
            "summary": "Multilateral groupings (G20, BRICS, ASEAN, QUAD, UN), Treaties, Strategic Corridors & Maritime Doctrines from CA.",
            "points": [
                "Turns recurring international summits and bilateral rows into structured static background cards.",
                "Tracks headquarters, founding history, India's membership, and strategic significance."
            ]
        },
        "Static SciTech": {
            "summary": "Space missions, AI & Quantum tech, Semiconductors, Digital Public Infrastructure, Biotech & Public Health fundamentals.",
            "points": [
                "Distills technical definitions, working principles, and institutional mandates (ISRO, ICMR, MeitY) from news briefings.",
                "High-yield for UPSC/APSC Prelims conceptual statement questions."
            ]
        },
        "Static History": {
            "summary": "Modern Indian History icons, Constitutional legacy, UNESCO sites, Classical Arts, GI Tags & Post-1947 milestones.",
            "points": [
                "Captures timeless historical, cultural, and heritage notes triggered by anniversaries, awards, and excavations.",
                "Mapped to NCERT Themes in Indian History & Art and Culture."
            ]
        },
        "Assam Static": {
            "summary": "High-yield APSC GS Paper V static foundations: Assam Accord, Brahmaputra ecology, Parks, Ahom & Bhakti heritage, and Governance.",
            "points": [
                "Synthesizes static Assam polity, geography, economy, literature, and cultural heritage across Weeks 1–100+.",
                "Mapped to Assam SEBA Class 9–10 Social Science & Elective Geography/History."
            ]
        },
    },
    "pillars": {
        "Constitutional Framework & Rights": {
            "summary": "Articles, Amendments, Fundamental Rights, Delimitation, Federalism, and Parliament.",
            "points": ["Core constitutional architecture frequently tested in UPSC Prelims & GS Paper II."]
        },
        "Laws, Judiciary & Governance": {
            "summary": "Major Parliamentary Acts, Supreme Court doctrines, Local Bodies, and Welfare Schemes.",
            "points": ["Static statutory bodies, legal provisions, and administrative reforms."]
        },
        "Monetary, Banking & Fiscal Core": {
            "summary": "RBI tools, inflation targeting, banking norms, budget, GST, and external sector.",
            "points": ["Conceptual macroeconomics and financial regulation fundamentals."]
        },
        "Real Economy, Agri & Infrastructure": {
            "summary": "Agriculture, MSP, manufacturing, energy transition, logistics, and labour indicators.",
            "points": ["Sectoral economic policies, schemes, and structural growth drivers."]
        },
        "Physical Geography & Disasters": {
            "summary": "Atmosphere, monsoon, cyclones, Himalayan physiography, rivers, and GLOFs.",
            "points": ["NCERT physical geography processes and disaster management mechanisms."]
        },
        "Biodiversity, Parks & Climate Treaties": {
            "summary": "Protected areas, Ramsar wetlands, IUCN species, COP/UNFCCC, and conservation laws.",
            "points": ["High-frequency Prelims environment & ecology static checklist."]
        },
        "Global Groupings & Multilateral Bodies": {
            "summary": "UN organs, G20, BRICS, ASEAN, QUAD, SCO, WTO, IMF, and maritime frameworks.",
            "points": ["Founding treaties, memberships, and India's strategic posture."]
        },
        "Neighbourhood, Treaties & Geopolitics": {
            "summary": "Water treaties, border architecture, bilateral trade pacts (CEPA/FTA), and corridors.",
            "points": ["Evergreen geopolitical context behind India's external relations."]
        },
        "Space, Frontier Tech & Digital Core": {
            "summary": "ISRO launch vehicles, AI, Quantum, Semiconductors, Cyber security, and DPI.",
            "points": ["Core scientific concepts and national tech missions."]
        },
        "Biotech, Health & Defence Tech": {
            "summary": "Genetics, vaccines, AMR, disease control, DRDO missiles, and indigenous defence.",
            "points": ["Applied science, public health fundamentals, and strategic tech."]
        },
        "Modern History & Heritage": {
            "summary": "Freedom movement, reform icons, UNESCO monuments, GI crafts, and living traditions.",
            "points": ["Art, culture, and modern historical background linked to current events."]
        },
        "Assam Polity, History & Culture": {
            "summary": "Assam Accord, Sixth Schedule, Ahom & Vaishnavite legacy, GI crafts, and literary icons.",
            "points": ["Core APSC GS Paper V static heritage and constitutional provisions."]
        },
        "Assam Geography, Ecology & Economy": {
            "summary": "Brahmaputra basin, National Parks, Wetlands, Tea/Silk, Energy, and State Schemes.",
            "points": ["Essential Assam spatial, ecological, and developmental foundations."]
        },
    },
    "clusters": {}
}

# Curated high-yield canonical static anchors (consolidates repeated CA mentions into 1 master static card)
CANONICAL_ANCHORS: list[dict[str, Any]] = [
    # --- POLITY ---
    {
        "id": "S_POL_DELIMITATION",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Parliament, Elections & Delimitation",
        "staticType": "articles",
        "title": "Delimitation, Seat Allocation & Women's Reservation (Art. 81, 82, 170, 334A)",
        "ncert": "NCERT Class 11 Indian Constitution at Work — Ch. 3 & Ch. 5 (Election & Legislature)",
        "keywords": ["delimitation", "article 82", "article 81", "article 170", "article 334a", "women's reservation", "106th amendment", "131st amendment", "132nd amendment", "gerrymandering"],
        "basePoints": [
            "Article 81 & 170: Govern composition and seat allocation of Lok Sabha and State Legislative Assemblies.",
            "Article 82 & 327: Provide for readjustment of constituencies after each census via a Delimitation Act passed by Parliament.",
            "42nd Amendment (1976) & 84th Amendment (2001): Froze inter-state Lok Sabha seat shares based on the 1971 Census to avoid penalizing population-stabilizing states.",
            "106th Amendment Act (2023) / Article 334A: Introduces 33% reservation for women in Lok Sabha and State Assemblies, linked to census and delimitation."
        ]
    },
    {
        "id": "S_POL_PREVENTIVE_DETENTION",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Fundamental Rights & Preventive Detention",
        "staticType": "articles",
        "title": "Preventive Detention, Article 21–22 & National Security Act (NSA), 1980",
        "ncert": "NCERT Class 11 Indian Constitution at Work — Ch. 2 (Rights in the Indian Constitution)",
        "keywords": ["national security act", "preventive detention", "article 22", "article 21", "habeas corpus", "uapa"],
        "basePoints": [
            "Article 21: Guarantees protection of life and personal liberty except according to procedure established by law (expanded via Maneka Gandhi case to due process).",
            "Article 22(3)–(7): Explicitly permits preventive detention with safeguards — Advisory Board review beyond 3 months and right to be informed of grounds.",
            "National Security Act (NSA), 1980: Empowers Central/State governments to detain persons up to 12 months without trial for threats to national security, public order, or essential supplies."
        ]
    },
    {
        "id": "S_POL_ANTIDEFECTION",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Parliament, Elections & Delimitation",
        "staticType": "articles",
        "title": "Anti-Defection Law (10th Schedule) & Parliamentary Whips",
        "ncert": "NCERT Class 11 Indian Constitution at Work — Ch. 5 (Legislature)",
        "keywords": ["anti-defection", "tenth schedule", "10th schedule", "whip", "52nd amendment", "kihoto hollohan", "speaker disqualification"],
        "basePoints": [
            "52nd Constitutional Amendment Act (1985): Added the Tenth Schedule laying down grounds for disqualification of MPs/MLAs on defection.",
            "91st Amendment Act (2003): Removed the 'split' (1/3rd) exception; only a merger of at least 2/3rd legislators is exempted.",
            "Kihoto Hollohan Case (1992): Presiding Officer's decision under the 10th Schedule is subject to judicial review on grounds of mala fides or perversity."
        ]
    },
    {
        "id": "S_POL_FEDERALISM_ART3",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Federalism, States & Governor",
        "staticType": "articles",
        "title": "Article 3 (State Reorganisation & Renaming), Federalism & Role of Governor",
        "ncert": "NCERT Class 11 Indian Constitution at Work — Ch. 7 (Federalism)",
        "keywords": ["article 3", "renaming", "governor", "article 200", "article 356", "federalism", "inter-state council", "sixth schedule", "statehood"],
        "basePoints": [
            "Article 3: Empowers Parliament to form new states, alter boundaries, or change names by simple majority after Presidential reference to the concerned State Legislature (whose view is non-binding).",
            "Governor's Assent (Article 200): Options to assent, withhold, return (non-money bills), or reserve bills for the President's consideration.",
            "Cooperative & Asymmetric Federalism: Balances Union supremacy with special provisions (Articles 371A–J, Fifth & Sixth Schedules)."
        ]
    },
    {
        "id": "S_POL_JUDICIARY",
        "subj": "Static Polity",
        "pillar": "Laws, Judiciary & Governance",
        "cluster": "Judiciary & Constitutional Bodies",
        "staticType": "institutions",
        "title": "Supreme Court, Judicial Review, Collegium & Tribunals",
        "ncert": "NCERT Class 11 Indian Constitution at Work — Ch. 6 (Judiciary)",
        "keywords": ["supreme court", "high court", "collegium", "judicial review", "basic structure", "tribunal", "article 142", "article 32", "article 226", "constitutional morality"],
        "basePoints": [
            "Article 32 & 226: Writ jurisdiction (Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo Warranto) for enforcement of Fundamental Rights.",
            "Article 142: Grants Supreme Court power to pass decrees necessary for doing 'complete justice'.",
            "Basic Structure Doctrine (Kesavananda Bharati, 1973): Parliament's amending power under Article 368 cannot alter core constitutional principles."
        ]
    },
    {
        "id": "S_POL_LOCAL_BODIES",
        "subj": "Static Polity",
        "pillar": "Laws, Judiciary & Governance",
        "cluster": "Local Governance & Administration",
        "staticType": "articles",
        "title": "Urban Local Bodies & Panchayati Raj (73rd & 74th Amendments)",
        "ncert": "NCERT Class 11 Indian Constitution at Work — Ch. 8 (Local Governments)",
        "keywords": ["74th amendment", "73rd amendment", "municipal", "mayor", "panchayat", "urban local", "gram sabha", "12th schedule", "11th schedule"],
        "basePoints": [
            "73rd Amendment (1992): Added Part IX & 11th Schedule (29 subjects) establishing 3-tier Panchayati Raj Institutions with mandatory 1/3rd reservation for women.",
            "74th Amendment (1992): Added Part IXA & 12th Schedule (18 subjects) for Nagar Panchayats, Municipal Councils, and Municipal Corporations.",
            "State Finance Commission (Art. 243I / 243Y) & State Election Commission (Art. 243K / 243ZA) ensure fiscal devolution and regular elections."
        ]
    },
    {
        "id": "S_POL_JUVENILE_SOCIAL",
        "subj": "Static Polity",
        "pillar": "Laws, Judiciary & Governance",
        "cluster": "Social Justice, Policing & Welfare",
        "staticType": "acts",
        "title": "Juvenile Justice Act (2015), CARA, Policing & Social Security Laws",
        "ncert": "NCERT Class 11–12 Indian Society & Political Science (Social Justice)",
        "keywords": ["juvenile justice", "cara", "child welfare committee", "police reform", "prakash singh", "road accidents", "good samaritan", "disability", "rpwd"],
        "basePoints": [
            "Juvenile Justice Act, 2015: Classifies children (<18) into 'in need of care & protection' (handled by CWC) and 'in conflict with law' (handled by JJB); allows preliminary assessment for 16–18 age group in heinous offences (>=7 yrs punishment).",
            "CARA (Central Adoption Resource Authority): Statutory body under Ministry of Women & Child Development regulating in-country and inter-country adoptions.",
            "Prakash Singh Guidelines (2006): Supreme Court directives for police reforms including State Security Commissions and fixed tenure for DGPs."
        ]
    },
    {
        "id": "S_POL_ELECTION_BODIES",
        "subj": "Static Polity",
        "pillar": "Laws, Judiciary & Governance",
        "cluster": "Judiciary & Constitutional Bodies",
        "staticType": "institutions",
        "title": "Election Commission (Art. 324), CAG (Art. 148), UPSC & Finance Commission",
        "ncert": "NCERT Class 11 Indian Constitution at Work — Ch. 3 (Election & Representation)",
        "keywords": ["election commission", "article 324", "evm", "vvpat", "cag", "article 148", "finance commission", "article 280", "nhrc", "lokpal", "cvc", "cbi"],
        "basePoints": [
            "Election Commission of India (Article 324): Autonomous constitutional body conducting Parliament, State Legislature, President, and Vice-President elections.",
            "Finance Commission (Article 280): Constituted every 5 years by the President to recommend vertical & horizontal tax devolution between Centre and States.",
            "CAG (Article 148): Guardian of the public purse auditing Union and State accounts."
        ]
    },
    # --- ECONOMY ---
    {
        "id": "S_ECO_RBI_MONETARY",
        "subj": "Static Economy",
        "pillar": "Monetary, Banking & Fiscal Core",
        "cluster": "RBI, Inflation & Banking",
        "staticType": "institutions",
        "title": "RBI Monetary Policy, CRR/SLR/Repo Rate, Inflation & D-SIBs",
        "ncert": "NCERT Class 12 Macroeconomics — Ch. 3 (Money and Banking)",
        "keywords": ["rbi", "monetary policy", "crr", "slr", "repo rate", "inflation", "cpi", "wpi", "d-sib", "liquidity", "mpc", "sebi", "nbfc", "upi"],
        "basePoints": [
            "Monetary Policy Committee (MPC): Statutory 6-member body (RBI Act, 1934) targeting CPI inflation at 4% (+/- 2%).",
            "Quantitative Tools: Repo Rate (short-term RBI lending), CRR (cash reserve with RBI — lowering CRR expands liquidity), SLR (liquid assets held by banks), and OMO.",
            "D-SIBs (Domestic Systemically Important Banks): 'Too Big to Fail' banks (SBI, HDFC, ICICI) requiring extra Common Equity Tier-1 capital buffers."
        ]
    },
    {
        "id": "S_ECO_FISCAL_TAX",
        "subj": "Static Economy",
        "pillar": "Monetary, Banking & Fiscal Core",
        "cluster": "Fiscal Policy, Budget & Trade",
        "staticType": "concepts",
        "title": "Union Budget, Fiscal Deficit, GST Council & External Trade (BoP/Tariffs)",
        "ncert": "NCERT Class 12 Macroeconomics — Ch. 5 & Ch. 6 (Government Budget & Open Economy)",
        "keywords": ["budget", "fiscal deficit", "gst", "tariff", "trade deficit", "fdi", "current account", "bop", "gdp", "taxation", "frbm", "customs"],
        "basePoints": [
            "Article 112 (Annual Financial Statement): Divides Budget into Revenue Account (consumption/transfers) and Capital Account (asset creation/liabilities).",
            "GST Council (Article 279A): Federal body chaired by Union Finance Minister deciding GST rates and exemptions (Centre 1/3rd weight, States 2/3rd weight, 3/4th majority required).",
            "Balance of Payments (BoP): Comprises Current Account (goods, services, remittances) and Capital Account (FDI, FPI, ECBs)."
        ]
    },
    {
        "id": "S_ECO_AGRI_FOOD",
        "subj": "Static Economy",
        "pillar": "Real Economy, Agri & Infrastructure",
        "cluster": "Agriculture, MSP & Rural Economy",
        "staticType": "concepts",
        "title": "Agriculture, MSP (CACP), Food Security, Crop Production & PDS",
        "ncert": "NCERT Class 11 Indian Economic Development — Ch. 2 & Ch. 6",
        "keywords": ["msp", "minimum support price", "cacp", "rice", "wheat", "paddy", "agriculture", "fertiliser", "fertilizer", "fci", "pds", "food security", "farmer", "dairy"],
        "basePoints": [
            "MSP Mechanism: Recommended by CACP (Commission for Agricultural Costs & Prices) and approved by CCEA for 22 mandated crops + FRP for sugarcane.",
            "Cost Formulas: A2 (out-of-pocket costs), A2+FL (includes unpaid family labour), and C2 (comprehensive cost including imputed land rent & capital interest).",
            "Buffer Stocks & PDS: Managed by FCI (Food Corporation of India) under the National Food Security Act, 2013."
        ]
    },
    {
        "id": "S_ECO_INFRA_ENERGY",
        "subj": "Static Economy",
        "pillar": "Real Economy, Agri & Infrastructure",
        "cluster": "Infrastructure, Industry & Energy",
        "staticType": "acts",
        "title": "Infrastructure (PM Gati Shakti), PLI Schemes, MSMEs & Energy Transition",
        "ncert": "NCERT Class 11 Indian Economic Development — Ch. 8 (Infrastructure)",
        "keywords": ["pli", "gati shakti", "msme", "green hydrogen", "solar", "nuclear energy", "infrastructure", "logistics", "semiconductor", "manufacturing", "critical mineral"],
        "basePoints": [
            "PM Gati Shakti: GIS-based National Master Plan integrating 16+ ministries for multimodal logistics and last-mile connectivity.",
            "PLI (Production Linked Incentive) Schemes: Output-linked incentives across 14 key manufacturing sectors to boost domestic value addition and exports.",
            "Energy Transition: National Green Hydrogen Mission, 500 GW non-fossil capacity target by 2030, and Net Zero by 2070."
        ]
    },
    # --- GEOGRAPHY & ENVIRONMENT ---
    {
        "id": "S_GEO_CLIMATE_MONSOON",
        "subj": "Static Geography",
        "pillar": "Physical Geography & Disasters",
        "cluster": "Climatology & Extreme Weather",
        "staticType": "concepts",
        "title": "Indian Monsoon, El Niño/La Niña, IOD, Cyclones & Urban Air Quality",
        "ncert": "NCERT Class 11 Fundamentals of Physical Geography & India: Physical Environment — Ch. 4",
        "keywords": ["monsoon", "el nino", "la nina", "indian ocean dipole", "cyclone", "heatwave", "western disturbance", "jet stream", "cloudburst", "aqi", "air pollution", "ozone"],
        "basePoints": [
            "Monsoon Drivers: Differential heating of land/sea, ITCZ shift, Mascarene High, Tibetan Plateau heating, Tropical Easterly Jet, ENSO, and Indian Ocean Dipole (IOD).",
            "Tropical Cyclones: Require sea surface temperature >27°C, Coriolis force, low vertical wind shear, and pre-existing low-pressure disturbance.",
            "Air Quality Index (AQI): Tracks 8 pollutants (PM10, PM2.5, NO2, SO2, CO, O3, NH3, Pb) under National Air Quality Monitoring Programme."
        ]
    },
    {
        "id": "S_GEO_RIVERS_DISASTERS",
        "subj": "Static Geography",
        "pillar": "Physical Geography & Disasters",
        "cluster": "Physiography, Rivers & Disasters",
        "staticType": "places",
        "title": "Himalayan Rivers, GLOFs, Landslides, Earthquakes & Disaster Management",
        "ncert": "NCERT Class 11 India: Physical Environment — Ch. 3 & Ch. 7 (Drainage & Natural Hazards)",
        "keywords": ["glof", "glacier", "landslide", "earthquake", "volcano", "river", "basin", "ndma", "disaster", "tsunami", "groundwater", "erosion", "himalaya"],
        "basePoints": [
            "GLOF (Glacial Lake Outburst Flood): Sudden release of water from moraine-dammed glacial lakes triggered by ice/rock avalanches or rapid warming.",
            "Disaster Management Act, 2005: Creates 3-tier institutional structure — NDMA (chaired by PM), SDMA (CM), and DDMA (District Collector) + NDRF.",
            "Himalayan vs Peninsular Rivers: Perennial snow+rain-fed antecedent Himalayan rivers vs seasonal, mature-valley Peninsular rivers."
        ]
    },
    {
        "id": "S_GEO_BIODIVERSITY_PARKS",
        "subj": "Static Geography",
        "pillar": "Biodiversity, Parks & Climate Treaties",
        "cluster": "Species, Wetlands & Protected Areas",
        "staticType": "places",
        "title": "Protected Areas (WPA 1972), Ramsar Wetlands, Biosphere Reserves & IUCN",
        "ncert": "NCERT Class 12 Biology — Ch. 15 (Biodiversity and Conservation)",
        "keywords": ["ramsar", "wetland", "national park", "biosphere", "iucn", "tiger", "elephant", "cheetah", "rhino", "turtle", "dolphin", "mangrove", "coral", "wildlife protection", "cites", "species"],
        "basePoints": [
            "Wildlife (Protection) Act, 1972 (amended 2022): Rationalized Schedules into 4 (Schedule I highest protection, II lesser, III plants, IV CITES specimens); establishes National Parks, Sanctuaries, Conservation & Community Reserves.",
            "Ramsar Convention (1971): Intergovernmental treaty for 'wise use' of wetlands; Montreux Record lists Ramsar sites facing ecological change.",
            "Project Tiger (1973) & NTCA: Statutory authority overseeing Tiger Reserves across India."
        ]
    },
    {
        "id": "S_GEO_CLIMATE_TREATIES",
        "subj": "Static Geography",
        "pillar": "Biodiversity, Parks & Climate Treaties",
        "cluster": "Climate Treaties & Carbon Mechanisms",
        "staticType": "acts",
        "title": "UNFCCC/COP, Paris Agreement, Biochar, Carbon Markets & Global Conventions",
        "ncert": "NCERT Class 12 Biology — Ch. 16 & Environment Compendium",
        "keywords": ["unfccc", "paris agreement", "cop", "carbon", "biochar", "net zero", "cbdr", "minamata", "basel", "stockholm convention", "biodiversity", "plastic treaty", "deep sea"],
        "basePoints": [
            "UNFCCC & Paris Agreement (2015): Aims to limit warming well below 2°C (pursuing 1.5°C) via Nationally Determined Contributions (NDCs) and Article 6 carbon markets.",
            "Biochar: Carbon-rich porous material produced by pyrolysis of biomass in low-oxygen conditions (400–700°C), useful for carbon sequestration and soil health.",
            "Key Chemicals/Nature Treaties: CBD (Biodiversity), Minamata (Mercury), Basel (Hazardous Waste), Stockholm (POPs), Montreal/Kigali (Ozone & HFCs)."
        ]
    },
    # --- IR ---
    {
        "id": "S_IR_MULTILATERAL",
        "subj": "Static IR",
        "pillar": "Global Groupings & Multilateral Bodies",
        "cluster": "G20, BRICS, QUAD, ASEAN & UN",
        "staticType": "institutions",
        "title": "G20, BRICS, ASEAN, QUAD, SCO, UN Organs & Bretton Woods (IMF/WTO)",
        "ncert": "NCERT Class 12 Contemporary World Politics — Ch. 6 (International Organisations)",
        "keywords": ["g20", "brics", "asean", "quad", "sco", "united nations", "unsc", "wto", "imf", "world bank", "icj", "indo-pacific", "g7", "african union"],
        "basePoints": [
            "G20 (est. 1999): 19 countries + EU + African Union (joined under India's 2023 Presidency); represents ~85% of global GDP and ~75% of global trade; no permanent secretariat (works via Troika).",
            "BRICS: Expanded major emerging-economy bloc with New Development Bank (NDB, Shanghai).",
            "QUAD (India, USA, Japan, Australia) & ASEAN: Key pillars of India's Free and Open Indo-Pacific and Act East Policy."
        ]
    },
    {
        "id": "S_IR_NEIGHBOURHOOD_TREATIES",
        "subj": "Static IR",
        "pillar": "Neighbourhood, Treaties & Geopolitics",
        "cluster": "Neighbourhood, Borders & Trade Pacts",
        "staticType": "acts",
        "title": "Neighbourhood First, SAARC/BIMSTEC, Water Treaties & Bilateral FTAs/CEPAs",
        "ncert": "NCERT Class 12 Contemporary World Politics — Ch. 5 (Contemporary South Asia)",
        "keywords": ["saarc", "bimstec", "cepa", "fta", "indus waters", "teesta", "pakistan", "bangladesh", "nepal", "bhutan", "sri lanka", "maldives", "myanmar", "chabahar", "imec"],
        "basePoints": [
            "SAARC (1985, Kathmandu) vs BIMSTEC (1997, Dhaka): BIMSTEC bridges South and Southeast Asia around the Bay of Bengal.",
            "CEPA vs FTA: Free Trade Agreements cut tariffs on goods; Comprehensive Economic Partnership Agreements (CEPA) also cover services, investment, IPR, and regulatory cooperation.",
            "Indus Waters Treaty (1960, brokered by World Bank): Allocates Eastern rivers (Ravi, Beas, Sutlej) to India and Western rivers (Indus, Jhelum, Chenab) to Pakistan."
        ]
    },
    # --- SCI-TECH ---
    {
        "id": "S_SCI_SPACE",
        "subj": "Static SciTech",
        "pillar": "Space, Frontier Tech & Digital Core",
        "cluster": "ISRO, Orbits & Space Missions",
        "staticType": "institutions",
        "title": "ISRO Launch Vehicles (PSLV/GSLV/LVM3), Orbits, Gaganyaan & Astronomy",
        "ncert": "NCERT Class 11–12 Physics & Science (Gravitation, Satellites & Space)",
        "keywords": ["isro", "pslv", "gslv", "lvm3", "gaganyaan", "chandrayaan", "aditya", "satellite", "orbit", "nasa", "esa", "telescope", "black hole", "space", "navic"],
        "basePoints": [
            "Orbits: LEO (160–2,000 km — Earth observation/ISS), MEO (Navigation — GPS/NavIC), GEO (35,786 km — Communication), Sun-Synchronous Polar Orbit (consistent lighting).",
            "ISRO Launchers: PSLV (4-stage workhorse), GSLV Mk-II (cryogenic upper stage), LVM3 (heavy lift, Gaganyaan-rated), SSLV (on-demand small satellites).",
            "Key Missions: Gaganyaan (human spaceflight), Aditya-L1 (Lagrange Point 1 solar observatory), NavIC (regional navigation constellation)."
        ]
    },
    {
        "id": "S_SCI_AI_QUANTUM_CHIP",
        "subj": "Static SciTech",
        "pillar": "Space, Frontier Tech & Digital Core",
        "cluster": "AI, Quantum, Cloud & Semiconductors",
        "staticType": "concepts",
        "title": "Artificial Intelligence, Post-Quantum Cryptography, Cloud & Semiconductors",
        "ncert": "NCERT Class 12 Physics — Ch. 14 (Semiconductor Electronics) & Computer Science",
        "keywords": ["quantum", "cryptography", "artificial intelligence", "llm", "deepfake", "semiconductor", "cloud", "azure", "meghraj", "dpdp", "cyber", "5g", "6g", "dpi"],
        "basePoints": [
            "Post-Quantum Cryptography (PQC): Cryptographic algorithms (lattice/hash-based) resistant to quantum attacks (Shor's algorithm breaking RSA/ECC) and 'Harvest Now, Decrypt Later' threats.",
            "National Quantum Mission (NQM): Focuses on quantum computing, quantum communications (QKD), sensing, and materials.",
            "Semiconductor Ecosystem: India Semiconductor Mission (ISM) supports fabs, OSAT/ATMP packaging units (including Jagiroad, Assam), and chip design."
        ]
    },
    {
        "id": "S_SCI_BIOTECH_HEALTH",
        "subj": "Static SciTech",
        "pillar": "Biotech, Health & Defence Tech",
        "cluster": "Biotech, Vaccines & Public Health",
        "staticType": "concepts",
        "title": "CRISPR Gene Editing, Vaccines, Antimicrobial Resistance (AMR) & Public Health",
        "ncert": "NCERT Class 12 Biology — Ch. 8, Ch. 11 & Ch. 12 (Human Health & Biotechnology)",
        "keywords": ["crispr", "gene", "vaccine", "amr", "antimicrobial", "tuberculosis", "malaria", "dengue", "virus", "who", "icmr", "biotech", "dreadds", "cancer", "car-t"],
        "basePoints": [
            "CRISPR-Cas9: Bacterial immune-derived gene-editing tool using guide RNA + Cas9 endonuclease for precise DNA edits.",
            "Antimicrobial Resistance (AMR): Occurs when bacteria/viruses/fungi evolve resistance to drugs; addressed via One Health approach.",
            "Vaccine Platforms: Live-attenuated, inactivated, subunit/recombinant, viral-vector, and mRNA vaccines."
        ]
    },
    {
        "id": "S_SCI_DEFENCE",
        "subj": "Static SciTech",
        "pillar": "Biotech, Health & Defence Tech",
        "cluster": "Defence Systems & Indigenisation",
        "staticType": "institutions",
        "title": "Indigenous Defence Systems (DRDO, AMCA, Missiles, Naval & Rifles)",
        "ncert": "India Year Book — Defence & Strategic Affairs",
        "keywords": ["amca", "drdo", "missile", "brahmos", "agni", "prithvi", "akash", "tejas", "ak-203", "submarine", "frigate", "drone", "defence", "stealth"],
        "basePoints": [
            "AMCA (Advanced Medium Combat Aircraft): India's indigenous 5th-generation twin-engine stealth multirole fighter developed by ADA/DRDO.",
            "IGMDP Legacy & Missiles: Agni (ballistic), Prithvi (short-range), Akash (SAM), Nag (ATGM), BrahMos (supersonic cruise missile — India-Russia JV).",
            "Atmanirbhar Defence: Positive Indigenisation Lists, iDEX innovation ecosystem, and joint ventures (e.g., AK-203 'Sher' rifle at Korwa)."
        ]
    },
    # --- HISTORY ---
    {
        "id": "S_HIS_MODERN_HERITAGE",
        "subj": "Static History",
        "pillar": "Modern History & Heritage",
        "cluster": "Modern India, UNESCO & GI Traditions",
        "staticType": "concepts",
        "title": "Modern India Reformers, Constitutional Legacy, UNESCO Heritage & GI Tags",
        "ncert": "NCERT Class 12 Themes in Indian History Part III & Class 11 Fine Arts",
        "keywords": ["gandhi", "ambedkar", "bose", "patel", "nehru", "satyagraha", "unesco", "gi tag", "geographical indication", "classical language", "harappa", "temple", "monument", "festival", "1971", "vijay diwas"],
        "basePoints": [
            "Geographical Indication (GI) Tag: Governed by GI of Goods (Registration & Protection) Act, 1999 (valid 10 years, renewable); administered by CGPDTM under DPIIT.",
            "UNESCO World Heritage & Intangible Heritage: Recognizes sites of Outstanding Universal Value (including Assam's Charaideo Moidams, Kaziranga, Manas).",
            "Classical Languages of India: Criteria include high antiquity (1,500–2,000 years), ancient heritage texts, and distinct literary tradition (now includes Assamese, Bengali, Marathi, Pali, Prakrit alongside Tamil, Sanskrit, Kannada, Telugu, Malayalam, Odia)."
        ]
    },
    # --- ASSAM STATIC ---
    {
        "id": "S_ASM_ACCORD_POLITY",
        "subj": "Assam Static",
        "pillar": "Assam Polity, History & Culture",
        "cluster": "Assam Accord, Sixth Schedule & Governance",
        "staticType": "acts",
        "title": "Assam Accord (1985), Clause 6, Sixth Schedule & State Governance (Basundhara/e-Khazna)",
        "ncert": "Assam SEBA Class 9–10 Social Science — Political Science & Assam GS Paper V",
        "keywords": ["assam accord", "clause 6", "sixth schedule", "btc", "bodoland", "karbi", "dima hasao", "caa", "nrc", "khazna", "basundhara", "assam border", "assam assembly"],
        "basePoints": [
            "Assam Accord (15 Aug 1985): Fixed 24 March 1971 as cut-off date for detection/deportation of foreigners; Clause 6 mandates constitutional, legislative, and administrative safeguards for Assamese people.",
            "Sixth Schedule (Articles 244(2) & 275(1)): Autonomous District Councils in Assam — Bodoland Territorial Region (BTR), Karbi Anglong, and Dima Hasao.",
            "Mission Basundhara & e-Khazna: Flagship digital land-revenue and land-rights reforms under Assam Land and Revenue Regulation, 1886."
        ]
    },
    {
        "id": "S_ASM_BRAHMAPUTRA_ECOLOGY",
        "subj": "Assam Static",
        "pillar": "Assam Geography, Ecology & Economy",
        "cluster": "Brahmaputra Basin, Floods & Wildlife",
        "staticType": "places",
        "title": "Brahmaputra Basin, Flood & Erosion Management, Assam National Parks & Wetlands",
        "ncert": "Assam SEBA Class 9–10 Geography & Elective Geography (Geography of Assam)",
        "keywords": ["brahmaputra", "barak", "assam flood", "kaziranga", "manas", "orang", "nameri", "dibru-saikhowa", "raimona", "dehing patkai", "sikhna jwhwlao", "pobitora", "deepor beel", "majuli"],
        "basePoints": [
            "Brahmaputra River System: Originates as Yarlung Tsangpo (Tibet), enters Arunachal as Siang, flows ~2,880 km total (~640 km through Assam) with major tributaries Subansiri, Manas, Jia Bharali, Kopili, Dhansiri, and Lohit.",
            "Assam's National Parks: Kaziranga (UNESCO), Manas (UNESCO), Nameri, Orang, Dibru-Saikhowa, Raimona, Dehing Patkai (plus newest additions) & Pobitora WLS (highest rhino density).",
            "Deepor Beel: Assam's lone Ramsar wetland southwest of Guwahati, vital stormwater basin and bird sanctuary."
        ]
    },
    {
        "id": "S_ASM_HISTORY_CULTURE",
        "subj": "Assam Static",
        "pillar": "Assam Polity, History & Culture",
        "cluster": "Ahom Legacy, Vaishnavism, Literature & GI Crafts",
        "staticType": "concepts",
        "title": "Ahom Kingdom (Moidams/Lachit), Neo-Vaishnavism, Assam Literature & GI Crafts",
        "ncert": "Assam SEBA Class 9–10 History (History of Assam) & Assampedia",
        "keywords": ["ahom", "lachit", "moidam", "charaideo", "sankardev", "madhavdev", "satra", "bhaona", "sattriya", "bihu", "gamosa", "muga", "sualkuchi", "borgohain", "bhupen hazarika", "jyoti prasad", "bodo", "bagurumba", "jhumoir"],
        "basePoints": [
            "Ahom Dynasty (1228–1826): Founded by Chaolung Sukaphaa; Charaideo Moidams (UNESCO World Heritage Site, 2024); Battle of Saraighat (1671) led by Lachit Borphukan.",
            "Neo-Vaishnavite Movement (Ekasarana Dharma): Spearheaded by Srimanta Sankardev & Madhavdev; institutions of Satra & Namghar, Ankiya Naat/Bhaona, Borgeet, and Sattriya classical dance.",
            "Assam GI Heritage: Muga Silk, Assam Gamosa, Jaapi, Sarthebari Bell Metal, Majuli Mask-making, Bodo Dokhona/Aronai, and Assam Orthodox Tea."
        ]
    },
    {
        "id": "S_ASM_ECONOMY_INFRA",
        "subj": "Assam Static",
        "pillar": "Assam Geography, Ecology & Economy",
        "cluster": "Assam Economy, Welfare & Connectivity",
        "staticType": "acts",
        "title": "Assam Economy (Tea, Oil, Semiconductor Jagiroad), Connectivity & State Welfare Schemes",
        "ncert": "Assam SEBA Class 10 Economics & Economic Survey of Assam",
        "keywords": ["jagiroad", "semiconductor", "doloo", "orunodoi", "nijut moina", "advantage assam", "assam tea", "numaligarh", "digboi", "assam budget", "amrit brikshya", "gunotsav"],
        "basePoints": [
            "Industrial Core: Historic Digboi Refinery (1901), Numaligarh Refinery (NRL), Tea industry (~50%+ of India's tea), and Tata's Semiconductor OSAT plant at Jagiroad (Morigaon).",
            "Key State Welfare Schemes: Orunodoi (direct benefit transfer for women-headed households), Nijut Moina (higher education stipends for girls), Gunotsav (school quality assessment).",
            "Strategic Connectivity: Act East gateway — Bogibeel/Dhola-Sadiya bridges, National Waterway-2 (Brahmaputra), and greenfield airport projects (e.g., Doloo)."
        ]
    },
]

CURRENT_ONLY_HEADING_RE = re.compile(
    r"(what(?:'s|’s|\s+is)\s+(?:the\s+)?news|current\s+(?:news|context|case|status|development)|"
    r"why\s+in\s+(?:the\s+)?news|recent\s+development|answers?\s+of\s+previous|thank\s+you)",
    re.IGNORECASE,
)

STATIC_HEADING_RE = re.compile(
    r"(what\s+is|what\s+are|about|background|history|evolution|constitutional|article|provision|"
    r"feature|objective|function|structure|mechanism|type|classification|significance|framework|"
    r"act,?\s*\d{4}|body|commission|committee|doctrine|concept|how\s+does|how\s+it\s+works|"
    r"when\s+did|origin|scope|criticism|challenge|key\s+feature|working|principle|role\s+of|"
    r"scheme|policy|treaty|convention|amendment|schedule|definition|composition|mandate)",
    re.IGNORECASE,
)

SUBJ_TO_STATIC_MAP = {
    "Polity": ("Static Polity", "Laws, Judiciary & Governance", "NCERT Class 11–12 Political Science"),
    "Economy": ("Static Economy", "Real Economy, Agri & Infrastructure", "NCERT Class 11–12 Economics"),
    "Geography": ("Static Geography", "Biodiversity, Parks & Climate Treaties", "NCERT Class 11–12 Geography & Biology"),
    "IR": ("Static IR", "Neighbourhood, Treaties & Geopolitics", "NCERT Class 12 Contemporary World Politics"),
    "SciTech": ("Static SciTech", "Space, Frontier Tech & Digital Core", "NCERT Science & Technology Basics"),
    "History": ("Static History", "Modern History & Heritage", "NCERT Themes in Indian History & Fine Arts"),
    "Misc": ("Static Polity", "Laws, Judiciary & Governance", "UPSC General Studies Static Reference"),
    "Assam Polity": ("Assam Static", "Assam Polity, History & Culture", "Assam SEBA Social Science & GS Paper V"),
    "Assam History": ("Assam Static", "Assam Polity, History & Culture", "Assam SEBA History & Cultural Heritage"),
    "Assam Geography": ("Assam Static", "Assam Geography, Ecology & Economy", "Assam SEBA Class 9–10 Geography"),
    "Assam Economy": ("Assam Static", "Assam Geography, Ecology & Economy", "Assam Economic Survey & SEBA Economics"),
    "Assam SciTech": ("Static SciTech", "Space, Frontier Tech & Digital Core", "NCERT Science & Assam Research Institutions"),
    "Assam Misc": ("Assam Static", "Assam Polity, History & Culture", "APSC GS Paper V Reference"),
}


def load_data_js() -> dict[str, Any]:
    raw = DATA_JS_PATH.read_text(encoding="utf-8")
    out: dict[str, Any] = {}
    for var_name in ("SUBJECT_DEFS", "HIERARCHY_EXPLANATIONS", "NATIONAL_TOPICS", "ASSAM_TOPICS"):
        m = re.search(rf"const\s+{var_name}\s*=\s*(.+?);\s*(?:\n|$)", raw)
        if not m:
            raise RuntimeError(f"Could not locate {var_name} in {DATA_JS_PATH}")
        out[var_name] = json.loads(m.group(1))
    return out


def infer_static_type(title: str, blob: str) -> str:
    text = f"{title} {blob[:600]}".lower()
    if re.search(r"\b(article\s+\d+|amendment|schedule|constitution)\b", text):
        return "articles"
    if re.search(r"\b(act,?\s*\d{4}|bill|scheme|mission|yojana|policy|treaty|convention)\b", text):
        return "acts"
    if re.search(r"\b(commission|authority|bank|rbi|sebi|isro|drdo|court|tribunal|council|un|g20|brics|asean|quad|who|wto|imf|unesco|organization|organisation)\b", text):
        return "institutions"
    if re.search(r"\b(national park|sanctuary|wetland|ramsar|river|basin|glacier|biosphere|species|mountain|island|sea|ocean|strait|pass)\b", text):
        return "places"
    return "concepts"


def extract_static_sections(topic: dict[str, Any]) -> list[dict[str, Any]]:
    static_secs: list[dict[str, Any]] = []
    for sec in topic.get("sections", []):
        h = (sec.get("heading") or "").strip()
        bullets = [b.strip() for b in (sec.get("bullets") or []) if b and len(b.strip()) >= 12]
        if not bullets:
            continue
        if CURRENT_ONLY_HEADING_RE.search(h):
            continue
        if STATIC_HEADING_RE.search(h) or (h.lower() not in ("key highlights", "infographic", "example", "examples", "note") and len(bullets) >= 2):
            static_secs.append({"heading": h, "bullets": bullets[:6]})
    return static_secs


def bump_index_static_version() -> None:
    if not INDEX_HTML_PATH.exists():
        return
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M")
    html = INDEX_HTML_PATH.read_text(encoding="utf-8")
    updated = re.sub(r'static_data\.js(?:\?v=[^"\']*)?', f'static_data.js?v={stamp}', html)
    if updated != html:
        INDEX_HTML_PATH.write_text(updated, encoding="utf-8")


def build_static_dataset() -> dict[str, Any]:
    data = load_data_js()
    all_ca = [
        ("national", t) for t in data["NATIONAL_TOPICS"]
    ] + [
        ("assam", t) for t in data["ASSAM_TOPICS"]
    ]

    ca_to_static: dict[str, list[dict[str, str]]] = {}

    # 1. Populate canonical high-yield static anchors by scanning all 1,900+ CA topics
    anchor_cards: list[dict[str, Any]] = []
    anchor_matched_ca: set[str] = set()

    for anc in CANONICAL_ANCHORS:
        matched_links: list[dict[str, str]] = []
        extra_secs: list[dict[str, Any]] = []
        seen_bullets: set[str] = {b.lower()[:50] for b in anc["basePoints"]}
        kws = anc["keywords"]

        for mode, t in all_ca:
            # Restrict Assam Static anchors primarily to Assam + relevant National mentions
            blob = (
                f"{t.get('title', '')} {t.get('title', '')} "
                f"{' '.join(s.get('heading', '') for s in t.get('sections', []))} "
                f"{' '.join(b for s in t.get('sections', []) for b in s.get('bullets', [])[:2])}"
            ).lower()
            hits = sum(1 for kw in kws if kw in blob)
            title_hit = any(kw in t.get("title", "").lower() for kw in kws)
            if title_hit or hits >= 2:
                matched_links.append({
                    "id": t["id"],
                    "mode": mode,
                    "subj": t["subj"],
                    "date": t["date"],
                    "title": t["title"],
                })
                anchor_matched_ca.add(t["id"])
                ca_to_static.setdefault(t["id"], []).append({
                    "id": anc["id"],
                    "subj": anc["subj"],
                    "title": anc["title"],
                })

                # Pull up to 2 crisp static sections from matching topics (cap total extra sections per anchor)
                if len(extra_secs) < 5:
                    for sec in extract_static_sections(t):
                        if len(extra_secs) >= 5:
                            break
                        fresh_bullets = []
                        for b in sec["bullets"][:4]:
                            sig = b.lower()[:50]
                            if sig not in seen_bullets:
                                seen_bullets.add(sig)
                                fresh_bullets.append(b)
                        if fresh_bullets:
                            sec_title = sec["heading"]
                            if len(sec_title) < 28 and t["title"].split()[0].lower() not in sec_title.lower():
                                short_t = t["title"][:34].rstrip(" -–:")
                                sec_title = f"{sec_title} — {short_t}"
                            extra_secs.append({"heading": sec_title, "bullets": fresh_bullets})

        sections = [{"heading": "Core Static Foundation", "bullets": list(anc["basePoints"])}]
        sections.extend(extra_secs)

        # Deduplicate & cap CA links displayed (newest first)
        seen_lid = set()
        unique_links = []
        for lk in matched_links:
            if lk["id"] not in seen_lid:
                seen_lid.add(lk["id"])
                unique_links.append(lk)

        card = {
            "id": anc["id"],
            "subj": anc["subj"],
            "pillar": anc["pillar"],
            "cluster": anc["cluster"],
            "staticType": anc["staticType"],
            "title": anc["title"],
            "ncert": anc["ncert"],
            "date": f"In News {len(unique_links)}×" if unique_links else "Core Static",
            "newsCount": len(unique_links),
            "caLinks": unique_links[:18],
            "sections": sections,
        }
        anchor_cards.append(card)

    # 2. Extract standalone high-quality Static Cards from rich CA topics not already covered by anchors
    standalone_cards: list[dict[str, Any]] = []
    seen_standalone_titles: set[str] = set()

    for mode, t in all_ca:
        if t["id"] in anchor_matched_ca:
            continue
        static_secs = extract_static_sections(t)
        # Only promote topics with genuinely substantive static explanations (at least 1 clear static heading & >=3 bullets total)
        total_static_bullets = sum(len(s["bullets"]) for s in static_secs)
        has_explicit_static = any(STATIC_HEADING_RE.search(s["heading"]) for s in static_secs)
        if not (has_explicit_static and total_static_bullets >= 3):
            continue

        norm_title = re.sub(r"\W+", "", t["title"].lower())[:32]
        if not norm_title or norm_title in seen_standalone_titles:
            continue
        seen_standalone_titles.add(norm_title)

        s_subj, s_pillar, ncert_ref = SUBJ_TO_STATIC_MAP.get(
            t["subj"], ("Static Polity", "Laws, Judiciary & Governance", "NCERT Reference")
        )
        # Route National Misc topics to their actual static discipline instead of dumping into Polity
        if t["subj"] == "Misc":
            mblob = f"{t['title']} {t.get('cluster', '')} {' '.join(s['heading'] for s in static_secs)}".lower()
            if any(k in mblob for k in ("defence", "defense", "missile", "exercise", "naval", "army", "air force", "physics", "chemistry", "medicine", "science", "tech", "ai ", "space", "satellite", "nobel")):
                s_subj, s_pillar, ncert_ref = "Static SciTech", "Biotech, Health & Defence Tech", "NCERT Science & Strategic Affairs"
            elif any(k in mblob for k in ("strait", "archipelago", "island", "sea", "ocean", "river", "mountain", "species", "plant", "cycad", "earth hour", "environment", "climate", "wildlife", "forest", "wetland", "biosphere", "volcano", "glacier")):
                s_subj, s_pillar, ncert_ref = "Static Geography", "Biodiversity, Parks & Climate Treaties", "NCERT Class 11–12 Geography & Environment"
            elif any(k in mblob for k in ("heritage", "culture", "award", "honour", "prize", "festival", "book", "literature", "sport", "olympic", "history", "unesco", "temple", "day", "diwas")):
                s_subj, s_pillar, ncert_ref = "Static History", "Modern History & Heritage", "NCERT Art, Culture & General Awareness"
            elif any(k in mblob for k in ("trade", "index", "bank", "economic", "gdp", "tax", "tourism", "market")):
                s_subj, s_pillar, ncert_ref = "Static Economy", "Real Economy, Agri & Infrastructure", "NCERT Class 11–12 Economics"

        s_cluster = t.get("cluster") or "General Static Concepts"
        s_type = infer_static_type(t["title"], " ".join(s["heading"] for s in static_secs))
        sid = "S_" + re.sub(r"[^A-Za-z0-9_]", "", t["id"])

        card = {
            "id": sid,
            "subj": s_subj,
            "pillar": s_pillar,
            "cluster": s_cluster,
            "staticType": s_type,
            "title": t["title"],
            "ncert": ncert_ref,
            "date": "In News 1×",
            "newsCount": 1,
            "caLinks": [{
                "id": t["id"],
                "mode": mode,
                "subj": t["subj"],
                "date": t["date"],
                "title": t["title"],
            }],
            "sections": static_secs[:5],
        }
        standalone_cards.append(card)
        ca_to_static.setdefault(t["id"], []).append({
            "id": sid,
            "subj": s_subj,
            "title": t["title"],
        })

    # Combine: high-frequency canonical anchors first, then standalone cards sorted by bullet richness
    all_static = anchor_cards + standalone_cards
    all_static.sort(key=lambda x: (-x["newsCount"], x["title"]))

    # Cap reverse links per CA topic to top 3 most relevant static concepts
    for cid, links in list(ca_to_static.items()):
        seen = set()
        dedup = []
        for lk in links:
            if lk["id"] not in seen:
                seen.add(lk["id"])
                dedup.append(lk)
        ca_to_static[cid] = dedup[:3]

    out_js = "\n".join([
        "/* Auto-generated Static_DNA conceptual dataset extracted from National & Assam Current Affairs */",
        f"const STATIC_SUBJECT_DEFS = {json.dumps(STATIC_SUBJECT_DEFS, ensure_ascii=False)};",
        f"const STATIC_TYPE_LABELS = {json.dumps(STATIC_TYPE_LABELS, ensure_ascii=False)};",
        f"const STATIC_EXPLANATIONS = {json.dumps(STATIC_EXPLANATIONS, ensure_ascii=False)};",
        f"const STATIC_TOPICS = {json.dumps(all_static, ensure_ascii=False)};",
        f"const CA_TO_STATIC = {json.dumps(ca_to_static, ensure_ascii=False)};",
        "",
    ])
    tmp = STATIC_JS_PATH.with_suffix(".js.tmp")
    tmp.write_text(out_js, encoding="utf-8")
    tmp.replace(STATIC_JS_PATH)
    bump_index_static_version()

    return {
        "anchor_count": len(anchor_cards),
        "standalone_count": len(standalone_cards),
        "total_static": len(all_static),
        "linked_ca_topics": len(ca_to_static),
        "size_kb": round(len(out_js.encode("utf-8")) / 1024),
    }


if __name__ == "__main__":
    stats = build_static_dataset()
    print("Built static_data.js:", json.dumps(stats))
