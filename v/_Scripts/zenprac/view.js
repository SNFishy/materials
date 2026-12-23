// Practise hub, StudyZen style: the four ways in, every trainer filtered by group with how much of its pool you've tried, and a quick question.
//   await dv.view("_Scripts/zenprac", {trainers: [[key, page, emoji, about, group, pool], ...], counts: {cards, qbank, papers, minis, trainers}})
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter;
  const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const T = (input && input.trainers) || [], N = (input && input.counts) || {};
  const [trRes, act, qbank, CH] = await Promise.all([rj("_Data/tr-results.json", {}), rj("_Data/activity.json", []), rj("_Data/qbank.json", []), rj("_Data/chapters.json", {})]);
  // gradient tiles with the shell's line icons
  const GR = ["g1", "g2", "g4", "g5", "g3"], I = (id, w) => window.ZI ? window.ZI(id, w) : "";
  const KI = { "t-speed": "bolt", "t-flip": "cards", "t-drill": "target", "t-pure": "triangle", "t-y1": "grad", "t-y2": "grad", "t-y3": "grad", qbank: "target", daily: "star", mini: "clock", mock: "clock", srs: "calendar", redo: "flame", "t-derive": "exam", "t-gaps": "exam", walk: "arrow", "t-define": "book", glossary: "book", "t-examiner": "exam", "t-command": "bookmark",
    "t-constants": "star", "t-higher": "chart", "t-units": "arrow", "t-rearrange": "sigma", "t-scaling": "chart", "t-eqrecall": "sigma", "t-symbols": "sigma", "t-crystal": "cube", "t-alloy": "layers", "t-poly": "wave", "t-fail": "crack", "t-method": "crack" };
  const DEF = { Recall: "cards", Understanding: "compass", Calculation: "calc", "Exam Practice": "paper" };
  const link = (path, inner, cls = "") => `<a class="internal-link ${cls}" data-href="${esc(path)}" href="#/${encodeURI(path)}">${inner}</a>`;
  const mt = s => esc(s).replace(/\$([^$]+)\$/g, (_, m) => { try { return katex.renderToString(m.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&amp;/g, "&"), { throwOnError: false }); } catch (e) { return m; } }).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
  const fmt = n => Number(n || 0).toLocaleString("en-GB");
  const by = {}; for (const a of act) { const x = by[a.k] = by[a.k] || { n: 0, s: 0, sc: 0, q: new Set() }; x.n++; if (a.s != null) { x.s += Number(a.s) || 0; x.sc++; } if (a.q != null) x.q.add(a.q); }
  const GROUPS = ["Recall", "Understanding", "Calculation", "Exam Practice"];
  const GC = { "Recall": 0, "Understanding": 1, "Calculation": 2, "Exam Practice": 3 };
  let tab = localStorage.getItem("oc-prac-tab") || "Recall";
  const root = dv.container.createDiv({ cls: "zp" });
  const big = [["Flashcard Flip", "cards", 0, "Flashcards", `${fmt(N.cards)} cards with spaced review`], ["Question Bank", "target", 4, "Question bank", `${fmt(N.qbank)} exam-style questions`],
    ["Question Drill", "calc", 2, "Calculations", `${fmt(N.drill)} questions with working`], ["Exam Prep", "paper", 3, "Papers", `${fmt(N.papers)} papers, ${fmt(N.minis)} mini papers`]];
  const tile = ([k, page, emo, about, grp, pool]) => {
    const x = by[k] || { n: 0, q: new Set() }, tried = pool ? Math.min(pool, Object.keys(trRes[k] || {}).length || x.q.size || x.n) : x.n;
    return link(page, `<i class="zp-ti" style="background:var(--${GR[GC[grp] || 0]})">${I(KI[k] || DEF[grp], 18)}</i><div><b>${esc(page)}</b><span>${esc(about)}</span><div class="zp-mini"><i style="width:${pool ? Math.min(100, 100 * tried / pool) : 0}%"></i></div><small>${pool ? `${fmt(tried)} of ${fmt(pool)} tried` : `${fmt(x.n)} answers`}</small></div>`, "zp-tr" + (x.n ? "" : " is-new"));
  };
  // a quick question from the bank: multiple choice only
  const mcqs = qbank.filter(q => q.type === "mcq" && q.options && q.options.length >= 3);
  let qi = Math.floor(Math.random() * Math.max(1, mcqs.length)), qn = 1;
  const quick = () => {
    const q = mcqs[qi % mcqs.length]; if (!q) return "";
    const right = "ABCDEFG".indexOf(String(q.answer || "A").trim()[0]);
    return `<div class="zp-q" data-right="${right}"><div class="zp-tags"><span>Chapter ${q.chapter}${CH[q.chapter] ? ` · ${esc(CH[q.chapter].title)}` : ""}</span><span>Multiple choice</span><span>${q.marks || 1} mark${(q.marks || 1) > 1 ? "s" : ""}</span></div>
      <h3>${mt(String(q.q).replace(/\s*\[\d+\]\s*$/, ""))}</h3>
      <div class="zp-opts">${q.options.map((o, i) => `<button class="zp-opt" data-i="${i}"><span class="zp-l">${"ABCDEFG"[i]}</span><span>${mt(o)}</span></button>`).join("")}</div>
      <div class="zp-explain">${mt((q.ms || []).join(" ").replace(/ ✓/g, ""))}</div>
      <div class="zp-qfoot"><span>Question ${qn} · from the Question Bank</span><button class="zp-next">Next question ${I("play", 13)}</button></div></div>`;
  };
  const paint = () => {
    const list = tab === "All" ? T : T.filter(t => t[4] === tab);
    root.innerHTML = `
    <div class="zp-head"><small>Practise</small><h1>Train your way</h1></div>
    <div class="zp-big">${big.map(([p, ic, ci, t, d]) => link(p, `<span class="zp-bi" style="background:var(--${GR[ci]})">${I(ic, 24)}</span><b>${t}</b><span>${d}</span>`, "zp-card")).join("")}</div>
    <div class="zp-sec"><h2>All ${T.length} trainers</h2>${link("All-Time Stats", "Your stats →")}</div>
    <div class="zp-seg">${["All", ...GROUPS].map(g => `<button data-g="${g}" class="${g === tab ? "is-on" : ""}">${g}</button>`).join("")}</div>
    ${tab === "All" ? GROUPS.map(g => `<div class="zp-gh"><h3>${g}</h3><span>${T.filter(t => t[4] === g).length} trainers</span></div><div class="zp-grid">${T.filter(t => t[4] === g).map(tile).join("")}</div>`).join("")
      : `<div class="zp-gh"><h3>${tab}</h3><span>${list.length} trainers</span></div><div class="zp-grid">${list.map(tile).join("")}</div>`}
    ${mcqs.length ? `<div class="zp-sec"><h2>Try one</h2>${link("Daily 10", "Daily 10 →")}</div><div class="zp-qwrap">${quick()}</div>` : ""}`;
  };
  paint();
  root.addEventListener("click", e => {
    const g = e.target.closest("[data-g]"); if (g) { tab = g.dataset.g; localStorage.setItem("oc-prac-tab", tab); paint(); return; }
    const o = e.target.closest(".zp-opt");
    if (o) { const box = o.closest(".zp-q"); if (box.classList.contains("is-done")) return; box.classList.add("is-done"); const r = Number(box.dataset.right);
      box.querySelectorAll(".zp-opt").forEach((b, i) => { if (i === r) b.classList.add("is-ok"); }); if (Number(o.dataset.i) !== r) o.classList.add("is-bad");
      (async () => { try { const a = await rj("_Data/activity.json", []); const q = mcqs[qi % mcqs.length]; a.push({ t: Date.now(), k: "qbank", s: Number(o.dataset.i) === r ? 1 : 0, c: q.chapter, q: q.id }); await ad.write("_Data/activity.json", JSON.stringify(a.slice(-20000))); } catch (x) {} })();
      return; }
    if (e.target.closest(".zp-next")) { qi = Math.floor(Math.random() * mcqs.length); qn++; root.querySelector(".zp-qwrap").innerHTML = quick(); }
  });
}
