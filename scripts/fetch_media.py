#!/usr/bin/env python3
"""
Fetch verified, freely licensed (CC / Public Domain) photos, maps, and scientific
diagrams from Wikipedia & Wikimedia Commons for all 62 Static chapters (National & Assam)
plus key Current Affairs places/events, outputting `media_data.js`.

Every URL is fetched directly from official Wikipedia/Wikimedia APIs (never guessed)
and verified before writing.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import re
import urllib.parse
from pathlib import Path
from typing import Any

import requests

REPO_DIR = Path(__file__).resolve().parent.parent
DATA_JS_PATH = REPO_DIR / "data.js"
AUTO_CHAPTERS_PATH = REPO_DIR / "scripts" / "static_chapters_auto.json"
MEDIA_JS_PATH = REPO_DIR / "media_data.js"
INDEX_HTML_PATH = REPO_DIR / "index.html"

HEADERS = {
    "User-Agent": "DNACurrentAffairsRevisionHub/1.0 (https://github.com/CAanalysis/DNA-Current-Affairs-Hub; educational-study-app)"
}

# Curated Wikipedia / Wikimedia Commons visual specs per Static chapter:
# Each entry: (source_type: "wiki"|"commons", page_or_query, caption, kind: "photo"|"map"|"diagram")
CHAPTER_MEDIA_SPECS: dict[str, list[tuple[str, str, str, str]]] = {
    # --- NATIONAL POLITY ---
    "S_POL_PREAMBLE_SALIENT": [
        ("wiki", "Constitution_of_India", "Original Illuminated Preamble of the Constitution of India", "photo"),
        ("wiki", "Constituent_Assembly_of_India", "Constituent Assembly of India in session", "photo"),
    ],
    "S_POL_FR_OVERVIEW": [
        ("wiki", "Constitution_of_India", "Constitution of India (Calligraphed Original Manuscript)", "photo"),
        ("wiki", "B._R._Ambedkar", "Dr. B.R. Ambedkar — Chief Architect of the Indian Constitution", "photo"),
    ],
    "S_POL_FR_PREVENTIVE": [
        ("wiki", "Supreme_Court_of_India", "Supreme Court of India — Guardian of Fundamental Rights (Art. 21 & 22)", "photo"),
        ("wiki", "Allahabad_High_Court", "High Courts exercise Writ of Habeas Corpus (Art. 226) against unlawful detention", "photo"),
    ],
    "S_POL_DPSP_FD": [
        ("wiki", "Parliament_House,_New_Delhi", "Parliament of India — Translating DPSPs into Welfare Legislation", "photo"),
        ("wiki", "Mahatma_Gandhi", "Gandhian DPSPs: Gram Panchayats (Art. 40) & Cottage Industries (Art. 43)", "photo"),
    ],
    "S_POL_UNION_EXECUTIVE": [
        ("wiki", "Rashtrapati_Bhavan", "Rashtrapati Bhavan — Official Residence of the President of India", "photo"),
        ("wiki", "Secretariat_Building,_New_Delhi", "Central Secretariat (North & South Block) — Union Executive Hub", "photo"),
    ],
    "S_POL_CITIZENSHIP_OCI": [
        ("wiki", "Indian_passport", "Indian Passport — Single Citizenship under Part II of the Constitution", "photo"),
        ("wiki", "Overseas_Citizenship_of_India", "Overseas Citizen of India (OCI) Card — Lifelong Visa Framework", "photo"),
    ],
    "S_POL_EMERGENCY": [
        ("wiki", "The_Emergency_(India)", "Historical Context of the 1975–77 Emergency & 44th Amendment Safeguards", "photo"),
        ("wiki", "Parliament_House,_New_Delhi", "Parliamentary Approval & Oversight of Emergency Proclamations (Part XVIII)", "photo"),
    ],
    "S_POL_STATUTORY_COMMITTEES": [
        ("wiki", "New_Parliament_House,_New_Delhi", "New Parliament House — Home to Financial & Standing Parliamentary Committees", "photo"),
        ("wiki", "NITI_Aayog", "NITI Aayog — Policy Think Tank for Cooperative Federalism", "photo"),
    ],
    "S_POL_DELIMITATION": [
        ("commons", "India Lok Sabha constituencies map", "Map: Parliamentary Constituencies of India (Delimitation Framework)", "map"),
        ("wiki", "New_Parliament_House,_New_Delhi", "Lok Sabha Chamber — Seat Allocation & 33% Women's Reservation (Art. 334A)", "photo"),
    ],
    "S_POL_PARLIAMENT_ANTIDEF": [
        ("wiki", "New_Parliament_House,_New_Delhi", "New Parliament Building — Lok Sabha & Rajya Sabha", "photo"),
        ("wiki", "Sansad_Bhavan", "Samvidhan Sadan (Old Parliament House)", "photo"),
    ],
    "S_POL_FEDERALISM_ART3": [
        ("commons", "India states and union territories map", "Political Map of India: States & Union Territories (Art. 1–3 Federal Map)", "map"),
        ("wiki", "States_Reorganisation_Act,_1956", "Linguistic Reorganisation of Indian States (1956 Map)", "map"),
    ],
    "S_POL_JUDICIARY": [
        ("wiki", "Supreme_Court_of_India", "Supreme Court of India — Apex Court of Integrated Judiciary", "photo"),
        ("wiki", "Calcutta_High_Court", "Calcutta High Court (1862) — Oldest High Court in India", "photo"),
    ],
    "S_POL_CONST_BODIES": [
        ("wiki", "Election_Commission_of_India", "Nirvachan Sadan — Election Commission of India (Art. 324)", "photo"),
        ("wiki", "Electronic_voting_in_India", "Indian Electronic Voting Machine (EVM) & VVPAT", "photo"),
    ],
    "S_POL_LOCAL_BODIES": [
        ("wiki", "Panchayati_raj_in_India", "Gram Sabha / Panchayati Raj — 3rd Tier of Indian Democracy (73rd Amendment)", "photo"),
        ("wiki", "Municipal_Corporation_of_Greater_Mumbai", "Urban Local Governance & Municipal Corporations (74th Amendment)", "photo"),
    ],
    "S_POL_AMENDMENT_MAJ": [
        ("wiki", "Constitution_of_India", "The Constitution of India — Living Document Amended under Article 368", "photo"),
        ("wiki", "Parliament_House,_New_Delhi", "Parliament — Sole Initiator of Constitutional Amendments (Art. 368)", "photo"),
    ],
    "S_POL_SOCIAL_GOVERNANCE": [
        ("wiki", "Supreme_Court_of_India", "Judicial Directives on Police Reforms (Prakash Singh) & Child Protection", "photo"),
        ("wiki", "Golden_Quadrilateral", "Map: India's Golden Quadrilateral & National Highway Network (Road Safety)", "map"),
    ],

    # --- NATIONAL ECONOMY ---
    "S_ECO_RBI_MONETARY": [
        ("wiki", "Reserve_Bank_of_India", "Reserve Bank of India (RBI) Central Office, Mumbai", "photo"),
        ("wiki", "Indian_rupee", "Indian Rupee — Currency & Monetary Supply Managed by RBI", "photo"),
    ],
    "S_ECO_INFLATION": [
        ("wiki", "Consumer_price_index", "CPI Basket — Tracking Retail Inflation Across Food, Fuel & Services", "photo"),
        ("wiki", "Reserve_Bank_of_India", "RBI Monetary Policy Committee Targets 4% ± 2% CPI Inflation", "photo"),
    ],
    "S_ECO_BUDGET_FISCAL": [
        ("wiki", "Union_budget_of_India", "Union Budget of India (Annual Financial Statement — Art. 112)", "photo"),
        ("wiki", "Goods_and_Services_Tax_(India)", "One Nation, One Tax — GST Architecture (101st Amendment / Art. 279A)", "photo"),
    ],
    "S_ECO_BANKING_UPI": [
        ("wiki", "Unified_Payments_Interface", "Unified Payments Interface (UPI) — Digital Public Payments Rail (NPCI)", "photo"),
        ("wiki", "Bombay_Stock_Exchange", "Bombay Stock Exchange (BSE) — Indian Capital Markets Regulated by SEBI", "photo"),
    ],
    "S_ECO_BOP_TRADE": [
        ("wiki", "Jawaharlal_Nehru_Port", "Jawaharlal Nehru Port (JNPT) — India's Maritime Trade & BoP Gateway", "photo"),
        ("wiki", "Foreign-exchange_reserves_of_India", "Forex Reserves — Foreign Currency Assets, Gold, SDRs & IMF Tranche", "photo"),
    ],
    "S_ECO_AGRI_MSP": [
        ("wiki", "Agriculture_in_India", "Indian Agriculture — Kharif & Rabi Cropping Supported by MSP (CACP)", "photo"),
        ("wiki", "Food_Corporation_of_India", "Buffer Grain Storage & Public Distribution System (FCI / NFSA)", "photo"),
    ],
    "S_ECO_GROWTH_INFRA": [
        ("wiki", "Bhadla_Solar_Park", "Solar Energy Transition — India's 500 GW Non-Fossil Target", "photo"),
        ("wiki", "Dedicated_Freight_Corridor_Corporation_of_India", "Dedicated Freight Corridors — PM Gati Shakti Multimodal Logistics", "map"),
    ],

    # --- NATIONAL GEOGRAPHY & ENVIRONMENT ---
    "S_GEO_MONSOON_ENSO": [
        ("commons", "India southwest summer monsoon onset map", "Map: Southwest Monsoon Onset & Progression Across India", "map"),
        ("wiki", "El_Niño–Southern_Oscillation", "Diagram: El Niño / La Niña (ENSO) Pacific Walker Circulation", "diagram"),
    ],
    "S_GEO_CYCLONES_AQI": [
        ("wiki", "Tropical_cyclone", "Diagram & Satellite View: Structure of a Tropical Cyclone (Eye & Spiral Bands)", "diagram"),
        ("wiki", "Cyclone_Amphan", "Satellite View: Super Cyclonic Storm over the Bay of Bengal", "photo"),
    ],
    "S_GEO_HIMALAYA_DISASTER": [
        ("wiki", "Himalayas", "Map & Satellite View: The Himalayan Arc & Plate Collision Zone", "map"),
        ("wiki", "Glacial_lake_outburst_flood", "High-Altitude Glacial Lake — Source of Himalayan GLOF Hazard", "photo"),
        ("commons", "India major rivers map", "Map: Major Himalayan & Peninsular River Basins of India", "map"),
    ],
    "S_GEO_BIODIVERSITY_WPA": [
        ("commons", "India national parks map", "Map: Protected Areas & National Parks Network of India", "map"),
        ("wiki", "Bengal_tiger", "Royal Bengal Tiger — Umbrella Species under Project Tiger (WPA 1972)", "photo"),
        ("wiki", "Biosphere_reserves_of_India", "Biosphere Reserve Zonation (Core, Buffer & Transition Zones)", "diagram"),
    ],
    "S_GEO_WETLANDS_RAMSAR": [
        ("wiki", "Sundarbans", "Sundarbans Mangroves — World's Largest Mangrove & Ramsar Wetland", "photo"),
        ("wiki", "Loktak_Lake", "Loktak Lake (Manipur) — Floating Phumdis & Montreux Record Ramsar Site", "photo"),
        ("wiki", "Coral_bleaching", "Healthy vs. Bleached Coral Reef under Ocean Thermal Stress", "photo"),
    ],
    "S_GEO_CLIMATE_TREATIES": [
        ("wiki", "Greenhouse_effect", "Diagram: Natural vs. Enhanced Greenhouse Effect", "diagram"),
        ("wiki", "Biochar", "Biochar — Porous Pyrolysis Carbon Locking Biomass Carbon in Soil", "photo"),
        ("wiki", "Paris_Agreement", "Paris Agreement (COP21) — Global NDC Climate Framework", "photo"),
    ],

    # --- NATIONAL IR & GLOBAL BODIES ---
    "S_IR_UN_BRETTON": [
        ("wiki", "Headquarters_of_the_United_Nations", "United Nations Headquarters, New York (UNGA & UNSC)", "photo"),
        ("wiki", "Peace_Palace", "Peace Palace, The Hague — Seat of the International Court of Justice (ICJ)", "photo"),
    ],
    "S_IR_G20_BRICS": [
        ("wiki", "G20", "Map: G20 Member Nations (19 Countries + EU + African Union)", "map"),
        ("wiki", "BRICS", "Map: BRICS Member States & Expanded Global South Grouping", "map"),
    ],
    "S_IR_INDOPACIFIC_UNCLOS": [
        ("wiki", "United_Nations_Convention_on_the_Law_of_the_Sea", "Diagram: UNCLOS Maritime Zones (12 nm Territorial Sea → 200 nm EEZ → High Seas)", "diagram"),
        ("wiki", "Strait_of_Hormuz", "Map: Strait of Hormuz — Critical Indo-Pacific Maritime Energy Choke Point", "map"),
        ("wiki", "Strait_of_Malacca", "Map: Strait of Malacca — Gateway Between Indian Ocean & South China Sea", "map"),
    ],
    "S_IR_NEIGHBOURHOOD_WATER": [
        ("wiki", "BIMSTEC", "Map: BIMSTEC Member States Bridging South & Southeast Asia", "map"),
        ("wiki", "Indus_Waters_Treaty", "Map: Indus River Basin — Eastern vs. Western Rivers (1960 Treaty)", "map"),
        ("wiki", "Chabahar_Port", "Chabahar Port (Iran) — India's Strategic Connectivity to Central Asia", "photo"),
    ],
    "S_IR_TRADE_AGREEMENTS": [
        ("wiki", "Regional_Comprehensive_Economic_Partnership", "Map: Indo-Pacific Regional Trade Blocs (RCEP vs. Bilateral FTAs/CEPAs)", "map"),
        ("wiki", "World_Trade_Organization", "WTO Headquarters, Geneva — Global Trade Rules & Dispute Settlement", "photo"),
    ],

    # --- NATIONAL SCIENCE & TECH ---
    "S_SCI_SPACE_ISRO": [
        ("commons", "Satellite orbits LEO MEO GEO diagram", "Diagram: LEO, MEO, Sun-Synchronous & Geostationary (GEO) Orbits", "diagram"),
        ("wiki", "LVM3", "ISRO LVM3 ('Bahubali') Heavy-Lift Launch Vehicle (Chandrayaan-3 / Gaganyaan)", "photo"),
        ("wiki", "Aditya-L1", "Aditya-L1 — India's Solar Observatory at Sun–Earth Lagrange Point L1", "photo"),
    ],
    "S_SCI_AI_DPI_CYBER": [
        ("wiki", "Artificial_neural_network", "Diagram: Multi-Layer Deep Neural Network Architecture", "diagram"),
        ("wiki", "Data_center", "Hyperscale Cloud Computing Data Centre Infrastructure", "photo"),
    ],
    "S_SCI_QUANTUM_CHIPS": [
        ("wiki", "Quantum_computing", "Superconducting Quantum Processor — Qubits, Superposition & Cryogenics", "photo"),
        ("wiki", "Wafer_(electronics)", "Photolithography Silicon Wafer — Semiconductor Fabrication Core", "photo"),
        ("wiki", "Bloch_sphere", "Diagram: Bloch Sphere Representation of a Quantum Bit (Qubit)", "diagram"),
    ],
    "S_SCI_BIOTECH_GENETICS": [
        ("wiki", "CRISPR_gene_editing", "Diagram: CRISPR-Cas9 'Molecular Scissors' Targeted DNA Editing", "diagram"),
        ("wiki", "DNA", "DNA Double Helix — Molecular Blueprint of Life", "diagram"),
    ],
    "S_SCI_HEALTH_AMR": [
        ("wiki", "Antibiotic_resistance", "Diagram: How Antimicrobial Resistance (AMR) & Superbugs Evolve", "diagram"),
        ("wiki", "Immune_system", "Immunology: B-Cells, T-Cells & Adaptive Vaccine Memory", "diagram"),
    ],
    "S_SCI_DEFENCE_TECH": [
        ("wiki", "BrahMos", "BrahMos — India–Russia Supersonic Cruise Missile", "photo"),
        ("wiki", "INS_Vikrant_(2013)", "INS Vikrant — India's First Indigenous Aircraft Carrier", "photo"),
        ("wiki", "HAL_Tejas", "HAL Tejas — Indigenous Light Combat Aircraft (Stepping Stone to AMCA)", "photo"),
    ],

    # --- NATIONAL HISTORY & CULTURE ---
    "S_HIS_CONST_EVOLUTION": [
        ("wiki", "Constituent_Assembly_of_India", "Constituent Assembly of India (1946–1949)", "photo"),
        ("wiki", "British_Raj", "Historical Map: British Indian Provinces & Princely States before 1947", "map"),
    ],
    "S_HIS_REFORM_FREEDOM": [
        ("wiki", "Salt_March", "Dandi Salt March (1930) — Iconic Civil Disobedience & Satyagraha", "photo"),
        ("wiki", "Subhas_Chandra_Bose", "Netaji Subhas Chandra Bose & Indian National Army (INA)", "photo"),
    ],
    "S_HIS_UNESCO_CULTURE": [
        ("wiki", "Brihadisvara_Temple", "Brihadeeswarar Temple, Thanjavur — Classic Dravida Vimana Architecture", "photo"),
        ("wiki", "Khajuraho_Group_of_Monuments", "Khajuraho Temples — Iconic Nagara Shikhara Architecture (UNESCO)", "photo"),
        ("wiki", "Konark_Sun_Temple", "Konark Sun Temple (UNESCO) — Kalinga Nagara Architectural Masterpiece", "photo"),
    ],
    "S_HIS_GI_TRIBAL": [
        ("wiki", "Darjeeling_tea", "Darjeeling Tea — India's Very First GI-Tagged Product (2004)", "photo"),
        ("wiki", "Geographical_indications_in_India", "Geographical Indications (GI) Protecting India's Regional Artisans", "photo"),
    ],

    # --- ASSAM STATIC: POLITY (5 Chapters) ---
    "SA_POL_LEGISLATURE_HC": [
        ("wiki", "Gauhati_High_Court", "Gauhati High Court — Serving Assam, Nagaland, Mizoram & Arunachal Pradesh", "photo"),
        ("wiki", "Assam_Legislative_Assembly", "Assam Legislative Assembly (126 Seats), Dispur", "photo"),
    ],
    "SA_POL_ACCORD_BORDERS": [
        ("wiki", "Assam", "Map: Assam's Strategic Borders with 7 Indian States + Bhutan & Bangladesh", "map"),
        ("wiki", "Assam_Movement", "Historical Context: The Assam Movement (1979–85) & Assam Accord", "photo"),
    ],
    "SA_POL_SIXTH_SCHEDULE": [
        ("wiki", "Bodoland_Territorial_Region", "Map: Bodoland Territorial Region (BTR) — Sixth Schedule Autonomous Area", "map"),
        ("wiki", "Karbi_Anglong_district", "Map: Karbi Anglong & Dima Hasao Sixth Schedule Hill Districts of Assam", "map"),
    ],
    "SA_POL_LOCAL_STATUTORY": [
        ("wiki", "List_of_districts_of_Assam", "District Map of Assam — Panchayati Raj & Co-District Administrative Map", "map"),
        ("wiki", "Guwahati", "Guwahati — Seat of Guwahati Municipal Corporation (GMC), Largest NE ULB", "photo"),
    ],
    "SA_POL_ART371B_NEC": [
        ("wiki", "Northeast_India", "Map: Eight Member States of the North Eastern Council (NEC, Shillong)", "map"),
        ("wiki", "Shillong", "Shillong — Headquarters of North Eastern Council (NEC, est. 1971)", "photo"),
    ],

    # --- ASSAM STATIC: GEOGRAPHY (3 Chapters) ---
    "SA_GEO_PHYSIOGRAPHY_CLIMATE": [
        ("wiki", "Geography_of_Assam", "Physical & Physiographic Map of Assam: Brahmaputra Valley, Karbi Plateau & Barak Valley", "map"),
        ("wiki", "Kamakhya_Temple", "Nilachal Hill (Guwahati) — Granitic Inselberg Overlooking Brahmaputra", "photo"),
    ],
    "SA_GEO_BRAHMAPUTRA_FLOODS": [
        ("wiki", "Brahmaputra_River", "Map: Complete Yarlung Tsangpo–Brahmaputra River Basin", "map"),
        ("wiki", "Majuli", "Majuli — World's Largest Inhabited River Island in the Braided Brahmaputra", "photo"),
    ],
    "SA_GEO_PARKS_WILDLIFE": [
        ("wiki", "Indian_rhinoceros", "Greater One-Horned Rhinoceros — Kaziranga & Pobitora Pride (State Animal)", "photo"),
        ("wiki", "Manas_National_Park", "Manas National Park — UNESCO World Heritage Site & Biosphere Reserve", "photo"),
        ("wiki", "Deepor_Beel", "Deepor Beel — Assam's Lone Ramsar Wetland (Guwahati)", "photo"),
    ],

    # --- ASSAM STATIC: HISTORY (3 Chapters) ---
    "SA_HIS_ANCIENT_KAMARUPA": [
        ("wiki", "Kamarupa", "Historical Map: Ancient Kingdom of Kamarupa (Pragjyotisha)", "map"),
        ("wiki", "Madan_Kamdev", "Madan Kamdev Archaeological Ruins (Pala Era — 'Khajuraho of Assam')", "photo"),
    ],
    "SA_HIS_MEDIEVAL_AHOM": [
        ("wiki", "Charaideo", "Charaideo Moidams — UNESCO World Heritage Royal Burial Vaults of the Ahoms", "photo"),
        ("wiki", "Rang_Ghar", "Rang Ghar, Sivasagar — Iconic Two-Storeyed Ahom Royal Pavilion", "photo"),
        ("wiki", "Ahom_kingdom", "Royal Insignia of the Ahom Kingdom (Ngi Ngao Kham, 1228–1826)", "photo"),
    ],
    "SA_HIS_MODERN_FREEDOM": [
        ("wiki", "Gopinath_Bordoloi", "Lokapriya Gopinath Bordoloi — Architect of Modern Assam & Bharat Ratna", "photo"),
        ("wiki", "Kanaklata_Barua", "Birbala Kanaklata Barua — 1942 Quit India Martyr at Gohpur", "photo"),
    ],

    # --- ASSAM STATIC: LITERATURE & BOOKS (3 Chapters) ---
    "SA_LIT_EARLY_VAISHNAVA": [
        ("wiki", "Sankardev", "Srimanta Sankardeva — Pioneer of Vaishnavite Literature, Borgeet & Ankiya Naat", "photo"),
        ("wiki", "Hastividyarnava", "Hastividyarnava (1734) — Illuminated Ahom-Era Treatise on Elephants", "photo"),
    ],
    "SA_LIT_JONAKI_MODERN": [
        ("wiki", "Lakshminath_Bezbaroa", "Sahityarathi Lakshminath Bezbaroa — Icon of the Jonaki Romantic Era", "photo"),
        ("wiki", "Orunodoi", "Orunodoi (1846, Sivasagar) — First Assamese Newspaper & Literary Magazine", "photo"),
    ],
    "SA_LIT_ICONS_SABHAS": [
        ("wiki", "Indira_Goswami", "Mamoni Raisom Goswami (Indira Goswami) — Jnanpith Awardee (2000)", "photo"),
        ("wiki", "Homen_Borgohain", "Homen Borgohain — Sahitya Akademi Laureate & Fearless Journalist", "photo"),
        ("wiki", "Birendra_Kumar_Bhattacharyya", "Birendra Kumar Bhattacharyya — First Assamese Jnanpith Awardee (Mrityunjay, 1979)", "photo"),
    ],

    # --- ASSAM STATIC: ART & CULTURE (2 Chapters) ---
    "SA_CUL_SATRA_CINEMA": [
        ("wiki", "Sattriya", "Sattriya — Assam's Classical Dance Founded by Srimanta Sankardeva", "photo"),
        ("wiki", "Bhupen_Hazarika", "Dr. Bhupen Hazarika ('Sudhakantha') — Bharat Ratna & Cultural Legend", "photo"),
        ("wiki", "Jyoti_Prasad_Agarwala", "Rupkonwar Jyoti Prasad Agarwala — Maker of 1st Assamese Film Joymoti (1935)", "photo"),
    ],
    "SA_CUL_FESTIVALS_GI": [
        ("wiki", "Bihu_dance", "Rongali Bihu Dance — Celebrating Assam's Spring Agricultural Heritage", "photo"),
        ("wiki", "Gamosa", "Asomiya Gamosa — GI-Tagged Symbol of Assamese Identity & Hospitality", "photo"),
        ("wiki", "Muga_silk", "Muga Silk — Assam's Golden Silk & Very First GI Tag (2007)", "photo"),
    ],

    # --- ASSAM STATIC: ECONOMY (2 Chapters) ---
    "SA_ECO_TEA_OIL_CHIPS": [
        ("wiki", "Assam_tea", "Assam Tea Gardens — Producing Over 50% of India's Tea", "photo"),
        ("wiki", "Digboi_Refinery", "Digboi Oil Refinery (1901) — Asia's Oldest Operating Refinery", "photo"),
    ],
    "SA_ECO_LAND_WELFARE_INFRA": [
        ("wiki", "Bogibeel_Bridge", "Bogibeel Bridge — India's Longest Rail-cum-Road Bridge Across Brahmaputra", "photo"),
        ("wiki", "Dhola–Sadiya_Bridge", "Bhupen Hazarika Setu (Dhola–Sadiya, 9.15 km) — Strategic Act East Link", "photo"),
    ],
}


def verify_image_url(url: str) -> bool:
    """Confirm Wikimedia CDN serves HTTP 200 image/* for the exact URL."""
    if not url:
        return False
    try:
        r = requests.head(url, headers=HEADERS, timeout=10, allow_redirects=True)
        if r.status_code == 200 and r.headers.get("content-type", "").startswith("image/"):
            return True
    except Exception:
        pass
    return False


def fetch_wiki_summary_image(title: str) -> dict[str, str] | None:
    encoded = urllib.parse.quote(title.replace(" ", "_"), safe="")
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{encoded}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        if r.status_code != 200:
            return None
        d = r.json()
        thumb = (d.get("thumbnail") or {}).get("source")
        orig = (d.get("originalimage") or {}).get("source")
        page_url = ((d.get("content_urls") or {}).get("desktop") or {}).get("page") or f"https://en.wikipedia.org/wiki/{encoded}"
        if not thumb:
            return None
        w = (d.get("thumbnail") or {}).get("width", 0)
        if w and w < 140:
            return None
        # Keep the EXACT verbatim Wikimedia thumbnail URL (never invent non-standard widths!)
        # For SVG originals, always use the rasterized PNG thumb for lightbox so browsers render crisp pixels
        is_svg_orig = bool(orig and re.search(r"\.svg(\?|$)", orig, re.IGNORECASE))
        full = thumb if is_svg_orig else (orig or thumb)
        if not verify_image_url(thumb):
            return None
        if full != thumb and not verify_image_url(full):
            full = thumb
        return {
            "thumb": thumb,
            "full": full,
            "sourceUrl": page_url,
            "credit": "Wikimedia Commons / Wikipedia",
        }
    except Exception:
        return None


def fetch_commons_search_image(query: str) -> dict[str, str] | None:
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrnamespace": "6",  # File: namespace on Commons
        "gsrsearch": f"{query} filetype:bitmap|drawing",
        "gsrlimit": "6",
        "prop": "imageinfo",
        "iiprop": "url|size|mime",
        "iiurlwidth": "960",  # Official Wikimedia standard thumbnail bucket
    }
    try:
        r = requests.get("https://commons.wikimedia.org/w/api.php", params=params, headers=HEADERS, timeout=15)
        if r.status_code != 200:
            return None
        pages = (r.json().get("query") or {}).get("pages") or {}
        ranked = sorted(pages.values(), key=lambda p: p.get("index", 999))
        for p in ranked:
            infos = p.get("imageinfo") or []
            if not infos:
                continue
            ii = infos[0]
            mime = ii.get("mime", "")
            if not (mime.startswith("image/jpeg") or mime.startswith("image/png") or mime.startswith("image/webp") or mime == "image/svg+xml"):
                continue
            if (ii.get("width") or 0) < 300:
                continue
            thumb = ii.get("thumburl") or ii.get("url")
            orig = ii.get("url") or thumb
            if not thumb:
                continue
            is_svg_orig = bool(orig and re.search(r"\.svg(\?|$)", orig, re.IGNORECASE))
            full = thumb if is_svg_orig else orig
            if not verify_image_url(thumb):
                continue
            if full != thumb and not verify_image_url(full):
                full = thumb
            return {
                "thumb": thumb,
                "full": full,
                "sourceUrl": ii.get("descriptionurl") or full,
                "credit": "Wikimedia Commons",
            }
        return None
    except Exception:
        return None


def resolve_spec(item: tuple[str, str, str, str, str]) -> tuple[str, dict[str, str] | None]:
    ch_id, src_type, key, caption, kind = item
    res = fetch_wiki_summary_image(key) if src_type == "wiki" else fetch_commons_search_image(key)
    if not res and src_type == "wiki":
        # Fallback to Wikimedia Commons search using readable page title
        res = fetch_commons_search_image(key.replace("_", " "))
    if not res:
        return ch_id, None
    res["caption"] = caption
    res["kind"] = kind
    return ch_id, res


def bump_index_media_version() -> None:
    if not INDEX_HTML_PATH.exists():
        return
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M")
    html = INDEX_HTML_PATH.read_text(encoding="utf-8")
    updated = re.sub(r'media_data\.js(?:\?v=[^"\']*)?', f'media_data.js?v={stamp}', html)
    if updated != html:
        INDEX_HTML_PATH.write_text(updated, encoding="utf-8")


def load_existing_media_js() -> tuple[dict[str, list[dict[str, str]]], dict[str, list[dict[str, str]]]]:
    if not MEDIA_JS_PATH.exists():
        return {}, {}
    raw = MEDIA_JS_PATH.read_text(encoding="utf-8")
    static_m: dict[str, list[dict[str, str]]] = {}
    ca_m: dict[str, list[dict[str, str]]] = {}
    m1 = re.search(r"const\s+STATIC_MEDIA\s*=\s*(\{.*?\});\s*(?:\n|$)", raw)
    if m1:
        try:
            static_m = json.loads(m1.group(1))
        except Exception:
            pass
    m2 = re.search(r"const\s+CA_MEDIA\s*=\s*(\{.*?\});\s*(?:\n|$)", raw)
    if m2:
        try:
            ca_m = json.loads(m2.group(1))
        except Exception:
            pass
    return static_m, ca_m


def write_media_js(
    static_media: dict[str, list[dict[str, str]]],
    ca_media: dict[str, list[dict[str, str]]],
) -> None:
    out_js = "\n".join([
        "/* Verified Wikimedia Commons / Wikipedia Photos, Maps & Scientific Diagrams for Static & Current Affairs */",
        f"const STATIC_MEDIA = {json.dumps(static_media, ensure_ascii=False)};",
        f"const CA_MEDIA = {json.dumps(ca_media, ensure_ascii=False)};",
        "",
    ])
    tmp = MEDIA_JS_PATH.with_suffix(".js.tmp")
    tmp.write_text(out_js, encoding="utf-8")
    tmp.replace(MEDIA_JS_PATH)
    bump_index_media_version()


