#!/usr/bin/env python3
"""
Build Static_DNA textbook dataset (`static_data.js`) from curated UPSC/APSC
standard-book chapters + live bidirectional linkage to all Current Affairs
topics in `data.js`.

Every time `sync_spm_dna.py` ingests new National or Assam DNA PDFs, this
script re-links the textbook chapters to the newest CA topics, updates their
`In News N×` frequency counts, and refreshes `CA_TO_STATIC` without polluting
the static textbook prose with raw news fragments.
"""

from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_DIR = SCRIPT_DIR.parent
DATA_JS_PATH = REPO_DIR / "data.js"
STATIC_JS_PATH = REPO_DIR / "static_data.js"
INDEX_HTML_PATH = REPO_DIR / "index.html"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from static_chapters_part1 import CHAPTERS_PART_1
from static_chapters_part2 import CHAPTERS_PART_2

ALL_CHAPTERS: list[dict[str, Any]] = CHAPTERS_PART_1 + CHAPTERS_PART_2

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
    "acts": "Acts, Treaties & Schemes",
    "institutions": "Institutions & Bodies",
    "places": "Places, Rivers & Ecology",
    "concepts": "Core Theory & Tech",
}

STATIC_EXPLANATIONS = {
    "subjects": {
        "Static Polity": {
            "summary": "Laxmikanth & NCERT textbook theory for the Constitutional Articles, Amendments, Judiciary, Federalism & Governance concepts most frequently triggered in news.",
            "points": [
                "Each chapter explains core theory with everyday-life analogies, exact Articles/Amendments, Prelims traps, and Mains frameworks.",
                "Automatically cross-linked to every 2026 National & Assam Current Affairs topic that triggered the concept."
            ]
        },
        "Static Economy": {
            "summary": "NCERT Macroeconomics & Ramesh Singh / Vivek Singh textbook foundations covering Monetary Policy, Inflation, Budget/GST, Banking, BoP, MSP & Growth.",
            "points": [
                "Focuses on conceptual mechanisms (how repo rates affect EMIs, CPI vs WPI, A2+FL vs C2 MSP, BoP vs Forex) rather than transient numbers.",
                "Includes high-yield Prelims distinctions and live links to current economic news."
            ]
        },
        "Static Geography": {
            "summary": "NCERT Physical Geography, GC Leong & Shankar IAS Environment theory: Monsoon, ENSO, Cyclones, Himalayas/GLOFs, WPA 1972, Ramsar Wetlands & Climate Treaties.",
            "points": [
                "Explains physical mechanisms and ecological laws clearly with side-by-side comparisons (National Park vs Sanctuary vs Biosphere Reserve).",
                "Cross-linked to recurring 2026 climate, disaster, and wildlife news."
            ]
        },
        "Static IR": {
            "summary": "Standard International Relations textbook modules: UN/Bretton Woods, G20/BRICS, QUAD/ASEAN/UNCLOS, Neighbourhood Water Treaties & Trade Pacts (FTA/CEPA).",
            "points": [
                "Clarifies memberships, headquarters, legal nature, and India's strategic posture for Prelims & GS Paper II.",
                "Directly connected to current summits, maritime incidents, and bilateral negotiations."
            ]
        },
        "Static SciTech": {
            "summary": "NCERT Science & standard Prelims/Mains Sci-Tech theory: Orbits & ISRO, AI/DPI/DPDP, Quantum & Semiconductors, CRISPR/Biotech, Vaccines/AMR & Defence Missiles.",
            "points": [
                "Breaks down complex technology using intuitive real-world analogies alongside exact technical distinctions tested by UPSC/APSC.",
                "Linked to live 2026 tech launches, cyber outages, and defence milestones."
            ]
        },
        "Static History": {
            "summary": "Spectrum, Nitin Singhania & NCERT Heritage theory: Constitutional Evolution (1773–1947), Social Reformers, UNESCO Sites, Temple Styles, Classical Languages & GI Act.",
            "points": [
                "Distills timeless historical and cultural fundamentals frequently sparked by anniversaries, UNESCO listings, and GI announcements."
            ]
        },
        "Assam Static": {
            "summary": "APSC GS Paper V textbook reference (Assampedia & Assam SEBA Class 9–10): Assam Accord, Sixth Schedule, Brahmaputra Floods, Parks, Ahom & Neo-Vaishnavism, Economy & Welfare.",
            "points": [
                "Comprehensive evergreen Assam static chapters mapped directly to Assam_DNA weekly updates."
            ]
        },
    },
    "pillars": {
        "Constitutional Framework & Rights": {
            "summary": "Articles, Amendments, Fundamental Rights, Delimitation, Federalism & Parliamentary rules (Laxmikanth Core).",
            "points": ["Foundational constitutional provisions repeatedly tested in Prelims & GS II."]
        },
        "Laws, Judiciary & Governance": {
            "summary": "Supreme Court doctrines, Constitutional Bodies, 73rd/74th Local Bodies & Social Justice Acts.",
            "points": ["Institutional safeguards, writs, statutory bodies, and governance reforms."]
        },
        "Monetary, Banking & Fiscal Core": {
            "summary": "RBI tools, Inflation mechanics, Budget/GST architecture, Banking/UPI & Balance of Payments.",
            "points": ["Core macroeconomic theory and everyday financial intuition."]
        },
        "Real Economy, Agri & Infrastructure": {
            "summary": "Agriculture/MSP, Food Security, GDP/Middle-Income Trap, PM Gati Shakti, PLI & Energy Transition.",
            "points": ["Sectoral foundations linking macro policy to farms and factories."]
        },
        "Physical Geography & Disasters": {
            "summary": "Monsoon & ENSO, Cyclones & AQI, Himalayan Physiography, GLOFs & NDMA Disaster Framework.",
            "points": ["NCERT physical processes behind India's recurring weather and geological events."]
        },
        "Biodiversity, Parks & Climate Treaties": {
            "summary": "WPA 1972, Protected Areas, IUCN, Ramsar Wetlands, Mangroves, UNFCCC/Paris & Biochar.",
            "points": ["High-yield Shankar IAS environment laws, conventions, and ecological science."]
        },
        "Global Groupings & Multilateral Bodies": {
            "summary": "UN/ICJ/IMF/WTO, G20/BRICS, Indo-Pacific, QUAD, ASEAN, SCO & UNCLOS Maritime Law.",
            "points": ["Core global institutional architecture and maritime security rules."]
        },
        "Neighbourhood, Treaties & Geopolitics": {
            "summary": "SAARC vs BIMSTEC, Indus/Ganga/Teesta Water Treaties, Connectivity Corridors & FTA/CEPA ladder.",
            "points": ["Evergreen regional diplomacy and international trade principles."]
        },
        "Space, Frontier Tech & Digital Core": {
            "summary": "Orbits & ISRO Launchers, AI/Cloud/DPI/DPDP, Quantum Computing, PQC/QKD & Semiconductors.",
            "points": ["Core physics and digital infrastructure principles shaping modern daily life."]
        },
        "Biotech, Health & Defence Tech": {
            "summary": "CRISPR/GMOs/CAR-T, Immunology, Vaccines & AMR, Ballistic vs Cruise Missiles & Stealth (AMCA).",
            "points": ["Applied biology, public health science, and indigenous defence fundamentals."]
        },
        "Modern History & Heritage": {
            "summary": "1773–1947 Constitutional Acts, Reformers/Satyagraha, UNESCO Sites, Classical Languages & GI Act.",
            "points": ["Timeless Spectrum & Nitin Singhania static concepts linked to current heritage news."]
        },
        "Assam Polity, History & Culture": {
            "summary": "Assam Accord & Clause 6, Sixth Schedule ADCs, Ahom Kingdom, Charaideo Moidams & Neo-Vaishnavism.",
            "points": ["Core APSC GS Paper V historical, cultural, and constitutional pillars."]
        },
        "Assam Geography, Ecology & Economy": {
            "summary": "Brahmaputra/Barak Floods & Erosion, National Parks & Deepor Beel, Tea/Oil/Jagiroad & Basundhara.",
            "points": ["Essential Assam spatial, biodiversity, land-governance, and economic foundations."]
        },
    },
    "clusters": {}
}

