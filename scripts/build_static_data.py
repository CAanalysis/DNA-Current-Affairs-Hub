#!/usr/bin/env python3
"""
Build separate National Static (`Static_National`) and Assam Static (`Static_Assam`)
textbook datasets inside `static_data.js`, cross-linked bidirectionally to all
National & Assam Current Affairs topics in `data.js`, with automatic gap detection
and chapter auto-expansion.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

import requests

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_DIR = SCRIPT_DIR.parent
DATA_JS_PATH = REPO_DIR / "data.js"
STATIC_JS_PATH = REPO_DIR / "static_data.js"
INDEX_HTML_PATH = REPO_DIR / "index.html"
AUTO_CHAPTERS_PATH = SCRIPT_DIR / "static_chapters_auto.json"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from static_chapters_part1 import CHAPTERS_PART_1
from static_chapters_part2 import CHAPTERS_PART_2
from static_chapters_assam import ASSAM_STATIC_CHAPTERS

NATIONAL_STATIC_CHAPTERS: list[dict[str, Any]] = CHAPTERS_PART_1 + CHAPTERS_PART_2

STATIC_NATIONAL_DEFS = [
    {"key": "Static Polity", "label": "Polity & Constitution"},
    {"key": "Static Economy", "label": "Economy"},
    {"key": "Static Geography", "label": "Geography & Environment"},
    {"key": "Static IR", "label": "IR & Global Bodies"},
    {"key": "Static SciTech", "label": "Science & Tech"},
    {"key": "Static History", "label": "History & Culture"},
]

STATIC_ASSAM_DEFS = [
    {"key": "Assam Static Polity", "label": "Assam Polity"},
    {"key": "Assam Static Geography", "label": "Assam Geography"},
    {"key": "Assam Static History", "label": "Assam History"},
    {"key": "Assam Static Literature", "label": "Literature & Books"},
    {"key": "Assam Static Culture", "label": "Art & Culture"},
    {"key": "Assam Static Economy", "label": "Assam Economy"},
]

STATIC_TYPE_LABELS = {
    "articles": "Articles & Amendments",
    "acts": "Acts, Treaties & Schemes",
    "institutions": "Institutions & Bodies",
    "places": "Places, Rivers & Ecology",
    "concepts": "Core Theory & Tech",
}

STATIC_EXPLANATIONS = {
    "subjects": {
        # National Static
        "Static Polity": {
            "summary": "M. Laxmikanth, D.D. Basu & NCERT textbook theory: Preamble, FRs, DPSP, Union Executive, Parliament, Federalism, Judiciary, Emergency & Local Bodies.",
            "points": [
                "Covers the complete constitutional spine with everyday analogies, exact Articles/Amendments, Prelims traps, and Mains frameworks.",
                "Cross-linked to matching 2026 National & Assam Current Affairs topics."
            ]
        },
        "Static Economy": {
            "summary": "NCERT Macroeconomics & Ramesh Singh / Vivek Singh foundations: RBI Monetary Policy, Inflation, Budget/GST, Banking/UPI, BoP, MSP & Growth.",
            "points": [
                "Focuses on evergreen mechanisms (how repo rates affect EMIs, CPI vs WPI, A2+FL vs C2 MSP, BoP vs Forex) with high-yield Prelims distinctions."
            ]
        },
        "Static Geography": {
            "summary": "NCERT Physical Geography, GC Leong & Shankar IAS Environment: Monsoon, ENSO, Cyclones, Himalayas/GLOFs, WPA 1972, Ramsar & Climate Treaties.",
            "points": [
                "Clear physical processes and ecological laws with side-by-side comparisons (National Park vs Sanctuary vs Biosphere Reserve)."
            ]
        },
        "Static IR": {
            "summary": "Standard International Relations textbook modules: UN/Bretton Woods, G20/BRICS, QUAD/ASEAN/UNCLOS, Neighbourhood Water Treaties & FTA/CEPA.",
            "points": [
                "Clarifies memberships, legal status, maritime zones, and India's strategic posture for Prelims & GS Paper II."
            ]
        },
        "Static SciTech": {
            "summary": "NCERT Science & Prelims/Mains Sci-Tech theory: Orbits & ISRO, AI/DPI/DPDP, Quantum & Semiconductors, CRISPR/Biotech, Vaccines/AMR & Defence.",
            "points": [
                "Breaks down complex technology using intuitive real-world analogies alongside exact exam distinctions."
            ]
        },
        "Static History": {
            "summary": "Spectrum, Nitin Singhania & NCERT Heritage: Constitutional Evolution (1773–1947), Social Reformers, UNESCO Sites, Temples, Classical Languages & GI Act.",
            "points": [
                "Timeless historical and cultural foundations linked to current heritage anniversaries and UNESCO/GI news."
            ]
        },
        # Assam Static (Dedicated 6 subjects!)
        "Assam Static Polity": {
            "summary": "Assam State Legislature (126 seats), Executive & Gauhati High Court, Assam Accord (Sec. 6A), Sixth Schedule ADCs, APRA Panchayats/Statutory Councils & Art. 371B/244A/NEC.",
            "points": [
                "Complete APSC GS Paper II & V Polity spine distinguishing Constitutional Sixth Schedule ADCs from State-Act Statutory Councils."
            ]
        },
        "Assam Static Geography": {
            "summary": "Assam Physiography (Brahmaputra/Barak Valleys, Karbi Plateau, Barail Range), Soils/Minerals, Flood & Erosion dynamics, National Parks (Kaziranga to Sikhna Jwhwlao) & Deepor Beel.",
            "points": [
                "Grounded in Assam SEBA Class 9–10 Geography, Elective Geography, and Forest Dept/Shankar IAS conservation facts."
            ]
        },
        "Assam Static History": {
            "summary": "Ancient Kamarupa (Varman, Salastambha, Pala), Medieval Ahom Kingdom (1228–1826, Paik, Saraighat, Charaideo Moidams) & Modern Assam (Yandabo, Phulaguri, Patharughat, Freedom Movement).",
            "points": [
                "Chronological APSC GS-V historical narrative based on S.L. Baruah, Edward Gait, Assam SEBA History & Assampedia."
            ]
        },
        "Assam Static Literature": {
            "summary": "Assamese & Bodo Literature Canon: Charyapada, Madhava Kandali, Sankardeva–Madhavdeva, Bhattadeva, Buranjis, Orunodoi, Jonaki Trinity, Landmark Books, Jnanpith/Sahitya Akademi Laureates & Classical Language (2024).",
            "points": [
                "Dedicated reference for high-frequency APSC questions on Assamese books, authors, firsts, and Sahitya Sabhas."
            ]
        },
        "Assam Static Culture": {
            "summary": "Neo-Vaishnavite Heritage (Satra, Namghar, Bhaona, Sattriya), Assam Cinema & Mobile Theatre, Bihu & Tribal Festivals (Bagurumba, Ali-Aye-Ligang, Jhumoir, Jonbeel Mela) & 30+ GI Crafts.",
            "points": [
                "Evergreen cultural guide covering performing arts, tribal traditions, and GI-tagged Assamese crafts."
            ]
        },
        "Assam Static Economy": {
            "summary": "Assam Tea, 4 Oil Refineries & Bamboo 2G Bio-Ethanol, Jagiroad Semiconductor Hub, Land Governance (Mission Basundhara / e-Khazna), Act East Bridges/Waterways & Flagship Welfare Schemes.",
            "points": [
                "Based on Economic Survey of Assam, Assam Land & Revenue Regulation 1886, and APSC GS Paper V."
            ]
        },
    },
    "pillars": {
        "Constitutional Framework & Rights": {"summary": "Preamble, FRs, DPSP, Citizenship, Union Executive, Parliament, Federalism, Emergency & Art. 368.", "points": ["Core Laxmikanth constitutional architecture."]},
        "Laws, Judiciary & Governance": {"summary": "Supreme Court doctrines, Constitutional & Statutory Bodies, Parliamentary Committees, 73rd/74th Local Bodies & Social Justice.", "points": ["Institutional checks and citizen-centric governance."]},
        "Monetary, Banking & Fiscal Core": {"summary": "RBI tools, Inflation, Budget/GST, Banking/UPI & Balance of Payments.", "points": ["Core macroeconomic theory and everyday financial intuition."]},
        "Real Economy, Agri & Infrastructure": {"summary": "Agriculture/MSP, Food Security, GDP/Middle-Income Trap, PM Gati Shakti, PLI & Energy Transition.", "points": ["Sectoral foundations linking macro policy to farms and factories."]},
        "Physical Geography & Disasters": {"summary": "Monsoon & ENSO, Cyclones & AQI, Himalayan Physiography, GLOFs & NDMA Disaster Framework.", "points": ["NCERT physical processes behind India's recurring weather & geological events."]},
        "Biodiversity, Parks & Climate Treaties": {"summary": "WPA 1972, Protected Areas, IUCN, Ramsar Wetlands, Mangroves, UNFCCC/Paris & Biochar.", "points": ["High-yield Shankar IAS environment laws and conventions."]},
        "Global Groupings & Multilateral Bodies": {"summary": "UN/ICJ/IMF/WTO, G20/BRICS, Indo-Pacific, QUAD, ASEAN, SCO & UNCLOS Maritime Law.", "points": ["Core global institutional architecture and maritime rules."]},
        "Neighbourhood, Treaties & Geopolitics": {"summary": "SAARC vs BIMSTEC, Indus/Ganga/Teesta Water Treaties, Connectivity Corridors & FTA/CEPA ladder.", "points": ["Regional diplomacy and international trade principles."]},
        "Space, Frontier Tech & Digital Core": {"summary": "Orbits & ISRO Launchers, AI/Cloud/DPI/DPDP, Quantum Computing, PQC/QKD & Semiconductors.", "points": ["Core physics and digital infrastructure principles."]},
        "Biotech, Health & Defence Tech": {"summary": "CRISPR/GMOs/CAR-T, Immunology, Vaccines & AMR, Ballistic vs Cruise Missiles & Stealth (AMCA).", "points": ["Applied biology, public health science, and indigenous defence."]},
        "Modern History & Heritage": {"summary": "1773–1947 Constitutional Acts, Reformers/Satyagraha, UNESCO Sites, Classical Languages & GI Act.", "points": ["Spectrum & Nitin Singhania static concepts."]},
        # Assam Static Pillars
        "State Constitutional Machinery": {"summary": "Assam Assembly (126 seats), Executive/Cabinet, Advocate General, APSC & Gauhati High Court (4 states).", "points": ["Core constitutional machinery of Assam."]},
        "Identity, Citizenship & Federalism": {"summary": "Assam Accord (1985), Clause 6, Sec. 6A, Borders, Art. 371B, Art. 244A, NEC & DoNER.", "points": ["Asymmetric federalism & historical citizenship framework of Assam."]},
        "Autonomous & Local Governance": {"summary": "Sixth Schedule ADCs (BTR/KAAC/DHAC) vs Assam Panchayati Raj (APRA 1994), GMC & Statutory Councils.", "points": ["Assam's unique dual rural and autonomous governance system."]},
        "Physical Geography & Resources": {"summary": "Brahmaputra/Barak Valleys, Karbi Plateau, Barail Range, Bordoisila climate, soils, forests & minerals.", "points": ["Spatial and natural resource geography of Assam."]},
        "Drainage & Disasters": {"summary": "Brahmaputra & Barak tributaries, braided river dynamics, 1950 earthquake impact, floods & erosion.", "points": ["Understanding Assam's annual hydrological cycle."]},
        "Biodiversity & Conservation": {"summary": "Assam's National Parks (Kaziranga to Sikhna Jwhwlao), Biosphere Reserves, Pobitora & Deepor Beel.", "points": ["High-yield APSC wildlife & Ramsar ecology."]},
        "Ancient & Early Medieval Assam": {"summary": "Pragjyotisha, Kamarupa dynasties (Varman, Salastambha, Pala), inscriptions & Koch/Chutia/Kachari kingdoms.", "points": ["Pre-Ahom historical foundations of Assam."]},
        "Medieval Assam (1228–1826)": {"summary": "600-year Ahom Kingdom, Sukaphaa, Paik system, Saraighat (Lachit), Charaideo Moidams & Moamoria rebellion.", "points": ["Heart of medieval Assam history for APSC."]},
        "Modern Assam & Freedom Movement": {"summary": "Treaty of Yandabo (1826), Maniram Dewan, Phulaguri/Patharughat, Kanaklata, Kushal Konwar & Gopinath Bordoloi.", "points": ["Colonial Assam and its decisive role in India's freedom struggle."]},
        "Classical & Medieval Literature": {"summary": "Charyapada, Madhava Kandali, Sankardeva–Madhavdeva, Bhattadeva prose & Ahom Buranjis.", "points": ["1,500-year foundation behind Assamese Classical Language status."]},
        "Modern Assamese Literature & Books": {"summary": "Orunodoi, Jonaki Trinity (Bezbaroa), Hem Kosha, first novels/plays & Ramdhenu modernism.", "points": ["Landmark books and literary eras frequently asked in APSC."]},
        "Literary Laureates & Institutions": {"summary": "3 Jnanpith awardees, Sahitya Akademi masters, Homen Borgohain, Asam & Bodo Sahitya Sabhas.", "points": ["Modern literary icons and cultural institutions."]},
        "Vaishnavite Heritage & Performing Arts": {"summary": "Satras, Namghars, Bhaona, Sattriya Classical Dance, Assamese Cinema & Mobile Theatre.", "points": ["Assam's spiritual and performing arts traditions."]},
        "Folk, Tribal & Craft Heritage": {"summary": "Bihu agricultural cycle, Bodo/Mising/Karbi/Tiwa/Tea-Tribe festivals & 30+ GI-tagged crafts.", "points": ["Living pluralistic heritage of Assam."]},
        "Resources, Industry & Agriculture": {"summary": "Assam Tea, 4 Oil Refineries, Bamboo 2G Bio-Ethanol & Tata Jagiroad Semiconductor plant.", "points": ["Assam's industrial evolution from commodities to high-tech."]},
        "Land Governance, Connectivity & Welfare": {"summary": "Mission Basundhara, e-Khazna, Act East bridges/NW-2 & Orunodoi/Nijut Moina/Gunotsav.", "points": ["Digital land administration and human-capital welfare in Assam."]},
    },
    "clusters": {}
}

COMPATIBLE_CA_SUBJECTS: dict[str, set[str]] = {
    "Static Polity": {"Polity", "Misc", "Assam Polity"},
    "Static Economy": {"Economy", "Assam Economy", "Misc"},
    "Static Geography": {"Geography", "Assam Geography", "Misc"},
    "Static IR": {"IR", "Economy", "Misc"},
    "Static SciTech": {"SciTech", "Assam SciTech", "Misc", "Economy"},
    "Static History": {"History", "Assam History", "Misc", "Polity"},
    "Assam Static Polity": {"Assam Polity", "Assam Misc", "Polity"},
    "Assam Static Geography": {"Assam Geography", "Assam Misc", "Geography"},
    "Assam Static History": {"Assam History", "Assam Misc", "History"},
    "Assam Static Literature": {"Assam History", "Assam Misc", "History", "Misc"},
    "Assam Static Culture": {"Assam History", "Assam Misc", "History"},
    "Assam Static Economy": {"Assam Economy", "Assam SciTech", "Assam Polity", "Assam Misc", "Economy"},
}

ASSAM_STATIC_SUBJ_SET = {d["key"] for d in STATIC_ASSAM_DEFS}


def load_data_js() -> dict[str, Any]:
    raw = DATA_JS_PATH.read_text(encoding="utf-8")
    out: dict[str, Any] = {}
    for var_name in ("SUBJECT_DEFS", "HIERARCHY_EXPLANATIONS", "NATIONAL_TOPICS", "ASSAM_TOPICS"):
        m = re.search(rf"const\s+{var_name}\s*=\s*(.+?);\s*(?:\n|$)", raw)
        if not m:
            raise RuntimeError(f"Could not locate {var_name} in {DATA_JS_PATH}")
        out[var_name] = json.loads(m.group(1))
    return out


def bump_index_static_version() -> None:
    if not INDEX_HTML_PATH.exists():
        return
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M")
    html = INDEX_HTML_PATH.read_text(encoding="utf-8")
    updated = re.sub(r'static_data\.js(?:\?v=[^"\']*)?', f'static_data.js?v={stamp}', html)
    if updated != html:
        INDEX_HTML_PATH.write_text(updated, encoding="utf-8")


def load_auto_chapters() -> list[dict[str, Any]]:
    if not AUTO_CHAPTERS_PATH.exists():
        return []
    try:
        data = json.loads(AUTO_CHAPTERS_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def save_auto_chapters(chapters: list[dict[str, Any]]) -> None:
    AUTO_CHAPTERS_PATH.parent.mkdir(parents=True, exist_ok=True)
    AUTO_CHAPTERS_PATH.write_text(json.dumps(chapters, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


CURRENT_HEADING_RE = re.compile(
    r"(what(?:'s|’s|\s+is)\s+(?:the\s+)?news|current\s+(?:news|context|case|status|development)|"
    r"why\s+in\s+(?:the\s+)?news|recent\s+development|answers?\s+of\s+previous|thank\s+you)",
    re.IGNORECASE,
)

STATIC_THEORY_HEADING_RE = re.compile(
    r"(what\s+is|what\s+are|about|background|history|evolution|constitutional|article|provision|"
    r"feature|objective|function|structure|mechanism|significance|framework|act,?\s*\d{4}|"
    r"commission|committee|doctrine|concept|how\s+does|how\s+it\s+works|origin|scope|criticism|"
    r"challenge|key\s+feature|working|principle|role\s+of|scheme|policy|treaty|convention|definition)",
    re.IGNORECASE,
)

STOP_WORDS = {
    "india", "indian", "assam", "assamese", "national", "state", "states", "union", "government",
    "minister", "ministry", "report", "2024", "2025", "2026", "2027", "new", "first", "scheme",
    "mission", "policy", "project", "programme", "program", "act", "bill", "index", "day", "week",
    "world", "global", "international", "central", "high", "court", "law", "laws", "rules", "over",
    "under", "with", "from", "into", "about", "after", "before", "against", "between", "through",
    "issue", "issues", "gaps", "crisis", "reform", "reforms", "update", "updates", "analysis",
    "prelims", "mains", "paper", "system", "plan", "portal", "board", "council", "panel", "award",
    "awards", "prize", "prizes", "honour", "honours", "conference", "summit", "annual", "survey",
    "study", "status", "centre", "sector", "region", "special", "women", "youth", "child", "rural",
    "urban", "public", "private", "modern", "ancient", "china", "chinese", "russia", "russian",
    "america", "american", "europe", "european", "africa", "african", "guwahati", "delhi", "mumbai",
    "launch", "launched", "launches", "signed", "approved", "passes", "passed", "marks", "years",
    "decade", "growth", "development", "challenge", "challenges", "impact", "future", "role",
    "rising", "major", "giant", "record", "historic", "towards", "building", "making", "using",
    "amendment", "partnership", "economic", "strategic", "bilateral", "relations", "security",
    "framework", "initiative", "mechanism", "cooperation", "agreement", "review", "draft",
}

CA_TO_STATIC_DEFAULTS = {
    "Polity": ("Static Polity", "Laws, Judiciary & Governance", "Statutory & Governance Concepts", "M. Laxmikanth · NCERT Political Science"),
    "Economy": ("Static Economy", "Real Economy, Agri & Infrastructure", "Sectoral & Applied Economy", "NCERT Economics · Ramesh Singh"),
    "Geography": ("Static Geography", "Biodiversity, Parks & Climate Treaties", "Applied Geography & Ecology", "NCERT Geography · Shankar IAS Environment"),
    "IR": ("Static IR", "Neighbourhood, Treaties & Geopolitics", "Emerging Geopolitical Themes", "NCERT Contemporary World Politics · Standard IR"),
    "SciTech": ("Static SciTech", "Space, Frontier Tech & Digital Core", "Emerging Science & Technology", "NCERT Science · Standard Sci-Tech Notes"),
    "History": ("Static History", "Modern History & Heritage", "Historical & Cultural Concepts", "Spectrum · Nitin Singhania · NCERT History"),
    "Misc": ("Static Polity", "Laws, Judiciary & Governance", "Emerging Governance & Security", "UPSC GS Static Compendium"),
    "Assam Polity": ("Assam Static Polity", "State Constitutional Machinery", "Assam Governance & Polity", "Assampedia · Assam SEBA · APSC GS-V"),
    "Assam History": ("Assam Static History", "Modern Assam & Freedom Movement", "Assam Historical & Literary Themes", "Assam SEBA History · Assampedia"),
    "Assam Geography": ("Assam Static Geography", "Physical Geography & Resources", "Assam Geography & Ecology", "Assam SEBA Geography · APSC GS-V"),
    "Assam Economy": ("Assam Static Economy", "Resources, Industry & Agriculture", "Assam Economy & Development", "Economic Survey of Assam · APSC GS-V"),
    "Assam SciTech": ("Static SciTech", "Space, Frontier Tech & Digital Core", "Assam & National Frontier Tech", "NCERT Science · Assam Tech Institutions"),
    "Assam Misc": ("Assam Static Culture", "Folk, Tribal & Craft Heritage", "Assam Civic & Cultural Updates", "APSC GS Paper V Reference"),
}


def extract_topic_tokens(title: str) -> list[str]:
    toks = re.findall(r"[a-zA-Z]{4,}", title.lower())
    return [w for w in toks if w not in STOP_WORDS]


def extract_clean_static_sections(topic: dict[str, Any]) -> list[dict[str, Any]]:
    secs: list[dict[str, Any]] = []
    for s in topic.get("sections", []):
        h = (s.get("heading") or "").strip()
        bullets = [b.strip() for b in (s.get("bullets") or []) if b and len(b.strip()) >= 18]
        if not bullets or CURRENT_HEADING_RE.search(h):
            continue
        if STATIC_THEORY_HEADING_RE.search(h) or len(bullets) >= 2:
            secs.append({"heading": h, "bullets": bullets[:6]})
    return secs


def infer_static_type(title: str, text: str) -> str:
    blob = f"{title} {text[:500]}".lower()
    if re.search(r"\b(article\s+\d+|amendment|schedule|constitution)\b", blob):
        return "articles"
    if re.search(r"\b(act,?\s*\d{4}|bill|scheme|mission|yojana|policy|treaty|convention)\b", blob):
        return "acts"
    if re.search(r"\b(commission|authority|bank|court|tribunal|council|organization|organisation|agency|institute)\b", blob):
        return "institutions"
    if re.search(r"\b(park|sanctuary|wetland|river|basin|glacier|biosphere|species|mountain|island|sea|ocean|strait|corridor)\b", blob):
        return "places"
    return "concepts"


def author_chapter_with_gemini(
    api_key: str,
    candidate_title: str,
    ca_topics: list[dict[str, Any]],
    subj: str,
    pillar: str,
    cluster: str,
    default_ref: str,
) -> dict[str, Any] | None:
    context_lines = []
    for t in ca_topics[:4]:
        sec_preview = "; ".join(
            f"{s['heading']}: {' '.join(s['bullets'][:2])[:220]}"
            for s in t.get("sections", [])[:3]
        )
        context_lines.append(f"- [{t.get('date')}] {t.get('title')}: {sec_preview}")

    prompt = (
        f"You are authoring a concise, authoritative UPSC & APSC static textbook chapter "
        f"(styled after M. Laxmikanth, NCERT, Ramesh Singh, GC Leong, Shankar IAS, Spectrum, and Assampedia).\n"
        f"Topic triggered repeatedly in Current Affairs: \"{candidate_title}\" (Subject: {subj}).\n"
        f"Triggering CA items:\n" + "\n".join(context_lines) + "\n\n"
        f"Write pure EVERGREEN STATIC THEORY (NOT a summary of the news event). "
        f"Return STRICT JSON only (no markdown fences) matching this exact schema:\n"
        f'{{\n'
        f'  "title": "Crisp textbook chapter title",\n'
        f'  "staticType": "articles | acts | institutions | places | concepts",\n'
        f'  "ncert": "Standard book + NCERT/SEBA chapter reference",\n'
        f'  "keywords": ["6 to 10 lowercase matching keywords/phrases"],\n'
        f'  "sections": [\n'
        f'    {{"heading": "Concept & Everyday Intuition", "bullets": ["2-3 rich bullets with real-life analogy"]}},\n'
        f'    {{"heading": "Core Theoretical / Legal Framework", "bullets": ["3-4 detailed bullets with exact Articles/Acts/mechanisms"]}},\n'
        f'    {{"heading": "Prelims Traps & Key Distinctions", "bullets": ["2-3 Trap bullets testing subtle exam distinctions"]}},\n'
        f'    {{"heading": "Mains Analytical Dimensions", "bullets": ["2 bullets on significance, challenges & way forward"]}}\n'
        f'  ]\n'
        f'}}'
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.25, "responseMimeType": "application/json"},
    }
    try:
        resp = requests.post(url, json=payload, timeout=45)
        if resp.status_code != 200:
            return None
        txt = resp.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
        txt = re.sub(r"^```(?:json)?\s*|\s*```$", "", txt)
        parsed = json.loads(txt)
        if not parsed.get("title") or not parsed.get("sections"):
            return None
        slug = re.sub(r"[^A-Za-z0-9]", "", parsed["title"]).upper()[:14] or "CONCEPT"
        return {
            "id": f"S_AUTO_{slug}",
            "subj": subj,
            "pillar": pillar,
            "cluster": cluster,
            "staticType": parsed.get("staticType") if parsed.get("staticType") in STATIC_TYPE_LABELS else "concepts",
            "title": parsed["title"].strip(),
            "ncert": parsed.get("ncert") or default_ref,
            "keywords": [k.lower().strip() for k in parsed.get("keywords", []) if isinstance(k, str) and len(k.strip()) >= 3][:12],
            "sections": [
                {"heading": s["heading"].strip(), "bullets": [b.strip() for b in s["bullets"] if b.strip()]}
                for s in parsed["sections"]
                if s.get("heading") and s.get("bullets")
            ],
            "autoGenerated": True,
            "generatedBy": "gemini",
            "createdUtc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        }
    except Exception:
        return None


def synthesize_chapter_locally(
    candidate_title: str,
    ca_topics: list[dict[str, Any]],
    subj: str,
    pillar: str,
    cluster: str,
    default_ref: str,
    shared_kw: str,
) -> dict[str, Any] | None:
    merged_sections: list[dict[str, Any]] = []
    seen_bullets: set[str] = set()
    for t in ca_topics:
        for sec in extract_clean_static_sections(t):
            fresh = []
            for b in sec["bullets"]:
                sig = b.lower()[:48]
                if sig not in seen_bullets:
                    seen_bullets.add(sig)
                    fresh.append(b)
            if fresh:
                merged_sections.append({"heading": sec["heading"], "bullets": fresh[:5]})
            if len(merged_sections) >= 4:
                break
        if len(merged_sections) >= 4:
            break

    if sum(len(s["bullets"]) for s in merged_sections) < 4:
        return None

    kws = {shared_kw.lower()}
    for t in ca_topics[:3]:
        for tok in extract_topic_tokens(t.get("title", "")):
            if len(tok) >= 5:
                kws.add(tok)

    slug = re.sub(r"[^A-Za-z0-9]", "", candidate_title).upper()[:14] or "CONCEPT"
    return {
        "id": f"S_AUTO_{slug}",
        "subj": subj,
        "pillar": pillar,
        "cluster": cluster,
        "staticType": infer_static_type(candidate_title, " ".join(s["heading"] for s in merged_sections)),
        "title": candidate_title,
        "ncert": f"{default_ref} · Auto-consolidated from recurring DNA Static Notes",
        "keywords": sorted(kws)[:8],
        "sections": merged_sections,
        "autoGenerated": True,
        "generatedBy": "local-synthesizer",
        "createdUtc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }


def detect_and_expand_static_gaps(
    all_ca: list[tuple[str, dict[str, Any]]],
    covered_ca_ids: set[str],
    existing_chapters: list[dict[str, Any]],
    max_new_per_run: int = 3,
    min_recurrence: int = 3,
    dry_run: bool = False,
) -> list[dict[str, Any]]:
    existing_ids = {c["id"] for c in existing_chapters}
    existing_kws = {kw.lower() for c in existing_chapters for kw in c.get("keywords", [])}

    buckets: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for _, t in all_ca:
        if t["id"] in covered_ca_ids:
            continue
        if not extract_clean_static_sections(t):
            continue
        s_subj = CA_TO_STATIC_DEFAULTS.get(t.get("subj", ""), ("Static Polity",))[0]
        # Route Assam literature keywords cleanly to Assam Static Literature
        if s_subj == "Assam Static History" and any(w in t.get("title", "").lower() for w in ("book", "sahitya", "poet", "novel", "author", "literature", "magazine")):
            s_subj = "Assam Static Literature"
        for tok in set(extract_topic_tokens(t.get("title", ""))):
            if len(tok) < 5 or tok in existing_kws:
                continue
            buckets.setdefault((s_subj, tok), []).append(t)

    ranked_gaps: list[tuple[int, str, str, list[dict[str, Any]]]] = []
    for (s_subj, tok), tlist in buckets.items():
        distinct_dates = {t.get("isoDate") or t.get("date") for t in tlist}
        if len(distinct_dates) < min_recurrence:
            continue
        theory_hits = sum(
            1 for t in tlist
            if any(STATIC_THEORY_HEADING_RE.search(s.get("heading", "")) for s in t.get("sections", []))
        )
        if theory_hits < 2:
            continue
        ranked_gaps.append((len(distinct_dates), s_subj, tok, tlist))

    ranked_gaps.sort(key=lambda x: (-x[0], x[2]))

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    created: list[dict[str, Any]] = []
    used_topic_ids: set[str] = set()

    for freq, s_subj, tok, tlist in ranked_gaps:
        if len(created) >= max_new_per_run:
            break
        fresh_topics = [t for t in tlist if t["id"] not in used_topic_ids]
        if len({t.get("isoDate") or t.get("date") for t in fresh_topics}) < min_recurrence:
            continue

        rep = fresh_topics[0]
        _, pillar, cluster, default_ref = CA_TO_STATIC_DEFAULTS.get(
            rep.get("subj", ""),
            (s_subj, "Laws, Judiciary & Governance", "Emerging Static Concepts", "NCERT / Standard Reference"),
        )
        if s_subj == "Assam Static Literature":
            pillar, cluster = "Literary Laureates & Institutions", "Emerging Assam Literature"
        candidate_title = f"{tok.capitalize()}: Static Concepts & Policy Framework ({rep['title'][:42].rstrip(' -–:')})"
        if dry_run:
            print(f"  [GAP DETECTED] ({freq}× in {s_subj}) keyword='{tok}' -> e.g. '{rep['title']}'")
            created.append({"title": candidate_title, "subj": s_subj, "freq": freq, "keyword": tok})
            used_topic_ids.update(t["id"] for t in fresh_topics)
            continue

        chapter = None
        if api_key:
            chapter = author_chapter_with_gemini(api_key, candidate_title, fresh_topics, s_subj, pillar, cluster, default_ref)
        if chapter is None:
            chapter = synthesize_chapter_locally(candidate_title, fresh_topics, s_subj, pillar, cluster, default_ref, tok)

        if chapter and chapter["id"] not in existing_ids:
            existing_ids.add(chapter["id"])
            created.append(chapter)
            used_topic_ids.update(t["id"] for t in fresh_topics)
            print(f"  ✓ Auto-created Static chapter ({chapter['generatedBy']}): [{chapter['subj']}] {chapter['title']}")

    return created


def build_static_dataset(auto_expand: bool = True, max_new: int = 3, dry_run: bool = False) -> dict[str, Any]:
    data = load_data_js()
    all_ca = [
        ("national", t) for t in data["NATIONAL_TOPICS"]
    ] + [
        ("assam", t) for t in data["ASSAM_TOPICS"]
    ]

    auto_chapters = load_auto_chapters()
    combined_chapters = NATIONAL_STATIC_CHAPTERS + ASSAM_STATIC_CHAPTERS + auto_chapters

    def link_all(chapters: list[dict[str, Any]]):
        ca_to_static: dict[str, list[tuple[int, dict[str, str]]]] = {}
        nat_cards: list[dict[str, Any]] = []
        assam_cards: list[dict[str, Any]] = []
        covered_ids: set[str] = set()

        for ch in chapters:
            is_assam_ch = ch["subj"] in ASSAM_STATIC_SUBJ_SET
            target_mode = "static_assam" if is_assam_ch else "static_national"
            allowed_subjs = COMPATIBLE_CA_SUBJECTS.get(ch["subj"], set())
            kws = ch.get("keywords", [])
            scored_links: list[tuple[int, dict[str, str]]] = []

            for mode, t in all_ca:
                if allowed_subjs and t.get("subj") not in allowed_subjs:
                    continue
                title_l = (t.get("title") or "").lower()
                sec_heads = " ".join(s.get("heading", "") for s in t.get("sections", [])).lower()
                sec_body = " ".join(b for s in t.get("sections", []) for b in s.get("bullets", [])[:2]).lower()
                if is_assam_ch and mode == "national":
                    if not any(w in (title_l + " " + sec_heads) for w in ("assam", "brahmaputra", "kaziranga", "ahom", "moidam", "bodo", "sixth schedule", "jagiroad", "northeast", "sattriya", "gamosa", "assamese")):
                        continue

                score = 0
                for kw in kws:
                    pat = rf"\b{re.escape(kw.lower())}"
                    if re.search(pat, title_l):
                        score += 4
                    elif re.search(pat, sec_heads):
                        score += 2
                    elif re.search(pat, sec_body):
                        score += 1

                if score >= 3:
                    covered_ids.add(t["id"])
                    link_obj = {
                        "id": t["id"],
                        "mode": mode,
                        "subj": t["subj"],
                        "date": t["date"],
                        "title": t["title"],
                    }
                    scored_links.append((score, link_obj))
                    ca_to_static.setdefault(t["id"], []).append((
                        score,
                        {"id": ch["id"], "mode": target_mode, "subj": ch["subj"], "title": ch["title"]},
                    ))

            scored_links.sort(key=lambda x: -x[0])
            seen_ids: set[str] = set()
            unique_links: list[dict[str, str]] = []
            for _, lk in scored_links:
                if lk["id"] not in seen_ids:
                    seen_ids.add(lk["id"])
                    unique_links.append(lk)

            card = {
                "id": ch["id"],
                "subj": ch["subj"],
                "pillar": ch["pillar"],
                "cluster": ch["cluster"],
                "staticType": ch["staticType"],
                "title": ch["title"],
                "ncert": ch["ncert"],
                "date": f"In News {len(unique_links)}×" if unique_links else "Core Textbook",
                "newsCount": len(unique_links),
                "caLinks": unique_links[:16],
                "sections": ch["sections"],
            }
            if is_assam_ch:
                assam_cards.append(card)
            else:
                nat_cards.append(card)

        clean_ca_to_static: dict[str, list[dict[str, str]]] = {}
        for cid, pairs in ca_to_static.items():
            pairs.sort(key=lambda x: -x[0])
            seen: set[str] = set()
            top_links: list[dict[str, str]] = []
            for _, lk in pairs:
                if lk["id"] not in seen:
                    seen.add(lk["id"])
                    top_links.append(lk)
                if len(top_links) >= 2:
                    break
            if top_links:
                clean_ca_to_static[cid] = top_links

        return nat_cards, assam_cards, clean_ca_to_static, covered_ids

    nat_cards, assam_cards, clean_ca_to_static, covered_ids = link_all(combined_chapters)

    new_auto: list[dict[str, Any]] = []
    if auto_expand:
        new_auto = detect_and_expand_static_gaps(
            all_ca, covered_ids, combined_chapters,
            max_new_per_run=max_new, min_recurrence=3, dry_run=dry_run,
        )
        if new_auto and not dry_run:
            auto_chapters.extend(new_auto)
            save_auto_chapters(auto_chapters)
            combined_chapters = NATIONAL_STATIC_CHAPTERS + ASSAM_STATIC_CHAPTERS + auto_chapters
            nat_cards, assam_cards, clean_ca_to_static, covered_ids = link_all(combined_chapters)

    if dry_run:
        return {
            "static_national": len(nat_cards),
            "static_assam": len(assam_cards),
            "linked_ca_topics": len(clean_ca_to_static),
            "detected_gaps": len(new_auto),
        }

    out_js = "\n".join([
        "/* Separate National Static & Assam Static Standard-Book Textbook Datasets cross-linked to Current Affairs */",
        f"const STATIC_NATIONAL_DEFS = {json.dumps(STATIC_NATIONAL_DEFS, ensure_ascii=False)};",
        f"const STATIC_ASSAM_DEFS = {json.dumps(STATIC_ASSAM_DEFS, ensure_ascii=False)};",
        f"const STATIC_TYPE_LABELS = {json.dumps(STATIC_TYPE_LABELS, ensure_ascii=False)};",
        f"const STATIC_EXPLANATIONS = {json.dumps(STATIC_EXPLANATIONS, ensure_ascii=False)};",
        f"const STATIC_NATIONAL_TOPICS = {json.dumps(nat_cards, ensure_ascii=False)};",
        f"const STATIC_ASSAM_TOPICS = {json.dumps(assam_cards, ensure_ascii=False)};",
        f"const CA_TO_STATIC = {json.dumps(clean_ca_to_static, ensure_ascii=False)};",
        "",
    ])
    tmp = STATIC_JS_PATH.with_suffix(".js.tmp")
    tmp.write_text(out_js, encoding="utf-8")
    tmp.replace(STATIC_JS_PATH)
    bump_index_static_version()

    return {
        "static_national": len(nat_cards),
        "static_assam": len(assam_cards),
        "total_static": len(nat_cards) + len(assam_cards),
        "auto_added": len(new_auto),
        "linked_ca_topics": len(clean_ca_to_static),
        "size_kb": round(len(out_js.encode("utf-8")) / 1024),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build separate National Static & Assam Static textbook datasets")
    parser.add_argument("--no-expand", action="store_true", help="Do not auto-create new static chapters for recurring gaps")
    parser.add_argument("--max-new", type=int, default=3, help="Max new auto-generated chapters per run")
    parser.add_argument("--dry-run", action="store_true", help="Detect recurring static gaps without writing files")
    cli_args = parser.parse_args()
    stats = build_static_dataset(auto_expand=not cli_args.no_expand, max_new=cli_args.max_new, dry_run=cli_args.dry_run)
    print("Static_DNA build result:", json.dumps(stats))
