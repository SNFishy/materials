// Chapter trainers: 40 activities per chapter in four sets of ten (recall, exam practice, calculate and apply, understand).
// await dv.view("_Scripts/ctrain", {chapter: n})     one chapter
// await dv.view("_Scripts/ctrain", {hub: true})      overview of every chapter, by level
// Data: _Data/ct/NN.json (lib/ctdata.py), the generated questions in _Data/drill/NN.json and the question bank.
// Results: _Data/ctrain.json {"NN:act": {n, ok, runs, best, last}} · misses: _Data/ctmiss.json {"NN": [items]}
const CT_RES = "_Data/ctrain.json", CT_MISS = "_Data/ctmiss.json";
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter;
  const inp = input || {};
  const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const kx = (tex, d) => { try { return window.katex.renderToString(tex, { displayMode: !!d, throwOnError: false, strict: "ignore" }); } catch (e) { return esc(tex); } };
  const math = s => esc(s).replace(/\n/g, "\u0001").replace(/\$\$([^$]+?)\$\$/g, (_, m) => kx(unesc(m), true)).replace(/\$([^$\n]+?)\$/g, (_, m) => kx(unesc(m), false)).replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>").replace(/\u0001/g, "<br>");
  const unesc = s => s.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&amp;/g, "&");
  const texIn = s => s.replace(/\$\$([^$]+?)\$\$/g, (_, m) => kx(unesc(m), true)).replace(/\$([^$\n]+?)\$/g, (_, m) => kx(unesc(m)));
  const readJ = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const writeJ = async (p, v) => { if (!(await ad.exists("_Data"))) await ad.mkdir("_Data"); await ad.write(p, JSON.stringify(v)); };
  const ocAct = async (k, s, c) => { const a = await readJ("_Data/activity.json", []); a.push({ t: Date.now(), k, s, c }); await writeJ("_Data/activity.json", a.slice(-20000)); };
  const nn = n => String(n).padStart(2, "0");
  const rnd = a => a[Math.floor(Math.random() * a.length)];
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const uniq = a => [...new Set(a)];
  const STOP = new Set("the and for that this with from into are was were has have its their them then than when what which where while will would there these those each also only more most such been being does doing over under about after before between because other some very much many used uses using your you can could should must may might not but any all one two three four five per via how why who whom it's it is be as at by of on in to or an a".split(" "));
  const words = s => String(s).toLowerCase().replace(/\$[^$]*\$/g, " ").replace(/[^a-z0-9θωτσ\s-]/g, " ").split(/\s+/).filter(w => w.length > 3 && !STOP.has(w));
  const stem = w => w.replace(/(ing|ed|es|s|ly)$/, "");
  const nums = s => (String(s).match(/-?\d+(?:\.\d+)?/g) || []).filter(x => !/^[0-9]$/.test(x) || true);
  const keyHit = (pt, ans) => { const pn = nums(pt.replace(/\$[^$]*\$/g, " ")), an = new Set(nums(ans)); if (pn.length && pn.slice(-2).every(x => an.has(x))) return true; const k = uniq(words(pt).map(stem)); if (!k.length) return false; const a = new Set(words(ans).map(stem)); return k.filter(w => a.has(w)).length / k.length >= (k.length <= 2 ? 1 : 0.5); };
  const normT = s => String(s).toLowerCase().replace(/\(.*?\)/g, "").replace(/[^a-z0-9]/g, "");
  const strip = s => String(s).replace(/\s*\[\d+\]\s*$/, "").trim();
  const FIELDS = ["A-level", "University Year 1", "University Year 2", "University Year 3"];
  const CATS = [["recall", "🧠", "Recall", "Remember the facts, terms and cards"], ["exam", "📝", "Exam practice", "Exam-style questions, marked like a paper"], ["calc", "🧮", "Calculate and apply", "Numbers, formulas and units"], ["think", "🔍", "Understand", "Spot mistakes, explain, connect ideas"]];
  const chapters = await readJ("_Data/chapters.json", {});

  // ---------------------------------------------------------------- hub: every chapter at a glance
  if (inp.hub) {
    const res = await readJ(CT_RES, {});
    const root = dv.container.createDiv({ cls: "ot ct" });
    const by = {};
    for (const k of Object.keys(res)) { const [c] = k.split(":"); (by[+c] = by[+c] || []).push(res[k]); }
    const tried = Object.values(by).reduce((s, a) => s + a.length, 0), n = Object.values(res).reduce((s, r) => s + r.n, 0), ok = Object.values(res).reduce((s, r) => s + r.ok, 0);
    root.innerHTML = `<div class="ot-stats"><div class="ot-stat"><b>${Object.keys(chapters).length * 40}</b><span>chapter trainers</span></div><div class="ot-stat"><b>${tried}</b><span>tried</span></div><div class="ot-stat"><b>${n}</b><span>questions answered</span></div><div class="ot-stat"><b>${n ? Math.round(100 * ok / n) + "%" : "–"}</b><span>accuracy</span></div></div>`;
    for (const f of FIELDS.keys()) {
      const list = Object.entries(chapters).filter(([, c]) => c.level === f);
      if (!list.length) continue;
      root.createEl("h3", { cls: "ct-fh", text: FIELDS[f] });
      const g = root.createDiv({ cls: "ct-hub" });
      for (const [k, c] of list) {
        const a = by[+k] || [], pct = Math.round(100 * a.length / 40);
        const el = g.createEl("a", { cls: "ct-hc internal-link", attr: { href: `${nn(k)} Trainers`, "data-href": `${nn(k)} Trainers` } });
        el.innerHTML = `<span class="ct-hn">${nn(k)}</span><span class="ct-ht">${esc(c.title)}</span><span class="ct-hm"><i style="width:${pct}%"></i></span><small>${a.length}/40</small>`;
        el.onclick = e => { e.preventDefault(); app.workspace.openLinkText(`${nn(k)} Trainers`, "", false); };
      }
    }
    return;
  }

  // ---------------------------------------------------------------- one chapter
  const CH = inp.chapter, KEY = nn(CH);
  const D = await readJ(`_Data/ct/${KEY}.json`, null);
  if (!D) { dv.container.createEl("p", { text: "Trainer data is missing for this chapter." }); return; }
  const qbAll = await readJ("_Data/qbank.json", []);
  const QB = qbAll.filter(q => q.chapter === CH);
  const PR = (await readJ(`_Data/q/${KEY}.json`, [])).filter(q => q.g !== "True or false");
  if (!window.ocMath) { try { await dv.view("_Scripts/mathcheck"); } catch (e) {} }
  // the generated questions: "ans" is TeX such as 8.31\\ \\text{MPa}, so the unit is what follows the first "\\ "
  const DR = (await readJ(`_Data/drill/${KEY}.json`, [])).map(g => { const k = (g.ans && typeof g.ans === "string") ? g.ans.indexOf("\\ ") : -1; return g.k === "mcq" ? { q: g.q, choices: g.opts, ans: g.opts[g.ans], ex: g.ex, t: g.tag }
    : { q: g.q, num: g.chk && g.chk.v, chk: g.chk, tex: g.ans, unit: k > 0 ? g.ans.slice(k + 2) : "", ex: (g.work || []).join("\n"), t: g.tag }; });
  // neighbours at the same level (for wrong options and "which chapter?") and one chapter from another level (odd one out)
  const fieldCh = Object.keys(chapters).map(Number).filter(n => chapters[n].level === D.level && n !== CH);
  const near = fieldCh.sort((a, b) => Math.abs(a - CH) - Math.abs(b - CH)).slice(0, 6);
  const NB = (await Promise.all(near.map(n => readJ(`_Data/ct/${nn(n)}.json`, null)))).filter(Boolean);
  const otherCh = Object.keys(chapters).map(Number).filter(n => chapters[n].level !== D.level);
  const OF = await readJ(`_Data/ct/${nn(otherCh[(CH * 7) % otherCh.length])}.json`, { cards: [], defs: [], title: "" });

  // fact pools
  const facts = [...D.defs.map(([t, d]) => ({ t, d })), ...D.cards.filter(c => c[0].length < 90 && c[1].length < 220).map(([q, a]) => ({ t: q, d: a, card: 1 }))];
  const defs = D.defs.length >= 4 ? D.defs.map(([t, d]) => ({ t, d })) : facts;
  const nbDefs = NB.flatMap(c => c.defs.map(([t, d]) => ({ t, d, ch: c.n, title: c.title })));
  const nbCards = NB.flatMap(c => c.cards.map(([q, a]) => ({ t: q, d: a, ch: c.n, title: c.title })));
  const bullets = D.notes.flatMap(s => s.b.map(b => ({ h: s.h, b })));
  const nbBullets = NB.flatMap(c => c.notes.flatMap(s => s.b.map(b => ({ h: s.h, b, ch: c.n, title: c.title }))));
  const eqns = D.eqns.filter(e => e.tex), nbEqns = NB.flatMap(c => c.eqns.filter(e => e.tex));
  const allEqns = eqns.length >= 2 ? eqns : eqns.concat(nbEqns);
  const syms = allEqns.flatMap(e => e.syms.map(([s, m]) => ({ s, m, e: e.n })));
  const mcqH = QB.filter(q => q.type === "mcq"), mcqAll = QB.filter(q => q.type === "mcq");
  const writ = QB.filter(q => q.type !== "mcq" && q.type !== "calc");
  const genNum = DR.filter(g => g.num != null && isFinite(g.num)), genMc = DR.filter(g => g.choices && g.choices.length > 1);
  const numItem = g => ({ type: "num", q: g.q, a: g.num, chk: g.chk, tex: g.tex, unit: g.unit, ex: g.ex, tag: g.t });
  const pickD = (pool, n, avoid, key = "d") => shuffle(uniq(pool.map(x => x[key]).filter(x => x && !avoid.includes(x)))).slice(0, n);

  // item builders: every builder returns one item or null
  const mc = (q, right, wrong, ex, extra) => { wrong = uniq(wrong).filter(w => w !== right).slice(0, 3); if (!wrong.length) return null; const ch = shuffle([right, ...wrong]); return Object.assign({ type: "mc", q, choices: ch, ans: ch.indexOf(right), ex }, extra || {}); };
  const qbMC = q => { const i = "ABCD".indexOf(q.answer); const ch = q.options.map((o, k) => ({ o, k })); const sh = shuffle(ch); return { type: "mc", q: strip(q.q), choices: sh.map(x => x.o), ans: sh.findIndex(x => x.k === i), ex: (q.ms || []).join(" "), marks: 1 }; };
  const qbWritten = q => ({ type: "written", q: strip(q.q), points: (q.ms || []).map(p => p.replace(/\s*✓\s*$/, "")), marks: q.marks || (q.ms || []).length || 1, ex: q.guidance || "" });
  const fmtNum = (x, unit) => { const a = Math.abs(x); let t; if (a === 0) t = "0"; else if (a >= 1e5 || a < 1e-3) { const [m, e] = x.toExponential(2).split("e"); t = `${+m}\\times10^{${+e}}`; } else t = String(+x.toPrecision(3)); return `$${t}${unit ? "\\ " + unit : ""}$`; };
  const pracSplit = p => { const i = p.md.indexOf("> [!mine]"); const q = (i >= 0 ? p.md.slice(0, i) : p.md).trim(); const sol = i >= 0 ? p.md.slice(i).split("\n").slice(1).map(l => l.replace(/^> ?/, "")).join("\n").trim() : ""; return { q: strip(q), sol: sol.replace(/^- /gm, "• ").replace(/ ✓/g, "") }; };

  const B = {
    // RECALL
    flip: () => { const c = rnd(D.cards); return { type: "self", q: c[0], back: c[1], tag: c[2] }; },
    cardmc: () => { const c = rnd(D.cards); return mc(c[0], c[1], pickD(D.cards.map(x => ({ d: x[1] })).concat(nbCards), 3, [c[1]]), "", { tag: c[2] }); },
    revcard: () => { const c = rnd(D.cards); return mc(`Which question does this answer?<div class="ct-quote">${esc(c[1])}</div>`, c[0], pickD(D.cards.map(x => ({ d: x[0] })).concat(nbCards.map(x => ({ d: x.t }))), 3, [c[0]]), "", { raw: 1 }); },
    termdef: () => { const f = rnd(defs); return mc(`What does **${f.t}** mean?`, f.d, pickD(defs.concat(nbDefs), 3, [f.d]), ""); },
    defterm: () => { const f = rnd(defs); return mc(`Which term matches?<div class="ct-quote">${esc(f.d)}</div>`, f.t, pickD(defs.concat(nbDefs), 3, [f.t], "t"), "", { raw: 1 }); },
    typeterm: () => { const f = rnd(defs); const t = f.t.replace(/\s*\(.*?\)\s*/g, " ").trim(); const ab = (f.t.match(/\(([^)]+)\)/) || [])[1]; return { type: "text", q: `Type the term:<div class="ct-quote">${esc(f.d)}</div>`, raw: 1, accept: [f.t, t, ab].filter(Boolean), hint: `${t.length} letters, starts with “${t[0]}”` }; },
    truefalse: () => { const f = rnd(defs); const real = Math.random() < 0.5; const d = real ? f.d : (pickD(defs.concat(nbDefs), 1, [f.d])[0] || f.d); const isT = d === f.d; return { type: "mc", q: `True or false?<div class="ct-quote"><b>${esc(f.t)}</b>: ${esc(d)}</div>`, raw: 1, choices: ["True", "False"], ans: isT ? 0 : 1, keep: 1, ex: isT ? "" : `${f.t} actually means: ${f.d}` }; },
    match: () => { const pool = shuffle(defs.length >= 4 ? defs : facts).slice(0, 4); if (pool.length < 3) return null; return { type: "match", q: "Match each term to its meaning.", pairs: pool.map(f => [f.t, f.d]) }; },
    gap: () => { const b = rnd(bullets.filter(x => words(x.b.replace(/\$[^$]*\$/g, "")).length >= 3)); if (!b) return null; const ws = uniq(b.b.replace(/\$[^$]*\$/g, " ").match(/[A-Za-z][A-Za-z-]{4,}/g) || []).filter(w => !STOP.has(w.toLowerCase())); if (!ws.length) return null; const w = ws.sort((a, c) => c.length - a.length)[Math.floor(Math.random() * Math.min(3, ws.length))]; const others = uniq(bullets.concat(nbBullets).flatMap(x => x.b.replace(/\$[^$]*\$/g, " ").match(/[A-Za-z][A-Za-z-]{4,}/g) || [])).filter(x => x.toLowerCase() !== w.toLowerCase() && !STOP.has(x.toLowerCase())); return mc(`Fill the gap (${b.h}):<div class="ct-quote">${math(b.b.replace(new RegExp("\\b" + w + "\\b"), "_____"))}</div>`, w, shuffle(others).slice(0, 3), "", { raw: 1 }); },
    speed: () => B.cardmc() || B.termdef(),
    // EXAM
    mcqh: () => { const q = rnd(mcqH.length ? mcqH : mcqAll); return q ? qbMC(q) : null; },
    mcqall: () => { const q = rnd(mcqAll); return q ? qbMC(q) : null; },
    written: () => { const q = rnd(writ); if (q) return qbWritten(q); const p = rnd(PR); if (!p) return null; const s = pracSplit(p); return { type: "self", q: s.q, back: s.sol, md: 1 }; },
    worked: () => { const p = rnd(PR); if (!p) return B.written(); const s = pracSplit(p); return { type: "self", q: s.q, back: s.sol, md: 1, tag: p.g }; },
    calcpaper: () => { const g = rnd(genNum); if (g) return numItem(g); const q = rnd(writ); return q ? qbWritten(q) : null; },
    timed: () => B.mcqall(),
    hard: () => { const pool = QB.filter(q => q.level >= 2 && q.type !== "calc"); const q = rnd(pool.length ? pool : QB); return q.type === "mcq" ? qbMC(q) : qbWritten(q); },
    pickans: () => { const g = rnd(genNum); if (!g) return B.mcqall(); const right = `$${g.tex}$`; const wrong = [g.num * 10, g.num / 10, g.num * 2, g.num / 2, g.num * 1.5].map(x => fmtNum(x, g.unit)); return mc(g.q, right, shuffle(wrong), g.ex, { tag: g.t }); },
    minitest: () => Math.random() < 0.6 ? B.mcqall() : (B.written() || B.mcqall()),
    redo: null, // filled from misses
    // CALCULATE AND APPLY
    gen: null, // generator trainers (lib)
    seeded: () => { const g = rnd(genNum); return g ? numItem(g) : null; },
    estimate: () => { const g = rnd(genNum); if (!g || !g.num) return null; const c = [`$${g.tex}$`, ...[g.num * 10, g.num / 10, g.num * 100].map(x => fmtNum(x, g.unit))]; return mc(`Estimate first. Which is the right order of magnitude?<div class="ct-quote">${math(g.q)}</div>`, c[0], c.slice(1), g.ex, { raw: 1 }); },
    units: () => { const pool = genNum.filter(g => g.unit); const g = rnd(pool); if (!g) return null; const hid = g.q.replace(/\s+in (?:[^\s.?()]+)(?=[.?]| \()/, ""); const us = uniq(D.units.concat(NB.flatMap(c => c.units)).filter(u => u && u !== g.unit)); return mc(`Which unit fits this answer best?<div class="ct-quote">${math(hid)}</div>`, `$${g.unit}$`, shuffle(us).slice(0, 3).map(u => `$${u}$`), g.ex, { raw: 1 }); },
    quick: () => B.seeded(),
    genmc: () => { const g = rnd(genMc); if (!g) return B.pickans(); return mc(g.q, g.ans, g.choices.filter(c => c !== g.ans), g.ex, { tag: g.t }); },
    checkans: () => { const g = rnd(genNum); if (!g || !g.num) return null; const ok = Math.random() < 0.5; const shown = ok ? g.num : g.num * rnd([1.5, 0.5, 10, 0.1, 2]); return { type: "mc", q: `A student’s answer is ${ok ? kx(g.tex) : math(fmtNum(shown, g.unit))}. Is it right?<div class="ct-quote">${math(g.q)}</div>`, raw: 1, choices: ["Right", "Wrong"], ans: ok ? 0 : 1, keep: 1, ex: `The answer is $${g.tex}$.\n${g.ex}` }; },
    formula: () => { const e = rnd(allEqns); if (!e || allEqns.length < 2) return null; return mc(`Which formula is **${e.n}**?`, `$$${e.tex}$$`, shuffle(allEqns.concat(nbEqns).filter(x => x.n !== e.n)).map(x => `$$${x.tex}$$`).slice(0, 3), e.use); },
    whichf: () => { const pool = allEqns.filter(e => e.use); const e = rnd(pool); if (!e || allEqns.length < 2) return null; return mc(`Which formula do you reach for? <i>${esc(e.use)}</i>`, e.n, allEqns.concat(nbEqns).map(x => x.n).filter(x => x !== e.n), `$$${e.tex}$$`, { raw: 1 }); },
    symbol: () => { const s = rnd(syms); if (!s || syms.length < 2) return null; return mc(`In ${esc(s.e)}, what does ${math(s.s)} stand for?`, s.m, syms.concat(nbEqns.flatMap(e => e.syms.map(([a, m]) => ({ m })))).map(x => x.m), "", { raw: 1 }); },
    // UNDERSTAND
    mistake: () => { const m = rnd(D.mistakes.concat(NB.flatMap(c => c.mistakes))); if (!m) return null; const ok = shuffle(bullets.filter(b => !/\$/.test(b.b) && b.b.length < 160)).slice(0, 3).map(b => b.b); return mc("Three of these are correct. Which one is a common mistake?", m[0], ok, `The correct version: ${m[1]}`); },
    oddone: () => { const ins = shuffle(defs).slice(0, 3).map(f => f.t); const here = new Set(D.defs.map(d => d[0].toLowerCase())); const out = rnd((OF.defs.length ? OF.defs.map(d => d[0]) : OF.cards.map(c => c[0])).filter(t => !here.has(t.toLowerCase()))); if (ins.length < 3 || !out) return null; const ch = shuffle([...ins, out]); return { type: "mc", q: `Odd one out: which does <b>not</b> belong in ${esc(D.title)}?`, raw: 1, choices: ch, ans: ch.indexOf(out), ex: `“${out}” comes from ${OF.title}.` }; },
    section: () => { if (D.notes.length < 2) return B.whichch(); const b = rnd(bullets); return mc(`Which part of the notes does this belong to?<div class="ct-quote">${math(b.b)}</div>`, b.h, D.notes.map(s => s.h), "", { raw: 1 }); },
    explain: () => { const c = rnd(D.cards.filter(x => x[1].length > 25)) || rnd(D.cards); return { type: "written", q: `Explain in your own words: ${c[0]}`, points: c[1].split(/;|\. (?=[A-Z])/).map(s => s.trim()).filter(s => s.length > 3).slice(0, 3), marks: Math.min(3, Math.max(1, c[1].split(/;|\. (?=[A-Z])/).filter(s => s.trim().length > 3).length)), ex: c[1] }; },
    thisthat: () => { const [a, b] = shuffle(defs).slice(0, 2); if (!b) return null; const f = rnd([a, b]); return { type: "mc", q: `This or that?<div class="ct-quote">${esc(f.d)}</div>`, raw: 1, choices: [a.t, b.t], ans: f === a ? 0 : 1, keep: 1, ex: "" }; },
    blurt: () => { const s = rnd(D.notes); if (!s) return null; return { type: "blurt", raw: 1, q: `Blurt it: write everything you remember about <b>${esc(s.h)}</b>.`, points: s.b }; },
    whichch: () => { if (!NB.length) return null; const pool = [...facts.map(f => Object.assign({ ch: CH, title: D.title }, f)), ...nbDefs, ...nbCards]; const f = rnd(pool); return mc(`Which chapter is this from?<div class="ct-quote"><b>${esc(f.t)}</b>: ${esc(f.d)}</div>`, f.title, [D.title, ...NB.map(c => c.title)], "", { raw: 1 }); },
    explgap: () => { const q = rnd(mcqH.filter(q => (q.ms || []).join(" ").length > 40)); if (!q) return B.gap(); const t = q.ms.join(" "); const ws = uniq(t.replace(/\$[^$]*\$/g, " ").match(/[A-Za-z][A-Za-z-]{4,}/g) || []).filter(w => !STOP.has(w.toLowerCase())); if (!ws.length) return B.gap(); const w = rnd(ws); const others = uniq(mcqAll.flatMap(x => (x.ms || []).join(" ").match(/[A-Za-z][A-Za-z-]{4,}/g) || [])).filter(x => x.toLowerCase() !== w.toLowerCase()); return mc(`Complete the explanation for: <i>${esc(strip(q.q))}</i><div class="ct-quote">${esc(t.replace(new RegExp("\\b" + w + "\\b"), "_____"))}</div>`, w, shuffle(others).slice(0, 3), "", { raw: 1 }); },
    intruder: () => { const pool = QB.filter(q => (q.ms || []).length >= 2 && q.type !== "mcq"); const q = rnd(pool.filter(q => q.type !== "calc").length ? pool.filter(q => q.type !== "calc") : pool); if (!q) return B.mistake(); const other = rnd(qbAll.filter(x => x.chapter !== CH && (x.ms || []).length >= 2 && x.type !== "mcq" && x.type !== "calc")); if (!other) return null; const bad = rnd(other.ms).replace(/\s*✓\s*$/, ""); const good = q.ms.map(p => p.replace(/\s*✓\s*$/, "")).slice(0, 3); const ch = shuffle([...good, bad]); return { type: "mc", q: `Which line is <b>not</b> a mark-scheme point for this question?<div class="ct-quote">${math(strip(q.q))}</div>`, raw: 1, choices: ch, ans: ch.indexOf(bad), ex: "" }; },
    mixed: null,
  };

  // one line icon per activity (engine icon set); g0, g1... are the chapter's own question types
  if (!window.ocIcon) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
  const IC = {"flip": "cards", "cardmc": "help", "revcard": "swap", "termdef": "book-open", "defterm": "type", "typeterm": "pen", "truefalse": "tf", "match": "link", "gap": "gap", "speed": "zap", "mcqh": "help", "mcqall": "layers", "written": "file-text", "worked": "clipboard", "calcpaper": "calculator", "timed": "clock", "hard": "flame", "pickans": "target", "minitest": "flask", "redo": "rotate", "genmix": "dice", "formula": "sigma", "whichf": "search", "symbol": "omega", "units": "scale", "estimate": "trending", "checkans": "check", "genmc": "puzzle", "quick": "zap", "calcmcq": "help", "calcwr": "pen", "stretch": "flame", "applywr": "file-text", "process": "order", "mistake": "bug", "oddone": "odd", "section": "map", "explain": "chat", "thisthat": "updown", "blurt": "bulb", "whichch": "library", "explgap": "puzzle", "intruder": "stamp", "mixed": "dice"};
  const ico = a => window.ocIcon ? window.ocIcon(IC[a.id] || "calculator", 18) : a.ic;
  // the 40 activities
  const A = [];
  const add = (cat, id, ic, name, desc, build, opt) => A.push(Object.assign({ cat, id, ic, name, desc, build }, opt || {}));
  add("recall", "flip", "🃏", "Flashcard flip", "See the card, recall it, flip and rate yourself", B.flip);
  add("recall", "cardmc", "🎴", "Card quiz", "Pick the right answer to each card", B.cardmc);
  add("recall", "revcard", "🔄", "Reverse cards", "Answer shown: which card is it?", B.revcard);
  add("recall", "termdef", "📖", "Term → meaning", "Pick the definition", B.termdef);
  add("recall", "defterm", "🔤", "Meaning → term", "Pick the term", B.defterm);
  add("recall", "typeterm", "⌨️", "Type the term", "Spell it from memory", B.typeterm);
  add("recall", "truefalse", "⚖️", "True or false", "Is the definition right?", B.truefalse);
  add("recall", "match", "🔗", "Match-up", "Pair terms with meanings", B.match, { len: 4 });
  add("recall", "gap", "✏️", "Fill the gap", "Missing word from the notes", B.gap);
  add("recall", "speed", "⚡", "60-second blitz", "As many as you can in a minute", B.speed, { time: 60, len: 40 });
  add("exam", "mcqh", "❓", "MCQ sprint", "Hand-written exam multiple choice", B.mcqh);
  add("exam", "mcqall", "🗂️", "Full MCQ bank", "Every multiple-choice question for this chapter", B.mcqall);
  add("exam", "written", "📝", "Written answers", "Type it, auto-marked against the mark scheme", B.written, { len: 5 });
  add("exam", "worked", "📐", "Worked problems", "Solve on paper, then check the worked solution", B.worked, { len: 5 });
  add("exam", "calcpaper", "🧾", genNum.length ? "Calculation section" : "Long answers", genNum.length ? "Exam calculations, typed answer" : "Exam written answers", B.calcpaper);
  add("exam", "timed", "⏱️", "Timed section", "8 questions in 6 minutes", B.timed, { time: 360, len: 8 });
  add("exam", "hard", "🔥", "Hard questions", "Higher-level questions only", B.hard, { len: 6 });
  add("exam", "pickans", "🎯", "Pick the right answer", "Spot the correct final answer", B.pickans);
  add("exam", "minitest", "🧪", "Mini test", "Mixed MCQ and written, scored", B.minitest, { len: 8 });
  add("exam", "redo", "🔁", "Redo my mistakes", "Everything you got wrong in this chapter", null, { redo: 1 });
  // calculate and apply: generator trainers first, then the rest until there are ten
  const calc = [];
  const byT = {}; for (const g of DR) (byT[g.t] = byT[g.t] || []).push(g);
  const topics = D.topics.filter(t => (byT[t] || []).length >= 5).slice(0, 5);
  const fromT = t => () => { const g = rnd(byT[t]); return g.num != null ? numItem(g) : mc(g.q, g.ans, g.choices.filter(c => c !== g.ans), g.ex, { tag: g.t }); };
  topics.forEach((t, k) => calc.push(["g" + k, "⚙️", t, `${byT[t].length} generated questions`, fromT(t)]));
  if (topics.length > 1) calc.push(["genmix", "🔀", "Mixed calculator", "All this chapter’s question types at random", () => fromT(rnd(topics))()]);
  const calcRest = [["formula", "∑", "Name → formula", "Pick the right formula", B.formula, allEqns.length >= 2],
    ["whichf", "🧭", "Which formula?", "Match the job to the formula", B.whichf, allEqns.filter(e => e.use).length >= 2], ["symbol", "🔣", "What’s that symbol?", "Meaning of each symbol", B.symbol, syms.length >= 2],
    ["units", "📏", "Units check", "Which unit does it come out in?", B.units, genNum.some(g => g.unit)], ["estimate", "🔭", "Order of magnitude", "Estimate before you calculate", B.estimate, genNum.length],
    ["checkans", "🧐", "Check the answer", "Is the student right?", B.checkans, genNum.length], ["genmc", "🛠️", "Apply it", "Applied multiple choice", B.genmc, genMc.length || genNum.length],
    ["quick", "⚡", "Quick-fire numbers", "Two minutes of calculations", B.quick, genNum.length, { time: 120, len: 30 }]];
  for (const [id, ic, name, desc, b, okk, opt] of calcRest) if (okk && calc.length < 10) calc.push([id, ic, name, desc, b, opt]);
  const fill = [["calcmcq", "🧷", "Applied MCQs", "Exam multiple choice on using the ideas", B.mcqall], ["calcwr", "🖊️", "Show your working", "Worked problem, self-marked", B.worked, { len: 5 }],
    ["stretch", "🔥", "Stretch questions", "The hardest questions for this chapter", B.hard, { len: 6 }],
    ["applywr", "📐", "Apply it in writing", "Written answers, auto-marked", B.written, { len: 5 }], ["process", "🪜", "Process check", "Steps and settings from the cards", B.cardmc]];
  for (const [id, ic, name, desc, b, opt] of fill) if (calc.length < 10) calc.push([id, ic, name, desc, b, opt]);
  for (const [id, ic, name, desc, b, opt] of calc.slice(0, 10)) add("calc", id, ic, name, desc, b, opt);
  add("think", "mistake", "🚫", "Spot the mistake", "Find the common error", B.mistake);
  add("think", "oddone", "🧩", "Odd one out", "Which term doesn’t belong?", B.oddone);
  add("think", "section", "🗺️", "Where does it go?", "Place each point in the notes", B.section);
  add("think", "explain", "💬", "Explain it", "Written, auto-marked on key points", B.explain, { len: 5 });
  add("think", "thisthat", "↔️", "This or that", "Two similar terms: which one?", B.thisthat);
  add("think", "blurt", "🧠", "Blurt it", "Write all you know, then tick it off", B.blurt, { len: 3 });
  add("think", "whichch", "📚", "Which chapter?", "Link ideas across the level", B.whichch);
  add("think", "explgap", "🧷", "Complete the explanation", "Finish the mark-scheme reasoning", B.explgap);
  add("think", "intruder", "🕵️", "Mark-scheme intruder", "Which point doesn’t earn a mark?", B.intruder);
  add("think", "mixed", "🎲", "Mixed bag", "A bit of everything above", null, { mixed: 1 });
  try { localStorage.setItem("ct-acts-" + KEY, JSON.stringify(A.map(a => [a.cat, a.id, a.ic, a.name]))); } catch (e) {}

  let res = await readJ(CT_RES, {});
  const rk = a => `${KEY}:${a.id}`;
  const root = dv.container.createDiv({ cls: "ot et ct" });
  const stats = root.createDiv({ cls: "ot-stats" });
  const body = root.createDiv();
  const drawStats = () => {
    const mine = A.map(a => res[rk(a)]).filter(Boolean);
    const n = mine.reduce((s, r) => s + r.n, 0), ok = mine.reduce((s, r) => s + r.ok, 0);
    stats.innerHTML = `<div class="ot-stat"><b>${mine.length}<small>/${A.length}</small></b><span>trainers tried</span></div><div class="ot-stat"><b>${n}</b><span>questions answered</span></div><div class="ot-stat"><b>${n ? Math.round(100 * ok / n) + "%" : "–"}</b><span>accuracy</span></div><div class="ot-stat"><b>${mine.filter(r => (r.best || 0) >= 80).length}</b><span>scored 80%+</span></div>`;
  };
  let cat = localStorage.getItem("mat:ct-cat") || "all";
  const drawPicker = () => {
    drawStats();
    body.innerHTML = "";
    const bar = body.createDiv({ cls: "ot-panel ot-row et-bar" });
    for (const [c, ic, nm] of [["all", "✨", "All 40"], ...CATS]) {
      const b = bar.createEl("button", { cls: "ot-chip" + (cat === c ? " is-on" : "") });
      b.innerHTML = c === "all" ? `${ic} ${nm}` : `${ic} ${nm} <span>${A.filter(a => a.cat === c).length}</span>`;
      b.onclick = () => { cat = c; localStorage.setItem("mat:ct-cat", c); drawPicker(); };
    }
    for (const [c, ic, nm, about] of CATS) {
      if (cat !== "all" && cat !== c) continue;
      const list = A.filter(a => a.cat === c);
      const done = list.filter(a => res[rk(a)]).length;
      const sec = body.createDiv({ cls: "ct-sec ct-" + c });
      sec.innerHTML = `<div class="ct-sh"><span class="ct-si">${ic}</span><div><b>${nm}</b><small>${about}</small></div><span class="ct-sc">${done}/${list.length}</span></div>`;
      const tiles = sec.createDiv({ cls: "et-tiles ct-tiles" });
      for (const a of list) {
        const r = res[rk(a)];
        const el = tiles.createDiv({ cls: "et-tile ct-tile" });
        const nm2 = a.name;
        el.innerHTML = `<div class="et-tile-h"><span class="et-ic">${ico(a)}</span><b>${esc(nm2)}</b></div><div class="et-tile-d">${esc(a.desc)}${a.time ? ` · ${a.time >= 120 ? a.time / 60 + " min" : a.time + " s"}` : ""}</div>
          <div class="et-tile-f"><div class="et-meter"><i style="width:${r ? r.best || 0 : 0}%"></i></div><span>${r ? `best ${r.best || 0}% · ${r.runs || 0}×` : "new"}</span></div>`;
        el.onclick = () => start(a);
      }
    }
  };
  const numOK = (v, it) => { try { return !!window.ocMath.check(String(v), it.chk).ok; } catch (e) { return false; } };

  const makeItem = async a => {
    for (let k = 0; k < 12; k++) {
      let it = null;
      if (a.mixed) { const others = A.filter(x => x.build && !x.mixed); it = rnd(others).build(); }
      else if (a.redo) { const m = (await readJ(CT_MISS, {}))[KEY] || []; it = m.length ? Object.assign({}, rnd(m)) : B.mcqall(); }
      else it = a.build();
      if (it) return it;
    }
    return { type: "self", q: "Nothing to ask here yet for this chapter. Try another trainer.", back: "" };
  };

  // ---------------------------------------------------------------- runner
  const start = async a => {
    const LEN = a.len || 10, T0 = Date.now();
    let i = 0, score = 0, streak = 0, bestStreak = 0, cur = null, answered = false, timer = null, over = false;
    const log = [];
    let redoNote = "";
    if (a.redo) { const m = (await readJ(CT_MISS, {}))[KEY] || []; redoNote = m.length ? `${m.length} saved mistakes` : "No mistakes saved yet, so here are questions from the bank"; }
    const title = a.name;
    const left = () => a.time ? Math.max(0, a.time - Math.floor((Date.now() - T0) / 1000)) : null;
    const next = async () => { cur = await makeItem(a); answered = false; draw(); };
    const header = () => `<div class="et-top"><button class="ot-btn et-back">← ${a.cat === "calc" ? "Trainers" : "All trainers"}</button><b class="et-title">${esc(title)}</b>${cur && cur.tag && cur.tag !== title ? `<span class="et-pill">${esc(cur.tag)}</span>` : ""}${a.time ? `<span class="et-pill ct-clock">⏱ ${left()} s</span>` : ""}<span class="et-score">${score}/${i}</span>${streak >= 3 ? `<span class="et-pill is-hot">🔥 ${streak}</span>` : ""}</div>
      ${a.time && a.len > 10 ? "" : `<div class="et-prog">${Array.from({ length: LEN }, (_, k) => `<i class="${k < log.length ? (log[k].ok ? "ok" : "no") : k === i ? "cur" : ""}"></i>`).join("")}</div>`}${redoNote && i === 0 ? `<div class="ot-muted">${esc(redoNote)}</div>` : ""}`;
    const H = (it, x) => it.html ? String(x == null ? "" : x).replace(/\$\$([^$]+?)\$\$/g, (_, m) => kx(m, true)).replace(/\$([^$\n]+?)\$/g, (_, m) => kx(m)) : math(x);
    const qhtml = it => it.html ? H(it, it.q) : it.raw ? (it.q.includes("<") ? texIn(it.q) : math(it.q)) : math(it.q);
    const draw = () => {
      drawStats();
      const it = cur;
      let inner = "";
      if (it.type === "mc") inner = `<div class="et-choices">${it.choices.map((c, k) => `<button data-k="${k}"><kbd>${k + 1}</kbd><span>${/^\$\$/.test(c) ? kx(c.slice(2, -2), true) : H(it, c)}</span></button>`).join("")}</div>`;
      else if (it.type === "text" || it.type === "num") inner = `<form class="et-ans" autocomplete="off"><input class="ot-input et-inp" inputmode="text" placeholder="${it.type === "num" ? "Your answer, e.g. 218 or 1.2e-5" : it.hint ? esc(it.hint) : "Type your answer"}"><span class="et-unit">${it.unit ? kx(it.unit) : ""}</span><button class="ot-btn is-main">Check</button><button type="button" class="ot-btn et-skip">Show me</button></form>`;
      else if (it.type === "self") inner = `<div class="ct-row"><button class="ot-btn is-main ct-reveal">Show the answer</button></div><div class="ct-back"></div>`;
      else if (it.type === "written" || it.type === "blurt") inner = `<textarea class="ot-input ct-ta" rows="${it.type === "blurt" ? 6 : 4}" placeholder="${it.type === "blurt" ? "Write everything you can remember…" : `Your answer${it.marks ? ` (${it.marks} mark${it.marks > 1 ? "s" : ""})` : ""}`}"></textarea><div class="ct-row"><button class="ot-btn is-main ct-mark">Mark my answer</button><button class="ot-btn ct-selfm">Show the mark scheme (self-mark)</button></div><div class="ct-back"></div>`;
      else if (it.type === "match") { it.right = it.right || shuffle(it.pairs.map((p, k) => k)); inner = `<div class="ct-match"><div class="ct-mcol">${it.pairs.map((p, k) => `<button class="ct-ml" data-k="${k}">${math(p[0])}</button>`).join("")}</div><div class="ct-mcol">${it.right.map(k => `<button class="ct-mr" data-k="${k}">${math(it.pairs[k][1])}</button>`).join("")}</div></div><div class="ot-muted">Tap a term, then its meaning.</div>`; }
      body.innerHTML = `<div class="ot-panel et-run ct-run ct-${a.cat}">${header()}<div class="et-q">${qhtml(it)}</div>${it.fig ? `<div class="et-fig">${it.fig}</div>` : ""}${inner}<div class="et-fb"></div></div>`;
      body.querySelector(".et-back").onclick = () => { over = true; clearInterval(timer); drawPicker(); };
      if (it.type === "mc") body.querySelectorAll(".et-choices button").forEach(b => b.onclick = () => submit(+b.dataset.k));
      else if (it.type === "text" || it.type === "num") { const f = body.querySelector("form"); f.onsubmit = e => { e.preventDefault(); submit(body.querySelector(".et-inp").value); }; body.querySelector(".et-skip").onclick = () => submit(null); setTimeout(() => { const x = body.querySelector(".et-inp"); if (x) x.focus({ preventScroll: true }); }, 30); }
      else if (it.type === "self") body.querySelector(".ct-reveal").onclick = () => {
        body.querySelector(".ct-reveal").remove();
        const bk = body.querySelector(".ct-back");
        bk.innerHTML = `<div class="et-ex"><div class="et-k">Answer</div>${math(it.back || "—")}</div><div class="ct-row"><button class="ot-btn ct-ok">✓ I got it</button><button class="ot-btn ct-no">✗ I missed it</button></div>`;
        bk.querySelector(".ct-ok").onclick = () => submit(true); bk.querySelector(".ct-no").onclick = () => submit(false);
      };
      else if (it.type === "written" || it.type === "blurt") {
        const show = auto => {
          const ans = body.querySelector(".ct-ta").value;
          body.querySelectorAll(".ct-mark,.ct-selfm").forEach(b => b.remove());
          const hits = it.points.map(p => auto && keyHit(p, ans));
          const max = it.type === "blurt" ? it.points.length : Math.min(it.marks || it.points.length, it.points.length);
          const bk = body.querySelector(".ct-back");
          bk.innerHTML = `<div class="et-ex"><div class="et-k">${it.type === "blurt" ? "The notes: tick what you remembered" : auto ? "Auto-marked: change any tick you disagree with" : "Mark scheme: tick the points you made"}</div>${it.points.map((p, k) => `<label class="ct-pt"><input type="checkbox" data-k="${k}" ${hits[k] ? "checked" : ""}><span>${math(p)}</span></label>`).join("")}${it.ex ? `<div class="ot-muted" style="margin-top:6px">${math(it.ex)}</div>` : ""}</div><div class="ct-row"><b class="ct-tally"></b><button class="ot-btn is-main ct-done">Confirm mark</button></div>`;
          const tally = () => { const n = [...bk.querySelectorAll("input:checked")].length; bk.querySelector(".ct-tally").textContent = `${Math.min(n, max)}/${max}`; return Math.min(n, max); };
          bk.querySelectorAll("input").forEach(x => x.onchange = tally); tally();
          bk.querySelector(".ct-done").onclick = () => { const got = tally(); submit(got >= Math.ceil(max / 2), `${got}/${max}`); };
        };
        body.querySelector(".ct-mark").onclick = () => show(true);
        body.querySelector(".ct-selfm").onclick = () => show(false);
      } else if (it.type === "match") {
        let sel = null, wrong = 0, done = 0;
        const L = body.querySelectorAll(".ct-ml"), Rr = body.querySelectorAll(".ct-mr");
        L.forEach(b => b.onclick = () => { if (b.disabled) return; L.forEach(x => x.classList.remove("is-sel")); b.classList.add("is-sel"); sel = +b.dataset.k; });
        Rr.forEach(b => b.onclick = () => {
          if (sel == null || b.disabled) return;
          if (+b.dataset.k === sel) { b.disabled = true; b.classList.add("ok"); const l = body.querySelector(`.ct-ml[data-k="${sel}"]`); l.disabled = true; l.classList.remove("is-sel"); l.classList.add("ok"); sel = null; if (++done === it.pairs.length) submit(wrong <= 1, wrong ? `${wrong} wrong tr${wrong > 1 ? "ies" : "y"}` : "first time"); }
          else { wrong++; b.classList.add("no"); setTimeout(() => b.classList.remove("no"), 500); }
        });
      }
    };
    const fmtAns = it => it.type === "mc" ? (/^\$\$/.test(it.choices[it.ans]) ? kx(it.choices[it.ans].slice(2, -2)) : H(it, it.choices[it.ans])) : it.type === "text" ? esc(it.accept[0]) : it.type === "num" ? kx(it.tex) : "";
    const submit = async (v, note) => {
      if (answered) return; answered = true;
      const it = cur; let ok;
      if (it.type === "mc") ok = v === it.ans;
      else if (it.type === "text") ok = v != null && it.accept.some(x => normT(x) === normT(v));
      else if (it.type === "num") ok = v != null && v !== "" && numOK(v, it);
      else ok = !!v;
      if (ok) { score++; streak++; bestStreak = Math.max(bestStreak, streak); } else streak = 0;
      log.push({ q: it.q, raw: it.raw || it.html, ok, a: fmtAns(it), note });
      // misses: keep for "Redo my mistakes"; a right answer in redo removes it
      if (it.type !== "self" && it.type !== "blurt") {
        const miss = await readJ(CT_MISS, {}); const m = miss[KEY] = miss[KEY] || []; const id = it.q.slice(0, 120);
        const at = m.findIndex(x => x.q.slice(0, 120) === id);
        if (!ok && at < 0) { const c = Object.assign({}, it); delete c.right; m.push(c); if (m.length > 40) m.shift(); }
        if (ok && a.redo && at >= 0) m.splice(at, 1);
        await writeJ(CT_MISS, miss);
      }
      await ocAct("trainer", ok ? 1 : 0, CH);
      if (it.type === "mc") body.querySelectorAll(".et-choices button").forEach((b, k) => { b.disabled = true; if (k === it.ans) b.classList.add("ok"); else if (k === v) b.classList.add("no"); });
      else if (it.type === "text" || it.type === "num") { const x = body.querySelector(".et-inp"); x.disabled = true; x.classList.add(ok ? "ok" : "no"); body.querySelectorAll("form button").forEach(b => b.remove()); }
      else body.querySelectorAll(".ct-back button, .ct-back input, .ct-ta").forEach(b => b.disabled = true);
      const fb = body.querySelector(".et-fb");
      const sh = it.type === "mc" || it.type === "text" || it.type === "num";
      fb.innerHTML = `<div class="et-res ${ok ? "ok" : "no"}"><b>${ok ? rnd(["Correct!", "Spot on.", "Nice.", "Yes!"]) : sh && v == null ? "Answer" : "Not this time."}</b> ${note ? `<span>${esc(note)}</span>` : ""} ${!ok && sh ? `<span>The answer is <b>${fmtAns(it)}</b></span>` : ""}</div>
        ${it.ex && sh ? `<div class="et-ex"><div class="et-k">Why</div>${/^\$\$/.test(it.ex) ? kx(it.ex.slice(2, -2), true) : H(it, it.ex)}</div>` : ""}
        <div class="ot-row et-nav"><button class="ot-btn is-main et-next">${i + 1 >= LEN || (a.time && !left()) ? "See results" : "Next"} →</button><span class="ot-muted">Enter ↵</span></div>`;
      body.querySelector(".et-next").onclick = adv; body.querySelector(".et-next").focus({ preventScroll: true });
      body.querySelector(".et-score").textContent = `${score}/${i + 1}`;
      if (a.time && left() && i + 1 < LEN && it.type === "mc") setTimeout(() => { if (answered && !over && cur === it) adv(); }, ok ? 450 : 1400);
    };
    const adv = () => { if (over) return; i++; if (i >= LEN || (a.time && !left())) finish(); else next(); };
    const finish = async () => {
      if (over) return; over = true; clearInterval(timer);
      document.removeEventListener("keydown", keys);
      const n = log.length, pct = n ? Math.round(100 * score / n) : 0;
      res = await readJ(CT_RES, {});
      const r = res[rk(a)] = res[rk(a)] || { n: 0, ok: 0, runs: 0, best: 0 };
      r.n += n; r.ok += score; r.runs++; r.best = Math.max(r.best || 0, pct); r.last = Date.now();
      await writeJ(CT_RES, res);
      drawStats();
      body.innerHTML = `<div class="ot-panel et-run et-done ct-run ct-${a.cat}"><div class="et-k">${esc(title)}</div><div class="et-big">${score}/${n}</div>
        <div class="ot-muted">${pct >= 90 ? "Outstanding." : pct >= 70 ? "Solid work." : pct >= 50 ? "Getting there." : "Keep at it: read the answers and go again."} Best streak ${bestStreak} · ${Math.round((Date.now() - T0) / 1000)} s · personal best ${r.best}%</div>
        <div class="ot-row et-nav" style="justify-content:center"><button class="ot-btn is-main et-again">↻ Go again</button><button class="ot-btn ct-nexttr">Next trainer →</button><button class="ot-btn et-back">← All trainers</button></div>
        <div class="et-log">${log.map((l, k) => `<div class="${l.ok ? "ok" : "no"}"><span>${k + 1}</span><div>${l.raw ? texIn(l.q) : math(l.q)}<div class="ot-muted">${l.ok ? "✓" : "✗"}${l.note ? " " + esc(l.note) : ""}${l.a ? ` · Answer: <b>${l.a}</b>` : ""}</div></div></div>`).join("")}</div></div>`;
      body.querySelector(".et-again").onclick = () => start(a);
      body.querySelector(".et-back").onclick = drawPicker;
      body.querySelector(".ct-nexttr").onclick = () => start(A[(A.indexOf(a) + 1) % A.length]);
    };
    const keys = e => {
      if (!document.body.contains(root) || over) { document.removeEventListener("keydown", keys); return; }
      if (/TEXTAREA/.test((document.activeElement || {}).tagName || "")) return;
      if (answered && e.key === "Enter") { e.preventDefault(); const b = body.querySelector(".et-next"); if (b) b.click(); }
      else if (!answered && cur && cur.type === "mc" && /^[1-9]$/.test(e.key) && !/INPUT/.test((document.activeElement || {}).tagName || "")) { const k = +e.key - 1; if (k < cur.choices.length) submit(k); }
    };
    document.addEventListener("keydown", keys);
    if (a.time) timer = setInterval(() => { if (!document.body.contains(root)) { clearInterval(timer); return; } const c = body.querySelector(".ct-clock"); if (c) c.textContent = `⏱ ${left()} s`; if (!left()) { clearInterval(timer); finish(); } }, 500);
    await next();
    root.scrollIntoView({ block: "start", behavior: "smooth" });
  };
  drawPicker();
}