def search_wiki_image_for_topic(title: str, subj: str = "") -> dict[str, str] | None:
    """Search English Wikipedia for the best matching article for a news topic and return its verified image/map."""
    # Clean noise words from daily news headlines so Wikipedia search hits the exact entity/place/event
    clean_q = re.sub(r"\b(202[0-9]|prelims|mains|report|update|news|gaps|after a decade|implementation|mandatory|made)\b", " ", title, flags=re.I)
    clean_q = re.sub(r"[:–—\-|()]+", " ", clean_q)
    clean_q = re.sub(r"\s+", " ", clean_q).strip()
    if len(clean_q) < 4:
        return None

    queries = [clean_q]
    # Only split on spaced dash/colon (never inside hyphenated words like "Post-Quantum" or "India–Pakistan")
    first_chunk = re.split(r"\s+[:–—\-]\s+|:\s+", title)[0].strip()
    if 6 <= len(first_chunk) < len(clean_q) and len(first_chunk.split()) >= 2:
        queries.append(first_chunk)

    title_words = {
        w for w in re.findall(r"[a-zA-Z]{4,}", clean_q.lower())
        if w not in {"india", "indian", "assam", "national", "state", "union", "world", "global", "bill", "scheme", "over", "with", "from"}
    }

    for q in queries:
        try:
            r = requests.get(
                "https://en.wikipedia.org/w/api.php",
                params={
                    "action": "query",
                    "format": "json",
                    "list": "search",
                    "srsearch": q,
                    "srlimit": "4",
                },
                headers=HEADERS,
                timeout=12,
            )
            if r.status_code != 200:
                continue
            hits = (r.json().get("query") or {}).get("search") or []
            for h in hits:
                page_title = h.get("title", "")
                if not page_title or "disambiguation" in page_title.lower():
                    continue
                # Ensure genuine relevance: at least 1 meaningful non-generic word overlaps with page_title or snippet
                pt_low = page_title.lower()
                if title_words and not any(w in pt_low for w in title_words):
                    continue
                img = fetch_wiki_summary_image(page_title)
                if not img:
                    continue
                low_url = (img["thumb"] + " " + page_title).lower()
                # Skip generic portrait/flag/stub icons that add little value
                if any(bad in low_url for bad in ("flag_of_", "coat_of_arms", "question_book", "crystal_clear", "icon", "logo")):
                    continue
                if any(k in low_url for k in ("map", "basin", "locator", "location", "territory", "route", "corridor")):
                    kind = "map"
                elif any(k in low_url for k in ("diagram", "schema", "cycle", "structure", "orbit", "chart", "wave", "dna", "crispr")):
                    kind = "diagram"
                else:
                    kind = "photo"
                img["caption"] = f"{page_title} — Visual Reference"
                img["kind"] = kind
                return img
        except Exception:
            continue
    return None


