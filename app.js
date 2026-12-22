(() => {
  "use strict";

  const STORAGE_REVISED_KEY = "dna_hub_revised_sections_v1";
  const STORAGE_THEME_KEY = "dna_hub_theme_v1";

  let curMode = "national"; // 'national' | 'assam' | 'static_national' | 'static_assam'
  let curSubj = "Polity";
  let curNatRange = "2026-12";
  let curAssamRange = "81-100";
  let curStaticFilter = "all";

  function isStaticMode(mode = curMode) {
    return mode === "static_national" || mode === "static_assam";
  }
  let curView = window.innerWidth <= 768 ? "tree" : "flow"; // 'tree' | 'flow' | 'notes'
  let sidebarGroupMode = "day"; // 'day' | 'pillar'
  let treeGroupMode = "pillar"; // 'pillar' | 'day'
  let sidebarSortAsc = false; // false = most recent first
  let activeTopicId = null;
  let expandedTopics = new Set(); // Topics whose "News & Highlights" box is open
  let openDeepNodes = new Set(); // Specific Level-4 deep-dive branch IDs
  let expandedMetaNodes = new Set(); // Root / Pillar / Related Group boxes expanded
  let collapsedTreePillars = new Set();
  let collapsedTreeClusters = new Set();
  let expandedLongSummaries = new Set();
  let treeOverviewOpen = false;
  let singleFocusMode = true;
  let revisedSections = loadRevisedSections();
  let lastCanvasDragMoved = false;

  const MIN_ZOOM = 0.12;
  const MAX_ZOOM = 2.2;
  const cam = { tx: 30, ty: 30, zoom: 0.9 };
  let animFrameId = null;
  let layoutState = { nodeRects: new Map(), worldW: 1400, worldH: 900, visibleTopics: [] };

  function loadRevisedSections() {
    try {
      const raw = localStorage.getItem(STORAGE_REVISED_KEY);
      return raw ? new Set(JSON.parse(raw)) : new Set();
    } catch {
      return new Set();
    }
  }

  function saveRevisedSections() {
    try {
      localStorage.setItem(STORAGE_REVISED_KEY, JSON.stringify([...revisedSections]));
    } catch {
      // Ignore storage quota errors
    }
  }

  function applyTheme(theme) {
    const t = theme === "light" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", t);
    const toggleBtn = document.getElementById("themeToggle");
    if (toggleBtn) {
      toggleBtn.textContent = t === "dark" ? "☀️" : "🌙";
      toggleBtn.title = t === "dark" ? "Switch to Light theme" : "Switch to Dark theme";
    }
    const meta = document.getElementById("metaThemeColor");
    if (meta) meta.setAttribute("content", t === "dark" ? "#0b1020" : "#f4f7fb");
    try {
      localStorage.setItem(STORAGE_THEME_KEY, t);
    } catch {
      // Ignore storage errors
    }
  }

  function initTheme() {
    let saved = null;
    try {
      saved = localStorage.getItem(STORAGE_THEME_KEY);
    } catch {
      saved = null;
    }
    if (saved === "light" || saved === "dark") {
      applyTheme(saved);
    } else {
      applyTheme("dark");
    }
  }

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function formatBulletHtml(raw) {
    let safe = escapeHtml(raw).replace(/\*([^*<>]{2,80})\*/g, "<em>$1</em>");
    const colonIdx = safe.indexOf(":");
    if (colonIdx > 1 && colonIdx < 56 && !safe.slice(0, colonIdx).includes("http") && !safe.slice(0, colonIdx).includes("<")) {
      return `<strong>${safe.slice(0, colonIdx + 1)}</strong>${safe.slice(colonIdx + 1)}`;
    }
    return safe;
  }

  const MONTH_NUMS = {
    jan: 1, january: 1, feb: 2, february: 2, mar: 3, march: 3, apr: 4, april: 4,
    may: 5, jun: 6, june: 6, jul: 7, july: 7, aug: 8, august: 8,
    sep: 9, sept: 9, september: 9, oct: 10, october: 10, nov: 11, november: 11, dec: 12, december: 12
  };

  function parseDateOrder(dateStr, topic = null) {
    if (topic && topic.isoDate) {
      return Number(String(topic.isoDate).replace(/-/g, "")) || 0;
    }
    const str = String(dateStr || "");
    const wk = str.match(/Week\s+(\d+)/i);
    if (wk) return Number(wk[1]);
    const dm = str.match(/(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]+)(?:\s+(\d{4}))?/i);
    if (dm && MONTH_NUMS[dm[2].toLowerCase()]) {
      const m = MONTH_NUMS[dm[2].toLowerCase()];
      const y = Number(dm[3] || 2026);
      const d = Number(dm[1]);
      return y * 10000 + m * 100 + d;
    }
    const day = str.match(/(\d+)/);
    return day ? Number(day[1]) : 999;
  }

  function shortDateLabel(dateStr) {
    return String(dateStr || "")
      .replace(/(\d+(?:st|nd|rd|th))\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+202\d/i, (_, d, m) => `${d} ${m.slice(0, 1).toUpperCase() + m.slice(1).toLowerCase()}`)
      .replace(/Week\s+(\d+)/i, "Wk $1");
  }

  function isMobileScreen() {
    return window.innerWidth <= 768;
  }

  function isMobileViewport() {
    const vp = document.getElementById("flowViewport");
    return (vp ? vp.clientWidth : window.innerWidth) < 760;
  }

  function getStaticNationalTopics() {
    return typeof STATIC_NATIONAL_TOPICS !== "undefined" ? STATIC_NATIONAL_TOPICS : [];
  }

  function getStaticAssamTopics() {
    return typeof STATIC_ASSAM_TOPICS !== "undefined" ? STATIC_ASSAM_TOPICS : [];
  }

  function getStaticTypeLabel(typeKey) {
    if (typeof STATIC_TYPE_LABELS !== "undefined" && STATIC_TYPE_LABELS[typeKey]) {
      return STATIC_TYPE_LABELS[typeKey];
    }
    return "Static Concept";
  }

  function getCaToStaticLinks(topicId) {
    if (typeof CA_TO_STATIC !== "undefined" && Array.isArray(CA_TO_STATIC[topicId])) {
      return CA_TO_STATIC[topicId];
    }
    return [];
  }

  function getMediaForTopic(topic) {
    if (!topic) return [];
    if (isStaticMode()) {
      return typeof STATIC_MEDIA !== "undefined" && Array.isArray(STATIC_MEDIA[topic.id])
        ? STATIC_MEDIA[topic.id]
        : [];
    }
    const imgs = [];
    const seen = new Set();
    // 1. Prioritize topic-specific news photo/map fetched for this exact CA event/place
    if (typeof CA_MEDIA !== "undefined" && Array.isArray(CA_MEDIA[topic.id])) {
      for (const m of CA_MEDIA[topic.id]) {
        if (seen.has(m.thumb)) continue;
        seen.add(m.thumb);
        imgs.push(m);
        if (imgs.length >= 2) return imgs;
      }
    }
    // 2. Supplement up to 2 visuals with relevant verified maps/diagrams from linked Static chapters
    if (typeof STATIC_MEDIA !== "undefined") {
      const links = getCaToStaticLinks(topic.id);
      for (const lk of links) {
        const list = STATIC_MEDIA[lk.id] || [];
        for (const m of list) {
          if (seen.has(m.thumb)) continue;
          seen.add(m.thumb);
          imgs.push(m);
          if (imgs.length >= 2) return imgs;
        }
      }
    }
    return imgs;
  }

  function buildMediaStripHtml(topic) {
    const items = getMediaForTopic(topic);
    if (!items.length) return "";
    const kindLabel = k => (k === "map" ? "🗺️ Map" : k === "diagram" ? "🔬 Diagram" : "📷 Place/Event");
    return `
      <div class="media-strip">
        ${items.map(m => {
          const kind = m.kind || "photo";
          return `
            <button
              type="button"
              class="media-card is-${escapeHtml(kind)}"
              data-lightbox-full="${escapeHtml(m.full || m.thumb)}"
              data-lightbox-cap="${escapeHtml(m.caption || topic.title)}"
              data-lightbox-kind="${escapeHtml(kind)}"
              data-lightbox-src="${escapeHtml(m.sourceUrl || m.full || "")}"
              title="Tap to enlarge"
            >
              <div class="media-thumb-box">
                <img src="${escapeHtml(m.thumb)}" alt="${escapeHtml(m.caption || topic.title)}" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.closest('.media-card').style.display='none'" />
                <span class="media-kind-pill">${kindLabel(kind)}</span>
                <span class="media-zoom-pill">⤢</span>
              </div>
              <div class="media-cap">${escapeHtml(m.caption || "")}</div>
            </button>
          `;
        }).join("")}
      </div>
    `;
  }

  function openMediaLightbox(fullUrl, caption, kind, sourceUrl) {
    const overlay = document.getElementById("mediaLightbox");
    const img = document.getElementById("lightboxImg");
    const cap = document.getElementById("lightboxCaption");
    const badge = document.getElementById("lightboxKindBadge");
    const srcLink = document.getElementById("lightboxSourceLink");
    const wrap = img.closest(".lightbox-img-wrap");
    if (!overlay || !img) return;
    img.src = fullUrl;
    img.alt = caption || "";
    cap.textContent = caption || "";
    badge.textContent = kind === "map" ? "🗺️ Map" : kind === "diagram" ? "🔬 Diagram" : "📷 Visual Reference";
    if (wrap) wrap.classList.toggle("light-canvas", kind === "map" || kind === "diagram");
    if (srcLink) {
      srcLink.href = sourceUrl || fullUrl;
      srcLink.classList.toggle("hidden", !(sourceUrl || fullUrl));
    }
    overlay.classList.remove("hidden");
  }

  function closeMediaLightbox() {
    const overlay = document.getElementById("mediaLightbox");
    const img = document.getElementById("lightboxImg");
    if (overlay) overlay.classList.add("hidden");
    if (img) img.src = "";
  }

  function getSubjectDefs(mode = curMode) {
    if (mode === "static_national") return typeof STATIC_NATIONAL_DEFS !== "undefined" ? STATIC_NATIONAL_DEFS : [];
    if (mode === "static_assam") return typeof STATIC_ASSAM_DEFS !== "undefined" ? STATIC_ASSAM_DEFS : [];
    return SUBJECT_DEFS[mode] || [];
  }

  function getTopicPool() {
    if (curMode === "static_national") return getStaticNationalTopics();
    if (curMode === "static_assam") return getStaticAssamTopics();
    return curMode === "national" ? NATIONAL_TOPICS : ASSAM_TOPICS;
  }

  const STATIC_FILTERS = [
    { key: "all", label: "All Chapters" },
    { key: "high", label: "🔥 High-Yield (2+)" },
    { key: "articles", label: "Articles & Amend." },
    { key: "acts", label: "Acts & Schemes" },
    { key: "institutions", label: "Institutions" },
    { key: "places", label: "Places & Ecology" },
    { key: "concepts", label: "Core Theory" }
  ];

  // Pre-build lowercase search text lazily on first search for fast mobile boot
  let searchIndexBuilt = false;
  function buildSearchIndex() {
    if (searchIndexBuilt) return;
    searchIndexBuilt = true;
    const indexTopic = t => {
      const secText = (t.sections || [])
        .map(s => `${s.heading || ""} ${(s.bullets || []).join(" ")}`)
        .join(" ");
      const caText = (t.caLinks || []).map(c => `${c.title || ""} ${c.date || ""}`).join(" ");
      t._searchBlob = (
        `${t.title || ""} ${t.date || ""} ${t.pillar || ""} ${t.cluster || ""} ${t.syllabus || ""} ${t.source || ""} ${t.ncert || ""} ${t.staticType || ""} ${secText} ${caText} ${t.question || ""}`
      ).toLowerCase();
    };
    NATIONAL_TOPICS.forEach(indexTopic);
    ASSAM_TOPICS.forEach(indexTopic);
    getStaticNationalTopics().forEach(indexTopic);
    getStaticAssamTopics().forEach(indexTopic);
  }

  const SHORT_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  let NAT_RANGES = [];
  let ASSAM_RANGES = [];

  function buildDynamicRanges() {
    // National ranges: latest 3 individual months + earlier quarters + All
    const months = new Set();
    const years = new Set();
    for (const t of NATIONAL_TOPICS) {
      if (t.isoDate && /^\d{4}-\d{2}/.test(t.isoDate)) {
        months.add(t.isoDate.slice(0, 7));
        years.add(t.isoDate.slice(0, 4));
      }
    }
    const sortedMonths = [...months].sort().reverse();
    const natList = [];
    for (const ym of sortedMonths.slice(0, 3)) {
      const [y, m] = ym.split("-").map(Number);
      natList.push({
        key: ym,
        label: `${SHORT_MONTHS[m - 1]} ${y}`,
        min: `${ym}-01`,
        max: `${ym}-31`
      });
    }
    const covered = new Set(sortedMonths.slice(0, 3));
    const olderQuarters = [
      { key: "q4-2026", label: "Oct–Dec 26", min: "2026-10-01", max: "2026-12-31", months: ["2026-10", "2026-11", "2026-12"] },
      { key: "q3-2026", label: "Jul–Sep 26", min: "2026-07-01", max: "2026-09-30", months: ["2026-07", "2026-08", "2026-09"] },
      { key: "q2-2026", label: "Apr–Jun 26", min: "2026-04-01", max: "2026-06-30", months: ["2026-04", "2026-05", "2026-06"] },
      { key: "q1-2026", label: "Jan–Mar 26", min: "2026-01-01", max: "2026-03-31", months: ["2026-01", "2026-02", "2026-03"] }
    ];
    for (const q of olderQuarters) {
      if (q.months.some(m => months.has(m) && !covered.has(m))) {
        natList.push({ key: q.key, label: q.label, min: q.min, max: q.max });
      }
    }
    const yrSorted = [...years].sort();
    const yrLabel = yrSorted.length > 1 ? `${yrSorted[0]}–${yrSorted[yrSorted.length - 1]}` : (yrSorted[0] || "2026");
    natList.push({ key: "all", label: `All ${yrLabel}`, min: "2000-01-01", max: "2099-12-31" });
    NAT_RANGES = natList;
    if (NAT_RANGES.length && !NAT_RANGES.some(r => r.key === curNatRange)) {
      curNatRange = NAT_RANGES[0].key;
    }

    // Assam ranges: dynamic 20-week buckets up to max week present
    let maxWk = 100;
    for (const t of ASSAM_TOPICS) {
      const wk = parseDateOrder(t.date, t);
      if (wk > maxWk && wk < 1000) maxWk = wk;
    }
    const topBucketEnd = Math.ceil(maxWk / 20) * 20;
    const assamList = [];
    for (let end = topBucketEnd; end >= 20; end -= 20) {
      const start = end - 19;
      assamList.push({ key: `${start}-${end}`, label: `Wk ${start}–${end}`, min: start, max: end });
    }
    assamList.push({ key: "all", label: `All 1–${maxWk}`, min: 1, max: 9999 });
    ASSAM_RANGES = assamList;
    if (ASSAM_RANGES.length && !ASSAM_RANGES.some(r => r.key === curAssamRange)) {
      curAssamRange = ASSAM_RANGES[0].key;
    }
  }

  function updateModeTabLabels() {
    const natBtn = document.getElementById("modeNationalBtn");
    const assamBtn = document.getElementById("modeAssamBtn");
    const staticNatBtn = document.getElementById("modeStaticNatBtn");
    const staticAssamBtn = document.getElementById("modeStaticAssamBtn");
    const compact = window.innerWidth <= 768;
    let maxWk = 100;
    for (const t of ASSAM_TOPICS) {
      const wk = parseDateOrder(t.date, t);
      if (wk > maxWk && wk < 1000) maxWk = wk;
    }
    const natYears = [...new Set(NATIONAL_TOPICS.map(t => (t.isoDate || "").slice(0, 4)).filter(Boolean))].sort();
    const yrSpan = natYears.length > 1 ? `${natYears[0]}–${natYears[natYears.length - 1]}` : (natYears[0] || "2026");
    const snCount = getStaticNationalTopics().length;
    const saCount = getStaticAssamTopics().length;

    if (natBtn) {
      natBtn.textContent = compact
        ? `Nation_DNA (${NATIONAL_TOPICS.length.toLocaleString()})`
        : `Nation_DNA (${NATIONAL_TOPICS.length.toLocaleString()} · ${yrSpan})`;
    }
    if (assamBtn) {
      assamBtn.textContent = compact
        ? `Assam_DNA (${ASSAM_TOPICS.length.toLocaleString()})`
        : `Assam_DNA (${ASSAM_TOPICS.length.toLocaleString()} · Wk 1–${maxWk})`;
    }
    if (staticNatBtn) {
      staticNatBtn.textContent = compact
        ? `National Static (${snCount})`
        : `National Static (${snCount} Ch.)`;
    }
    if (staticAssamBtn) {
      staticAssamBtn.textContent = compact
        ? `Assam Static (${saCount})`
        : `Assam Static (${saCount} Ch. · GS V)`;
    }
  }

  function matchesActiveRange(t) {
    if (isStaticMode()) {
      if (curStaticFilter === "all") return true;
      if (curStaticFilter === "high") return (t.newsCount || 0) >= 2;
      return t.staticType === curStaticFilter;
    }
    if (curMode === "national") {
      if (curNatRange === "all") return true;
      const r = NAT_RANGES.find(x => x.key === curNatRange);
      if (!r) return true;
      const iso = t.isoDate || "2026-12-01";
      return iso >= r.min && iso <= r.max;
    }
    if (curAssamRange === "all") return true;
    const r = ASSAM_RANGES.find(x => x.key === curAssamRange);
    if (!r) return true;
    const wk = parseDateOrder(t.date, t);
    return wk >= r.min && wk <= r.max;
  }

  function getSearchQuery() {
    const el = document.getElementById("searchInput");
    return el ? el.value.trim().toLowerCase() : "";
  }

  function topicMatchesQuery(t, q) {
    if (!q) return true;
    buildSearchIndex();
    return (t._searchBlob || "").includes(q);
  }

  function getFilteredTopics() {
    const q = getSearchQuery();
    return getTopicPool().filter(t => {
      if (t.subj !== curSubj) return false;
      if (!q) return matchesActiveRange(t);
      return topicMatchesQuery(t, q);
    });
  }

  function getOrderedTopics(topics) {
    if (isStaticMode()) {
      return [...topics].sort((a, b) => {
        if (sidebarSortAsc) {
          return a.title.localeCompare(b.title);
        }
        const diff = (b.newsCount || 0) - (a.newsCount || 0);
        if (diff !== 0) return diff;
        return a.title.localeCompare(b.title);
      });
    }
    return [...topics].sort((a, b) => {
      const diff = parseDateOrder(a.date, a) - parseDateOrder(b.date, b);
      if (diff !== 0) return sidebarSortAsc ? diff : -diff;
      return a.title.localeCompare(b.title);
    });
  }

  function getQuestionTypeLabel(q) {
    const str = String(q || "");
    if (/\b(\d+\s*marks|\d+\s*words|mains\s+practice|mains\s+question)\b/i.test(str)) {
      return "Mains Question";
    }
    if (/\b(prelims|consider the following|which of the (?:above|statements)|select the correct|only\s+1|only\s+2|a\.\s+1\s|b\.\s+2\s)\b/i.test(str)) {
      return "Practice MCQ";
    }
    if (/\b(discuss|critically\s+(?:examine|analyze|evaluate)|comment|elucidate|identify challenges)\b/i.test(str)) {
      return "Mains Question";
    }
    return "Practice Question";
  }

  /**
   * Splits sections into:
   * - summarySections: shown inside the initial "What's in News & Key Highlights" box
   * - deepSections: deeper background/provisions opened individually on click
   */
  function splitTopicSections(topic) {
    if (isStaticMode() && topic.sections && topic.sections.length) {
      return {
        summarySections: [{ sec: topic.sections[0], idx: 0 }],
        deepSections: topic.sections.slice(1).map((sec, i) => ({ sec, idx: i + 1 }))
      };
    }
    const newsRegex = /(what(?:'s|’s|\s+is)\s+(?:the\s+)?news|current\s+news|current\s+context|why\s+in\s+news)/i;
    const highlightRegex = /(key\s+highlights|highlights|infographic)/i;

    const newsSecs = [];
    const highlightSecs = [];
    const deepSecs = [];

    (topic.sections || []).forEach((sec, idx) => {
      const item = { sec, idx };
      if (newsRegex.test(sec.heading)) newsSecs.push(item);
      else if (highlightRegex.test(sec.heading)) highlightSecs.push(item);
      else deepSecs.push(item);
    });

    let summarySections = [...newsSecs, ...highlightSecs];
    if (!summarySections.length && topic.sections && topic.sections.length) {
      summarySections = [{ sec: topic.sections[0], idx: 0 }];
      deepSecs.shift();
    }

    return { summarySections, deepSections: deepSecs };
  }

  function getTopicRevisedProgress(topic) {
    const { deepSections } = splitTopicSections(topic);
    const total = deepSections.length + 1; // summary + deep sections
    let done = revisedSections.has(`${topic.id}__summary`) ? 1 : 0;
    for (const d of deepSections) {
      if (revisedSections.has(`${topic.id}__sec_${d.idx}`)) done++;
    }
    return { done, total };
  }

  function openMobileDrawer(open) {
    const sb = document.getElementById("topicSidebar");
    const bd = document.getElementById("drawerBackdrop");
    sb.classList.toggle("mobile-open", open);
    bd.classList.toggle("hidden", !open);
    document.body.style.overflow = open ? "hidden" : "";
  }

  let toastTimer = null;
  function showToast(msg) {
    const el = document.getElementById("toastNotice");
    if (!el) return;
    el.textContent = msg;
    el.classList.remove("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.add("hidden"), 2600);
  }

  function buildGeminiPrompt(topic, subHeading = "") {
    const scope = (curMode === "assam" || curMode === "static_assam") ? "APSC / Assam & UPSC" : "UPSC / State PCS";
    const subPart = subHeading ? ` — Focus specifically on: "${subHeading}".` : "";
    return `Explain "${topic.title}" (${topic.date}) for ${scope} exam preparation.${subPart} Give clear current context, key constitutional/conceptual points, and likely Prelims/Mains angles.`;
  }

  function buildMetaGeminiUrl(title, summary) {
    const scope = (curMode === "assam" || curMode === "static_assam") ? "APSC / Assam & UPSC" : "UPSC / State PCS";
    const query = `Explain "${title}" (${summary}) for ${scope} exam preparation with core concepts, constitutional/static basics, and key takeaways.`;
    return `https://www.google.com/search?udm=50&q=${encodeURIComponent(query)}`;
  }

  function buildGeminiSearchUrl(topic, subHeading = "") {
    const query = buildGeminiPrompt(topic, subHeading);
    return `https://www.google.com/search?udm=50&q=${encodeURIComponent(query)}`;
  }

  async function openGeminiAppWithPrompt(topic, subHeading = "") {
    const prompt = buildGeminiPrompt(topic, subHeading);
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(prompt);
        showToast("Study prompt copied — paste it into Gemini!");
      } else {
        showToast("Opening Gemini...");
      }
    } catch {
      showToast("Opening Gemini...");
    }
    window.open("https://gemini.google.com/app", "_blank", "noopener");
  }

  function getHierarchyExplanations() {
    if (isStaticMode() && typeof STATIC_EXPLANATIONS !== "undefined") {
      return STATIC_EXPLANATIONS;
    }
    return typeof HIERARCHY_EXPLANATIONS !== "undefined"
      ? HIERARCHY_EXPLANATIONS
      : { subjects: {}, pillars: {}, clusters: {} };
  }

  function setRangeFilter(kind, rangeKey) {
    if (kind === "national") curNatRange = rangeKey;
    else if (kind === "assam") curAssamRange = rangeKey;
    else if (kind === "static" || isStaticMode(kind)) curStaticFilter = rangeKey;
    // Clear search if user taps a range chip explicitly
    const searchEl = document.getElementById("searchInput");
    if (searchEl && searchEl.value.trim()) {
      searchEl.value = "";
      updateSearchUiState();
      renderSubtabs();
    }
    activeTopicId = null;
    expandedTopics.clear();
    openDeepNodes.clear();
    expandedMetaNodes.clear();
    renderMobileRangeBar();
    renderView({ fitOnRender: true });
  }

  function renderMobileRangeBar() {
    const bar = document.getElementById("mobileRangeBar");
    const strip = document.getElementById("quickFilterStrip");
    const scopePill = document.getElementById("searchScopePill");
    const hasQ = Boolean(getSearchQuery());

    if (strip) strip.classList.toggle("has-search-notice", hasQ);
    if (scopePill) scopePill.classList.toggle("hidden", !hasQ);
    if (!bar) return;

    const list = isStaticMode()
      ? STATIC_FILTERS
      : curMode === "assam" ? ASSAM_RANGES : NAT_RANGES;
    const activeKey = isStaticMode()
      ? curStaticFilter
      : curMode === "assam" ? curAssamRange : curNatRange;
    const kind = isStaticMode() ? "static" : curMode;

    bar.classList.toggle("is-search-overridden", hasQ);
    bar.innerHTML = list
      .map(r => `<button class="wk-chip ${activeKey === r.key ? "active" : ""}" data-rangekind="${kind}" data-range="${r.key}">${r.label}</button>`)
      .join("");

    bar.querySelectorAll("[data-range]").forEach(btn => {
      btn.addEventListener("click", () => setRangeFilter(btn.dataset.rangekind, btn.dataset.range));
    });
  }

  function updateSearchUiState() {
    const q = getSearchQuery();
    const clearBtn = document.getElementById("searchClearBtn");
    if (clearBtn) clearBtn.classList.toggle("hidden", !q);
    renderMobileRangeBar();
  }

  function renderSubtabs() {
    const bar = document.getElementById("subtabBar");
    const defs = getSubjectDefs();
    const q = getSearchQuery();
    const pool = getTopicPool();
    const html = defs
      .map(d => {
        const countBadge = q
          ? ` (${pool.filter(t => t.subj === d.key && topicMatchesQuery(t, q)).length})`
          : "";
        return `<button class="subtab-btn ${curSubj === d.key ? "active" : ""}" data-subj="${escapeHtml(d.key)}" role="tab" aria-selected="${curSubj === d.key}">${escapeHtml(d.label)}${countBadge}</button>`;
      })
      .join("");
    bar.innerHTML = html;
    bar.querySelectorAll(".subtab-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        curSubj = btn.dataset.subj;
        activeTopicId = null;
        expandedTopics.clear();
        openDeepNodes.clear();
        expandedMetaNodes.clear();
        collapsedTreePillars.clear();
        collapsedTreeClusters.clear();
        renderSubtabs();
        renderView({ fitOnRender: true });
      });
    });
  }

  function renderSidebar(topics) {
    const sb = document.getElementById("topicSidebar");
    const def = getSubjectDefs().find(x => x.key === curSubj) || { label: curSubj };
    const ordered = getOrderedTopics(topics);
    const hasQ = Boolean(getSearchQuery());
    const isStatic = isStaticMode();

    const groups = new Map();
    for (const t of ordered) {
      const key = sidebarGroupMode === "day"
        ? (isStatic ? getStaticTypeLabel(t.staticType) : t.date)
        : t.pillar;
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(t);
    }

    const filterChipsHtml = isStatic
      ? `<div class="week-range-bar ${hasQ ? "is-search-overridden" : ""}" role="group" aria-label="Static concept filter">
           ${STATIC_FILTERS.map(r => `<button class="wk-chip ${curStaticFilter === r.key ? "active" : ""}" data-rangekind="static" data-range="${r.key}">${r.label}</button>`).join("")}
         </div>`
      : curMode === "assam"
        ? `<div class="week-range-bar ${hasQ ? "is-search-overridden" : ""}" role="group" aria-label="Assam week filter">
             ${ASSAM_RANGES.map(r => `<button class="wk-chip ${curAssamRange === r.key ? "active" : ""}" data-rangekind="assam" data-range="${r.key}">${r.label}</button>`).join("")}
           </div>`
        : `<div class="week-range-bar ${hasQ ? "is-search-overridden" : ""}" role="group" aria-label="National month filter">
             ${NAT_RANGES.map(r => `<button class="wk-chip ${curNatRange === r.key ? "active" : ""}" data-rangekind="national" data-range="${r.key}">${r.label}</button>`).join("")}
           </div>`;

    let html = `
      <div class="sidebar-title">
        <span>${escapeHtml(def.label)} (${topics.length})</span>
        <button class="btn sidebar-close-btn" id="sidebarCloseBtn" aria-label="Close topic drawer">✕</button>
      </div>
      <div class="sidebar-controls">
        <div class="seg-group">
          <button class="seg-btn ${sidebarGroupMode === "day" ? "active" : ""}" id="grpDayBtn">${isStatic ? "By Type" : "Day-wise"}</button>
          <button class="seg-btn ${sidebarGroupMode === "pillar" ? "active" : ""}" id="grpPillarBtn">By Pillar</button>
        </div>
        <button class="btn" id="sortOrderBtn" title="Toggle sort order">${isStatic ? (sidebarSortAsc ? "A–Z" : "🔥 News") : (sidebarSortAsc ? "↑ Oldest" : "↓ Latest")}</button>
      </div>
      ${filterChipsHtml}
    `;

    if (!ordered.length) {
      html += `<p style="font-size:0.82rem;color:var(--text-muted);padding:0.4rem;">No matching topics.</p>`;
    } else {
      for (const [groupLabel, items] of groups.entries()) {
        html += `<div class="day-group"><div class="day-label"><span>${escapeHtml(groupLabel)}</span><span>${items.length}</span></div>`;
        for (const t of items) {
          const isExp = expandedTopics.has(t.id);
          const isAct = activeTopicId === t.id;
          const { deepSections } = splitTopicSections(t);
          const extraCount = deepSections.length + (t.question ? 1 : 0);
          const prog = getTopicRevisedProgress(t);
          const statusLabel = isExp
            ? "Open"
            : prog.done > 0
              ? `✓ ${prog.done}/${prog.total}`
              : extraCount > 0
                ? `${isStatic ? "Theory" : "News"} + ${extraCount}`
                : isStatic ? "Theory" : "News";

          html += `
            <button class="side-topic ${isAct ? "active" : ""} ${isExp ? "is-expanded" : ""}" data-tid="${escapeHtml(t.id)}">
              <div class="st-row">
                <span class="st-title">${escapeHtml(t.title)}</span>
                <span class="st-pill">${escapeHtml(statusLabel)}</span>
              </div>
              <div class="st-meta">
                <span>${escapeHtml(shortDateLabel(t.date))} · ${escapeHtml(t.cluster || t.pillar)}</span>
              </div>
            </button>
          `;
        }
        html += `</div>`;
      }
    }

    sb.innerHTML = html;

    sb.querySelector("#sidebarCloseBtn").addEventListener("click", () => openMobileDrawer(false));
    sb.querySelector("#grpDayBtn").addEventListener("click", () => {
      sidebarGroupMode = "day";
      renderSidebar(topics);
    });
    sb.querySelector("#grpPillarBtn").addEventListener("click", () => {
      sidebarGroupMode = "pillar";
      renderSidebar(topics);
    });
    sb.querySelector("#sortOrderBtn").addEventListener("click", () => {
      sidebarSortAsc = !sidebarSortAsc;
      renderView({ fitOnRender: false });
    });
    sb.querySelectorAll("[data-range]").forEach(btn => {
      btn.addEventListener("click", () => setRangeFilter(btn.dataset.rangekind, btn.dataset.range));
    });
    sb.querySelectorAll(".side-topic").forEach(btn => {
      btn.addEventListener("click", () => {
        openMobileDrawer(false);
        handleSidebarTopicClick(btn.dataset.tid);
      });
    });
  }

  function ensureTopicOpenInActiveView(topicId) {
    const topics = getFilteredTopics();
    const target = topics.find(t => t.id === topicId);
    if (!target) return;

    if (singleFocusMode) {
      expandedTopics.clear();
      openDeepNodes.clear();
    }
    expandedTopics.add(topicId);
    activeTopicId = topicId;

    if (curView === "tree") {
      // Ensure parent pillar & cluster are uncollapsed
      collapsedTreePillars.delete(`${curSubj}:${target.pillar}`);
      collapsedTreeClusters.delete(`${curSubj}:${target.pillar}:${target.cluster || target.pillar}`);
      renderSidebar(topics);
      renderTreeFlow(topics);
      requestAnimationFrame(() => {
        const el = document.getElementById("tree-topic-" + topicId);
        if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    } else if (curView === "flow") {
      renderSidebar(topics);
      renderFlowchart(topics, { preserveCamera: true });
      focusTopicSubtree(topicId);
    } else {
      renderSidebar(topics);
      renderLinearNotes(topics);
      const card = document.getElementById("topic-" + topicId);
      if (card) card.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function handleSidebarTopicClick(topicId) {
    if (curView === "notes") {
      activeTopicId = topicId;
      const topics = getFilteredTopics();
      renderSidebar(topics);
      renderLinearNotes(topics);
      const card = document.getElementById("topic-" + topicId);
      if (card) card.scrollIntoView({ behavior: "smooth", block: "start" });
      return;
    }

    if (curView === "tree") {
      ensureTopicOpenInActiveView(topicId);
      return;
    }

    const alreadyOpen = expandedTopics.has(topicId);
    if (alreadyOpen) {
      closeTopic(topicId);
      return;
    }
    ensureTopicOpenInActiveView(topicId);
  }

  function closeTopic(topicId) {
    expandedTopics.delete(topicId);
    for (const bid of [...openDeepNodes]) {
      if (bid.startsWith(topicId + "__")) openDeepNodes.delete(bid);
    }
    if (activeTopicId === topicId) {
      activeTopicId = null;
    }
    const topics = getFilteredTopics();
    renderSidebar(topics);
    if (curView === "tree") {
      const container = document.getElementById("treeContainer");
      if (container) renderTreeWithAnchor(container, "data-tree-topic", topicId);
      else renderTreeFlow(topics);
    } else if (curView === "flow") {
      renderFlowchart(topics, { preserveCamera: true });
      if (!expandedTopics.size) {
        fitAll({ animate: true });
      }
    }
  }

  function toggleTopicInChart(topicId) {
    if (expandedTopics.has(topicId)) {
      closeTopic(topicId);
    } else {
      ensureTopicOpenInActiveView(topicId);
    }
  }

  function toggleDeepBranch(topicId, branchId) {
    const opening = !openDeepNodes.has(branchId);
    if (opening) openDeepNodes.add(branchId);
    else openDeepNodes.delete(branchId);

    const topics = getFilteredTopics();
    if (curView === "tree") {
      renderTreeFlow(topics);
      if (opening) {
        requestAnimationFrame(() => {
          const el = document.getElementById("tree-deep-" + branchId);
          if (el) el.scrollIntoView({ behavior: "smooth", block: "nearest" });
        });
      }
      return;
    }

    renderFlowchart(topics, { preserveCamera: true });
    if (opening) focusTopicSubtree(topicId, branchId);
    else focusTopicSubtree(topicId);
  }

  function updateToolbarButtons() {
    const accBtn = document.getElementById("toggleAccordionBtn");
    if (accBtn) {
      accBtn.textContent = `One at a Time: ${singleFocusMode ? "On" : "Off"}`;
      accBtn.classList.toggle("active-toggle", singleFocusMode);
    }
  }

  function updateStatusPill(topics) {
    const pill = document.getElementById("flowStatusPill");
    if (!pill) return;
    const isStatic = isStaticMode();
    if (activeTopicId) {
      const t = topics.find(x => x.id === activeTopicId);
      if (t) {
        const openCount = [...openDeepNodes].filter(id => id.startsWith(t.id + "__")).length;
        const boxLabel = isStatic ? "Static Core open" : "News & Highlights open";
        const stateText = expandedTopics.has(t.id)
          ? `${boxLabel}${openCount ? ` · ${openCount} explanation box${openCount === 1 ? "" : "es"} open` : ""} — click header to close`
          : `Click box to open ${isStatic ? "Static Core" : "News & Highlights"}`;
        pill.textContent = `${shortDateLabel(t.date)} · ${t.title} — ${stateText}`;
        return;
      }
    }
    pill.textContent = isStatic
      ? `${topics.length} static concepts — click any box to open Static Core Foundation, click again to close`
      : `${topics.length} day topics — click any box to open News & Highlights, click again to close`;
  }

  function buildSummaryBoxHtml(t) {
    const { summarySections, deepSections } = splitTopicSections(t);
    const totalBullets = summarySections.reduce((a, s) => a + s.sec.bullets.length, 0);
    const showAllLong = expandedLongSummaries.has(t.id);
    const MAX_PREVIEW_BULLETS = 7;

    let remainingBudget = showAllLong ? Infinity : MAX_PREVIEW_BULLETS;
    const blocksHtml = summarySections.map(({ sec }) => {
      if (remainingBudget <= 0) return "";
      const slice = sec.bullets.slice(0, remainingBudget);
      remainingBudget -= slice.length;
      return `
        <div class="summary-sec-block">
          <div class="summary-sec-title">${escapeHtml(sec.heading)}</div>
          <ul class="sub-bullets">
            ${slice.map(b => `<li>${formatBulletHtml(b)}</li>`).join("")}
          </ul>
        </div>
      `;
    }).join("");

    const needsMoreToggle = totalBullets > MAX_PREVIEW_BULLETS;
    const moreToggleHtml = needsMoreToggle
      ? `<button class="mini-chip-btn" data-toggle-long="${escapeHtml(t.id)}" style="margin-top:0.25rem;">${showAllLong ? "Show fewer points ▴" : `Show all ${totalBullets} points ▾`}</button>`
      : "";

    const isStatic = isStaticMode();
    const sumRevId = `${t.id}__summary`;
    const isSumRevised = revisedSections.has(sumRevId);
    const qLabel = getQuestionTypeLabel(t.question);

    const deepBranchesHtml = (deepSections.length || t.question) ? `
      <div class="branch-launcher">
        <div class="branch-launcher-head">
          <span>${isStatic ? "Chapter Sections (tap to study in detail)" : "Sub-topics (tap to expand)"}</span>
          ${deepSections.length > 1 ? `<button class="mini-chip-btn" data-open-all-deep="${escapeHtml(t.id)}">${isStatic ? "Read All Sections" : "Toggle All"}</button>` : ""}
        </div>
        <div class="branch-btn-list">
          ${deepSections.map(({ sec, idx }) => {
            const bid = `${t.id}__sec_${idx}`;
            const isOpen = openDeepNodes.has(bid);
            const isRev = revisedSections.has(bid);
            const label = sec.heading.length > 36 ? sec.heading.slice(0, 35) + "…" : sec.heading;
            return `<button class="branch-btn ${isOpen ? "is-open" : ""}" data-open-branch="${escapeHtml(bid)}" data-topic-id="${escapeHtml(t.id)}">${isOpen ? "▾" : "+"} ${escapeHtml(label)} (${sec.bullets.length})${isRev ? " ✓" : ""}</button>`;
          }).join("")}
          ${t.question ? (() => {
            const bid = `${t.id}__mcq`;
            const isOpen = openDeepNodes.has(bid);
            return `<button class="branch-btn branch-mcq ${isOpen ? "is-open" : ""}" data-open-branch="${escapeHtml(bid)}" data-topic-id="${escapeHtml(t.id)}">${isOpen ? "▾" : "+"} ${escapeHtml(qLabel)}</button>`;
          })() : ""}
        </div>
      </div>
    ` : "";

    const ncertHtml = isStatic && t.ncert
      ? `<div class="static-ncert-bar"><strong>📖 Reference:</strong> ${escapeHtml(t.ncert)}</div>`
      : "";

    let crossLinksHtml = "";
    if (isStatic && Array.isArray(t.caLinks) && t.caLinks.length) {
      const shown = t.caLinks.slice(0, 6);
      const extra = t.caLinks.length - shown.length;
      crossLinksHtml = `
        <div class="cross-link-bar">
          <div class="cross-link-head">📰 Triggered in Current Affairs (${t.caLinks.length}${extra > 0 ? `, showing latest ${shown.length}` : ""})</div>
          <div class="cross-link-list">
            ${shown.map(lk => {
              const shortT = lk.title.length > 36 ? lk.title.slice(0, 35) + "…" : lk.title;
              return `<button class="cross-link-chip to-ca" data-jump-mode="${escapeHtml(lk.mode)}" data-jump-subj="${escapeHtml(lk.subj)}" data-jump-id="${escapeHtml(lk.id)}">${escapeHtml(shortDateLabel(lk.date))} · ${escapeHtml(shortT)} →</button>`;
            }).join("")}
          </div>
        </div>
      `;
    } else if (!isStatic) {
      const staticLinks = getCaToStaticLinks(t.id);
      if (staticLinks.length) {
        crossLinksHtml = `
          <div class="cross-link-bar">
            <div class="cross-link-head">📘 Linked Static Concepts (tap to study static base)</div>
            <div class="cross-link-list">
              ${staticLinks.map(lk => {
                const shortT = lk.title.length > 42 ? lk.title.slice(0, 41) + "…" : lk.title;
                return `<button class="cross-link-chip" data-jump-mode="${escapeHtml(lk.mode || "static_national")}" data-jump-subj="${escapeHtml(lk.subj)}" data-jump-id="${escapeHtml(lk.id)}">📘 ${escapeHtml(shortT)} →</button>`;
              }).join("")}
            </div>
          </div>
        `;
      }
    }

    const mediaStripHtml = buildMediaStripHtml(t);

    return `
      <div class="summary-kicker-row" data-close-summary="${escapeHtml(t.id)}" title="Click header to close this box">
        <span class="summary-kicker">${isStatic ? "📖 Textbook Theory &amp; Intuition" : "What's in News &amp; Key Highlights"}</span>
        <span class="summary-head-right">
          <button class="mini-chip-btn ${isSumRevised ? "checked" : ""}" data-action="revise" data-sec="${escapeHtml(sumRevId)}">${isSumRevised ? "✓ Revised" : "Mark ✓"}</button>
          <span class="mini-chip-btn">✕</span>
        </span>
      </div>
      ${ncertHtml}
      ${mediaStripHtml}
      ${blocksHtml}
      ${moreToggleHtml}
      ${deepBranchesHtml}
      <div class="summary-gemini-bar">
        <a class="gemini-btn" href="${escapeHtml(buildGeminiSearchUrl(t))}" target="_blank" rel="noopener">✨ Search in Gemini</a>
        <button class="gemini-btn gemini-btn-ghost" data-gemini-app="${escapeHtml(t.id)}">Copy &amp; Open Gemini ↗</button>
      </div>
      ${crossLinksHtml}
    `;
  }

  function buildDeepBranchHtml(t, item) {
    if (item.kind === "mcq") {
      const qLabel = getQuestionTypeLabel(t.question);
      return `
        <div class="sub-head" data-close-branch="${escapeHtml(item.id)}" data-topic-id="${escapeHtml(t.id)}" title="Click header to close">
          <span class="sub-head-title">${escapeHtml(qLabel)}</span>
          <div class="sub-head-actions">
            <a class="gemini-btn" href="${escapeHtml(buildGeminiSearchUrl(t, "Solve and explain the practice question on " + t.title))}" target="_blank" rel="noopener">✨ Gemini</a>
            <span class="mini-chip-btn">✕</span>
          </div>
        </div>
        <pre class="sub-mcq-pre">${escapeHtml(t.question)}</pre>
      `;
    }

    const secId = item.id;
    const isRevised = revisedSections.has(secId);
    return `
      <div class="sub-head" data-close-branch="${escapeHtml(secId)}" data-topic-id="${escapeHtml(t.id)}" title="Click header to close">
        <span class="sub-head-title">${escapeHtml(item.sec.heading)}</span>
        <div class="sub-head-actions">
          <a class="gemini-btn" href="${escapeHtml(buildGeminiSearchUrl(t, item.sec.heading))}" target="_blank" rel="noopener" title="Search this sub-topic in Gemini">✨ Gemini</a>
          <button class="mini-chip-btn ${isRevised ? "checked" : ""}" data-action="revise" data-sec="${escapeHtml(secId)}">${isRevised ? "✓ Revised" : "Mark ✓"}</button>
          <span class="mini-chip-btn">✕</span>
        </div>
      </div>
      <ul class="sub-bullets">
        ${item.sec.bullets.map(b => `<li>${formatBulletHtml(b)}</li>`).join("")}
      </ul>
    `;
  }

  function renderMetaBoxInner(kicker, title, info, metaKey) {
    const isOpen = expandedMetaNodes.has(metaKey);
    const summary = (info && info.summary) ? info.summary : "";
    const points = (info && Array.isArray(info.points)) ? info.points : [];
    const hasDetails = points.length > 0;
    return `
      <div class="meta-head-row">
        <span class="fn-kicker">${escapeHtml(kicker)}</span>
        ${hasDetails ? `<span class="meta-toggle-hint">${isOpen ? "Hide ▾" : "Explain +"}</span>` : ""}
      </div>
      <div class="fn-title">${escapeHtml(title)}</div>
      ${summary ? `<div class="meta-summary">${escapeHtml(summary)}</div>` : ""}
      ${isOpen && hasDetails ? `
        <div class="meta-detail">
          <ul>${points.map(pt => `<li>${escapeHtml(pt)}</li>`).join("")}</ul>
          <a class="gemini-btn" href="${escapeHtml(buildMetaGeminiUrl(title, summary))}" target="_blank" rel="noopener">✨ Search in Gemini</a>
        </div>
      ` : ""}
    `;
  }

  /* ============================================================
     MOBILE-NATIVE VERTICAL CONNECTED FLOWCHART (TREE FLOW VIEW)
     ============================================================ */
  function buildTreeTopicHtml(t, orderedList) {
    const isOpen = expandedTopics.has(t.id);
    const { deepSections } = splitTopicSections(t);
    const extraCount = deepSections.length + (t.question ? 1 : 0);
    const prog = getTopicRevisedProgress(t);
    const idxInList = orderedList.findIndex(x => x.id === t.id);
    const prevTopic = idxInList > 0 ? orderedList[idxInList - 1] : null;
    const nextTopic = idxInList >= 0 && idxInList < orderedList.length - 1 ? orderedList[idxInList + 1] : null;

    let expandedHtml = "";
    if (isOpen) {
      const deepCards = [];
      for (const { sec, idx } of deepSections) {
        const bid = `${t.id}__sec_${idx}`;
        if (!openDeepNodes.has(bid)) continue;
        deepCards.push(`
          <div class="tree-deep-card ${revisedSections.has(bid) ? "is-revised" : ""}" id="tree-deep-${escapeHtml(bid)}">
            ${buildDeepBranchHtml(t, { kind: "sec", id: bid, sec })}
          </div>
        `);
      }
      if (t.question && openDeepNodes.has(`${t.id}__mcq`)) {
        const bid = `${t.id}__mcq`;
        deepCards.push(`
          <div class="tree-deep-card is-mcq" id="tree-deep-${escapeHtml(bid)}">
            ${buildDeepBranchHtml(t, { kind: "mcq", id: bid })}
          </div>
        `);
      }

      expandedHtml = `
        <div class="tree-summary-branch">
          <div class="tree-summary-card">
            ${buildSummaryBoxHtml(t)}
            ${deepCards.length ? `<div class="tree-deep-stack">${deepCards.join("")}</div>` : ""}
            <div class="tree-topic-nav">
              <button class="tree-nav-btn" ${prevTopic ? `data-tree-jump="${escapeHtml(prevTopic.id)}"` : "disabled"}>← Prev Topic</button>
              <button class="tree-nav-btn" ${nextTopic ? `data-tree-jump="${escapeHtml(nextTopic.id)}"` : "disabled"}>Next Topic →</button>
            </div>
          </div>
        </div>
      `;
    }

    return `
      <div class="tree-topic-wrap" id="tree-topic-${escapeHtml(t.id)}">
        <button class="tree-topic-card ${isOpen ? "is-open" : ""}" data-tree-topic="${escapeHtml(t.id)}" aria-expanded="${isOpen}">
          <div class="tree-topic-badges">
            <span class="tree-topic-badge-left">
              <span class="badge b-date">${escapeHtml(shortDateLabel(t.date))}</span>
              ${t.syllabus ? `<span class="badge b-src">${escapeHtml(t.syllabus)}</span>` : ""}
              ${prog.done > 0 ? `<span class="badge b-rev">✓ ${prog.done}/${prog.total}</span>` : ""}
            </span>
            <span class="subflow-pill-hint">${isOpen ? "Close ▴" : extraCount > 0 ? `${isStaticMode() ? "Theory" : "News"} + ${extraCount} ▾` : "Read ▾"}</span>
          </div>
          <div class="tree-topic-title">${escapeHtml(t.title)}</div>
          ${t.source || treeGroupMode === "day" ? `
            <div class="tree-topic-meta">
              <span>${escapeHtml(treeGroupMode === "day" ? (t.cluster || t.pillar) : (t.source || ""))}</span>
              ${treeGroupMode === "day" && t.source ? `<span>${escapeHtml(t.source)}</span>` : ""}
            </div>
          ` : ""}
        </button>
        ${expandedHtml}
      </div>
    `;
  }

  function renderTreeFlow(topics) {
    const def = getSubjectDefs().find(x => x.key === curSubj) || { label: curSubj };
    const hexp = getHierarchyExplanations();
    const subjInfo = (hexp.subjects || {})[curSubj] || { summary: "", points: [] };
    const isStatic = isStaticMode();

    document.getElementById("treeTitle").textContent = `${def.label}`;
    document.getElementById("treeStatsBadge").textContent = `${topics.length} ${isStatic ? "concepts" : "topics"}`;
    document.getElementById("treeSummary").textContent = subjInfo.summary || "";

    const detailEl = document.getElementById("treeSubjectDetail");
    const overviewBtn = document.getElementById("treeMetaToggleBtn");
    const hasOverviewPoints = Array.isArray(subjInfo.points) && subjInfo.points.length > 0;
    overviewBtn.classList.toggle("hidden", !hasOverviewPoints);
    overviewBtn.textContent = treeOverviewOpen ? "Overview ▴" : "Overview ▾";
    detailEl.classList.toggle("hidden", !treeOverviewOpen || !hasOverviewPoints);
    if (treeOverviewOpen && hasOverviewPoints) {
      detailEl.innerHTML = `
        <div class="meta-detail" style="margin-top:0;padding-top:0;border-top:none;">
          <ul>${subjInfo.points.map(pt => `<li>${escapeHtml(pt)}</li>`).join("")}</ul>
          <a class="gemini-btn" href="${escapeHtml(buildMetaGeminiUrl(def.label, subjInfo.summary || ""))}" target="_blank" rel="noopener">✨ Search Subject Overview in Gemini</a>
        </div>
      `;
    }

    document.getElementById("treeByPillarBtn").classList.toggle("active", treeGroupMode === "pillar");
    const treeDayBtn = document.getElementById("treeByDayBtn");
    treeDayBtn.classList.toggle("active", treeGroupMode === "day");
    treeDayBtn.textContent = isStatic ? "By Type" : "Day-wise";
    document.getElementById("treeSortBtn").textContent = isStatic
      ? (sidebarSortAsc ? "A–Z" : "🔥 High-Yield")
      : (sidebarSortAsc ? "↑ Oldest" : "↓ Latest");

    const container = document.getElementById("treeContainer");
    if (!topics.length) {
      const q = getSearchQuery();
      container.innerHTML = `
        <div class="tree-pillar" style="padding:1rem;">
          <div class="tree-pillar-title">${q ? "No topics match your search" : "No items in this filter"}</div>
          <p class="tree-pillar-summary">${q ? "Clear your search to browse all items." : "Tap another filter chip above or select All."}</p>
        </div>
      `;
      return;
    }

    const ordered = getOrderedTopics(topics);
    let html = "";

    if (treeGroupMode === "day") {
      const dayGroups = new Map();
      for (const t of ordered) {
        const grpKey = isStatic ? getStaticTypeLabel(t.staticType) : t.date;
        if (!dayGroups.has(grpKey)) dayGroups.set(grpKey, []);
        dayGroups.get(grpKey).push(t);
      }
      for (const [dateLabel, items] of dayGroups.entries()) {
        html += `
          <section class="tree-day-group">
            <div class="tree-day-header">
              <span>${isStatic ? "📘" : "📅"} ${escapeHtml(dateLabel)}</span>
              <span>${items.length} ${items.length === 1 ? "item" : "items"}</span>
            </div>
            <div class="tree-day-rail">
              ${items.map(t => buildTreeTopicHtml(t, ordered)).join("")}
            </div>
          </section>
        `;
      }
    } else {
      const pillarMap = new Map();
      for (const t of ordered) {
        if (!pillarMap.has(t.pillar)) pillarMap.set(t.pillar, new Map());
        const clusterMap = pillarMap.get(t.pillar);
        const clKey = t.cluster || t.pillar;
        if (!clusterMap.has(clKey)) clusterMap.set(clKey, []);
        clusterMap.get(clKey).push(t);
      }
      const sortedPillars = [...pillarMap.entries()].sort((a, b) => a[0].localeCompare(b[0]));

      // Build flat navigation order matching rendered pillar/cluster order
      const visualOrder = [];
      for (const [, cm] of sortedPillars) {
        for (const [, list] of cm.entries()) {
          visualOrder.push(...list);
        }
      }

      for (const [pillarName, clusterMap] of sortedPillars) {
        const pKey = `${curSubj}:${pillarName}`;
        const pMetaKey = `pil:${curSubj}:${pillarName}`;
        const pCollapsed = collapsedTreePillars.has(pKey);
        const pInfo = (hexp.pillars || {})[pillarName] || { summary: "", points: [] };
        const pCount = [...clusterMap.values()].reduce((a, arr) => a + arr.length, 0);
        const pMetaOpen = expandedMetaNodes.has(pMetaKey);

        let clustersHtml = "";
        for (const [clusterName, cTopics] of clusterMap.entries()) {
          const cKey = `${curSubj}:${pillarName}:${clusterName}`;
          const cCollapsed = collapsedTreeClusters.has(cKey);
          const cInfo = (hexp.clusters || {})[clusterName] || { summary: "", points: [] };

          clustersHtml += `
            <div class="tree-cluster ${cCollapsed ? "is-collapsed" : ""}">
              <button class="tree-cluster-head" data-tree-cluster="${escapeHtml(cKey)}" aria-expanded="${!cCollapsed}">
                <div style="min-width:0;">
                  <div class="tree-cluster-kicker">Related Group · ${cTopics.length}</div>
                  <div class="tree-cluster-title">${escapeHtml(clusterName)}</div>
                  ${cInfo.summary ? `<div class="tree-cluster-summary">${escapeHtml(cInfo.summary)}</div>` : ""}
                </div>
                <span class="tree-chevron" style="transform:${cCollapsed ? "rotate(-90deg)" : "none"};">▾</span>
              </button>
              <div class="tree-cluster-topics">
                ${cTopics.map(t => buildTreeTopicHtml(t, visualOrder)).join("")}
              </div>
            </div>
          `;
        }

        html += `
          <section class="tree-pillar ${pCollapsed ? "is-collapsed" : ""}">
            <button class="tree-pillar-head" data-tree-pillar="${escapeHtml(pKey)}" aria-expanded="${!pCollapsed}">
              <div style="min-width:0;">
                <span class="tree-kicker">Thematic Pillar</span>
                <div class="tree-pillar-title">${escapeHtml(pillarName)}</div>
                ${pInfo.summary ? `<div class="tree-pillar-summary">${escapeHtml(pInfo.summary)}</div>` : ""}
              </div>
              <div class="tree-head-right">
                <span class="badge b-pillar">${pCount}</span>
                <span class="tree-chevron">▾</span>
              </div>
            </button>
            <div class="tree-pillar-body">
              ${pInfo.points && pInfo.points.length ? `
                <div class="tree-meta-expand-row">
                  <button class="mini-chip-btn" data-tree-meta="${escapeHtml(pMetaKey)}">${pMetaOpen ? "Hide Concept Notes ▴" : "💡 Pillar Concept Notes ▾"}</button>
                  <a class="gemini-btn" href="${escapeHtml(buildMetaGeminiUrl(pillarName, pInfo.summary || ""))}" target="_blank" rel="noopener">✨ Gemini</a>
                </div>
                ${pMetaOpen ? `
                  <div class="tree-meta-points">
                    <div class="meta-detail" style="margin-top:0;padding-top:0;border-top:none;">
                      <ul style="margin-bottom:0;">${pInfo.points.map(pt => `<li>${escapeHtml(pt)}</li>`).join("")}</ul>
                    </div>
                  </div>
                ` : ""}
              ` : ""}
              <div class="tree-cluster-rail">
                ${clustersHtml}
              </div>
            </div>
          </section>
        `;
      }
    }

    container.innerHTML = html;
    bindTreeEvents(container);
  }

  function renderTreeWithAnchor(container, attrName, attrVal) {
    const prevEl = container.querySelector(`[${attrName}="${CSS.escape(attrVal)}"]`);
    const prevTop = prevEl ? prevEl.getBoundingClientRect().top : null;
    renderTreeFlow(getFilteredTopics());
    if (prevTop !== null) {
      const nextEl = container.querySelector(`[${attrName}="${CSS.escape(attrVal)}"]`);
      if (nextEl) {
        const delta = nextEl.getBoundingClientRect().top - prevTop;
        if (Math.abs(delta) > 1) window.scrollBy(0, delta);
      }
    }
  }

  function bindTreeEvents(container) {
    container.querySelectorAll("[data-tree-pillar]").forEach(btn => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.treePillar;
        if (collapsedTreePillars.has(key)) collapsedTreePillars.delete(key);
        else collapsedTreePillars.add(key);
        renderTreeWithAnchor(container, "data-tree-pillar", key);
      });
    });

    container.querySelectorAll("[data-tree-cluster]").forEach(btn => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.treeCluster;
        if (collapsedTreeClusters.has(key)) collapsedTreeClusters.delete(key);
        else collapsedTreeClusters.add(key);
        renderTreeWithAnchor(container, "data-tree-cluster", key);
      });
    });

    container.querySelectorAll("[data-tree-meta]").forEach(btn => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.treeMeta;
        if (expandedMetaNodes.has(key)) expandedMetaNodes.delete(key);
        else expandedMetaNodes.add(key);
        renderTreeWithAnchor(container, "data-tree-meta", key);
      });
    });

    container.querySelectorAll("[data-tree-topic]").forEach(btn => {
      btn.addEventListener("click", () => {
        const tid = btn.dataset.treeTopic;
        if (expandedTopics.has(tid)) {
          closeTopic(tid);
        } else {
          ensureTopicOpenInActiveView(tid);
        }
      });
    });

    container.querySelectorAll("[data-tree-jump]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        ensureTopicOpenInActiveView(btn.dataset.treeJump);
      });
    });

    bindSharedSummaryAndDeepEvents(container);
  }

  function bindSharedSummaryAndDeepEvents(rootEl) {
    rootEl.querySelectorAll("[data-close-summary]").forEach(head => {
      head.addEventListener("click", e => {
        if (e.target.closest("[data-action='revise']")) return;
        e.stopPropagation();
        closeTopic(head.dataset.closeSummary);
      });
    });

    rootEl.querySelectorAll("[data-toggle-long]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const tid = btn.dataset.toggleLong;
        if (expandedLongSummaries.has(tid)) expandedLongSummaries.delete(tid);
        else expandedLongSummaries.add(tid);
        const topics = getFilteredTopics();
        if (curView === "tree") renderTreeFlow(topics);
        else renderFlowchart(topics, { preserveCamera: true });
      });
    });

    rootEl.querySelectorAll("[data-open-branch]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        toggleDeepBranch(btn.dataset.topicId, btn.dataset.openBranch);
      });
    });

    rootEl.querySelectorAll("[data-close-branch]").forEach(el => {
      el.addEventListener("click", e => {
        if (e.target.closest("a, [data-action='revise']")) return;
        e.stopPropagation();
        toggleDeepBranch(el.dataset.topicId, el.dataset.closeBranch);
      });
    });

    rootEl.querySelectorAll("[data-gemini-app]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const t = getFilteredTopics().find(x => x.id === btn.dataset.geminiApp);
        if (t) openGeminiAppWithPrompt(t);
      });
    });

    rootEl.querySelectorAll("[data-open-all-deep]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const tid = btn.dataset.openAllDeep;
        const topics = getFilteredTopics();
        const t = topics.find(x => x.id === tid);
        if (!t) return;
        const { deepSections } = splitTopicSections(t);
        const branchIds = deepSections.map(d => `${t.id}__sec_${d.idx}`);
        if (t.question) branchIds.push(`${t.id}__mcq`);
        const allAlreadyOpen = branchIds.every(id => openDeepNodes.has(id));
        if (allAlreadyOpen) branchIds.forEach(id => openDeepNodes.delete(id));
        else branchIds.forEach(id => openDeepNodes.add(id));

        if (curView === "tree") {
          renderTreeFlow(topics);
        } else {
          renderFlowchart(topics, { preserveCamera: true });
          focusTopicSubtree(tid);
        }
      });
    });

    rootEl.querySelectorAll("[data-action='revise']").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const secId = btn.dataset.sec;
        if (revisedSections.has(secId)) revisedSections.delete(secId);
        else revisedSections.add(secId);
        saveRevisedSections();
        const topics = getFilteredTopics();
        renderSidebar(topics);
        if (curView === "tree") renderTreeFlow(topics);
        else renderFlowchart(topics, { preserveCamera: true });
      });
    });

    rootEl.querySelectorAll("[data-jump-id]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        jumpCrossTrack(btn.dataset.jumpMode, btn.dataset.jumpSubj, btn.dataset.jumpId);
      });
    });

    rootEl.querySelectorAll("[data-lightbox-full]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        openMediaLightbox(
          btn.dataset.lightboxFull,
          btn.dataset.lightboxCap,
          btn.dataset.lightboxKind,
          btn.dataset.lightboxSrc
        );
      });
    });
  }

  function jumpCrossTrack(targetMode, targetSubj, targetId) {
    // Clear search so target is guaranteed visible
    const searchEl = document.getElementById("searchInput");
    if (searchEl && searchEl.value.trim()) {
      searchEl.value = "";
    }
    curMode = targetMode;
    curSubj = targetSubj;

    // Ensure the active filter includes the target topic
    if (isStaticMode(targetMode)) {
      curStaticFilter = "all";
    } else if (targetMode === "national") {
      const t = NATIONAL_TOPICS.find(x => x.id === targetId);
      if (t && !matchesActiveRange(t)) curNatRange = "all";
    } else if (targetMode === "assam") {
      const t = ASSAM_TOPICS.find(x => x.id === targetId);
      if (t && !matchesActiveRange(t)) curAssamRange = "all";
    }

    document.querySelectorAll(".mode-btn").forEach(b => {
      const isAct = b.dataset.mode === curMode;
      b.classList.toggle("active", isAct);
      b.setAttribute("aria-selected", String(isAct));
    });

    activeTopicId = null;
    expandedTopics.clear();
    openDeepNodes.clear();
    expandedMetaNodes.clear();
    collapsedTreePillars.clear();
    collapsedTreeClusters.clear();

    updateSearchUiState();
    renderSubtabs();
    renderMobileRangeBar();
    ensureTopicOpenInActiveView(targetId);
  }

  /* ============================================================
     2D PAN & ZOOM INTERACTIVE CANVAS FLOWCHART
     ============================================================ */
  function renderFlowchart(topics, opts = {}) {
    const def = getSubjectDefs().find(x => x.key === curSubj) || { label: curSubj };
    const hexp = getHierarchyExplanations();
    const subjInfo = (hexp.subjects || {})[curSubj] || { summary: "", points: [] };
    document.getElementById("chartTitle").textContent = `${def.label} — ${isStaticMode() ? "Static Textbook Map" : "Revision Flowchart"}`;
    document.getElementById("chartNcert").textContent = subjInfo.summary || "";
    document.getElementById("chartStatsBadge").textContent = `${topics.length} ${isStaticMode() ? "chapters" : "topics"}`;
    updateStatusPill(topics);
    updateToolbarButtons();

    const nodesLayer = document.getElementById("flowNodes");
    const edgesSvg = document.getElementById("flowEdges");

    if (!topics.length) {
      const q = getSearchQuery();
      const emptyTitle = q ? "No topics match your search" : "No items in this filter";
      const emptySub = q ? "Clear the search box to restore the flowchart." : "Select 'All' or another filter chip.";
      nodesLayer.innerHTML = `<div class="fnode fnode-root" style="left:24px;top:40px;"><div class="fn-kicker">No Match</div><div class="fn-title">${emptyTitle}</div><div class="fn-sub">${emptySub}</div></div>`;
      edgesSvg.innerHTML = "";
      layoutState = { nodeRects: new Map(), worldW: 400, worldH: 200, visibleTopics: [] };
      if (!opts.preserveCamera) fitAll();
      return;
    }

    const mobileMode = isMobileViewport();

    const chronTopics = getOrderedTopics(topics);
    const pillarMap = new Map();
    for (const t of chronTopics) {
      if (!pillarMap.has(t.pillar)) pillarMap.set(t.pillar, new Map());
      const clusterMap = pillarMap.get(t.pillar);
      const clKey = t.cluster || t.pillar;
      if (!clusterMap.has(clKey)) clusterMap.set(clKey, []);
      clusterMap.get(clKey).push(t);
    }
    const sortedPillars = [...pillarMap.entries()].sort((a, b) => a[0].localeCompare(b[0]));

    const X_ROOT = mobileMode ? 16 : 24;
    const X_PILLAR = mobileMode ? 290 : 305;
    const X_CLUSTER = mobileMode ? 575 : 600;
    const X_TOPIC = mobileMode ? 855 : 895;
    const X_SUMMARY = mobileMode ? X_TOPIC + 16 : 1245;
    const X_DEEP = mobileMode ? X_TOPIC + 28 : 1685;

    const treeNodes = [];
    const edgesToDraw = [];
    const domFragments = [];

    const rootMetaKey = `subj:${curSubj}`;
    const rootNode = { id: "ROOT", x: X_ROOT, y: 0, w: 240, h: 110, gapAfter: 0, children: [] };
    treeNodes.push(rootNode);

    const rootEl = document.createElement("div");
    rootEl.className = `fnode fnode-root ${expandedMetaNodes.has(rootMetaKey) ? "fnode-meta-open" : ""}`;
    rootEl.dataset.nid = "ROOT";
    rootEl.dataset.metaKey = rootMetaKey;
    const modeLabel = curMode === "static_national"
      ? "National Static"
      : curMode === "static_assam"
        ? "Assam Static (GS V)"
        : curMode === "assam" ? "Assam DNA" : "National DNA";
    rootEl.innerHTML = renderMetaBoxInner(
      `${modeLabel} · ${topics.length} ${isStaticMode() ? "Chapters" : "Topics"}`,
      def.label,
      subjInfo,
      rootMetaKey
    );
    domFragments.push({ node: rootNode, el: rootEl });

    let pIdx = 0;
    let cIdx = 0;

    for (const [pillarName, clusterMap] of sortedPillars) {
      const pid = `PIL_${pIdx++}`;
      const pMetaKey = `pil:${curSubj}:${pillarName}`;
      const pInfo = (hexp.pillars || {})[pillarName] || { summary: "", points: [] };
      const pNode = { id: pid, x: X_PILLAR, y: 0, w: 250, h: 80, gapAfter: 18, children: [] };
      rootNode.children.push(pNode);
      treeNodes.push(pNode);
      edgesToDraw.push({ from: rootNode, to: pNode, kind: "hier" });

      const pEl = document.createElement("div");
      pEl.className = `fnode fnode-pillar ${expandedMetaNodes.has(pMetaKey) ? "fnode-meta-open" : ""}`;
      pEl.dataset.nid = pid;
      pEl.dataset.metaKey = pMetaKey;
      pEl.innerHTML = renderMetaBoxInner("Thematic Pillar", pillarName, pInfo, pMetaKey);
      domFragments.push({ node: pNode, el: pEl });

      for (const [clusterName, cTopics] of clusterMap.entries()) {
        const cid = `CLU_${cIdx++}`;
        const cMetaKey = `clu:${curSubj}:${clusterName}`;
        const cInfo = (hexp.clusters || {})[clusterName] || { summary: "", points: [] };
        const cNode = { id: cid, x: X_CLUSTER, y: 0, w: 245, h: 74, gapAfter: 14, children: [] };
        pNode.children.push(cNode);
        treeNodes.push(cNode);
        edgesToDraw.push({ from: pNode, to: cNode, kind: "hier", topicRefs: cTopics.map(x => x.id) });

        const cEl = document.createElement("div");
        cEl.className = `fnode fnode-cluster ${expandedMetaNodes.has(cMetaKey) ? "fnode-meta-open" : ""}`;
        cEl.dataset.nid = cid;
        cEl.dataset.metaKey = cMetaKey;
        cEl.innerHTML = renderMetaBoxInner("Related Group", clusterName, cInfo, cMetaKey);
        domFragments.push({ node: cNode, el: cEl });

        for (const t of cTopics) {
          const isExp = expandedTopics.has(t.id);
          const isAct = activeTopicId === t.id;
          const isDim = Boolean(activeTopicId && !isAct);

          const tNode = { id: t.id, x: X_TOPIC, y: 0, w: mobileMode ? 270 : 300, h: 70, gapAfter: 12, children: [], topic: t };
          cNode.children.push(tNode);
          treeNodes.push(tNode);
          edgesToDraw.push({ from: cNode, to: tNode, kind: "hier", topicId: t.id });

          const tEl = document.createElement("div");
          tEl.className = `fnode fnode-topic ${isAct ? "is-active" : ""} ${isExp ? "is-expanded" : ""} ${isDim ? "is-dimmed" : ""}`;
          tEl.dataset.nid = t.id;
          tEl.innerHTML = `
            <div class="topic-top-badges">
              <span class="topic-badge-left">
                <span class="badge b-date">${escapeHtml(shortDateLabel(t.date))}</span>
                ${isExp && t.source ? `<span class="badge b-src">${escapeHtml(t.source)}</span>` : ""}
              </span>
              <span class="subflow-pill-hint">${isExp ? "Open ▾" : "Open →"}</span>
            </div>
            <div class="fn-title">${escapeHtml(t.title)}</div>
            ${isExp ? `
              <div class="topic-actions">
                <span style="font-size:0.71rem;color:var(--accent-2);font-weight:700;">Click box again to close</span>
                <a class="gemini-btn" href="${escapeHtml(buildGeminiSearchUrl(t))}" target="_blank" rel="noopener">✨ Ask Gemini</a>
              </div>
            ` : ""}
          `;
          domFragments.push({ node: tNode, el: tEl });

          if (isExp) {
            const sumNode = {
              id: `${t.id}__summary`,
              x: X_SUMMARY,
              y: 0,
              w: mobileMode ? 320 : 390,
              h: 140,
              gapAfter: 12,
              children: []
            };
            treeNodes.push(sumNode);
            tNode.summaryNode = sumNode;

            const sumEl = document.createElement("div");
            sumEl.className = "fnode fnode-summary";
            sumEl.dataset.nid = sumNode.id;
            sumEl.innerHTML = buildSummaryBoxHtml(t);
            domFragments.push({ node: sumNode, el: sumEl });

            const { deepSections } = splitTopicSections(t);
            const openDeepList = [];
            for (const { sec, idx } of deepSections) {
              const bid = `${t.id}__sec_${idx}`;
              if (!openDeepNodes.has(bid)) continue;
              const dNode = {
                id: bid,
                x: X_DEEP,
                y: 0,
                w: mobileMode ? 320 : 360,
                h: 100,
                gapAfter: 12,
                children: []
              };
              treeNodes.push(dNode);
              openDeepList.push(dNode);

              const dEl = document.createElement("div");
              dEl.className = `fnode fnode-sub ${revisedSections.has(bid) ? "is-revised" : ""}`;
              dEl.dataset.nid = bid;
              dEl.innerHTML = buildDeepBranchHtml(t, { kind: "sec", id: bid, sec });
              domFragments.push({ node: dNode, el: dEl });
            }

            if (t.question && openDeepNodes.has(`${t.id}__mcq`)) {
              const bid = `${t.id}__mcq`;
              const qNode = {
                id: bid,
                x: X_DEEP,
                y: 0,
                w: mobileMode ? 320 : 360,
                h: 100,
                gapAfter: 12,
                children: []
              };
              treeNodes.push(qNode);
              openDeepList.push(qNode);

              const qEl = document.createElement("div");
              qEl.className = "fnode fnode-sub fnode-sub-mcq";
              qEl.dataset.nid = bid;
              qEl.innerHTML = buildDeepBranchHtml(t, { kind: "mcq", id: bid });
              domFragments.push({ node: qNode, el: qEl });
            }

            tNode.deepNodes = openDeepList;
          }
        }
      }
    }

    nodesLayer.innerHTML = "";
    const frag = document.createDocumentFragment();
    for (const item of domFragments) {
      item.el.style.left = item.node.x + "px";
      item.el.style.top = "0px";
      frag.appendChild(item.el);
    }
    nodesLayer.appendChild(frag);

    for (const item of domFragments) {
      item.node.w = item.el.offsetWidth;
      item.node.h = item.el.offsetHeight;
    }

    function measureSubtree(node) {
      if (node.summaryNode) {
        const deepH = (node.deepNodes || []).reduce((acc, d, i) => acc + d.h + (i ? 12 : 0), 0);
        if (mobileMode) {
          node.expTotalH = node.h + 18 + node.summaryNode.h + (deepH ? 18 + deepH : 0);
        } else {
          node.expTotalH = Math.max(node.h, node.summaryNode.h, deepH);
        }
        node.subtreeH = node.expTotalH;
        return node.subtreeH;
      }
      if (!node.children.length) {
        node.subtreeH = node.h;
        return node.subtreeH;
      }
      let childrenTotal = 0;
      node.children.forEach((ch, idx) => {
        childrenTotal += measureSubtree(ch);
        if (idx < node.children.length - 1) childrenTotal += ch.gapAfter;
      });
      node.childrenTotal = childrenTotal;
      node.subtreeH = Math.max(node.h, childrenTotal);
      return node.subtreeH;
    }

    function assignPositions(node, topY) {
      if (node.summaryNode) {
        if (mobileMode) {
          node.y = topY;
          let curY = node.y + node.h + 18;
          node.summaryNode.y = curY;
          edgesToDraw.push({ from: node, to: node.summaryNode, kind: "sub-vertical" });
          curY += node.summaryNode.h + 18;
          for (const d of (node.deepNodes || [])) {
            d.y = curY;
            curY += d.h + 12;
            edgesToDraw.push({ from: node.summaryNode, to: d, kind: "deep-vertical" });
          }
        } else {
          const blockTop = topY;
          node.y = blockTop;
          node.summaryNode.y = blockTop;
          edgesToDraw.push({ from: node, to: node.summaryNode, kind: "sub" });

          const deepList = node.deepNodes || [];
          const deepH = deepList.reduce((acc, d, i) => acc + d.h + (i ? 12 : 0), 0);
          let dy = deepH > node.summaryNode.h
            ? blockTop
            : blockTop + Math.max(0, (node.summaryNode.h - deepH) / 2);
          for (const d of deepList) {
            d.y = dy;
            dy += d.h + 12;
            edgesToDraw.push({ from: node.summaryNode, to: d, kind: "deep" });
          }
        }
        return;
      }

      if (!node.children.length) {
        node.y = topY;
        return;
      }
      const childrenStartY = topY + (node.subtreeH - node.childrenTotal) / 2;
      let cursorY = childrenStartY;
      for (const ch of node.children) {
        assignPositions(ch, cursorY);
        cursorY += ch.subtreeH + ch.gapAfter;
      }
      const firstChild = node.children[0];
      const lastChild = node.children[node.children.length - 1];
      const childrenCenterY = (firstChild.y + firstChild.h / 2 + lastChild.y + lastChild.h / 2) / 2;
      node.y = childrenCenterY - node.h / 2;
    }

    measureSubtree(rootNode);
    assignPositions(rootNode, 44);

    const rects = new Map();
    let maxRight = 800;
    let maxBottom = 500;
    for (const item of domFragments) {
      const n = item.node;
      item.el.style.left = n.x + "px";
      item.el.style.top = Math.round(n.y) + "px";
      rects.set(n.id, { x: n.x, y: n.y, w: n.w, h: n.h });
      maxRight = Math.max(maxRight, n.x + n.w + 90);
      maxBottom = Math.max(maxBottom, n.y + n.h + 90);
    }

    const elbowH = (x1, y1, x2, y2) => {
      const mx = Math.round((x1 + x2) / 2);
      return `M ${x1} ${y1} L ${mx} ${y1} L ${mx} ${y2} L ${x2} ${y2}`;
    };
    const elbowV = (x1, y1, x2, y2) => {
      const my = Math.round((y1 + y2) / 2);
      return `M ${x1} ${y1} L ${x1} ${my} L ${x2} ${my} L ${x2} ${y2}`;
    };

    const svgParts = [];
    for (const edge of edgesToDraw) {
      if (edge.kind === "sub") {
        const x1 = edge.from.x + edge.from.w;
        const y1 = Math.round(edge.from.y + Math.min(34, edge.from.h / 2));
        const x2 = edge.to.x;
        const y2 = Math.round(edge.to.y + Math.min(34, edge.to.h / 2));
        svgParts.push(`<path class="edge-sub" d="${elbowH(x1, y1, x2, y2)}"></path>`);
      } else if (edge.kind === "deep") {
        const x1 = edge.from.x + edge.from.w;
        const y1 = Math.round(edge.from.y + edge.from.h / 2);
        const x2 = edge.to.x;
        const y2 = Math.round(edge.to.y + edge.to.h / 2);
        svgParts.push(`<path class="edge-deep" d="${elbowH(x1, y1, x2, y2)}"></path>`);
      } else if (edge.kind === "sub-vertical" || edge.kind === "deep-vertical") {
        const x1 = Math.round(edge.from.x + 22);
        const y1 = edge.from.y + edge.from.h;
        const x2 = Math.round(edge.to.x + 22);
        const y2 = edge.to.y;
        const cls = edge.kind === "sub-vertical" ? "edge-sub" : "edge-deep";
        svgParts.push(`<path class="${cls}" d="${elbowV(x1, y1, x2, y2)}"></path>`);
      } else {
        const x1 = edge.from.x + edge.from.w;
        const y1 = Math.round(edge.from.y + edge.from.h / 2);
        const x2 = edge.to.x;
        const y2 = Math.round(edge.to.y + edge.to.h / 2);
        const isActiveEdge = activeTopicId && (
          edge.topicId === activeTopicId ||
          (edge.topicRefs && edge.topicRefs.includes(activeTopicId))
        );
        const isDimEdge = activeTopicId && !isActiveEdge && edge.from.id !== "ROOT";
        const cls = `edge-hier ${isActiveEdge ? "is-highlighted" : ""} ${isDimEdge ? "is-dimmed" : ""}`;
        svgParts.push(`<path class="${cls}" d="${elbowH(x1, y1, x2, y2)}"></path>`);
      }
    }

    edgesSvg.setAttribute("width", String(maxRight));
    edgesSvg.setAttribute("height", String(maxBottom));
    edgesSvg.innerHTML = svgParts.join("");

    layoutState = { nodeRects: rects, worldW: maxRight, worldH: maxBottom, visibleTopics: topics };
    bindNodeEvents(nodesLayer);

    if (!opts.preserveCamera) {
      fitAll({ animate: false });
    }
  }

  function bindNodeEvents(nodesLayer) {
    nodesLayer.querySelectorAll("[data-meta-key]").forEach(el => {
      el.addEventListener("click", e => {
        if (lastCanvasDragMoved) return;
        if (e.target.closest("a, button")) return;
        const key = el.dataset.metaKey;
        if (expandedMetaNodes.has(key)) expandedMetaNodes.delete(key);
        else expandedMetaNodes.add(key);
        renderFlowchart(getFilteredTopics(), { preserveCamera: true });
      });
    });

    nodesLayer.querySelectorAll(".fnode-topic").forEach(el => {
      el.addEventListener("click", e => {
        if (lastCanvasDragMoved) return;
        if (e.target.closest("a")) return;
        toggleTopicInChart(el.dataset.nid);
      });
    });

    bindSharedSummaryAndDeepEvents(nodesLayer);
  }

  // Pan & Zoom Helpers
  function applyCamera() {
    const world = document.getElementById("flowWorld");
    world.style.transform = `translate(${cam.tx}px, ${cam.ty}px) scale(${cam.zoom})`;
    document.getElementById("zoomResetBtn").textContent = `${Math.round(cam.zoom * 100)}%`;
  }

  function clampZoom(z) {
    return Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, z));
  }

  function cancelCameraAnim() {
    if (animFrameId !== null) {
      cancelAnimationFrame(animFrameId);
      animFrameId = null;
    }
  }

  function animateCameraTo(targetTx, targetTy, targetZoom, duration = 280) {
    cancelCameraAnim();
    const startTx = cam.tx;
    const startTy = cam.ty;
    const startZoom = cam.zoom;
    const t0 = performance.now();

    function step(now) {
      const p = Math.min(1, (now - t0) / duration);
      const ease = 1 - Math.pow(1 - p, 3);
      cam.tx = startTx + (targetTx - startTx) * ease;
      cam.ty = startTy + (targetTy - startTy) * ease;
      cam.zoom = startZoom + (targetZoom - startZoom) * ease;
      applyCamera();
      if (p < 1) {
        animFrameId = requestAnimationFrame(step);
      } else {
        animFrameId = null;
      }
    }
    animFrameId = requestAnimationFrame(step);
  }

  function fitBox(box, opts = {}) {
    const vp = document.getElementById("flowViewport");
    const vpW = vp.clientWidth || 900;
    const vpH = vp.clientHeight || 520;
    const padX = opts.padX ?? 24;
    const padTop = opts.padTop ?? (vpW <= 980 ? 18 : 50);
    const padBottom = opts.padBottom ?? (vpW <= 768 ? 54 : 52);
    const minZ = opts.minZoom ?? MIN_ZOOM;
    const maxZ = opts.maxZoom ?? 1.04;

    const availW = Math.max(160, vpW - padX * 2);
    const availH = Math.max(160, vpH - padTop - padBottom);
    const rawZoom = Math.min(availW / Math.max(box.w, 100), availH / Math.max(box.h, 100));
    const targetZoom = Math.min(maxZ, Math.max(minZ, rawZoom));
    const targetTx = padX + (availW - box.w * targetZoom) / 2 - box.x * targetZoom;
    const targetTy = box.h * targetZoom > availH
      ? padTop - box.y * targetZoom
      : padTop + (availH - box.h * targetZoom) / 2 - box.y * targetZoom;

    if (opts.animate !== false) {
      animateCameraTo(targetTx, targetTy, targetZoom);
    } else {
      cancelCameraAnim();
      cam.tx = targetTx;
      cam.ty = targetTy;
      cam.zoom = targetZoom;
      applyCamera();
    }
  }

  function fitAll(opts = {}) {
    if (!layoutState.nodeRects.size) return;
    let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    for (const r of layoutState.nodeRects.values()) {
      minX = Math.min(minX, r.x);
      minY = Math.min(minY, r.y);
      maxX = Math.max(maxX, r.x + r.w);
      maxY = Math.max(maxY, r.y + r.h);
    }
    fitBox(
      { x: minX, y: minY, w: maxX - minX, h: maxY - minY },
      { animate: opts.animate !== false, maxZoom: 0.98, padX: 20 }
    );
  }

  function focusTopicSubtree(topicId, deepFocusId = null) {
    const tRect = layoutState.nodeRects.get(topicId);
    const sumRect = layoutState.nodeRects.get(`${topicId}__summary`);
    const mobileMode = isMobileViewport();

    if (!tRect) return;

    if (mobileMode && deepFocusId && layoutState.nodeRects.has(deepFocusId)) {
      const dr = layoutState.nodeRects.get(deepFocusId);
      fitBox(
        { x: dr.x - 8, y: dr.y - 8, w: dr.w + 16, h: dr.h + 16 },
        { animate: true, minZoom: 0.85, maxZoom: 1.04, padX: 12, padTop: 14, padBottom: 54 }
      );
      return;
    }

    if (mobileMode && sumRect) {
      fitBox(
        { x: sumRect.x - 8, y: sumRect.y - 10, w: sumRect.w + 16, h: sumRect.h + 20 },
        { animate: true, minZoom: 0.85, maxZoom: 1.04, padX: 12, padTop: 14, padBottom: 54 }
      );
      return;
    }

    let minX = tRect.x - 14;
    let minY = tRect.y;
    let maxX = tRect.x + tRect.w;
    let maxY = tRect.y + tRect.h;

    for (const [id, r] of layoutState.nodeRects.entries()) {
      if (id.startsWith(topicId + "__")) {
        minX = Math.min(minX, r.x);
        minY = Math.min(minY, r.y);
        maxX = Math.max(maxX, r.x + r.w);
        maxY = Math.max(maxY, r.y + r.h);
      }
    }

    fitBox(
      { x: minX, y: minY, w: maxX - minX, h: maxY - minY },
      { animate: true, minZoom: 0.72, maxZoom: 1.0, padX: 24 }
    );
  }

  function zoomBy(factor, clientX, clientY) {
    cancelCameraAnim();
    const vp = document.getElementById("flowViewport");
    const rect = vp.getBoundingClientRect();
    const mx = clientX !== undefined ? clientX - rect.left : rect.width / 2;
    const my = clientY !== undefined ? clientY - rect.top : rect.height / 2;

    const oldZoom = cam.zoom;
    const newZoom = clampZoom(oldZoom * factor);
    if (newZoom === oldZoom) return;

    const wx = (mx - cam.tx) / oldZoom;
    const wy = (my - cam.ty) / oldZoom;
    cam.zoom = newZoom;
    cam.tx = mx - wx * newZoom;
    cam.ty = my - wy * newZoom;
    applyCamera();
  }

  function setupPanAndZoom() {
    const vp = document.getElementById("flowViewport");
    let tracking = false;
    let dragging = false;
    let startX = 0;
    let startY = 0;
    let startTx = 0;
    let startTy = 0;
    const pointers = new Map();
    let lastPinchDist = null;

    vp.addEventListener("wheel", e => {
      e.preventDefault();
      const factor = Math.exp(-e.deltaY * 0.0018);
      zoomBy(Math.min(1.25, Math.max(0.8, factor)), e.clientX, e.clientY);
    }, { passive: false });

    vp.addEventListener("pointerdown", e => {
      if (e.button !== 0 && e.pointerType === "mouse") return;
      // On desktop mouse, allow selecting bullet text & clicking buttons/links directly
      if (e.pointerType === "mouse" && e.target.closest("button, a, .sub-bullets, .sub-mcq-pre")) {
        return;
      }
      // On touch, allow buttons/links to fire immediately unless multi-touch pinch
      if (e.pointerType !== "mouse" && e.target.closest("button, a") && pointers.size === 0) {
        return;
      }

      cancelCameraAnim();
      pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });

      if (pointers.size === 1) {
        tracking = true;
        dragging = false;
        lastCanvasDragMoved = false;
        startX = e.clientX;
        startY = e.clientY;
        startTx = cam.tx;
        startTy = cam.ty;
      } else if (pointers.size === 2) {
        tracking = false;
        dragging = false;
        lastCanvasDragMoved = true;
        const pts = [...pointers.values()];
        lastPinchDist = Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y);
      }
    });

    vp.addEventListener("pointermove", e => {
      if (!pointers.has(e.pointerId)) return;
      pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });

      if (pointers.size === 2) {
        const pts = [...pointers.values()];
        const dist = Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y);
        if (lastPinchDist && dist > 10) {
          const cx = (pts[0].x + pts[1].x) / 2;
          const cy = (pts[0].y + pts[1].y) / 2;
          zoomBy(dist / lastPinchDist, cx, cy);
        }
        lastPinchDist = dist;
        return;
      }

      if (tracking) {
        const dx = e.clientX - startX;
        const dy = e.clientY - startY;
        if (!dragging && Math.hypot(dx, dy) > 8) {
          dragging = true;
          lastCanvasDragMoved = true;
          vp.classList.add("dragging");
          try { vp.setPointerCapture(e.pointerId); } catch {}
        }
        if (dragging) {
          cam.tx = startTx + dx;
          cam.ty = startTy + dy;
          applyCamera();
        }
      }
    });

    const endPointer = e => {
      pointers.delete(e.pointerId);
      if (pointers.size < 2) lastPinchDist = null;
      if (pointers.size === 0) {
        tracking = false;
        dragging = false;
        vp.classList.remove("dragging");
        if (lastCanvasDragMoved) {
          setTimeout(() => { lastCanvasDragMoved = false; }, 60);
        }
      }
    };
    vp.addEventListener("pointerup", endPointer);
    vp.addEventListener("pointercancel", endPointer);
  }

  /* ============================================================
     LINEAR READING NOTES VIEW
     ============================================================ */
  function renderLinearNotes(topics) {
    const container = document.getElementById("topicsContainer");
    const ordered = getOrderedTopics(topics);
    if (!ordered.length) {
      container.innerHTML = `<div class="topic-card"><p style="color:var(--text-muted);">No matching topics found.</p></div>`;
      return;
    }
    container.innerHTML = ordered.map(t => {
      const qLabel = getQuestionTypeLabel(t.question);
      return `
        <article class="topic-card ${activeTopicId === t.id ? "focused" : ""}" id="topic-${escapeHtml(t.id)}">
          <div class="topic-head">
            <div>
              <h3>${escapeHtml(t.title)}</h3>
              <div class="meta-row">
                <span class="badge b-date">${escapeHtml(t.date)}</span>
                <span class="badge b-pillar">${escapeHtml(t.pillar)}</span>
                <span class="badge b-src">${escapeHtml(t.cluster || "")}</span>
                ${t.syllabus ? `<span class="badge b-src">${escapeHtml(t.syllabus)}</span>` : ""}
                ${t.source ? `<span class="badge b-src">Source: ${escapeHtml(t.source)}</span>` : ""}
              </div>
            </div>
            <div style="display:flex;gap:0.42rem;flex-wrap:wrap;">
              <button class="btn" data-open-in-flow="${escapeHtml(t.id)}">Open in Flowchart ↗</button>
              <a class="gemini-btn" href="${escapeHtml(buildGeminiSearchUrl(t))}" target="_blank" rel="noopener">✨ Search in Gemini</a>
              <button class="gemini-btn gemini-btn-ghost" data-notes-gemini="${escapeHtml(t.id)}">Copy &amp; Open Gemini ↗</button>
            </div>
          </div>
          ${isStaticMode() && t.ncert ? `<div class="static-ncert-bar"><strong>📖 Reference:</strong> ${escapeHtml(t.ncert)}</div>` : ""}
          ${buildMediaStripHtml(t)}
          ${t.sections.map(sec => `
            <div class="pt-section">
              <h4>${escapeHtml(sec.heading)}</h4>
              <ul>${sec.bullets.map(b => `<li>${formatBulletHtml(b)}</li>`).join("")}</ul>
            </div>
          `).join("")}
          ${isStaticMode() && Array.isArray(t.caLinks) && t.caLinks.length ? `
            <div class="cross-link-bar">
              <div class="cross-link-head">📰 Triggered in Current Affairs (${t.caLinks.length})</div>
              <div class="cross-link-list">
                ${t.caLinks.slice(0, 8).map(lk => `<button class="cross-link-chip to-ca" data-jump-mode="${escapeHtml(lk.mode)}" data-jump-subj="${escapeHtml(lk.subj)}" data-jump-id="${escapeHtml(lk.id)}">${escapeHtml(shortDateLabel(lk.date))} · ${escapeHtml(lk.title)} →</button>`).join("")}
              </div>
            </div>
          ` : (!isStaticMode() && getCaToStaticLinks(t.id).length ? `
            <div class="cross-link-bar">
              <div class="cross-link-head">📘 Linked Static Concepts</div>
              <div class="cross-link-list">
                ${getCaToStaticLinks(t.id).map(lk => `<button class="cross-link-chip" data-jump-mode="${escapeHtml(lk.mode || "static_national")}" data-jump-subj="${escapeHtml(lk.subj)}" data-jump-id="${escapeHtml(lk.id)}">📘 ${escapeHtml(lk.title)} →</button>`).join("")}
              </div>
            </div>
          ` : "")}
          ${t.question ? `
            <details class="mcq-box">
              <summary>${escapeHtml(qLabel)} (Tap to expand)</summary>
              <pre>${escapeHtml(t.question)}</pre>
            </details>
          ` : ""}
        </article>
      `;
    }).join("");

    container.querySelectorAll("[data-open-in-flow]").forEach(btn => {
      btn.addEventListener("click", () => {
        const targetView = isMobileScreen() ? "tree" : "flow";
        setViewMode(targetView, { skipRender: true });
        ensureTopicOpenInActiveView(btn.dataset.openInFlow);
      });
    });
    container.querySelectorAll("[data-notes-gemini]").forEach(btn => {
      btn.addEventListener("click", () => {
        const t = getFilteredTopics().find(x => x.id === btn.dataset.notesGemini);
        if (t) openGeminiAppWithPrompt(t);
      });
    });
    container.querySelectorAll("[data-jump-id]").forEach(btn => {
      btn.addEventListener("click", () => {
        jumpCrossTrack(btn.dataset.jumpMode, btn.dataset.jumpSubj, btn.dataset.jumpId);
      });
    });
    container.querySelectorAll("[data-lightbox-full]").forEach(btn => {
      btn.addEventListener("click", () => {
        openMediaLightbox(
          btn.dataset.lightboxFull,
          btn.dataset.lightboxCap,
          btn.dataset.lightboxKind,
          btn.dataset.lightboxSrc
        );
      });
    });
  }

  function syncViewButtons() {
    document.getElementById("viewTreeBtn").classList.toggle("active", curView === "tree");
    document.getElementById("viewFlowBtn").classList.toggle("active", curView === "flow");
    document.getElementById("viewNotesBtn").classList.toggle("active", curView === "notes");

    document.getElementById("mbTreeBtn").classList.toggle("active", curView === "tree");
    document.getElementById("mbCanvasBtn").classList.toggle("active", curView === "flow");
    document.getElementById("mbNotesBtn").classList.toggle("active", curView === "notes");

    document.getElementById("treeFlowPanel").classList.toggle("hidden", curView !== "tree");
    document.getElementById("masterChartCard").classList.toggle("hidden", curView !== "flow");
    document.getElementById("linearNotesPanel").classList.toggle("hidden", curView !== "notes");
  }

  function setViewMode(view, opts = {}) {
    curView = view;
    syncViewButtons();
    if (!opts.skipRender) {
      renderView({ fitOnRender: true });
    }
  }

  function renderView(opts = {}) {
    const ws = document.getElementById("subjectWorkspace");
    ws.classList.remove("hidden");
    const topics = getFilteredTopics();
    renderSidebar(topics);

    if (curView === "tree") {
      const container = document.getElementById("treeContainer");
      if (container) renderTreeWithAnchor(container, "data-tree-topic", topicId);
      else renderTreeFlow(topics);
    } else if (curView === "flow") {
      renderFlowchart(topics, { preserveCamera: !opts.fitOnRender });
    } else {
      renderLinearNotes(topics);
    }
  }

  function toggleFullscreen() {
    const card = document.getElementById("masterChartCard");
    const isFull = card.classList.toggle("fullscreen");
    document.getElementById("fullscreenBtn").textContent = isFull ? "✕ Exit" : "⛶ Fullscreen";
    setTimeout(() => {
      if (activeTopicId && expandedTopics.has(activeTopicId)) {
        focusTopicSubtree(activeTopicId);
      } else {
        fitAll({ animate: true });
      }
    }, 40);
  }

  function initEvents() {
    document.querySelectorAll(".mode-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".mode-btn").forEach(b => {
          b.classList.remove("active");
          b.setAttribute("aria-selected", "false");
        });
        btn.classList.add("active");
        btn.setAttribute("aria-selected", "true");
        curMode = btn.dataset.mode;
        activeTopicId = null;
        expandedTopics.clear();
        openDeepNodes.clear();
        expandedMetaNodes.clear();
        collapsedTreePillars.clear();
        collapsedTreeClusters.clear();
        if (curMode === "national") curSubj = "Polity";
        if (curMode === "assam") curSubj = "Assam Polity";
        if (curMode === "static_national") curSubj = "Static Polity";
        if (curMode === "static_assam") curSubj = "Assam Static Polity";
        renderSubtabs();
        renderMobileRangeBar();
        renderView({ fitOnRender: true });
      });
    });

    document.getElementById("mobileTopicsBtn").addEventListener("click", () => openMobileDrawer(true));
    document.getElementById("mbTopicsBtn").addEventListener("click", () => openMobileDrawer(true));
    document.getElementById("drawerBackdrop").addEventListener("click", () => openMobileDrawer(false));

    // Lightbox modal close handlers
    const lb = document.getElementById("mediaLightbox");
    const lbClose = document.getElementById("lightboxCloseBtn");
    if (lbClose) lbClose.addEventListener("click", closeMediaLightbox);
    if (lb) {
      lb.addEventListener("click", e => {
        if (e.target === lb) closeMediaLightbox();
      });
    }

    // Collapsible Mobile Search Toggle
    document.getElementById("mobileSearchToggle").addEventListener("click", () => {
      const btn = document.getElementById("mobileSearchToggle");
      const wrap = document.getElementById("searchWrap");
      const opening = !wrap.classList.contains("mobile-open");
      wrap.classList.toggle("mobile-open", opening);
      btn.classList.toggle("active-toggle", opening);
      btn.setAttribute("aria-expanded", String(opening));
      if (opening) {
        const input = document.getElementById("searchInput");
        setTimeout(() => input.focus(), 40);
      }
    });

    // Debounced Search Input + Clear buttons
    let searchTimer = null;
    const runSearchUpdate = () => {
      updateSearchUiState();
      renderSubtabs();
      renderView({ fitOnRender: true });
    };
    document.getElementById("searchInput").addEventListener("input", () => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(runSearchUpdate, 140);
    });
    const clearSearch = () => {
      const input = document.getElementById("searchInput");
      input.value = "";
      clearTimeout(searchTimer);
      runSearchUpdate();
    };
    document.getElementById("searchClearBtn").addEventListener("click", clearSearch);
    document.getElementById("clearScopeBtn").addEventListener("click", clearSearch);

    // Desktop + Mobile View Switchers
    document.getElementById("viewTreeBtn").addEventListener("click", () => setViewMode("tree"));
    document.getElementById("viewFlowBtn").addEventListener("click", () => setViewMode("flow"));
    document.getElementById("viewNotesBtn").addEventListener("click", () => setViewMode("notes"));
    document.getElementById("mbTreeBtn").addEventListener("click", () => setViewMode("tree"));
    document.getElementById("mbCanvasBtn").addEventListener("click", () => setViewMode("flow"));
    document.getElementById("mbNotesBtn").addEventListener("click", () => setViewMode("notes"));

    // Tree Flow Header Controls
    document.getElementById("treeMetaToggleBtn").addEventListener("click", () => {
      treeOverviewOpen = !treeOverviewOpen;
      renderTreeFlow(getFilteredTopics());
    });
    document.getElementById("treeByPillarBtn").addEventListener("click", () => {
      treeGroupMode = "pillar";
      renderTreeFlow(getFilteredTopics());
    });
    document.getElementById("treeByDayBtn").addEventListener("click", () => {
      treeGroupMode = "day";
      renderTreeFlow(getFilteredTopics());
    });
    document.getElementById("treeSortBtn").addEventListener("click", () => {
      sidebarSortAsc = !sidebarSortAsc;
      renderView({ fitOnRender: false });
    });
    document.getElementById("treeCollapseAllBtn").addEventListener("click", () => {
      expandedTopics.clear();
      openDeepNodes.clear();
      expandedMetaNodes.clear();
      activeTopicId = null;
      const topics = getFilteredTopics();
      renderSidebar(topics);
      renderTreeFlow(topics);
    });

    // Theme Toggle (persisted)
    document.getElementById("themeToggle").addEventListener("click", () => {
      const cur = document.documentElement.getAttribute("data-theme");
      applyTheme(cur === "dark" ? "light" : "dark");
    });

    // Canvas Zoom & Toolbar
    document.getElementById("zoomInBtn").addEventListener("click", () => zoomBy(1.18));
    document.getElementById("zoomOutBtn").addEventListener("click", () => zoomBy(0.85));
    document.getElementById("miniZoomIn").addEventListener("click", () => zoomBy(1.18));
    document.getElementById("miniZoomOut").addEventListener("click", () => zoomBy(0.85));
    document.getElementById("zoomResetBtn").addEventListener("click", () => {
      zoomBy(1.0 / cam.zoom);
    });
    document.getElementById("fitAllBtn").addEventListener("click", () => fitAll({ animate: true }));
    document.getElementById("miniFit").addEventListener("click", () => fitAll({ animate: true }));
    document.getElementById("focusActiveBtn").addEventListener("click", () => {
      if (activeTopicId && layoutState.nodeRects.has(activeTopicId)) {
        focusTopicSubtree(activeTopicId);
      } else {
        fitAll({ animate: true });
      }
    });

    document.getElementById("collapseAllBtn").addEventListener("click", () => {
      expandedTopics.clear();
      openDeepNodes.clear();
      expandedMetaNodes.clear();
      activeTopicId = null;
      const topics = getFilteredTopics();
      renderSidebar(topics);
      renderFlowchart(topics, { preserveCamera: true });
      fitAll({ animate: true });
    });

    document.getElementById("toggleAccordionBtn").addEventListener("click", () => {
      singleFocusMode = !singleFocusMode;
      updateToolbarButtons();
    });

    document.getElementById("fullscreenBtn").addEventListener("click", toggleFullscreen);

    // Floating Back-to-Top button for scrolling lists
    const fab = document.getElementById("fabTopBtn");
    window.addEventListener("scroll", () => {
      const show = curView !== "flow" && window.scrollY > 360;
      fab.classList.toggle("hidden", !show);
    }, { passive: true });
    fab.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });

    // Keyboard shortcuts
    document.addEventListener("keydown", e => {
      if (e.target.closest("input, textarea")) return;
      if (e.key === "Escape") {
        const lb = document.getElementById("mediaLightbox");
        if (lb && !lb.classList.contains("hidden")) {
          closeMediaLightbox();
          return;
        }
        const sb = document.getElementById("topicSidebar");
        if (sb.classList.contains("mobile-open")) {
          openMobileDrawer(false);
          return;
        }
      }
      if (curView !== "flow") return;
      if (e.key === "=" || e.key === "+") {
        e.preventDefault();
        zoomBy(1.18);
      } else if (e.key === "-") {
        e.preventDefault();
        zoomBy(0.85);
      } else if (e.key === "0") {
        e.preventDefault();
        fitAll({ animate: true });
      } else if (e.key.toLowerCase() === "f") {
        e.preventDefault();
        toggleFullscreen();
      } else if (e.key === "Escape") {
        const card = document.getElementById("masterChartCard");
        if (card.classList.contains("fullscreen")) {
          toggleFullscreen();
        } else if (expandedTopics.size || expandedMetaNodes.size) {
          expandedTopics.clear();
          openDeepNodes.clear();
          expandedMetaNodes.clear();
          activeTopicId = null;
          const topics = getFilteredTopics();
          renderSidebar(topics);
          renderFlowchart(topics, { preserveCamera: true });
          fitAll({ animate: true });
        }
      }
    });

    let resizeTimer = null;
    window.addEventListener("resize", () => {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(() => {
        updateModeTabLabels();
        if (curView === "flow") {
          renderFlowchart(getFilteredTopics(), { preserveCamera: true });
          if (activeTopicId && expandedTopics.has(activeTopicId)) {
            focusTopicSubtree(activeTopicId);
          } else {
            fitAll({ animate: false });
          }
        }
      }, 120);
    });

    setupPanAndZoom();
  }

  function setupAutomaticUpdateCheck() {
    const buildMeta = document.querySelector('meta[name="dna-build"]');
    if (!buildMeta) return;

    const currentBuild = buildMeta.getAttribute("content");
    let checking = false;

    const checkForUpdate = async () => {
      if (checking || document.visibilityState !== "visible") return;
      checking = true;
      try {
        const response = await fetch(`./index.html?dna-poll=${Date.now()}`, {
          cache: "no-store",
          headers: { "Cache-Control": "no-cache" }
        });
        if (!response.ok) return;
        const html = await response.text();
        const match = html.match(/<meta\s+name="dna-build"\s+content="([^"]+)"/i);
        if (match && match[1] !== currentBuild) {
          window.location.replace(`./index.html?dna-refresh=${Date.now()}`);
        }
      } catch (error) {
        // Network/hosting interruptions should not affect the revision hub.
      } finally {
        checking = false;
      }
    };

    window.setInterval(checkForUpdate, 5 * 60 * 1000);
    document.addEventListener("visibilitychange", () => {
      if (document.visibilityState === "visible") checkForUpdate();
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initTheme();
    setupAutomaticUpdateCheck();
    buildDynamicRanges();
    updateModeTabLabels();
    initEvents();
    syncViewButtons();
    renderSubtabs();
    renderMobileRangeBar();
    renderView({ fitOnRender: true });
  });
})();
