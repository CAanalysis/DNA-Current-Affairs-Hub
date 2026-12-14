(() => {
  "use strict";

  const STORAGE_REVISED_KEY = "dna_hub_revised_sections_v1";

  let curMode = "national"; // 'national' | 'assam'
  let curSubj = "Polity";
  let curNatRange = "2026-12"; // '2026-12' | '2026-11' | '2026-10' | 'q3' | 'q2' | 'q1' | 'all'
  let curAssamRange = "81-100"; // '81-100' | '61-80' | '41-60' | '21-40' | '1-20' | 'all'
  let curView = "flow"; // 'flow' | 'notes'
  let sidebarGroupMode = "day"; // 'day' | 'pillar'
  let sidebarSortAsc = false; // false = most recent first (top)
  let activeTopicId = null;
  let expandedTopics = new Set(); // Topics whose single "News & Highlights" box is open
  let openDeepNodes = new Set(); // Specific Level-4 deep-dive branch IDs (`${tid}__sec_${idx}` or `${tid}__mcq`)
  let expandedMetaNodes = new Set(); // Root / Pillar / Related Group boxes expanded for full conceptual notes
  let expandedLongSummaries = new Set();
  let singleFocusMode = true;
  let revisedSections = loadRevisedSections();

  const MIN_ZOOM = 0.25;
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

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function formatBulletHtml(raw) {
    const safe = escapeHtml(raw);
    const colonIdx = safe.indexOf(":");
    if (colonIdx > 1 && colonIdx < 48 && !safe.slice(0, colonIdx).includes("http")) {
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

  function isMobileViewport() {
    const vp = document.getElementById("flowViewport");
    return (vp ? vp.clientWidth : window.innerWidth) < 760;
  }

  function getTopicPool() {
    return curMode === "national" ? NATIONAL_TOPICS : ASSAM_TOPICS;
  }

  const NAT_RANGES = [
    { key: "2026-12", label: "Dec 2026", min: "2026-12-01", max: "2026-12-31" },
    { key: "2026-11", label: "Nov 2026", min: "2026-11-01", max: "2026-11-30" },
    { key: "2026-10", label: "Oct 2026", min: "2026-10-01", max: "2026-10-31" },
    { key: "q3", label: "Jul–Sep", min: "2026-07-01", max: "2026-09-30" },
    { key: "q2", label: "Apr–Jun", min: "2026-04-01", max: "2026-06-30" },
    { key: "q1", label: "Jan–Mar", min: "2026-01-01", max: "2026-03-31" },
    { key: "all", label: "All 2026", min: "2000-01-01", max: "2099-12-31" }
  ];

  const ASSAM_RANGES = [
    { key: "81-100", label: "Wk 81–100", min: 81, max: 100 },
    { key: "61-80", label: "Wk 61–80", min: 61, max: 80 },
    { key: "41-60", label: "Wk 41–60", min: 41, max: 60 },
    { key: "21-40", label: "Wk 21–40", min: 21, max: 40 },
    { key: "1-20", label: "Wk 1–20", min: 1, max: 20 },
    { key: "all", label: "All 1–100", min: 1, max: 999 }
  ];

  function matchesActiveRange(t) {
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

  function topicMatchesQuery(t, q) {
    if (!q) return true;
    const blob = (
      t.title + " " +
      t.date + " " +
      t.pillar + " " +
      (t.cluster || "") + " " +
      JSON.stringify(t.sections) + " " +
      (t.question || "")
    ).toLowerCase();
    return blob.includes(q);
  }

  function getFilteredTopics() {
    const q = document.getElementById("searchInput").value.trim().toLowerCase();
    return getTopicPool().filter(t => {
      if (t.subj !== curSubj) return false;
      if (!q) return matchesActiveRange(t);
      return topicMatchesQuery(t, q);
    });
  }

  function getOrderedTopics(topics) {
    return [...topics].sort((a, b) => {
      const diff = parseDateOrder(a.date, a) - parseDateOrder(b.date, b);
      if (diff !== 0) return sidebarSortAsc ? diff : -diff;
      return a.title.localeCompare(b.title);
    });
  }

  /**
   * Splits sections into:
   * - summarySections: shown inside the ONE initial "What's in News & Key Highlights" box
   * - deepSections: deeper background/provisions opened individually on click
   */
  function splitTopicSections(topic) {
    const newsRegex = /(what is the news|current news|current context|why in news)/i;
    const highlightRegex = /(key highlights|infographic)/i;

    const newsSecs = [];
    const highlightSecs = [];
    const deepSecs = [];

    topic.sections.forEach((sec, idx) => {
      const item = { sec, idx };
      if (newsRegex.test(sec.heading)) newsSecs.push(item);
      else if (highlightRegex.test(sec.heading)) highlightSecs.push(item);
      else deepSecs.push(item);
    });

    let summarySections = [...newsSecs, ...highlightSecs];
    if (!summarySections.length && topic.sections.length) {
      summarySections = [{ sec: topic.sections[0], idx: 0 }];
      deepSecs.shift();
    }

    return { summarySections, deepSections: deepSecs };
  }

  function openMobileDrawer(open) {
    const sb = document.getElementById("topicSidebar");
    const bd = document.getElementById("drawerBackdrop");
    sb.classList.toggle("mobile-open", open);
    bd.classList.toggle("hidden", !open);
  }

  let toastTimer = null;
  function showToast(msg) {
    const el = document.getElementById("toastNotice");
    if (!el) return;
    el.textContent = msg;
    el.classList.remove("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.add("hidden"), 2800);
  }

  function buildGeminiPrompt(topic, subHeading = "") {
    const scope = curMode === "assam" ? "APSC / Assam & UPSC" : "UPSC / State PCS";
    const subPart = subHeading ? ` — Focus specifically on: "${subHeading}".` : "";
    return `Explain "${topic.title}" (${topic.date}) for ${scope} exam preparation.${subPart} Give clear current context, key constitutional/conceptual points, and likely Prelims/Mains angles.`;
  }

  function buildMetaGeminiUrl(title, summary) {
    const scope = curMode === "assam" ? "APSC / Assam & UPSC" : "UPSC / State PCS";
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

  function renderSubtabs() {
    const bar = document.getElementById("subtabBar");
    const defs = SUBJECT_DEFS[curMode];
    const q = document.getElementById("searchInput").value.trim().toLowerCase();
    const pool = getTopicPool();
    const html = defs
      .map(d => {
        const countBadge = q
          ? ` (${pool.filter(t => t.subj === d.key && topicMatchesQuery(t, q)).length})`
          : "";
        return `<button class="subtab-btn ${curSubj === d.key ? "active" : ""}" data-subj="${escapeHtml(d.key)}">${escapeHtml(d.label)}${countBadge}</button>`;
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
        renderSubtabs();
        renderView({ fitOnRender: true });
      });
    });
  }

  function renderSidebar(topics) {
    const sb = document.getElementById("topicSidebar");
    const def = SUBJECT_DEFS[curMode].find(x => x.key === curSubj) || { label: curSubj };
    const ordered = getOrderedTopics(topics);

    const groups = new Map();
    for (const t of ordered) {
      const key = sidebarGroupMode === "day" ? t.date : t.pillar;
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(t);
    }

    let html = `
      <div class="sidebar-title">
        <span>${escapeHtml(def.label)} (${topics.length})</span>
        <button class="btn sidebar-close-btn" id="sidebarCloseBtn" aria-label="Close drawer">✕</button>
      </div>
      <div class="sidebar-controls">
        <div class="seg-group">
          <button class="seg-btn ${sidebarGroupMode === "day" ? "active" : ""}" id="grpDayBtn">Day-wise</button>
          <button class="seg-btn ${sidebarGroupMode === "pillar" ? "active" : ""}" id="grpPillarBtn">By Pillar</button>
        </div>
        <button class="btn" id="sortOrderBtn" title="Toggle chronological order">${sidebarSortAsc ? "↑ Oldest" : "↓ Latest"}</button>
      </div>
      ${curMode === "assam" ? `
        <div class="week-range-bar" role="group" aria-label="Assam week filter">
          ${ASSAM_RANGES.map(r => `<button class="wk-chip ${curAssamRange === r.key ? "active" : ""}" data-rangekind="assam" data-range="${r.key}">${r.label}</button>`).join("")}
        </div>
      ` : `
        <div class="week-range-bar" role="group" aria-label="National month filter">
          ${NAT_RANGES.map(r => `<button class="wk-chip ${curNatRange === r.key ? "active" : ""}" data-rangekind="national" data-range="${r.key}">${r.label}</button>`).join("")}
        </div>
      `}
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
          const statusLabel = isExp
            ? "Open"
            : extraCount > 0
              ? `News + ${extraCount}`
              : "News";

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
      btn.addEventListener("click", () => {
        if (btn.dataset.rangekind === "national") {
          curNatRange = btn.dataset.range;
        } else {
          curAssamRange = btn.dataset.range;
        }
        activeTopicId = null;
        expandedTopics.clear();
        openDeepNodes.clear();
        expandedMetaNodes.clear();
        renderView({ fitOnRender: true });
      });
    });
    sb.querySelectorAll(".side-topic").forEach(btn => {
      btn.addEventListener("click", () => {
        openMobileDrawer(false);
        handleSidebarTopicClick(btn.dataset.tid);
      });
    });
  }

  function handleSidebarTopicClick(topicId) {
    if (curView === "notes") {
      activeTopicId = topicId;
      renderSidebar(getFilteredTopics());
      renderLinearNotes(getFilteredTopics());
      const card = document.getElementById("topic-" + topicId);
      if (card) card.scrollIntoView({ behavior: "smooth", block: "start" });
      return;
    }

    const alreadyOpen = expandedTopics.has(topicId);
    if (alreadyOpen) {
      closeTopic(topicId);
      return;
    }

    if (singleFocusMode) {
      expandedTopics.clear();
      openDeepNodes.clear();
    }
    expandedTopics.add(topicId);
    activeTopicId = topicId;

    const topics = getFilteredTopics();
    renderSidebar(topics);
    renderFlowchart(topics, { preserveCamera: true });
    focusTopicSubtree(topicId);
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
    renderFlowchart(topics, { preserveCamera: true });
    if (!expandedTopics.size) {
      fitAll({ animate: true });
    }
  }

  function toggleTopicInChart(topicId) {
    if (expandedTopics.has(topicId)) {
      closeTopic(topicId);
    } else {
      if (singleFocusMode) {
        expandedTopics.clear();
        openDeepNodes.clear();
      }
      expandedTopics.add(topicId);
      activeTopicId = topicId;
      const topics = getFilteredTopics();
      renderSidebar(topics);
      renderFlowchart(topics, { preserveCamera: true });
      focusTopicSubtree(topicId);
    }
  }

  function toggleDeepBranch(topicId, branchId) {
    const opening = !openDeepNodes.has(branchId);
    if (opening) {
      openDeepNodes.add(branchId);
    } else {
      openDeepNodes.delete(branchId);
    }
    const topics = getFilteredTopics();
    renderFlowchart(topics, { preserveCamera: true });
    if (opening) {
      focusTopicSubtree(topicId, branchId);
    } else {
      focusTopicSubtree(topicId);
    }
  }

  function updateToolbarButtons() {
    const accBtn = document.getElementById("toggleAccordionBtn");
    accBtn.textContent = `One at a Time: ${singleFocusMode ? "On" : "Off"}`;
    accBtn.classList.toggle("active-toggle", singleFocusMode);
  }

  function updateStatusPill(topics) {
    const pill = document.getElementById("flowStatusPill");
    if (activeTopicId) {
      const t = topics.find(x => x.id === activeTopicId);
      if (t) {
        const openCount = [...openDeepNodes].filter(id => id.startsWith(t.id + "__")).length;
        const stateText = expandedTopics.has(t.id)
          ? `News & Highlights open${openCount ? ` · ${openCount} explanation box${openCount === 1 ? "" : "es"} open` : ""} — click box header to close`
          : "Click topic box to open News & Highlights";
        pill.textContent = `${shortDateLabel(t.date)} · ${t.title} — ${stateText}`;
        return;
      }
    }
    pill.textContent = `${topics.length} day topics — click any box to open News & Highlights, click again to close`;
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
      ? `<button class="mini-chip-btn" data-toggle-long="${escapeHtml(t.id)}" style="margin-top:0.2rem;">${showAllLong ? "Show fewer points ▴" : `Show all ${totalBullets} points ▾`}</button>`
      : "";

    const deepBranchesHtml = (deepSections.length || t.question) ? `
      <div class="branch-launcher">
        <div class="branch-launcher-head">
          <span>Sub-topics (click to open / close box)</span>
          ${deepSections.length > 1 ? `<button class="mini-chip-btn" data-open-all-deep="${escapeHtml(t.id)}">Toggle All</button>` : ""}
        </div>
        <div class="branch-btn-list">
          ${deepSections.map(({ sec, idx }) => {
            const bid = `${t.id}__sec_${idx}`;
            const isOpen = openDeepNodes.has(bid);
            const label = sec.heading.length > 34 ? sec.heading.slice(0, 33) + "…" : sec.heading;
            return `<button class="branch-btn ${isOpen ? "is-open" : ""}" data-open-branch="${escapeHtml(bid)}" data-topic-id="${escapeHtml(t.id)}">${isOpen ? "▾" : "+"} ${escapeHtml(label)} (${sec.bullets.length})</button>`;
          }).join("")}
          ${t.question ? (() => {
            const bid = `${t.id}__mcq`;
            const isOpen = openDeepNodes.has(bid);
            return `<button class="branch-btn branch-mcq ${isOpen ? "is-open" : ""}" data-open-branch="${escapeHtml(bid)}" data-topic-id="${escapeHtml(t.id)}">${isOpen ? "▾" : "+"} Practice MCQ</button>`;
          })() : ""}
        </div>
      </div>
    ` : "";

    return `
      <div class="summary-kicker-row" data-close-summary="${escapeHtml(t.id)}" title="Click header to close this box">
        <span class="summary-kicker">What's in News &amp; Key Highlights</span>
        <span class="summary-head-right">
          <span class="badge b-date">${escapeHtml(shortDateLabel(t.date))}</span>
          <span class="mini-chip-btn">✕</span>
        </span>
      </div>
      ${blocksHtml}
      ${moreToggleHtml}
      <div class="summary-gemini-bar">
        <a class="gemini-btn" href="${escapeHtml(buildGeminiSearchUrl(t))}" target="_blank" rel="noopener">✨ Search in Gemini</a>
        <button class="gemini-btn gemini-btn-ghost" data-gemini-app="${escapeHtml(t.id)}">Copy &amp; Open Gemini App ↗</button>
      </div>
      ${deepBranchesHtml}
    `;
  }

  function buildDeepBranchHtml(t, item) {
    if (item.kind === "mcq") {
      return `
        <div class="sub-head" data-close-branch="${escapeHtml(item.id)}" data-topic-id="${escapeHtml(t.id)}" title="Click header to close">
          <span class="sub-head-title">Practice Question</span>
          <div class="sub-head-actions">
            <a class="gemini-btn" href="${escapeHtml(buildGeminiSearchUrl(t, "Solve and explain the practice MCQ on " + t.title))}" target="_blank" rel="noopener">✨ Gemini</a>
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

  function getHierarchyExplanations() {
    return typeof HIERARCHY_EXPLANATIONS !== "undefined"
      ? HIERARCHY_EXPLANATIONS
      : { subjects: {}, pillars: {}, clusters: {} };
  }

  function renderFlowchart(topics, opts = {}) {
    const def = SUBJECT_DEFS[curMode].find(x => x.key === curSubj) || { label: curSubj };
    const hexp = getHierarchyExplanations();
    const subjInfo = (hexp.subjects || {})[curSubj] || { summary: "", points: [] };
    document.getElementById("chartTitle").textContent = `${def.label} — Revision Flowchart`;
    document.getElementById("chartNcert").textContent = subjInfo.summary || "";
    document.getElementById("chartStatsBadge").textContent = `${topics.length} topics`;
    updateStatusPill(topics);
    updateToolbarButtons();

    const nodesLayer = document.getElementById("flowNodes");
    const edgesSvg = document.getElementById("flowEdges");

    if (!topics.length) {
      const q = document.getElementById("searchInput").value.trim();
      const emptyTitle = q ? "No topics match your search" : "No topics in this date/week filter";
      const emptySub = q ? "Clear the search box to restore the flowchart." : "Select 'All' or another month/week range chip in the sidebar.";
      nodesLayer.innerHTML = `<div class="fnode fnode-root" style="left:24px;top:40px;"><div class="fn-kicker">No Match</div><div class="fn-title">${emptyTitle}</div><div class="fn-sub">${emptySub}</div></div>`;
      edgesSvg.innerHTML = "";
      layoutState = { nodeRects: new Map(), worldW: 400, worldH: 200, visibleTopics: [] };
      if (!opts.preserveCamera) fitAll();
      return;
    }

    const mobileMode = isMobileViewport();

    // Order topics according to active sort (most recent on top by default)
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
    rootEl.innerHTML = renderMetaBoxInner(
      `${curMode === "national" ? "National DNA" : "Assam DNA"} · ${topics.length} Topics`,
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

    // Mount all nodes once to measure natural wrapped height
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

    // Clean straight/stepped orthogonal tree connectors (NO curved loop arrows, NO clickable edge pills)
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
    // Click Subject Root / Thematic Pillar / Related Group box -> toggle deeper explanation points
    nodesLayer.querySelectorAll("[data-meta-key]").forEach(el => {
      el.addEventListener("click", e => {
        if (e.target.closest("a, button")) return;
        const key = el.dataset.metaKey;
        if (expandedMetaNodes.has(key)) expandedMetaNodes.delete(key);
        else expandedMetaNodes.add(key);
        renderFlowchart(getFilteredTopics(), { preserveCamera: true });
      });
    });

    // Click topic box itself -> open / close News & Highlights box
    nodesLayer.querySelectorAll(".fnode-topic").forEach(el => {
      el.addEventListener("click", e => {
        if (e.target.closest("a")) return;
        toggleTopicInChart(el.dataset.nid);
      });
    });

    // Click News & Highlights box header -> close News & Highlights box
    nodesLayer.querySelectorAll("[data-close-summary]").forEach(head => {
      head.addEventListener("click", e => {
        e.stopPropagation();
        closeTopic(head.dataset.closeSummary);
      });
    });

    nodesLayer.querySelectorAll("[data-toggle-long]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const tid = btn.dataset.toggleLong;
        if (expandedLongSummaries.has(tid)) expandedLongSummaries.delete(tid);
        else expandedLongSummaries.add(tid);
        renderFlowchart(getFilteredTopics(), { preserveCamera: true });
      });
    });

    nodesLayer.querySelectorAll("[data-open-branch]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        toggleDeepBranch(btn.dataset.topicId, btn.dataset.openBranch);
      });
    });

    // Click opened detailed explanation box header -> close that box
    nodesLayer.querySelectorAll("[data-close-branch]").forEach(el => {
      el.addEventListener("click", e => {
        if (e.target.closest("a, [data-action='revise']")) return;
        e.stopPropagation();
        toggleDeepBranch(el.dataset.topicId, el.dataset.closeBranch);
      });
    });

    nodesLayer.querySelectorAll("[data-gemini-app]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const t = getFilteredTopics().find(x => x.id === btn.dataset.geminiApp);
        if (t) openGeminiAppWithPrompt(t);
      });
    });

    nodesLayer.querySelectorAll("[data-open-all-deep]").forEach(btn => {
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
        if (allAlreadyOpen) {
          branchIds.forEach(id => openDeepNodes.delete(id));
        } else {
          branchIds.forEach(id => openDeepNodes.add(id));
        }
        renderFlowchart(topics, { preserveCamera: true });
        focusTopicSubtree(tid);
      });
    });

    nodesLayer.querySelectorAll("[data-action='revise']").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const secId = btn.dataset.sec;
        if (revisedSections.has(secId)) revisedSections.delete(secId);
        else revisedSections.add(secId);
        saveRevisedSections();
        const topics = getFilteredTopics();
        renderSidebar(topics);
        renderFlowchart(topics, { preserveCamera: true });
      });
    });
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
    const padTop = opts.padTop ?? 50;
    const padBottom = opts.padBottom ?? 48;
    const minZ = opts.minZoom ?? MIN_ZOOM;
    const maxZ = opts.maxZoom ?? 1.04;

    const availW = Math.max(180, vpW - padX * 2);
    const availH = Math.max(180, vpH - padTop - padBottom);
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
    fitBox({ x: minX, y: minY, w: maxX - minX, h: maxY - minY }, { animate: opts.animate !== false, maxZoom: 0.98, padX: 22, padTop: 48, padBottom: 46 });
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
        { animate: true, minZoom: 0.88, maxZoom: 1.06, padX: 14, padTop: 18, padBottom: 46 }
      );
      return;
    }

    if (mobileMode && sumRect) {
      fitBox(
        { x: sumRect.x - 8, y: sumRect.y - 10, w: sumRect.w + 16, h: sumRect.h + 20 },
        { animate: true, minZoom: 0.88, maxZoom: 1.06, padX: 14, padTop: 18, padBottom: 46 }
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
      { animate: true, minZoom: 0.72, maxZoom: 1.0, padX: 24, padTop: 52, padBottom: 48 }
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
      if (e.target.closest("button, a, [data-meta-key], .fnode-topic, .summary-kicker-row, .sub-head, .sub-bullets, .sub-mcq-pre, .summary-gemini-bar")) {
        return;
      }
      cancelCameraAnim();
      pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
      vp.setPointerCapture(e.pointerId);

      if (pointers.size === 1) {
        dragging = true;
        startX = e.clientX;
        startY = e.clientY;
        startTx = cam.tx;
        startTy = cam.ty;
        vp.classList.add("dragging");
      } else if (pointers.size === 2) {
        dragging = false;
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

      if (dragging) {
        cam.tx = startTx + (e.clientX - startX);
        cam.ty = startTy + (e.clientY - startY);
        applyCamera();
      }
    });

    const endPointer = e => {
      pointers.delete(e.pointerId);
      if (pointers.size < 2) lastPinchDist = null;
      if (pointers.size === 0) {
        dragging = false;
        vp.classList.remove("dragging");
      }
    };
    vp.addEventListener("pointerup", endPointer);
    vp.addEventListener("pointercancel", endPointer);
  }

  function renderLinearNotes(topics) {
    const container = document.getElementById("topicsContainer");
    const ordered = getOrderedTopics(topics);
    if (!ordered.length) {
      container.innerHTML = `<div class="topic-card"><p style="color:var(--text-muted);">No matching topics found.</p></div>`;
      return;
    }
    container.innerHTML = ordered.map(t => `
      <article class="topic-card ${activeTopicId === t.id ? "focused" : ""}" id="topic-${escapeHtml(t.id)}">
        <div class="topic-head">
          <div>
            <h3>${escapeHtml(t.title)}</h3>
            <div class="meta-row">
              <span class="badge b-date">${escapeHtml(t.date)}</span>
              <span class="badge b-pillar">${escapeHtml(t.pillar)}</span>
              <span class="badge b-src">${escapeHtml(t.cluster || "")}</span>
              ${t.source ? `<span class="badge b-src">Source: ${escapeHtml(t.source)}</span>` : ""}
            </div>
          </div>
          <div style="display:flex;gap:0.45rem;flex-wrap:wrap;">
            <button class="btn" data-open-in-flow="${escapeHtml(t.id)}">Open in Flowchart ↗</button>
            <a class="gemini-btn" href="${escapeHtml(buildGeminiSearchUrl(t))}" target="_blank" rel="noopener">✨ Search in Gemini</a>
            <button class="gemini-btn gemini-btn-ghost" data-notes-gemini="${escapeHtml(t.id)}">Copy &amp; Open Gemini ↗</button>
          </div>
        </div>
        ${t.sections.map(sec => `
          <div class="pt-section">
            <h4>${escapeHtml(sec.heading)}</h4>
            <ul>${sec.bullets.map(b => `<li>${formatBulletHtml(b)}</li>`).join("")}</ul>
          </div>
        `).join("")}
        ${t.question ? `
          <details class="mcq-box">
            <summary>Practice Question (Click to expand)</summary>
            <pre>${escapeHtml(t.question)}</pre>
          </details>
        ` : ""}
      </article>
    `).join("");

    container.querySelectorAll("[data-open-in-flow]").forEach(btn => {
      btn.addEventListener("click", () => {
        setViewMode("flow");
        handleSidebarTopicClick(btn.dataset.openInFlow);
      });
    });
    container.querySelectorAll("[data-notes-gemini]").forEach(btn => {
      btn.addEventListener("click", () => {
        const t = getFilteredTopics().find(x => x.id === btn.dataset.notesGemini);
        if (t) openGeminiAppWithPrompt(t);
      });
    });
  }

  function setViewMode(view) {
    curView = view;
    document.getElementById("viewFlowBtn").classList.toggle("active", curView === "flow");
    document.getElementById("viewNotesBtn").classList.toggle("active", curView === "notes");
    document.getElementById("masterChartCard").classList.toggle("hidden", curView !== "flow");
    document.getElementById("linearNotesPanel").classList.toggle("hidden", curView !== "notes");
    renderView({ fitOnRender: true });
  }

  function renderView(opts = {}) {
    const ws = document.getElementById("subjectWorkspace");
    ws.classList.remove("hidden");
    const topics = getFilteredTopics();
    renderSidebar(topics);

    if (curView === "flow") {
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
        document.querySelectorAll(".mode-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        curMode = btn.dataset.mode;
        activeTopicId = null;
        expandedTopics.clear();
        openDeepNodes.clear();
        expandedMetaNodes.clear();
        if (curMode === "national") curSubj = "Polity";
        if (curMode === "assam") curSubj = "Assam Polity";
        renderSubtabs();
        renderView({ fitOnRender: true });
      });
    });

    document.getElementById("mobileTopicsBtn").addEventListener("click", () => openMobileDrawer(true));
    document.getElementById("drawerBackdrop").addEventListener("click", () => openMobileDrawer(false));

    document.getElementById("searchInput").addEventListener("input", () => {
      renderSubtabs();
      renderView({ fitOnRender: true });
    });
    document.getElementById("viewFlowBtn").addEventListener("click", () => setViewMode("flow"));
    document.getElementById("viewNotesBtn").addEventListener("click", () => setViewMode("notes"));

    document.getElementById("themeToggle").addEventListener("click", () => {
      const cur = document.documentElement.getAttribute("data-theme");
      document.documentElement.setAttribute("data-theme", cur === "dark" ? "light" : "dark");
    });

    document.getElementById("zoomInBtn").addEventListener("click", () => zoomBy(1.18));
    document.getElementById("zoomOutBtn").addEventListener("click", () => zoomBy(0.85));
    document.getElementById("miniZoomIn").addEventListener("click", () => zoomBy(1.18));
    document.getElementById("miniZoomOut").addEventListener("click", () => zoomBy(0.85));
    document.getElementById("zoomResetBtn").addEventListener("click", () => {
      cancelCameraAnim();
      cam.zoom = 1.0;
      applyCamera();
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

    document.addEventListener("keydown", e => {
      if (e.target.closest("input, textarea")) return;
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
        const sb = document.getElementById("topicSidebar");
        if (sb.classList.contains("mobile-open")) {
          openMobileDrawer(false);
          return;
        }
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

  document.addEventListener("DOMContentLoaded", () => {
    initEvents();
    renderSubtabs();
    renderView({ fitOnRender: true });
  });
})();
