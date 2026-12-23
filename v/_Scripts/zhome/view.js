// Home, remastered: greeting, "Continue where you left off", four stat tiles, today's plan, levels and labs.
//   await dv.view("_Scripts/zhome")
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter, esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const I = (n, w) => (window.ZI ? window.ZI(n, w) : "");
  try { await dv.view("_Scripts/game", { silent: true }); } catch (e) {}
  try { if (!window.ocDecks) await dv.view("_Scripts/decks", { silent: true }); } catch (e) {}
  const G = window.ocGame ? await window.ocGame.compute() : { cur: 0, xp: 0, lv: { L: 0, title: "Beginner" }, pbs: [] };
  const [chapters, ep, act, focus, daily, chres] = await Promise.all([rj("_Data/chapters.json", {}), rj("_Data/exam-prep.json", {}), rj("_Data/activity.json", []), rj("_Data/focus.json", []), rj("_Data/daily.json", {}), rj("_Data/challenge-results.json", {})]);
  const T = (ep.topics || {}).OC || {};
  const now = new Date(), ymd = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`, today = ymd(now);
  const h = now.getHours(), greet = h < 5 ? "Still up?" : h < 12 ? "Good morning!" : h < 18 ? "Good afternoon!" : "Good evening!";
  const name = (window.ZName && window.ZName()) || "";
  const dateStr = now.toLocaleDateString("en-GB", { weekday: "long", day: "numeric", month: "long" });

  // streak and XP
  const bestTxt = (G.pbs || []).find(p => p[1] === "Longest streak"); const best = bestTxt ? parseInt(bestTxt[2]) || 0 : 0;
  // cards
  let due = 0, fresh = 0; try { if (window.ocDecks) { const s = window.ocDecks.stats(await window.ocDecks.all()); due = s.due; fresh = s.fresh; } } catch (e) {}
  // minutes this week (answers count 45 s each, plus focus sessions and timed papers)
  const mon = new Date(now); mon.setHours(0, 0, 0, 0); mon.setDate(mon.getDate() - ((mon.getDay() + 6) % 7));
  const wk = (a, b) => Math.round(0.75 * act.filter(x => x.t >= a && x.t < b && !["focus", "paper"].includes(x.k)).length + focus.filter(f => f.t >= a && f.t < b).reduce((s, f) => s + (f.min || 0), 0));
  const minWeek = wk(mon.getTime(), mon.getTime() + 7 * 864e5), minLast = wk(mon.getTime() - 7 * 864e5, mon.getTime());
  // continue: the last chapter page opened
  const nn = n => String(n).padStart(2, "0");
  const COLS = [["Source", "Source Notes"], ["Simple", "Simple Notes"], ["Derivs", "Derivations"], ["Cards", "Flashcards"], ["Questions", "Practice Questions"], ["Paper", "Exam Paper"]];
  const recent = (app.workspace.getLastOpenFiles ? app.workspace.getLastOpenFiles() : []).find(p => /^01 Chapters\/\d\d /.test(p));
  let cn = recent ? parseInt(recent.split("/")[1]) : null;
  if (!cn) { const started = Object.keys(chapters).map(Number).sort((a, b) => a - b).find(n => COLS.some(([c]) => T[`${nn(n)}|${c}`]) && !COLS.every(([c]) => T[`${nn(n)}|${c}`])); cn = started || 1; }
  const ch = chapters[cn] || { title: "Density, forces and springs" }, ticks = COLS.filter(([c]) => T[`${nn(cn)}|${c}`]).length, nxt = COLS.find(([c]) => !T[`${nn(cn)}|${c}`]);
  const pageName = recent ? recent.split("/").pop().replace(/\.md$/, "") : `${nn(cn)} ${nxt ? nxt[1] : "Source Notes"}`;
  const part = cn <= 6 ? "A-level" : cn <= 14 ? "University Year 1" : cn <= 21 ? "University Year 2" : "University Year 3";
  // today's plan
  const dt = daily[today] || {}, dAns = Object.keys(dt.ans || {}).length, dPct = dt.done ? 100 : Math.round(100 * dAns / 10);
  const chToday = Object.values(chres).filter(r => r && r.last && ymd(new Date(r.last)) === today && r.ok).length;
  const ring = (v, col) => { const r = 22, C = 2 * Math.PI * r; return `<div class="zh-ring"><svg viewBox="0 0 52 52" width="52" height="52"><circle cx="26" cy="26" r="${r}" fill="none" stroke="var(--z-acc-soft)" stroke-width="4"/><circle cx="26" cy="26" r="${r}" fill="none" stroke="${col}" stroke-width="4" stroke-linecap="round" stroke-dasharray="${(C * Math.min(1, v / 100)).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 26 26)"/></svg><b>${Math.round(v)}%</b></div>`; };
  const nRev = due + Math.min(fresh, 20);
  const plan = [
    ["Spaced Review", "cards", "g1", "Spaced review", nRev ? `${nRev} cards · ${Math.max(1, Math.round(nRev * 0.3))} min` : "Nothing due · all caught up", nRev ? 0 : 100, "#6c5ce7"],
    ["Daily 10", "target", "g3", "Daily 10", dt.done ? `Done · ${dt.score || 0}/10` : "Mixed questions · 8 min", dPct, "#1f9c74"],
    ["Labs", "flask", "g4", "Lab missions", `${chToday} of 2 solved today · ${Object.values(chres).filter(r => r && r.ok).length} of 23 in all`, Math.min(100, 50 * chToday), "#e08a1e"],
  ];
  const FIELDS = [["A-level Chapters", "layers", "g1", "A-level", "6 chapters · springs to selection"], ["Year 1 Chapters", "cube", "g2", "University Year 1", "Crystals, phases, polymers"],
    ["Year 2 Chapters", "flame", "g4", "University Year 2", "Steels, alloys, failure"], ["Year 3 Chapters", "crack", "g5", "University Year 3", "Plasticity, fracture, function"],
    ["Phase Diagram Lab", "chart", "g3", "Phase Diagram Lab", "Tie lines and microstructures"], ["Tensile Tester", "wave", "g6", "Tensile Tester", "Pull ten materials to failure"],
    ["Unit Cell Viewer", "cube", "g1", "Unit Cell Viewer", "Nine structures in 3D"], ["Materials Chart", "dice", "g2", "Materials Chart", "Pick the best for the job"]];

  const root = dv.container.createDiv({ cls: "zh" });
  root.innerHTML = `
  <div class="zh-hello"><div class="zh-av">${esc((name[0] || "M").toUpperCase())}</div><div><span class="zh-k">${greet}</span><h1>${name ? esc(name) : "Welcome back"}</h1><span class="zh-k">${esc(dateStr)}</span></div></div>
  <div class="zh-top">
    <a class="zh-hero" data-l="${esc(pageName)}">
      <svg class="zh-orbit" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="88" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="1.2" stroke-dasharray="2 6"/><g fill="none" stroke="rgba(255,255,255,.92)" stroke-width="3.2" stroke-linejoin="round"><path d="M100 52 142 76v48l-42 24-42-24V76z"/><path d="M100 100v48M100 100l42-24M100 100 58 76"/></g><g fill="#fff"><circle cx="100" cy="52" r="7"/><circle cx="142" cy="76" r="7"/><circle cx="142" cy="124" r="7"/><circle cx="100" cy="148" r="7"/><circle cx="58" cy="124" r="7"/><circle cx="58" cy="76" r="7"/><circle cx="100" cy="100" r="9"/></g><circle cx="176" cy="62" r="9" fill="#fff" opacity=".85"/><circle cx="30" cy="150" r="5" fill="#fff" opacity=".5"/></svg>
      <span class="zh-k">Continue where you left off</span>
      <h2>${esc(ch.title)}</h2>
      <p>Chapter ${cn} · ${esc(part)} · ${ticks} of 6 study steps done</p>
      <div class="zh-foot"><div class="zh-bar"><span>${Math.round(100 * ticks / 6)}% complete${nxt ? ` · next: ${esc(nxt[1].toLowerCase())}` : " · all done"}</span><div><i style="width:${100 * ticks / 6}%"></i></div></div><span class="zh-play">Continue ${I("play", 14)}</span></div>
    </a>
    <div class="zh-stats">
      <a class="zh-stat" data-l="Quests and Records"><span class="zh-ic">${I("flame", 20)}</span><b>${G.cur}<small>${G.cur === 1 ? "day" : "days"}</small></b><span>Study streak${best ? ` · best ${best}` : ""}</span></a>
      <a class="zh-stat" data-l="Badges"><span class="zh-ic">${I("bolt", 20)}</span><b>${G.xp.toLocaleString()}<small>XP</small></b><span>Level ${G.lv.L} · ${esc(G.lv.title)}</span></a>
      <a class="zh-stat" data-l="Spaced Review"><span class="zh-ic">${I("cards", 20)}</span><b>${nRev}<small>due</small></b><span>Flashcards to review today${due ? "" : fresh ? " (new)" : ""}</span></a>
      <a class="zh-stat" data-l="Progress Report"><span class="zh-ic">${I("star", 20)}</span><b>${minWeek}<small>min</small></b><span>Studied this week${minLast ? ` · ${minWeek >= minLast ? "+" : "−"}${Math.abs(minWeek - minLast)}` : ""}</span></a>
    </div>
  </div>
  <div class="zh-sec"><h2>Today's plan</h2><a data-l="Study Plan">See all</a></div>
  <div class="zh-plan">${plan.map(([l, ic, g, t, s, v, c]) => `<a class="zh-task" data-l="${l}"><span class="zh-ti" style="background:var(--${g})">${I(ic, 24)}</span><div><b>${t}</b><span>${s}</span></div>${ring(v, c)}</a>`).join("")}</div>
  <div class="zh-sec"><h2>Levels and labs</h2><a data-l="Chapters">All chapters</a></div>
  <div class="zh-fields">${FIELDS.map(([l, ic, g, t, s]) => `<a class="zh-f" data-l="${l}"><span class="zh-fi" style="background:var(--${g})">${I(ic, 22)}</span><div><b>${t}</b><span>${s}</span></div></a>`).join("")}</div>`;
  root.querySelectorAll("[data-l]").forEach(a => a.onclick = e => { e.preventDefault(); app.workspace.openLinkText(a.dataset.l, "", false); });
}