# Restrict subject-level matching so irrelevant stray keyword hits don't cross-pollute
COMPATIBLE_CA_SUBJECTS: dict[str, set[str]] = {
    "Static Polity": {"Polity", "Misc", "Assam Polity"},
    "Static Economy": {"Economy", "Assam Economy", "Misc"},
    "Static Geography": {"Geography", "Assam Geography", "Misc"},
    "Static IR": {"IR", "Economy", "Misc"},
    "Static SciTech": {"SciTech", "Assam SciTech", "Misc", "Economy"},
    "Static History": {"History", "Assam History", "Misc", "Polity"},
    "Assam Static": {"Assam Polity", "Assam Geography", "Assam Economy", "Assam History", "Assam SciTech", "Assam Misc", "Polity", "Geography", "History"},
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

    ca_to_static: dict[str, list[tuple[int, dict[str, str]]]] = {}
    static_cards: list[dict[str, Any]] = []

    for ch in ALL_CHAPTERS:
        allowed_subjs = COMPATIBLE_CA_SUBJECTS.get(ch["subj"], set())
        kws = ch["keywords"]
        scored_links: list[tuple[int, dict[str, str]]] = []

        for mode, t in all_ca:
            if allowed_subjs and t.get("subj") not in allowed_subjs:
                continue
            # Keep Assam Static focused on Assam topics + explicitly Assam-mentioning National topics
            title_l = (t.get("title") or "").lower()
            sec_heads = " ".join(s.get("heading", "") for s in t.get("sections", [])).lower()
            sec_body = " ".join(b for s in t.get("sections", []) for b in s.get("bullets", [])[:2]).lower()
            if ch["subj"] == "Assam Static" and mode == "national":
                if not any(w in (title_l + " " + sec_heads) for w in ("assam", "brahmaputra", "kaziranga", "ahom", "moidam", "bodo", "sixth schedule", "jagiroad", "northeast")):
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
                    {"id": ch["id"], "subj": ch["subj"], "title": ch["title"]},
                ))

        # Sort linked CA topics by relevance score desc, keeping recent ones high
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
        static_cards.append(card)

    # Clean reverse map: top 2 most relevant static textbook chapters per CA topic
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

    out_js = "\n".join([
        "/* Curated Standard-Book Static_DNA Textbook Chapters cross-linked to National & Assam Current Affairs */",
        f"const STATIC_SUBJECT_DEFS = {json.dumps(STATIC_SUBJECT_DEFS, ensure_ascii=False)};",
        f"const STATIC_TYPE_LABELS = {json.dumps(STATIC_TYPE_LABELS, ensure_ascii=False)};",
        f"const STATIC_EXPLANATIONS = {json.dumps(STATIC_EXPLANATIONS, ensure_ascii=False)};",
        f"const STATIC_TOPICS = {json.dumps(static_cards, ensure_ascii=False)};",
        f"const CA_TO_STATIC = {json.dumps(clean_ca_to_static, ensure_ascii=False)};",
        "",
    ])
    tmp = STATIC_JS_PATH.with_suffix(".js.tmp")
    tmp.write_text(out_js, encoding="utf-8")
    tmp.replace(STATIC_JS_PATH)
    bump_index_static_version()

    return {
        "total_static": len(static_cards),
        "linked_ca_topics": len(clean_ca_to_static),
        "size_kb": round(len(out_js.encode("utf-8")) / 1024),
    }


if __name__ == "__main__":
    stats = build_static_dataset()
    print("Built textbook static_data.js:", json.dumps(stats))
