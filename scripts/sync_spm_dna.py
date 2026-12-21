#!/usr/bin/env python3
"""
Automated SPM IAS Academy DNA Downloader & Revision Hub Sync
------------------------------------------------------------
Fetches the latest:
  1. National Daily DNA videos from SPM IAS Academy YouTube channel
  2. Assam Weekly DNA (অসম বিশেষ) videos from SPM's Assam playlist

For each new video:
  - Extracts the Google Drive PDF link (pinned/official comment or description;
    prefers English PDF for Assam Weekly DNA)
  - Downloads and validates the PDF (%PDF header)
  - Saves locally into DNA_National/ or DNA_Assam/ (unless --no-save-pdfs)
  - Parses topics, sections, and Prelims/Mains practice questions cleanly
  - Auto-classifies into the exact (subj, pillar, cluster) taxonomy of data.js
  - Merges new topics into data.js without duplicates
  - Optionally commits & pushes updated data.js (--push)
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

import requests
from pypdf import PdfReader

CHANNEL_VIDEOS_URL = "https://www.youtube.com/channel/UCANZ2x04DA8q8amW1cuUfmA/videos"
ASSAM_PLAYLIST_URL = "https://www.youtube.com/playlist?list=PLHvj0eEtXPKIZ3OiAKHcAP350wZqopD1w"

REPO_DIR = Path(__file__).resolve().parent.parent
DATA_JS_PATH = REPO_DIR / "data.js"
INDEX_HTML_PATH = REPO_DIR / "index.html"
STATE_PATH = REPO_DIR / "scripts" / "sync_state.json"
NAT_PDF_DIR = REPO_DIR / "DNA_National"
ASSAM_PDF_DIR = REPO_DIR / "DNA_Assam"

MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
MONTH_MAP = {
    "jan": 1, "january": 1, "feb": 2, "february": 2, "mar": 3, "march": 3,
    "apr": 4, "april": 4, "may": 5, "jun": 6, "june": 6, "jul": 7, "july": 7,
    "aug": 8, "august": 8, "sep": 9, "sept": 9, "september": 9,
    "oct": 10, "october": 10, "nov": 11, "november": 11, "dec": 12, "december": 12,
}

# Taxonomy rules matching HIERARCHY_EXPLANATIONS in data.js
NAT_TAXONOMY: list[tuple[str, str, str, list[str]]] = [
    ("Polity", "Pillar A: Delimitation, Federalism & Constitution", "Delimitation & Territory",
     ["delimitation", "article 3", "renaming", "statehood", "census", "seat", "constituenc", "federal", "governor"]),
    ("Polity", "Pillar A: Delimitation, Federalism & Constitution", "Legislature, Elections & Rights",
     ["parliament", "lok sabha", "rajya sabha", "anti-defection", "whip", "election", "eci", "voting", "women's reservation", "fundamental right", "amendment bill", "bill 202"]),
    ("Polity", "Pillar A: Delimitation, Federalism & Constitution", "Judiciary & Constitutional Bodies",
     ["supreme court", "high court", "judiciary", "collegium", "cag", "upsc", "finance commission", "constitutional", "article 21", "article 22", "tribunal", "judicial"]),
    ("Polity", "Pillar B: Governance, Local Bodies & Welfare", "Urban Bodies & Administration",
     ["mayor", "municipal", "panchayat", "urban local", "74th", "73rd", "governance", "bureaucr", "civil service", "e-governance", "public administration", "digital governance"]),
    ("Polity", "Pillar B: Governance, Local Bodies & Welfare", "Policing, Justice & Social Security",
     ["police", "nsa", "national security act", "juvenile", "detention", "crime", "prison", "welfare", "pension", "social security", "child", "disability", "women safety", "bns", "bnss"]),

    ("IR", "Pillar A: Neighbourhood & Water Diplomacy", "Subcontinent & Border Dynamics",
     ["pakistan", "bangladesh", "nepal", "bhutan", "sri lanka", "maldives", "myanmar", "afghanistan", "saarc", "bimstec", "border", "indus", "teesta", "brahmaputra treaty"]),
    ("IR", "Pillar A: Neighbourhood & Water Diplomacy", "Bilateral Corridors & Treaties",
     ["bilateral", "cepa", "fta", "trade agreement", "corridor", "canada", "japan", "france", "united kingdom", "european union", "russia", "germany", "treaty"]),
    ("IR", "Pillar B: Indo-Pacific, West Asia & Global Order", "Maritime & Indo-Pacific Multilateral",
     ["quad", "indo-pacific", "asean", "brics", "g20", "g7", "sco", "united nations", "maritime", "south china sea", "aukus", "indian ocean", "wto", "imf", "multilateral"]),
    ("IR", "Pillar B: Indo-Pacific, West Asia & Global Order", "Conflicts, Energy & Major Powers",
     ["israel", "iran", "gaza", "ukraine", "united states", "china", "west asia", "middle east", "nato", "sanction", "opec", "geopolitic", "red sea"]),

    ("Economy", "Pillar A: Macro Growth & Monetary", "RBI Monetary & Capital Markets",
     ["rbi", "repo", "crr", "slr", "inflation", "monetary", "sebi", "bank", "nbfc", "upi", "rupee", "forex", "bond", "credit", "d-sib", "financial"]),
    ("Economy", "Pillar A: Macro Growth & Monetary", "Growth, Budget & Taxation",
     ["gdp", "budget", "fiscal", "gst", "tax", "customs", "export", "import", "trade deficit", "fdi", "current account", "economic survey", "pli", "tariff", "inflation"]),
    ("Economy", "Pillar B: Infrastructure, Energy & Human Capital", "Logistics, NE Infra & Industry",
     ["infrastructure", "railway", "highway", "port", "airport", "energy", "solar", "hydrogen", "nuclear power", "manufacturing", "msme", "logistics", "semiconductor", "mining", "agriculture", "msp", "rice", "crop", "fertiliser"]),
    ("Economy", "Pillar B: Infrastructure, Energy & Human Capital", "Labour, Poverty & Human Capital",
     ["labour", "employment", "unemployment", "skill", "poverty", "inequality", "gig worker", "education", "literacy", "demographic", "health expenditure", "niti aayog", "tourism"]),

    ("Geography", "Pillar A: Atmospheric & Physiographic", "Weather Extremes & Atmospheric",
     ["monsoon", "cyclone", "el nino", "la nina", "heatwave", "climate", "atmosphere", "ozone", "jet stream", "cloudburst", "western disturbance", "air quality", "aqi", "pollution"]),
    ("Geography", "Pillar A: Atmospheric & Physiographic", "Physiography, Rivers & Disasters",
     ["earthquake", "landslide", "glof", "glacier", "flood", "volcano", "river", "basin", "himalaya", "erosion", "drought", "disaster", "tsunami", "soil", "groundwater"]),
    ("Geography", "Pillar B: Biodiversity & Global Commons", "Species, Habitats & Wetlands",
     ["tiger", "elephant", "rhino", "cheetah", "bird", "turtle", "dolphin", "species", "national park", "sanctuary", "biosphere", "ramsar", "wetland", "mangrove", "coral", "iucn", "forest", "wildlife"]),
    ("Geography", "Pillar B: Biodiversity & Global Commons", "Oceans, Climate & Conservation Treaties",
     ["cop2", "cop3", "unfccc", "paris agreement", "carbon", "biochar", "biodiversity", "ocean", "arctic", "antarctic", "deep sea", "plastic treaty", "minamata", "cites", "conservation", "net zero", "climate change", "environment"]),

    ("SciTech", "Pillar A: Space, AI & Emerging Tech", "Space Missions & Observatories",
     ["isro", "nasa", "esa", "satellite", "orbit", "lunar", "moon", "mars", "gaganyaan", "chandrayaan", "aditya", "telescope", "asteroid", "black hole", "space", "rocket", "pslv", "gslv", "lvm3"]),
    ("SciTech", "Pillar A: Space, AI & Emerging Tech", "AI, Quantum, Biotech & Semiconductors",
     ["artificial intelligence", " ai ", "llm", "quantum", "semiconductor", "chip", "crispr", "gene", "biotech", "dna", "rna", "robotics", "fusion", "supercomputer", "battery", "dreadds", "nanotech"]),
    ("SciTech", "Pillar B: Digital Regulation & Public Health", "AI, Telecom & Digital Security",
     ["cyber", "deepfake", "5g", "6g", "telecom", "data protection", "dpdp", "digital", "cloud", "meghraj", "encryption", "dpi", "internet", "malware", "ransomware"]),
    ("SciTech", "Pillar B: Digital Regulation & Public Health", "Epidemiology, Health & Vaccines",
     ["vaccine", "disease", "virus", "bacteria", "amr", "antimicrobial", "cancer", "tb", "tuberculosis", "malaria", "dengue", "who", "icmr", "clinical trial", "medicine", "drug", "health", "organ"]),

    ("History", "Pillar A: Modern History & Constitutional Legacy", "Modern India & Reform Icons",
     ["gandhi", "ambedkar", "nehru", "patel", "bose", "bhagat singh", "freedom", "independence", "constituent assembly", "british", "colonial", "reform", "satyagraha", "1857", "1947", "centenary"]),
    ("History", "Pillar A: Modern History & Constitutional Legacy", "Post-1947 Defence & Statehood",
     ["1971", "1962", "1965", "kargil", "vijay diwas", "integration", "princely", "statehood", "linguistic"]),
    ("History", "Pillar B: Living Traditions & Cultural Heritage", "UNESCO, Arts & Monuments",
     ["unesco", "heritage", "temple", "monument", "archaeolog", "harappa", "indus valley", "inscription", "manuscript", "classical language", "dance", "music", "painting", "museum", "architecture"]),
    ("History", "Pillar B: Living Traditions & Cultural Heritage", "Tribal Festivals & GI Traditions",
     ["gi tag", "geographical indication", "festival", "tribal", "craft", "handloom", "folk", "intangible", "culture"]),

    ("Misc", "Pillar B: Defence, Days & Miscellaneous", "Defence Exercises & Security Ops",
     ["missile", "drdo", "army", "navy", "air force", "submarine", "aircraft", "rifle", "ak-203", "exercise", "defence", "defense", "frigate", "corvette", "drone", "radar", "indigenous"]),
    ("Misc", "Pillar A: Sports, Awards & Ethics", "Awards, Honours & Ethics (GS IV)",
     ["award", "prize", "nobel", "bharat ratna", "padma", "ethics", "integrity", "moral", "honour", "medal", "booker", "sahitya", "jnanpith"]),
    ("Misc", "Pillar A: Sports, Awards & Ethics", "National & Global Sports",
     ["olympic", "cricket", "chess", "badminton", "hockey", "football", "athletics", "world cup", "championship", "asian games", "khelo india", "sports"]),
    ("Misc", "Pillar B: Defence, Days & Miscellaneous", "Days, Indices & Misc Briefs",
     ["day", "diwas", "index", "ranking", "report", "village", "scheme", "campaign", "portal"]),
]

ASSAM_TAXONOMY: list[tuple[str, str, str, list[str]]] = [
    ("Assam Polity", "Pillar A: Legislature, Delimitation & Rights", "Assam Accord, CAA & Borders",
     ["assam accord", "clause 6", "caa", "nrc", "border", "meghalaya", "nagaland", "arunachal", "mizoram", "indigenous", "ilp", "sixth schedule", "btc", "bodoland", "karbi", "dima hasao"]),
    ("Assam Polity", "Pillar A: Legislature, Delimitation & Rights", "Legislature, Quota & Delimitation",
     ["assembly", "delimitation", "reservation", "bill", "act", "amendment", "election", "constituenc", "mla", "mp", "women's reservation"]),
    ("Assam Polity", "Pillar A: Legislature, Delimitation & Rights", "State Executive & Cabinet",
     ["cabinet", "chief minister", "governor", "policy", "commission", "committee", "secretariat"]),
    ("Assam Polity", "Pillar B: E-Governance & Administration", "Urban Bodies & Digital Revenue",
     ["khazna", "basundhara", "revenue", "land", "municipal", "gmc", "guwahati", "urban", "panchayat", "e-governance", "portal", "digital"]),
    ("Assam Polity", "Pillar B: E-Governance & Administration", "Policing, Road Safety & Justice",
     ["police", "crime", "court", "gauhati high court", "road safety", "traffic", "justice", "prison", "cyber", "law"]),
    ("Assam Polity", "Pillar B: E-Governance & Administration", "State Institutional Infra",
     ["institution", "administration", "district", "sub-district", "commissionerate", "headquarter"]),

    ("Assam Geography", "Pillar A: Brahmaputra Basin & Disasters", "Himalayan GLOF & Brahmaputra",
     ["brahmaputra", "barak", "flood", "erosion", "glof", "embankment", "river", "tributary", "earthquake", "landslide", "subansiri", "kopili", "manas river"]),
    ("Assam Geography", "Pillar C: Assam Wildlife & Biodiversity", "National Parks, Wetlands & Species",
     ["kaziranga", "manas", "orang", "nameri", "dibru-saikhowa", "raimona", "dehing patkai", "pobitora", "deepor beel", "wetland", "beel", "national park", "sanctuary", "rhino", "tiger", "elephant", "gibbon", "dolphin"]),
    ("Assam Geography", "Pillar C: Assam Wildlife & Biodiversity", "Migratory & Endemic Wildlife",
     ["bird", "migratory", "butterfly", "orchid", "species", "endemic", "wildlife", "biodiversity", "flora", "fauna"]),
    ("Assam Geography", "Pillar B: Urban Environment & Awards", "Forest Cover, Air & Waste",
     ["forest", "tree", "plantation", "amrit brikshya", "air quality", "pollution", "waste", "climate", "carbon", "environment"]),
    ("Assam Geography", "Pillar B: Urban Environment & Awards", "Urban Cleanliness & Noise Control",
     ["swachh", "clean", "sanitation", "noise", "smart city"]),

    ("Assam Economy", "Pillar A: Infrastructure & Industry", "Connectivity & Aviation Infra",
     ["airport", "doloo", "bridge", "highway", "railway", "expressway", "waterway", "tunnel", "connectivity", "transport", "logistics", "port"]),
    ("Assam Economy", "Pillar A: Infrastructure & Industry", "Industrial Incentives & Energy",
     ["semiconductor", "jagiroad", "industry", "industrial", "investment", "advantage assam", "oil", "gas", "refinery", "numaligarh", "power", "solar", "hydrogen", "bamboo", "msme", "startup"]),
    ("Assam Economy", "Pillar B: Agriculture & Welfare", "Agri-Value Chain & Livelihoods",
     ["tea", "agriculture", "paddy", "rice", "mustard", "horticulture", "dairy", "fishery", "livestock", "silk", "muga", "eri", "farmer", "livelihood", "shg"]),
    ("Assam Economy", "Pillar B: Agriculture & Welfare", "Social Welfare & Public Finance",
     ["budget", "orunodoi", "nijut moina", "welfare", "scheme", "pension", "subsidy", "economy", "gsdp", "revenue", "finance", "tourism"]),

    ("Assam History", "Pillar A: Literature & Cultural Icons", "Literature & Cultural Icons",
     ["borgohain", "sahitya", "litterateur", "author", "poet", "bhupen hazarika", "jyoti prasad", "bishnu rabha", "lakshminath", "zubeen", "book", "literature", "journalist", "icon"]),
    ("Assam History", "Pillar A: Literature & Cultural Icons", "Ahom Valour & Bhakti Heritage",
     ["ahom", "lachit", "charaideo", "moidam", "sankardev", "madhavdev", "satra", "namghar", "vaishnav", "bargaon", "kamarupa", "koch", "chutia", "kachari", "history", "freedom fighter"]),
    ("Assam History", "Pillar B: Festivals & Traditional Heritage", "GI Crafts, Cinema & Theatre",
     ["gi tag", "gamosa", "jaapi", "bell metal", "sarthebari", "sualkuchi", "cinema", "film", "theatre", "bhaona", "art", "craft", "handloom", "unesco", "museum"]),
    ("Assam History", "Pillar B: Festivals & Traditional Heritage", "Tribal Traditions & Folk Festivals",
     ["bihu", "bodo", "mising", "karbi", "rabha", "tiwa", "dimasa", "deori", "festival", "dance", "bagurumba", "jhumoir", "sattriya", "folk", "tribal", "heritage"]),

    ("Assam SciTech", "Pillar A: Space, AI & Frontier Tech", "Semiconductors, AI & Digital Tech",
     ["semiconductor", "packaging", "ai ", "artificial intelligence", "quantum", "iit guwahati", "robotics", "drone", "cyber", "tech", "digital", "supercomputer", "5g"]),
    ("Assam SciTech", "Pillar A: Space, AI & Frontier Tech", "Space, Radars & Satellites",
     ["space", "satellite", "isro", "radar", "nesac", "weather radar", "gis", "remote sensing"]),
    ("Assam SciTech", "Pillar B: Public Health, Biotech & Research", "Medical Institutes & Biotech",
     ["aiims", "medical college", "cancer", "hospital", "biotech", "genetics", "research", "institute", "tezu", "gauhati university"]),
    ("Assam SciTech", "Pillar B: Public Health, Biotech & Research", "Health Research & Disease Control",
     ["health", "disease", "malaria", "encephalitis", "dengue", "tb", "vaccine", "maternal", "nutrition", "anaemia", "anemia"]),

    ("Assam Misc", "Pillar A: Sports, Youth & State Honours", "Civilian & Service Honours",
     ["assam baibhav", "assam saurav", "assam gaurav", "padma", "award", "honour", "prize", "medal", "sahitya akademi"]),
    ("Assam Misc", "Pillar A: Sports, Youth & State Honours", "Grassroots to Olympic Sports",
     ["sport", "khel maharan", "cricket", "football", "boxing", "athletics", "olympic", "asian games", "stadium", "athlete", "player"]),
    ("Assam Misc", "Pillar B: Defence, Education & Civic Updates", "Education & Social Indicators",
     ["education", "school", "university", "college", "literacy", "nep", "gunotsav", "student", "youth", "census", "ranking", "index"]),
    ("Assam Misc", "Pillar B: Defence, Education & Civic Updates", "Defence, Days & General Updates",
     ["defence", "army", "air force", "exercise", "day", "diwas", "campaign", "general"]),
]

LEAKED_MCQ_HEADING_RE = re.compile(
    r"^((is/are |are |above is/are )?(in)?correct\??|statements?|"
    r"(the )?following statements|which of the (above |statements).*|"
    r"how many of the (above )?statements.*|select the correct answer.*|"
    r"answers? of previous day questions|.*consider the following statements?)$",
    re.IGNORECASE,
)


def ordinal(n: int) -> str:
    if 11 <= (n % 100) <= 13:
        suf = "th"
    else:
        suf = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


def run_ytdlp(args: list[str]) -> str:
    cmd = ["yt-dlp", "--no-warnings", *args]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 and not res.stdout.strip():
        raise RuntimeError(f"yt-dlp failed ({res.returncode}): {res.stderr.strip()[:400]}")
    return res.stdout


def list_playlist_videos(url: str, limit: int = 15) -> list[dict[str, str]]:
    videos: list[dict[str, str]] = []
    try:
        out = run_ytdlp([
            "--flat-playlist",
            "--playlist-end", str(limit),
            "--print", "%(id)s\t%(title)s",
            url,
        ])
        for line in out.splitlines():
            if "\t" not in line:
                continue
            vid, title = line.split("\t", 1)
            vid = vid.strip()
            title = title.strip()
            if vid and title:
                videos.append({"id": vid, "title": title})
    except Exception:
        videos = []

    if videos:
        return videos

    # Fallback: official YouTube XML RSS feed (works reliably on cloud IPs)
    rss_url = None
    m_ch = re.search(r"/channel/([^/]+)", url)
    m_pl = re.search(r"[?&]list=([^&]+)", url)
    if m_pl:
        rss_url = f"https://www.youtube.com/feeds/videos.xml?playlist_id={m_pl.group(1)}"
    elif m_ch:
        rss_url = f"https://www.youtube.com/feeds/videos.xml?channel_id={m_ch.group(1)}"
    if not rss_url:
        return []

    try:
        import html as _html
        rss = requests.get(rss_url, timeout=20).text
        for entry in re.findall(r"<entry>(.*?)</entry>", rss, re.S)[:limit]:
            m_id = re.search(r"<yt:videoId>(.*?)</yt:videoId>", entry)
            m_title = re.search(r"<title>(.*?)</title>", entry, re.S)
            if m_id and m_title:
                videos.append({
                    "id": m_id.group(1).strip(),
                    "title": _html.unescape(m_title.group(1).strip()),
                })
    except Exception:
        pass
    return videos


def _fetch_video_metadata_innertube(video_id: str) -> dict[str, Any] | None:
    """Fallback metadata & comments fetcher using YouTube watch page + youtubei/v1/next."""
    import html as _html
    headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
    try:
        page = requests.get(f"https://www.youtube.com/watch?v={video_id}", headers=headers, timeout=20).text
    except Exception:
        return None

    title_m = re.search(r"<title>(.*?)</title>", page, re.S)
    title = _html.unescape(title_m.group(1).replace(" - YouTube", "").strip()) if title_m else ""
    date_m = re.search(r'"publishDate":"(\d{4})-(\d{2})-(\d{2})"', page)
    upload_date = "".join(date_m.groups()) if date_m else None

    desc = ""
    desc_m = re.search(r'"shortDescription":"((?:[^"\\]|\\.)*)"', page)
    if desc_m:
        try:
            desc = json.loads(f'"{desc_m.group(1)}"')
        except Exception:
            desc = desc_m.group(1)

    comments: list[dict[str, Any]] = []
    api_key_m = re.search(r'"INNERTUBE_API_KEY":"([^"]+)"', page)
    tok_m = re.search(r'"continuationCommand":\{"token":"([^"]+)"', page)
    if api_key_m and tok_m:
        try:
            resp = requests.post(
                f"https://www.youtube.com/youtubei/v1/next?key={api_key_m.group(1)}",
                headers=headers,
                json={
                    "context": {"client": {"clientName": "WEB", "clientVersion": "2.20241201.00.00"}},
                    "continuation": tok_m.group(1),
                },
                timeout=20,
            ).text
            for link in re.findall(r'https?://drive\.google\.com/[^\s"\\]+', resp):
                comments.append({"text": link, "is_pinned": True, "author": "spmias"})
        except Exception:
            pass

    if title or desc or comments:
        return {
            "title": title,
            "upload_date": upload_date,
            "description": desc,
            "comments": comments,
        }
    return None


def fetch_video_metadata(video_id: str) -> dict[str, Any] | None:
    """Fetch video metadata & comments via yt-dlp, with Innertube watch+comments fallback."""
    url = f"https://www.youtube.com/watch?v={video_id}"
    client_args = [
        "youtube:max_comments=8,all,0,0",
        "youtube:player_client=tv,web;max_comments=8,all,0,0",
        "youtube:player_client=android;max_comments=8,all,0,0",
    ]
    for extra in client_args:
        try:
            out = run_ytdlp([
                "--ignore-errors",
                "--dump-single-json",
                "--skip-download",
                "--write-comments",
                "--extractor-args", extra,
                url,
            ])
            txt = (out or "").strip()
            if not txt or txt == "null":
                continue
            data = json.loads(txt)
            if isinstance(data, dict) and (data.get("comments") or data.get("description") or data.get("title")):
                if find_pdf_drive_id(data, is_assam=False) or find_pdf_drive_id(data, is_assam=True):
                    return data
        except Exception:
            continue
    return _fetch_video_metadata_innertube(video_id)


def extract_drive_file_id(text: str, prefer_english: bool = False) -> str | None:
    if not text:
        return None
    if prefer_english:
        m_eng = re.search(
            r"English\s+PDF\s*[:\-]?\s*https?://drive\.google\.com/file/d/([a-zA-Z0-9_-]+)",
            text, re.IGNORECASE,
        )
        if m_eng:
            return m_eng.group(1)
    m = re.search(r"https?://drive\.google\.com/file/d/([a-zA-Z0-9_-]+)", text)
    if m:
        return m.group(1)
    m2 = re.search(r"https?://drive\.google\.com/open\?id=([a-zA-Z0-9_-]+)", text)
    if m2:
        return m2.group(1)
    return None


def find_pdf_drive_id(meta: dict[str, Any], is_assam: bool = False) -> str | None:
    comments = meta.get("comments") or []
    # Check pinned / official SPM comments first
    ordered_comments = sorted(
        comments,
        key=lambda c: (
            0 if c.get("is_pinned") else 1,
            0 if "spmias" in str(c.get("author", "")).lower() else 1,
        ),
    )
    for c in ordered_comments:
        fid = extract_drive_file_id(c.get("text", ""), prefer_english=is_assam)
        if fid:
            return fid
    # Fallback to video description
    return extract_drive_file_id(meta.get("description", ""), prefer_english=is_assam)


def download_gdrive_pdf(file_id: str, dest_path: Path) -> Path:
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
    urls = [
        f"https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t",
        f"https://drive.google.com/uc?export=download&id={file_id}&confirm=t",
    ]
    last_err = "unknown error"
    for url in urls:
        try:
            resp = session.get(url, headers=headers, timeout=90, allow_redirects=True)
            if resp.status_code == 200 and resp.content[:4] == b"%PDF":
                dest_path.write_bytes(resp.content)
                return dest_path
            # Handle HTML confirmation form if Google Drive returns virus-scan interstitial
            if resp.status_code == 200 and b"confirm=" in resp.content:
                m_uuid = re.search(rb'name="uuid"\s+value="([^"]+)"', resp.content)
                m_confirm = re.search(rb'name="confirm"\s+value="([^"]+)"', resp.content)
                params = {"id": file_id, "export": "download", "confirm": (m_confirm.group(1).decode() if m_confirm else "t")}
                if m_uuid:
                    params["uuid"] = m_uuid.group(1).decode()
                resp2 = session.get("https://drive.usercontent.google.com/download", params=params, headers=headers, timeout=90)
                if resp2.status_code == 200 and resp2.content[:4] == b"%PDF":
                    dest_path.write_bytes(resp2.content)
                    return dest_path
            last_err = f"HTTP {resp.status_code}, content-type={resp.headers.get('content-type')}"
        except Exception as exc:
            last_err = str(exc)
    raise RuntimeError(f"Failed to download Google Drive PDF {file_id}: {last_err}")


def parse_national_date(title: str, upload_date: str | None) -> tuple[str, str]:
    """Returns (isoDate YYYY-MM-DD, displayDate '15th December 2026')."""
    year = int(upload_date[:4]) if upload_date and len(upload_date) >= 4 else datetime.date.today().year
    m = re.search(r"(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]+)(?:\s+(20\d{2}))?", title, re.IGNORECASE)
    if m and m.group(2).lower() in MONTH_MAP:
        day = int(m.group(1))
        month = MONTH_MAP[m.group(2).lower()]
        if m.group(3):
            year = int(m.group(3))
        iso = f"{year:04d}-{month:02d}-{day:02d}"
        disp = f"{ordinal(day)} {MONTH_NAMES[month - 1]} {year}"
        return iso, disp
    if upload_date and len(upload_date) == 8:
        y, mo, d = int(upload_date[:4]), int(upload_date[4:6]), int(upload_date[6:8])
        return f"{y:04d}-{mo:02d}-{d:02d}", f"{ordinal(d)} {MONTH_NAMES[mo - 1]} {y}"
    today = datetime.date.today()
    return today.isoformat(), f"{ordinal(today.day)} {MONTH_NAMES[today.month - 1]} {today.year}"


def parse_assam_week(title: str) -> int | None:
    m = re.search(r"Week\s*[-–:]?\s*(\d+)", title, re.IGNORECASE)
    return int(m.group(1)) if m else None


def classify_topic(title: str, syllabus: str, body_text: str, is_assam: bool) -> tuple[str, str, str]:
    taxonomy = ASSAM_TAXONOMY if is_assam else NAT_TAXONOMY
    blob = f" {title} {title} {syllabus} {body_text[:1500]} ".lower()

    # Strong syllabus bias for National DNA
    syl = syllabus.lower()
    syl_subj_boost: dict[str, int] = {}
    if not is_assam:
        if "international" in syl or re.search(r"\bir\b", syl):
            syl_subj_boost["IR"] = 12
        if "polity" in syl or "governance" in syl or "social justice" in syl:
            syl_subj_boost["Polity"] = 12
        if "economy" in syl or "agriculture" in syl:
            syl_subj_boost["Economy"] = 12
        if "environment" in syl or "geography" in syl or "disaster" in syl:
            syl_subj_boost["Geography"] = 12
        if "science" in syl or "s&t" in syl or "tech" in syl or "cyber" in syl:
            syl_subj_boost["SciTech"] = 12
        if "history" in syl or "culture" in syl or "heritage" in syl:
            syl_subj_boost["History"] = 12
        if "ethics" in syl or "gs paper iv" in syl or "defence" in syl or "security" in syl:
            syl_subj_boost["Misc"] = 10

    best_score = -1
    best_tuple = taxonomy[-1][:3]
    for subj, pillar, cluster, keywords in taxonomy:
        score = syl_subj_boost.get(subj, 0)
        for kw in keywords:
            pat = rf"\b{re.escape(kw.strip())}"
            if re.search(pat, blob):
                score += 4 if re.search(pat, title.lower()) else 1
        if score > best_score:
            best_score = score
            best_tuple = (subj, pillar, cluster)
    return best_tuple


def clean_line(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def make_topic_id(prefix: str, key: str, idx: int, title: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]", "", title).upper()[:8] or "TOPIC"
    return f"{prefix}_{key}_{idx}_{slug}"


def parse_sections_and_question(pages_text: list[str], topic_title: str) -> tuple[str, str, list[dict[str, Any]], str]:
    source = ""
    syllabus_parts: list[str] = []
    sections: list[dict[str, Any]] = []
    question_lines: list[str] = []

    cur_heading = "What's in News & Highlights"
    cur_bullets: list[str] = []
    in_question = False
    in_syllabus = False
    in_prev_answers = False

    def flush_section():
        nonlocal cur_bullets
        cleaned = [clean_line(b) for b in cur_bullets if clean_line(b)]
        if cleaned and not LEAKED_MCQ_HEADING_RE.match(cur_heading.strip()):
            h = cur_heading.strip()
            if re.match(r"^note-?$", h, re.IGNORECASE):
                h = "Note"
            elif re.match(r"^hints$", h, re.IGNORECASE):
                h = "Answer Writing Hints"
            # Merge if same heading as previous section
            if sections and sections[-1]["heading"].lower() == h.lower():
                sections[-1]["bullets"].extend(cleaned)
            else:
                sections.append({"heading": h, "bullets": cleaned})
        cur_bullets = []

    norm_title = re.sub(r"\W+", "", topic_title.lower())

    for page_raw in pages_text:
        lines = [ln.strip() for ln in page_raw.splitlines() if ln.strip()]
        if not lines:
            continue

        # Skip trailing "Answers of previous day questions" pages
        joined_head = " ".join(lines[:3]).lower()
        if "answers of previous" in joined_head or "previous day question" in joined_head:
            in_prev_answers = True
            continue
        if in_prev_answers:
            continue

        # Detect if this entire page is a practice question slide
        page_is_question = bool(re.search(
            r"(prelims practice question|mains practice question|practice question|consider the following statements|10 marks\s*/\s*150 words|15 marks\s*/\s*250 words)",
            page_raw, re.IGNORECASE,
        ))
        if page_is_question:
            flush_section()
            in_question = True

        for i, line in enumerate(lines):
            # Skip repeated slide title header on line 0/1
            if i <= 1:
                line_no_num = re.sub(r"^\d+\.\s*", "", line)
                if norm_title and re.sub(r"\W+", "", line_no_num.lower()) == norm_title:
                    continue

            if re.match(r"^source\s*[-–:]", line, re.IGNORECASE):
                in_syllabus = False
                if not source:
                    source = clean_line(re.sub(r"^source\s*[-–:]\s*", "", line, flags=re.IGNORECASE))
                continue

            if re.match(r"^date\s*[-–:]", line, re.IGNORECASE):
                in_syllabus = False
                continue

            if re.match(r"^syllabus\s*[-–:]?", line, re.IGNORECASE):
                rest = clean_line(re.sub(r"^syllabus\s*[-–:]?\s*", "", line, flags=re.IGNORECASE))
                if rest:
                    syllabus_parts.append(rest)
                in_syllabus = True
                continue

            if in_syllabus:
                if re.match(r"^[●•▪\-]\s*", line) and len(line) < 60:
                    val = clean_line(re.sub(r"^[●•▪\-]\s*", "", line))
                    if val and val.lower() not in ("prelims", "mains"):
                        syllabus_parts.append(val)
                    elif val and not syllabus_parts:
                        syllabus_parts.append(val)
                    continue
                elif syllabus_parts and len(line) < 28 and line.lower() in ("relations", "polity", "governance", "economy", "environment", "security", "technology", "justice", "history", "culture", "geography"):
                    syllabus_parts[-1] = clean_line(syllabus_parts[-1] + " " + line)
                    continue
                else:
                    in_syllabus = False

            if in_question:
                question_lines.append(line)
                continue

            # Detect start of inline question mid-page
            if re.match(r"^(prelims practice question|mains practice question|q\d*\.\s*)", line, re.IGNORECASE):
                flush_section()
                in_question = True
                question_lines.append(line)
                continue

            # Bullet line
            if re.match(r"^[●•▪➢➤►\-–]\s+", line) or re.match(r"^(\d+|[a-d])[.)]\s+", line):
                bullet_text = re.sub(r"^[●•▪➢➤►\-–]\s+", "", line).strip()
                if bullet_text:
                    cur_bullets.append(bullet_text)
                continue

            # Strict section heading heuristic (never split mid-sentence wrapped bullet lines)
            words = line.split()
            dangling_end = re.compile(
                r"\b(of|in|the|and|or|to|for|with|a|an|as|by|on|from|that|is|are|was|were|has|have|had|be|been|can|will|its|their|like|almost|which|into|over|under|between|about|this|these|those)$",
                re.IGNORECASE,
            )
            prev_incomplete = bool(
                cur_bullets
                and not cur_bullets[-1].rstrip().endswith((".", "?", "!", ":", ")"))
                and (dangling_end.search(cur_bullets[-1].rstrip()) or len(cur_bullets[-1]) < 140)
            )
            is_heading = (
                not prev_incomplete
                and 1 <= len(words) <= 9
                and 3 <= len(line) <= 62
                and line[0].isupper()
                and not line.endswith((".", ",", ";", "(", "-"))
                and not dangling_end.search(line)
                and not LEAKED_MCQ_HEADING_RE.match(line)
                and not re.match(r"^(article|section|schedule|it\s+|this\s+|these\s+|they\s+|such\s+|much\s+|using\s+|about\s+)", line, re.IGNORECASE)
                and (line.endswith(("?", ":")) or len(words) <= 6)
            )
            if is_heading:
                flush_section()
                cur_heading = line.rstrip(":- ").strip() or "Key Highlights"
            else:
                if cur_bullets:
                    cur_bullets[-1] = clean_line(cur_bullets[-1] + " " + line)
                else:
                    cur_bullets.append(line)

        if page_is_question:
            in_question = False

    flush_section()

    # Cap bullets per section cleanly while keeping richness
    final_sections = [s for s in sections if s["bullets"]]
    if not final_sections:
        fallback_text = clean_line(" ".join(pages_text))[:600]
        if fallback_text:
            final_sections = [{"heading": "What's in News & Highlights", "bullets": [fallback_text]}]

    syllabus = syllabus_parts[0] if syllabus_parts else ""
    question = "\n".join(question_lines).strip()
    if "●" in question:
        question = re.sub(r"\s*●\s*", "\n• ", question).lstrip("\n")

    return source, syllabus, final_sections, question


def parse_national_pdf(pdf_path: Path, iso_date: str, display_date: str) -> list[dict[str, Any]]:
    reader = PdfReader(str(pdf_path))
    pages = [(p.extract_text() or "") for p in reader.pages]
    if not pages:
        return []

    # Extract numbered topic list from Page 1
    toc_titles: dict[int, str] = {}
    for line in pages[0].splitlines():
        m = re.match(r"^\s*(\d+)\.\s+(.+)$", line.strip())
        if m:
            num = int(m.group(1))
            title = clean_line(m.group(2))
            if title and not re.search(r"december|january|february|march|april|may|june|july|august|september|october|november", title, re.I) or len(title) > 22:
                toc_titles[num] = title

    # Group pages by topic number header (lines[0] starting with "N. ")
    grouped: dict[int, list[str]] = {}
    current_num: int | None = None
    for idx, text in enumerate(pages):
        if idx < 3:
            continue
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        if not lines:
            continue
        # Stop at end-of-PDF previous-day answers
        if re.search(r"answers of previous day", " ".join(lines[:3]), re.IGNORECASE):
            break
        m = re.match(r"^(\d+)\.\s+(.+)$", lines[0])
        if m:
            num = int(m.group(1))
            if num <= 15:
                current_num = num
                if num not in toc_titles:
                    toc_titles[num] = clean_line(m.group(2))
        if current_num is not None:
            grouped.setdefault(current_num, []).append(text)

    topics: list[dict[str, Any]] = []
    date_compact = iso_date.replace("-", "")
    for num in sorted(grouped.keys()):
        title = toc_titles.get(num, f"Topic {num}")
        topic_pages = grouped[num]
        source, syllabus, sections, question = parse_sections_and_question(topic_pages, title)
        if not sections:
            continue
        body_preview = " ".join(b for s in sections for b in s["bullets"][:3])
        subj, pillar, cluster = classify_topic(title, syllabus, body_preview, is_assam=False)
        item: dict[str, Any] = {
            "id": make_topic_id("N", date_compact, num, title),
            "date": display_date,
            "isoDate": iso_date,
            "subj": subj,
            "pillar": pillar,
            "cluster": cluster,
            "title": title,
            "sections": sections,
        }
        if source:
            item["source"] = source
        if syllabus:
            item["syllabus"] = syllabus
        if question:
            item["question"] = question
        topics.append(item)
    return topics


def parse_assam_pdf(pdf_path: Path, week_num: int) -> list[dict[str, Any]]:
    reader = PdfReader(str(pdf_path))
    pages = [(p.extract_text() or "") for p in reader.pages]
    if not pages:
        return []

    # Extract bullet topic titles from TOC page (usually page 2)
    toc_titles: list[str] = []
    for p_idx in range(min(3, len(pages))):
        if "topics of the week" in pages[p_idx].lower() or "অসম বিশেষ" in pages[p_idx]:
            for line in pages[p_idx].splitlines():
                m = re.match(r"^\s*[•●▪\-]\s+(.+)$", line.strip())
                if m:
                    t = clean_line(m.group(1))
                    if len(t) >= 3 and "solve" not in t.lower():
                        toc_titles.append(t)
            if toc_titles:
                break

    if not toc_titles:
        return []

    norm_tocs = [(t, re.sub(r"\W+", "", t.lower())) for t in toc_titles]
    grouped: dict[int, list[str]] = {}
    cur_idx: int | None = None

    for p_idx in range(2, len(pages)):
        text = pages[p_idx]
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        if not lines:
            continue
        first_norm = re.sub(r"\W+", "", lines[0].lower())
        matched = None
        for idx, (_, nt) in enumerate(norm_tocs):
            if nt and (first_norm == nt or (len(nt) >= 8 and (nt in first_norm or first_norm in nt))):
                matched = idx
                break
        if matched is not None:
            cur_idx = matched
        if cur_idx is not None:
            grouped.setdefault(cur_idx, []).append(text)

    topics: list[dict[str, Any]] = []
    wk_key = f"W{week_num:02d}"
    for idx in sorted(grouped.keys()):
        title = toc_titles[idx]
        topic_pages = grouped[idx]
        source, syllabus, sections, question = parse_sections_and_question(topic_pages, title)
        if not sections:
            continue
        body_preview = " ".join(b for s in sections for b in s["bullets"][:3])
        subj, pillar, cluster = classify_topic(title, syllabus, body_preview, is_assam=True)
        item: dict[str, Any] = {
            "id": make_topic_id("A", wk_key, idx + 1, title),
            "date": f"Week {week_num}",
            "subj": subj,
            "pillar": pillar,
            "cluster": cluster,
            "title": title,
            "sections": sections,
        }
        if source:
            item["source"] = source
        if syllabus:
            item["syllabus"] = syllabus
        else:
            item["syllabus"] = "APSC GS Paper V"
        if question:
            item["question"] = question
        topics.append(item)
    return topics


def load_data_js() -> dict[str, Any]:
    raw = DATA_JS_PATH.read_text(encoding="utf-8")
    out: dict[str, Any] = {}
    for var_name in ("SUBJECT_DEFS", "HIERARCHY_EXPLANATIONS", "NATIONAL_TOPICS", "ASSAM_TOPICS"):
        m = re.search(rf"const\s+{var_name}\s*=\s*(.+?);\s*(?:\n|$)", raw)
        if not m:
            raise RuntimeError(f"Could not locate {var_name} in {DATA_JS_PATH}")
        out[var_name] = json.loads(m.group(1))
    return out


def write_data_js(data: dict[str, Any]) -> None:
    lines = [
        "/* Auto-generated & synced Current Affairs dataset (Nation_DNA + Assam_DNA) */",
        f"const SUBJECT_DEFS = {json.dumps(data['SUBJECT_DEFS'], ensure_ascii=False)};",
        f"const HIERARCHY_EXPLANATIONS = {json.dumps(data['HIERARCHY_EXPLANATIONS'], ensure_ascii=False)};",
        f"const NATIONAL_TOPICS = {json.dumps(data['NATIONAL_TOPICS'], ensure_ascii=False)};",
        f"const ASSAM_TOPICS = {json.dumps(data['ASSAM_TOPICS'], ensure_ascii=False)};",
        "",
    ]
    tmp = DATA_JS_PATH.with_suffix(".js.tmp")
    tmp.write_text("\n".join(lines), encoding="utf-8")
    tmp.replace(DATA_JS_PATH)
    bump_index_data_version()


def bump_index_data_version() -> None:
    """Update all website asset versions so browsers never serve stale data."""
    if not INDEX_HTML_PATH.exists():
        return
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M")
    html = INDEX_HTML_PATH.read_text(encoding="utf-8")
    html = re.sub(
        r'<meta name="dna-build" content="[^"]*" />',
        f'<meta name="dna-build" content="{stamp}" />',
        html,
    )
    updated = re.sub(r'data\.js(?:\?v=[^"\']*)?', f'data.js?v={stamp}', html)
    updated = re.sub(r'static_data\.js(?:\?v=[^"\']*)?', f'static_data.js?v={stamp}', updated)
    updated = re.sub(r'media_data\.js(?:\?v=[^"\']*)?', f'media_data.js?v={stamp}', updated)
    updated = re.sub(r'app\.js(?:\?v=[^"\']*)?', f'app.js?v={stamp}', updated)
    updated = re.sub(r'styles\.css(?:\?v=[^"\']*)?', f'styles.css?v={stamp}', updated)
    if updated != html:
        INDEX_HTML_PATH.write_text(updated, encoding="utf-8")


def load_state() -> dict[str, Any]:
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"processed_national_ids": [], "processed_assam_ids": []}


def save_state(state: dict[str, Any]) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def git_commit_and_push(summary: str) -> None:
    files = ["data.js", "static_data.js", "media_data.js", "index.html", "scripts/sync_state.json"]
    if (REPO_DIR / "scripts" / "static_chapters_auto.json").exists():
        files.append("scripts/static_chapters_auto.json")
    subprocess.run(["git", "add", *files], cwd=REPO_DIR, check=True)
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=REPO_DIR)
    if diff.returncode == 0:
        print("No git changes to commit.")
        return
    subprocess.run(["git", "commit", "-m", summary], cwd=REPO_DIR, check=True)
    subprocess.run(["git", "push", "origin", "HEAD"], cwd=REPO_DIR, check=True)
    print("Committed and pushed to origin.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync daily National DNA & weekly Assam DNA from SPM IAS Academy YouTube")
    parser.add_argument("--nat-limit", type=int, default=12, help="Number of recent channel videos to inspect")
    parser.add_argument("--assam-limit", type=int, default=6, help="Number of recent Assam playlist videos to inspect")
    parser.add_argument("--no-save-pdfs", action="store_true", help="Do not save PDFs into DNA_National/ or DNA_Assam/ (CI mode)")
    parser.add_argument("--push", action="store_true", help="Git commit & push updated data.js if new topics were added")
    parser.add_argument("--dry-run", action="store_true", help="Discover new videos without modifying data.js")
    args = parser.parse_args()

    data = load_data_js()
    state = load_state()
    seen_nat_vids = set(state.get("processed_national_ids", []))
    seen_assam_vids = set(state.get("processed_assam_ids", []))

    existing_nat_dates = {t.get("isoDate") for t in data["NATIONAL_TOPICS"] if t.get("isoDate")}
    existing_nat_keys = {
        (t.get("isoDate", ""), re.sub(r"\W+", "", t.get("title", "").lower()))
        for t in data["NATIONAL_TOPICS"]
    }
    existing_assam_weeks: set[int] = set()
    existing_assam_keys: set[tuple[int, str]] = set()
    for t in data["ASSAM_TOPICS"]:
        m = re.search(r"Week\s+(\d+)", str(t.get("date", "")), re.I)
        if m:
            wk = int(m.group(1))
            existing_assam_weeks.add(wk)
            existing_assam_keys.add((wk, re.sub(r"\W+", "", t.get("title", "").lower())))

    # Also detect already-downloaded PDFs on disk by video ID
    if NAT_PDF_DIR.exists():
        for f in NAT_PDF_DIR.glob("*.pdf"):
            m = re.search(r"_([A-Za-z0-9_-]{11})\.pdf$", f.name)
            if m:
                seen_nat_vids.add(m.group(1))

    added_nat: list[dict[str, Any]] = []
    added_assam: list[dict[str, Any]] = []
    new_labels: list[str] = []

    with tempfile.TemporaryDirectory(prefix="spm_dna_") as tmpdir:
        tmp_path = Path(tmpdir)

        # 1. Sync National Daily DNA
        print(f"Checking SPM IAS Academy channel for latest {args.nat_limit} videos...")
        nat_videos = list_playlist_videos(CHANNEL_VIDEOS_URL, limit=args.nat_limit)
        for v in nat_videos:
            vid, title = v["id"], v["title"]
            if "newspaper analysis" not in title.lower():
                continue
            if vid in seen_nat_vids:
                continue

            iso_guess, disp_guess = parse_national_date(title, None)
            if iso_guess in existing_nat_dates:
                seen_nat_vids.add(vid)
                continue

            print(f"  [National] Inspecting new video: {vid} | {title}")
            try:
                meta = fetch_video_metadata(vid)
            except Exception as exc:
                print(f"    ! Failed to fetch metadata for {vid}: {exc}")
                continue
            if not isinstance(meta, dict):
                print(f"    ! YouTube returned empty/blocked metadata for {vid} — will retry next run.")
                continue

            iso_date, disp_date = parse_national_date(meta.get("title", title), meta.get("upload_date"))
            if iso_date in existing_nat_dates:
                seen_nat_vids.add(vid)
                continue

            drive_id = find_pdf_drive_id(meta, is_assam=False)
            if not drive_id:
                print(f"    ! No Google Drive PDF link found yet for {vid} ({disp_date}) — will retry next run.")
                continue

            if args.dry_run:
                print(f"    [DRY-RUN] Would download PDF {drive_id} for {disp_date}")
                continue

            day_num = int(iso_date.split("-")[2])
            month_name = MONTH_NAMES[int(iso_date.split("-")[1]) - 1]
            year_num = iso_date.split("-")[0]
            pdf_filename = f"{iso_date}_{day_num:02d}_{month_name}_{year_num}_{vid}.pdf"
            dest = (tmp_path / pdf_filename) if args.no_save_pdfs else (NAT_PDF_DIR / pdf_filename)

            try:
                download_gdrive_pdf(drive_id, dest)
                print(f"    ✓ Downloaded PDF -> {dest}")
            except Exception as exc:
                print(f"    ! PDF download failed for {vid}: {exc}")
                continue

            parsed = parse_national_pdf(dest, iso_date, disp_date)
            count_added = 0
            for t in parsed:
                k = (t.get("isoDate", ""), re.sub(r"\W+", "", t["title"].lower()))
                if k not in existing_nat_keys:
                    existing_nat_keys.add(k)
                    added_nat.append(t)
                    count_added += 1

            seen_nat_vids.add(vid)
            existing_nat_dates.add(iso_date)
            if count_added:
                new_labels.append(disp_date)
                print(f"    ✓ Parsed & added {count_added} topics for {disp_date}")

        # 2. Sync Assam Weekly DNA (scan BOTH main channel uploads AND Assam playlist
        # so it keeps working even if SPM creates a new yearly Assam playlist)
        print(f"Checking channel uploads + SPM Assam playlist for latest Assam Weekly DNA...")
        assam_candidates: list[dict[str, str]] = []
        seen_cand: set[str] = set()
        for v in nat_videos:
            tl = v["title"].lower()
            if ("assam" in tl and ("current affairs" in tl or "weekly" in tl or "week" in tl)) or "অসম বিশেষ" in v["title"]:
                if v["id"] not in seen_cand:
                    seen_cand.add(v["id"])
                    assam_candidates.append(v)
        try:
            for v in list_playlist_videos(ASSAM_PLAYLIST_URL, limit=args.assam_limit):
                if v["id"] not in seen_cand:
                    seen_cand.add(v["id"])
                    assam_candidates.append(v)
        except Exception as exc:
            print(f"  ! Assam playlist fetch warning (channel feed still used): {exc}")

        for v in assam_candidates:
            vid, title = v["id"], v["title"]
            wk = parse_assam_week(title)
            if wk is None:
                continue
            if vid in seen_assam_vids or wk in existing_assam_weeks:
                seen_assam_vids.add(vid)
                continue

            print(f"  [Assam] Inspecting new video: {vid} | {title} (Week {wk})")
            try:
                meta = fetch_video_metadata(vid)
            except Exception as exc:
                print(f"    ! Failed to fetch metadata for {vid}: {exc}")
                continue
            if not isinstance(meta, dict):
                print(f"    ! YouTube returned empty/blocked metadata for Week {wk} ({vid}) — will retry next run.")
                continue

            drive_id = find_pdf_drive_id(meta, is_assam=True)
            if not drive_id:
                print(f"    ! No Google Drive PDF link found yet for Week {wk} ({vid}) — will retry next run.")
                continue

            if args.dry_run:
                print(f"    [DRY-RUN] Would download Assam Week {wk} PDF {drive_id}")
                continue

            pdf_filename = f"Week {wk}.pdf"
            dest = (tmp_path / pdf_filename) if args.no_save_pdfs else (ASSAM_PDF_DIR / pdf_filename)
            try:
                download_gdrive_pdf(drive_id, dest)
                print(f"    ✓ Downloaded Assam PDF -> {dest}")
            except Exception as exc:
                print(f"    ! Assam PDF download failed for Week {wk}: {exc}")
                continue

            parsed = parse_assam_pdf(dest, wk)
            count_added = 0
            for t in parsed:
                k = (wk, re.sub(r"\W+", "", t["title"].lower()))
                if k not in existing_assam_keys:
                    existing_assam_keys.add(k)
                    added_assam.append(t)
                    count_added += 1

            seen_assam_vids.add(vid)
            existing_assam_weeks.add(wk)
            if count_added:
                new_labels.append(f"Assam Week {wk}")
                print(f"    ✓ Parsed & added {count_added} Assam topics for Week {wk}")

    if args.dry_run:
        print("Dry-run complete.")
        return 0

    if added_nat or added_assam:
        # Prepend newest topics so most-recent appear first
        data["NATIONAL_TOPICS"] = added_nat + data["NATIONAL_TOPICS"]
        data["ASSAM_TOPICS"] = data["ASSAM_TOPICS"] + added_assam
        write_data_js(data)
        print(
            f"Updated data.js: +{len(added_nat)} National topics "
            f"(total {len(data['NATIONAL_TOPICS'])}), "
            f"+{len(added_assam)} Assam topics (total {len(data['ASSAM_TOPICS'])})."
        )
        try:
            sys.path.insert(0, str(REPO_DIR / "scripts"))
            from build_static_data import build_static_dataset
            st = build_static_dataset(auto_expand=True, max_new=3)
            print(
                f"Rebuilt static_data.js: {st['total_static']} static chapters "
                f"(+{st.get('auto_added', 0)} auto-added, {st['linked_ca_topics']} CA links)."
            )
        except Exception as exc:
            print(f"Warning: static_data.js rebuild failed: {exc}")

        try:
            sys.path.insert(0, str(REPO_DIR / "scripts"))
            from fetch_media import update_media_for_new_topics
            new_ids = {t["id"] for t in added_nat + added_assam}
            ms = update_media_for_new_topics(only_topic_ids=new_ids)
            print(
                f"Updated media_data.js: +{ms.get('ca_added', 0)} news photos/maps, "
                f"+{ms.get('auto_static_added', 0)} auto-static visuals."
            )
        except Exception as exc:
            print(f"Warning: media_data.js update failed: {exc}")
    else:
        print("Already up to date — no new topics found.")

    state["processed_national_ids"] = sorted(seen_nat_vids)
    state["processed_assam_ids"] = sorted(seen_assam_vids)
    state["last_sync_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    save_state(state)

    if args.push and (added_nat or added_assam):
        label_str = ", ".join(new_labels[:4])
        git_commit_and_push(f"Auto-sync SPM DNA: {label_str}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