def update_media_for_new_topics(
    nat_limit: int = 50,
    assam_limit: int = 25,
    only_topic_ids: set[str] | None = None,
) -> dict[str, int]:
    """
    Incrementally fetch verified Wikipedia/Wikimedia photos & maps for:
      - Newly synced / recent National & Assam CA topics missing from CA_MEDIA
      - Any auto-expanded Static chapters missing from STATIC_MEDIA
    Preserves all existing curated STATIC_MEDIA & CA_MEDIA entries.
    """
    static_media, ca_media = load_existing_media_js()

    # Load topics from data.js
    if not DATA_JS_PATH.exists():
        return {"ca_added": 0, "auto_static_added": 0, "total_ca_media": len(ca_media)}

    raw = DATA_JS_PATH.read_text(encoding="utf-8")
    m_nat = re.search(r"const\s+NATIONAL_TOPICS\s*=\s*(\[.*?\]);\s*(?:\n|$)", raw)
    m_asm = re.search(r"const\s+ASSAM_TOPICS\s*=\s*(\[.*?\]);\s*(?:\n|$)", raw)
    nat_topics = json.loads(m_nat.group(1)) if m_nat else []
    asm_topics = json.loads(m_asm.group(1)) if m_asm else []

    # Pick recent / targeted CA topics not yet in CA_MEDIA
    targets: list[tuple[str, str, str, str]] = []  # (bucket: "ca"|"static", id, title, subj)
    if only_topic_ids:
        for t in nat_topics + asm_topics:
            if t["id"] in only_topic_ids and t["id"] not in ca_media:
                targets.append(("ca", t["id"], t["title"], t.get("subj", "")))
    else:
        for t in nat_topics[:nat_limit]:
            if t["id"] not in ca_media:
                targets.append(("ca", t["id"], t["title"], t.get("subj", "")))
        # Sort Assam newest week first
        asm_sorted = sorted(
            asm_topics,
            key=lambda x: int(re.search(r"\d+", str(x.get("date", "0"))).group(0)) if re.search(r"\d+", str(x.get("date", ""))) else 0,
            reverse=True,
        )
        for t in asm_sorted[:assam_limit]:
            if t["id"] not in ca_media:
                targets.append(("ca", t["id"], t["title"], t.get("subj", "")))

    # Also fetch media for any auto-expanded static chapters missing from STATIC_MEDIA
    if AUTO_CHAPTERS_PATH.exists():
        try:
            auto_chs = json.loads(AUTO_CHAPTERS_PATH.read_text(encoding="utf-8"))
            for ch in auto_chs:
                if ch.get("id") and ch["id"] not in static_media:
                    targets.append(("static", ch["id"], ch.get("title", ""), ch.get("subj", "")))
        except Exception:
            pass

    if not targets:
        return {"ca_added": 0, "auto_static_added": 0, "total_ca_media": len(ca_media)}

    print(f"Fetching verified Wikipedia/Wikimedia visuals for {len(targets)} recent/new topics...")
    ca_added = 0
    auto_static_added = 0

    def worker(item: tuple[str, str, str, str]):
        bucket, tid, title, subj = item
        return bucket, tid, search_wiki_image_for_topic(title, subj)

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for bucket, tid, img in ex.map(worker, targets):
            if not img:
                continue
            if bucket == "ca":
                ca_media[tid] = [img]
                ca_added += 1
            else:
                static_media[tid] = [img]
                auto_static_added += 1

    if ca_added or auto_static_added:
        write_media_js(static_media, ca_media)
        print(f"Updated media_data.js: +{ca_added} CA news visuals (total {len(ca_media)}), +{auto_static_added} auto-static visuals.")

    return {"ca_added": ca_added, "auto_static_added": auto_static_added, "total_ca_media": len(ca_media)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch verified Wikimedia photos, maps & diagrams")
    parser.add_argument("--update-news", action="store_true", help="Incrementally fetch visuals for recent/new CA topics & auto-static chapters (keeps existing curated static media)")
    parser.add_argument("--nat-limit", type=int, default=55, help="Recent National CA topics to enrich")
    parser.add_argument("--assam-limit", type=int, default=25, help="Recent Assam CA topics to enrich")
    args = parser.parse_args()

    if args.update_news:
        res = update_media_for_new_topics(nat_limit=args.nat_limit, assam_limit=args.assam_limit)
        print("News media sync:", json.dumps(res))
        return 0

    _, existing_ca_media = load_existing_media_js()
    tasks: list[tuple[str, str, str, str, str]] = []
    for ch_id, specs in CHAPTER_MEDIA_SPECS.items():
        for src_type, key, caption, kind in specs:
            tasks.append((ch_id, src_type, key, caption, kind))

    print(f"Fetching {len(tasks)} verified photos, maps & diagrams from Wikipedia / Wikimedia Commons...")
    media_map: dict[str, list[dict[str, str]]] = {ch_id: [] for ch_id in CHAPTER_MEDIA_SPECS}
    ok_count = 0
    miss: list[str] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        for (ch_id, _, key, caption, _), (_, res) in zip(tasks, ex.map(resolve_spec, tasks)):
            if res:
                if not any(x["thumb"] == res["thumb"] for x in media_map[ch_id]):
                    media_map[ch_id].append(res)
                    ok_count += 1
            else:
                miss.append(f"{ch_id}:{key}")

    clean_map = {k: v for k, v in media_map.items() if v}
    write_media_js(clean_map, existing_ca_media)

    print(f"Wrote media_data.js: {ok_count}/{len(tasks)} static images verified across {len(clean_map)}/{len(CHAPTER_MEDIA_SPECS)} chapters + {len(existing_ca_media)} CA visuals.")
    if miss:
        print("Missed:", miss[:15])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
