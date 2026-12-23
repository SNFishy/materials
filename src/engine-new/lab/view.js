// Materials labs.  await dv.view("_Scripts/lab", {m: "phase" | "tensile" | "cell" | "chart"})
// Every lab has missions. A solved mission is saved to challenge-results.json, tr-results.json ("ch-<lab>") and activity.json,
// so it counts for XP, badges and the progress pages.
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter, o = input || {};
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const css = n => getComputedStyle(document.body).getPropertyValue(n).trim();
  const K = s => { try { return window.katex ? katex.renderToString(s, { throwOnError: false }) : s; } catch (e) { return s; } };
  const f = (v, s = 3) => { if (!isFinite(v)) return "–"; if (v === 0) return "0"; const a = Math.abs(v); return a >= 1e5 || a < 1e-3 ? v.toExponential(2) : String(+v.toPrecision(s)); };
  const root = dv.container.createDiv({ cls: "ot lb lb-" + o.m });
  const canvas = (host, draw, label) => {
    const cv = document.createElement("canvas"); cv.className = "lb-cv"; cv.setAttribute("role", "img"); cv.setAttribute("aria-label", label); host.appendChild(cv);
    const go = () => { const r = cv.getBoundingClientRect(); if (!r.width) return; const d = window.devicePixelRatio || 1; cv.width = r.width * d; cv.height = r.height * d; const g = cv.getContext("2d"); g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, r.width, r.height); draw(g, r.width, r.height); };
    new ResizeObserver(() => cv.isConnected && go()).observe(cv);
    new MutationObserver(() => cv.isConnected && go()).observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
    return { cv, go };
  };
  const ink = () => css("--z-ink") || "#222", mut = () => css("--z-muted") || "#777", line = () => css("--z-line2") || "#ccc", acc = () => css("--z-acc") || "#6c5ce7";
  const font = (g, px, w) => { g.font = `${w || 500} ${px}px "Plus Jakarta Sans", sans-serif`; };
  const seg = (name, items, cur) => `<div class="lb-seg" data-seg="${name}" role="group">${items.map(([k, t]) => `<button data-v="${k}" class="${k === cur ? "on" : ""}" aria-pressed="${k === cur}">${t}</button>`).join("")}</div>`;
  const onSeg = (name, fn) => root.querySelectorAll(`[data-seg="${name}"] button`).forEach(b => b.onclick = () => { root.querySelectorAll(`[data-seg="${name}"] button`).forEach(x => { x.classList.toggle("on", x === b); x.setAttribute("aria-pressed", x === b); }); fn(b.dataset.v); });

  // ---------------------------------------------------------------- missions
  const missions = (list, state) => {
    const box = root.createDiv({ cls: "lb-mi" });
    let i = 0, R = {};
    const id = k => `${o.m}-${k + 1}`;
    const draw = msg => {
      const m = list[i], ok = R[id(i)] && R[id(i)].ok, n = list.filter((_, k) => R[id(k)] && R[id(k)].ok).length;
      box.innerHTML = `<div class="lb-mh"><b>Missions</b><span>${n} of ${list.length} done</span><span class="lb-dots">${list.map((_, k) => `<button class="${k === i ? "cur" : ""} ${R[id(k)] && R[id(k)].ok ? "ok" : ""}" data-k="${k}" aria-label="Mission ${k + 1}">${k + 1}</button>`).join("")}</span></div>
        <p class="lb-mt">${m.t}</p><div class="lb-mb"><button class="ot-btn lb-check">Check</button><button class="ot-btn lb-hint">Hint</button><span class="lb-msg ${msg ? (msg[0] ? "ok" : "no") : ""}" role="status">${msg ? msg[1] : ok ? "Done. " + m.why : ""}</span></div>`;
      box.querySelectorAll(".lb-dots button").forEach(b => b.onclick = () => { i = +b.dataset.k; draw(); });
      box.querySelector(".lb-hint").onclick = () => { const s = box.querySelector(".lb-msg"); s.className = "lb-msg"; s.innerHTML = m.h; };
      box.querySelector(".lb-check").onclick = async () => {
        const good = !!m.ok(state()); const k = id(i);
        if (good) {
          const first = !(R[k] && R[k].ok);
          R = await rj("_Data/challenge-results.json", {}); const r = R[k] || { n: 0, ok: 0 }; r.n++; r.ok++; r.last = Date.now(); r.last_s = 1; R[k] = r; await ad.write("_Data/challenge-results.json", JSON.stringify(R));
          const T = await rj("_Data/tr-results.json", {}); (T["ch-" + o.m] = T["ch-" + o.m] || {})[k] = r; await ad.write("_Data/tr-results.json", JSON.stringify(T));
          if (first) { const A = await rj("_Data/activity.json", []); A.push({ t: Date.now(), k: "challenge", s: 1, c: m.c, lvl: 2 }); await ad.write("_Data/activity.json", JSON.stringify(A.slice(-20000))); }
          draw([true, "Correct. " + m.why]);
        } else draw([false, "Not yet. " + (m.no || "Adjust the lab and check again.")]);
      };
    };
    rj("_Data/challenge-results.json", {}).then(x => { R = x || {}; const nx = list.findIndex((_, k) => !(R[id(k)] && R[id(k)].ok)); i = nx < 0 ? 0 : nx; draw(); });
    return box;
  };

  // ================================================================ 1. phase diagrams
  const phase = () => {
    const ip = (tab, x) => { for (let i = 1; i < tab.length; i++) { const [a, p] = tab[i - 1], [b, q] = tab[i]; if ((x >= a && x <= b) || (x <= a && x >= b)) return a === b ? p : p + (q - p) * (x - a) / (b - a); } return x < Math.min(tab[0][0], tab[tab.length - 1][0]) === (tab[0][0] < tab[tab.length - 1][0]) ? tab[0][1] : tab[tab.length - 1][1]; };
    const inv = tab => T => ip(tab.map(([c, t]) => [t, c]), T);         // composition on a boundary at temperature T
    const CN = { liq: [[0, 1085], [10, 1137], [20, 1190], [31.5, 1250], [40, 1290], [50, 1328], [60, 1362], [70, 1393], [80, 1419], [90, 1439], [100, 1455]], sol: [[0, 1085], [10, 1110], [20, 1146], [30, 1188], [42.5, 1250], [50, 1280], [60, 1318], [70, 1355], [80, 1391], [90, 1425], [100, 1455]] };
    const PS = { ll: [[0, 327], [10, 304], [20, 279], [30, 257], [40, 237], [50, 214], [57, 200], [61.9, 183]], lr: [[61.9, 183], [70, 193], [80, 207], [90, 220], [100, 232]], sa: [[0, 327], [5, 301], [10, 270], [15, 226], [18, 200], [18.3, 183]], sb: [[97.8, 183], [98.8, 205], [100, 232]], va: [[2, 20], [6, 100], [11, 150], [18.3, 183]], vb: [[100, 20], [99.6, 100], [99, 150], [97.8, 183]] };
    const FC = { liq: [[0, 1538], [0.5, 1495], [2, 1355], [3, 1262], [4.3, 1147]], lr: [[4.3, 1147], [6.7, 1250]], sol: [[0, 1538], [0.2, 1490], [1, 1345], [2.14, 1147]], acm: [[0.76, 727], [1.0, 805], [1.5, 965], [2.14, 1147]], a3: [[0, 912], [0.2, 840], [0.4, 790], [0.76, 727]], al: [[0, 912], [0.022, 727]], av: [[0.005, 400], [0.022, 727]] };
    const SY = {
      cuni: { t: "Copper–nickel", b: "Ni", x: [0, 100], y: [1000, 1500], xt: 20, yt: 100, start: [35, 1230], curves: [CN.liq, CN.sol], inv: [], lab: [["Liquid", 28, 1400], ["α (solid solution)", 62, 1130], ["α + L", 47, 1290]],
        iv: T => T >= 1455 ? [["L", 0, 100]] : T <= 1085 ? [["α", 0, 100]] : [["L", 0, inv(CN.liq)(T)], ["α", inv(CN.sol)(T), 100]] },
      pbsn: { t: "Lead–tin", b: "Sn", x: [0, 100], y: [20, 350], xt: 20, yt: 50, start: [40, 200], curves: [PS.ll, PS.lr, PS.sa, PS.sb, PS.va, PS.vb], inv: [[183, 18.3, 97.8]], lab: [["Liquid", 62, 285], ["α", 6, 200], ["β", 99, 125], ["α + L", 34, 212], ["β + L", 84, 194], ["α + β", 55, 95]],
        iv: T => { const r = []; if (T >= 183) { if (T < 327) r.push(["α", 0, inv(PS.sa)(T)]); r.push(["L", T >= 327 ? 0 : inv(PS.ll)(T), T >= 232 ? 100 : inv(PS.lr)(T)]); if (T < 232) r.push(["β", inv(PS.sb)(T), 100]); } else r.push(["α", 0, inv(PS.va)(T)], ["β", inv(PS.vb)(T), 100]); return r; } },
      fec: { t: "Iron–carbon", b: "C", x: [0, 6.7], y: [400, 1600], xt: 1, yt: 200, start: [0.4, 760], curves: [FC.liq, FC.lr, FC.sol, FC.acm, FC.a3, FC.al, FC.av], inv: [[1147, 2.14, 6.7], [727, 0.022, 6.7]], lab: [["Liquid", 4, 1420], ["γ (austenite)", 0.95, 1060], ["γ + L", 2.35, 1255], ["γ + Fe₃C", 4, 930], ["α + Fe₃C", 3.6, 560], ["L + Fe₃C", 5.75, 1178]],
        iv: T => { const r = []; if (T >= 1147) { if (T < 1538) r.push(["γ", 0, inv(FC.sol)(T)]); r.push(["L", T >= 1538 ? 0 : inv(FC.liq)(T), T >= 1250 ? 6.7 : inv(FC.lr)(T)]); if (T < 1250) r.push(["Fe₃C", 6.7, 6.7]); } else if (T >= 727) { if (T < 912) r.push(["α", 0, inv(FC.al)(T)]); r.push(["γ", T >= 912 ? 0 : inv(FC.a3)(T), inv(FC.acm)(T)], ["Fe₃C", 6.7, 6.7]); } else r.push(["α", 0, inv(FC.av)(T)], ["Fe₃C", 6.7, 6.7]); return r; } } };
    const COL = { L: "#f59e0b", "α": "#3b82f6", "β": "#ec4899", "γ": "#10b981", "Fe₃C": "#64748b" };
    let sy = "pbsn", C, T;
    const at = (S, c, t) => { const iv = S.iv(t); for (const [n, a, b] of iv) if (c >= a - 1e-9 && c <= b + 1e-9) return { one: n, ph: [{ n, c, w: 1 }] }; for (let i = 1; i < iv.length; i++) { const lo = iv[i - 1][2], hi = iv[i][1]; if (c > lo && c < hi) return { ph: [{ n: iv[i - 1][0], c: lo, w: (hi - c) / (hi - lo) }, { n: iv[i][0], c: hi, w: (c - lo) / (hi - lo) }] }; } return { one: "?", ph: [] }; };
    // what the slowly cooled structure looks like: {pri: [phase, fraction], lam: [a, b], fraction}
    const micro = (S, c, t) => { const p = at(S, c, t);
      if (sy === "pbsn" && t < 183 && c > 18.3 && c < 97.8) { const e = c <= 61.9 ? (c - 18.3) / 43.6 : (97.8 - c) / 35.9; return { pri: c <= 61.9 ? "α" : "β", pf: 1 - e, lam: ["α", "β"], name: "eutectic" }; }
      if (sy === "fec" && t < 727 && c > 0.022 && c <= 2.14) { const e = c <= 0.76 ? (c - 0.022) / 0.738 : (6.7 - c) / 5.94; return { pri: c <= 0.76 ? "α" : "Fe₃C", pf: 1 - e, lam: ["α", "Fe₃C"], name: "pearlite" }; }
      return p.ph.length === 2 ? { pri: p.ph[0].n === "L" ? p.ph[1].n : p.ph[0].n, pf: p.ph[0].n === "L" ? p.ph[1].w : p.ph[0].w, oth: p.ph[0].n === "L" ? "L" : p.ph[1].n } : { pri: p.one, pf: 1 }; };
    root.innerHTML = `<div class="lb-bar">${seg("sys", Object.entries(SY).map(([k, s]) => [k, s.t]), sy)}</div>
      <div class="lb-grid"><div class="lb-host lb-main"></div><div class="lb-side"><div class="lb-host lb-mic"></div><div class="lb-read"></div></div></div>
      <div class="lb-ctl"><label>Composition <input type="range" class="lb-c"><b class="lb-cv2"></b></label><label>Temperature <input type="range" class="lb-t"><b class="lb-tv"></b></label><button class="ot-btn lb-cool">Cool slowly</button></div>`;
    const q = s => root.querySelector(s);
    let W = 0, H = 0; const L = 52, B = 42, TP = 14, RR = 16;
    const X = c => L + (c - SY[sy].x[0]) / (SY[sy].x[1] - SY[sy].x[0]) * (W - L - RR), Y = t => TP + (SY[sy].y[1] - t) / (SY[sy].y[1] - SY[sy].y[0]) * (H - TP - B);
    const main = canvas(q(".lb-main"), (g, w, h) => { W = w; H = h; const S = SY[sy];
      font(g, 11); g.fillStyle = mut(); g.strokeStyle = line(); g.lineWidth = 1; g.textAlign = "center";
      for (let c = S.x[0]; c <= S.x[1] + 1e-9; c += S.xt) { g.beginPath(); g.moveTo(X(c), TP); g.lineTo(X(c), H - B); g.stroke(); g.fillText(c, X(c), H - B + 16); }
      g.textAlign = "right"; for (let t = Math.ceil(S.y[0] / S.yt) * S.yt; t <= S.y[1]; t += S.yt) { g.beginPath(); g.moveTo(L, Y(t)); g.lineTo(W - RR, Y(t)); g.stroke(); g.fillText(t, L - 7, Y(t) + 4); }
      g.textAlign = "center"; font(g, 12, 600); g.fillText(`wt% ${S.b}`, (L + W - RR) / 2, H - 8); g.save(); g.translate(13, (H - B) / 2); g.rotate(-Math.PI / 2); g.fillText("Temperature (°C)", 0, 0); g.restore();
      g.strokeStyle = ink(); g.lineWidth = 2; g.lineJoin = "round"; for (const c of S.curves) { g.beginPath(); c.forEach(([a, t], i) => i ? g.lineTo(X(a), Y(t)) : g.moveTo(X(a), Y(t))); g.stroke(); }
      for (const [t, a, b] of S.inv) { g.beginPath(); g.moveTo(X(a), Y(t)); g.lineTo(X(b), Y(t)); g.stroke(); }
      g.fillStyle = mut(); font(g, w < 480 ? 10 : 13, 600); for (const [s, c, t] of S.lab) g.fillText(s, Math.min(X(c), W - RR - 10), Y(t));
      const p = at(S, C, T); g.setLineDash([4, 4]); g.strokeStyle = acc(); g.lineWidth = 1.3; g.beginPath(); g.moveTo(X(C), TP); g.lineTo(X(C), H - B); g.stroke(); g.setLineDash([]);
      if (p.ph.length === 2) { const [a, b] = p.ph; g.lineWidth = 5; g.strokeStyle = COL[b.n]; g.beginPath(); g.moveTo(X(a.c), Y(T)); g.lineTo(X(C), Y(T)); g.stroke(); g.strokeStyle = COL[a.n]; g.beginPath(); g.moveTo(X(C), Y(T)); g.lineTo(X(b.c), Y(T)); g.stroke(); for (const e of p.ph) { g.fillStyle = COL[e.n]; g.beginPath(); g.arc(X(e.c), Y(T), 6, 0, 7); g.fill(); } }
      g.fillStyle = "#fff"; g.strokeStyle = acc(); g.lineWidth = 4; g.beginPath(); g.arc(X(C), Y(T), 8, 0, 7); g.fill(); g.stroke();
    }, "Phase diagram with a movable point");
    const seeds = []; { let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 70; i++) seeds.push([rnd(), rnd(), rnd() * Math.PI, rnd()]); }
    const mic = canvas(q(".lb-mic"), (g, w, h) => {
      const S = SY[sy], m = micro(S, C, T), N = 260, M = Math.round(N * h / w), im = g.createImageData(N, M), hex = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
      const area = seeds.map(() => 0), own = new Int16Array(N * M), edge = new Uint8Array(N * M);
      for (let y = 0; y < M; y++) for (let x = 0; x < N; x++) { let d1 = 9, d2 = 9, k = 0; seeds.forEach((s, i) => { const d = Math.hypot(x / N - s[0], (y / M - s[1]) * M / N); if (d < d1) { d2 = d1; d1 = d; k = i; } else if (d < d2) d2 = d; }); own[y * N + x] = k; edge[y * N + x] = d2 - d1 < 0.008 ? 1 : 0; area[k]++; }
      const ord = seeds.map((s, i) => i).sort((a, b) => seeds[a][3] - seeds[b][3]), isP = {}; let sum = 0; for (const i of ord) { if (sum + area[i] / 2 < m.pf * N * M) { isP[i] = 1; } sum += area[i]; }
      const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), white = [255, 255, 255];
      for (let j = 0; j < N * M; j++) { const k = own[j], x = j % N, y = Math.floor(j / N), s = seeds[k]; let c;
        if (isP[k]) c = mix(hex(COL[m.pri] || "#888888"), white, 0.25 + 0.3 * s[3]);
        else if (m.lam) { const u = Math.sin((x * Math.cos(s[2]) + y * Math.sin(s[2])) * 0.8); c = mix(hex(COL[m.lam[u > (sy === "fec" ? 0.55 : 0) ? 1 : 0]]), white, 0.35); }
        else c = mix(hex(COL[m.oth] || COL[m.pri] || "#888888"), white, m.oth === "L" || m.pri === "L" ? 0.35 : 0.25 + 0.3 * s[3]);
        if (edge[j] && (isP[k] || m.oth !== "L") && m.pri !== "L") c = mix(c, [30, 25, 60], 0.55);
        im.data.set([c[0], c[1], c[2], 255], j * 4); }
      const t = document.createElement("canvas"); t.width = N; t.height = M; t.getContext("2d").putImageData(im, 0, 0); g.imageSmoothingEnabled = true; g.drawImage(t, 0, 0, w, h);
    }, "Sketch of the microstructure");
    const upd = () => {
      const S = SY[sy], p = at(S, C, T), m = micro(S, C, T), dc = sy === "fec" ? 2 : 1;
      q(".lb-c").value = C; q(".lb-t").value = T; q(".lb-cv2").textContent = `${C.toFixed(dc)}% ${S.b}`; q(".lb-tv").textContent = `${Math.round(T)} °C`;
      const sw = n => `<i class="lb-sw" style="background:${COL[n]}"></i>`;
      q(".lb-read").innerHTML = (p.ph.length === 2 ? `<b>Two phases: ${p.ph.map(e => e.n).join(" + ")}</b><table>${p.ph.map(e => `<tr><td>${sw(e.n)} ${e.n}</td><td>${e.c.toFixed(sy === "fec" ? 3 : 1)}% ${S.b}</td><td><b>${(100 * e.w).toFixed(1)}%</b></td></tr>`).join("")}</table>
        <div class="lb-eq">${K(`W_{${p.ph[0].n === "Fe₃C" ? "\\text{Fe}_3\\text{C}" : ({ "α": "\\alpha", "β": "\\beta", "γ": "\\gamma" })[p.ph[0].n] || p.ph[0].n}}=\\dfrac{${p.ph[1].c.toFixed(dc)}-${C.toFixed(dc)}}{${p.ph[1].c.toFixed(dc)}-${p.ph[0].c.toFixed(dc)}}`)}</div>` : `<b>One phase: ${sw(p.one)} ${p.one}</b><p>It has the alloy's own composition.</p>`)
        + (m.lam ? `<p>Slowly cooled structure: <b>${(100 * m.pf).toFixed(0)}%</b> primary ${m.pri} and <b>${(100 - 100 * m.pf).toFixed(0)}%</b> ${m.name}.</p>` : "");
      main.go(); mic.go();
    };
    let run = null; const stop = () => { if (run) { cancelAnimationFrame(run); run = null; q(".lb-cool").textContent = "Cool slowly"; } };
    const pick = k => { stop(); sy = k; const S = SY[k];[C, T] = S.start; const c = q(".lb-c"), t = q(".lb-t"); c.min = S.x[0]; c.max = S.x[1]; c.step = k === "fec" ? 0.01 : 0.5; t.min = S.y[0]; t.max = S.y[1]; t.step = 1; upd(); };
    onSeg("sys", pick);
    q(".lb-c").oninput = e => { C = +e.target.value; upd(); }; q(".lb-t").oninput = e => { stop(); T = +e.target.value; upd(); };
    q(".lb-cool").onclick = () => { if (run) return stop(); const S = SY[sy]; T = S.y[1]; q(".lb-cool").textContent = "Stop"; let t0 = performance.now(); const st = n => { if (!root.isConnected) return; T = S.y[1] - (S.y[1] - S.y[0]) * (n - t0) / 9000; if (T <= S.y[0]) { T = S.y[0]; upd(); return stop(); } upd(); run = requestAnimationFrame(st); }; run = requestAnimationFrame(st); };
    const drag = e => { const S = SY[sy], r = main.cv.getBoundingClientRect(); C = Math.min(S.x[1], Math.max(S.x[0], S.x[0] + (e.clientX - r.left - L) / (W - L - RR) * (S.x[1] - S.x[0]))); T = Math.min(S.y[1], Math.max(S.y[0], S.y[1] - (e.clientY - r.top - TP) / (H - TP - B) * (S.y[1] - S.y[0]))); upd(); };
    main.cv.onpointerdown = e => { stop(); main.cv.setPointerCapture(e.pointerId); drag(e); main.cv.onpointermove = drag; }; main.cv.onpointerup = main.cv.onpointercancel = () => { main.cv.onpointermove = null; };
    pick(sy);
    const st = () => { const p = at(SY[sy], C, T); return { sy, C, T, p, m: micro(SY[sy], C, T), w: n => (p.ph.find(e => e.n === n) || { w: 0 }).w, two: p.ph.length === 2 }; };
    missions([
      { c: 12, t: "In lead–tin, find a point where α and liquid are present in about equal amounts (45–55% liquid).", h: "Stay in the α + L region and move so that the two arms of the tie line are the same length.", why: "Equal arms mean equal amounts: that is the lever rule.", ok: s => s.sy === "pbsn" && s.two && s.w("α") > 0 && s.w("L") >= 0.45 && s.w("L") <= 0.55 },
      { c: 12, t: "Find the lead–tin alloy that stays fully liquid down to the lowest temperature. Set its composition and a temperature within 5 °C above its freezing point.", h: "Look for the bottom of the V.", why: "The eutectic, 61.9% Sn, freezes at 183 °C.", ok: s => s.sy === "pbsn" && Math.abs(s.C - 61.9) <= 1.5 && s.p.one === "L" && s.T <= 190 },
      { c: 12, t: "In copper–nickel, put a 50% Ni alloy where the solid that is forming contains more than 60% Ni.", h: "The first solid to form is the richest in nickel, so look just below the liquidus.", why: "The first solid is richer in the higher-melting element, which is why fast cooling causes coring.", ok: s => s.sy === "cuni" && Math.abs(s.C - 50) <= 1 && s.two && s.p.ph.find(e => e.n === "α").c > 60 },
      { c: 12, t: "In iron–carbon, choose a steel that is half ferrite and half pearlite (45–55%) at 700 °C or below.", h: "Use the pearlite fraction: (C − 0.022) ÷ 0.738.", why: "About 0.39% C gives equal ferrite and pearlite.", ok: s => s.sy === "fec" && s.T <= 700 && s.m.name === "pearlite" && s.m.pri === "α" && s.m.pf >= 0.45 && s.m.pf <= 0.55 },
      { c: 17, t: "A 0.8–1.2% C steel is to be hardened. Put it at a temperature where it is entirely austenite, below 1000 °C.", h: "Go above the line where the last Fe₃C dissolves.", why: "All the carbon is in solution, ready to be trapped by quenching.", ok: s => s.sy === "fec" && s.C >= 0.8 && s.C <= 1.2 && s.p.one === "γ" && s.T < 1000 },
      { c: 12, t: "Make a slowly cooled lead–tin solder that is at least 95% eutectic mixture at room temperature.", h: "Room temperature is at the bottom of the diagram. Go as close as you can to the eutectic composition.", why: "Near 61.9% Sn almost nothing solidifies before the eutectic.", ok: s => s.sy === "pbsn" && s.T <= 60 && s.m.name === "eutectic" && s.m.pf <= 0.05 },
    ], st);
  };

  // ================================================================ 2. tensile tester
  const tensile = () => {
    // plastic: Voce-type rise to UTS at strain eu, then necking to fracture stress sf at ef
    const MT = {
      mild: { t: "Mild steel", E: 210e3, sy: 250, su: 400, eu: 0.2, ef: 0.35, sf: 320, k: "metal", col: "#3b82f6", yp: 1 }, tool: { t: "Quenched steel (not tempered)", E: 210e3, sy: 1700, su: 1900, eu: 0.012, ef: 0.013, sf: 1890, k: "metal", col: "#ef4444" }, qt: { t: "Quenched and tempered steel", E: 210e3, sy: 1000, su: 1130, eu: 0.08, ef: 0.16, sf: 900, k: "metal", col: "#8b5cf6" },
      al: { t: "Aluminium 6061-T6", E: 69e3, sy: 275, su: 310, eu: 0.1, ef: 0.17, sf: 240, k: "metal", col: "#14b8a6" }, cu: { t: "Copper (annealed)", E: 120e3, sy: 60, su: 220, eu: 0.38, ef: 0.55, sf: 165, k: "metal", col: "#ea7a1e" }, iron: { t: "Grey cast iron", E: 110e3, sy: 150, su: 200, eu: 0.006, ef: 0.006, sf: 200, k: "brittle", col: "#64748b" },
      glass: { t: "Glass", E: 70e3, sy: 1e9, su: 50, eu: 50 / 70e3, ef: 50 / 70e3, sf: 50, k: "brittle", col: "#0ea5c6" }, alumina: { t: "Alumina", E: 380e3, sy: 1e9, su: 350, eu: 350 / 380e3, ef: 350 / 380e3, sf: 350, k: "brittle", col: "#a16207" },
      hdpe: { t: "HDPE", E: 1000, k: "drawn", ef: 5, su: 27, col: "#db2777", pts: [[0, 0], [0.02, 17], [0.05, 23.5], [0.1, 27], [0.18, 24], [0.35, 20], [1, 19.5], [2.5, 20.5], [3.8, 25], [5, 31]] }, rubber: { t: "Natural rubber", E: 1.5, k: "rubber", ef: 6, su: 22, col: "#16a34a" } };
    for (const m of Object.values(MT)) m.ey = m.sy ? m.sy / m.E : 0;
    const sig = (m, e) => { if (e <= 0) return 0; if (e > m.ef) return NaN;
      if (m.k === "drawn") { for (let i = 1; i < m.pts.length; i++) if (e <= m.pts[i][0]) { const [a, p] = m.pts[i - 1], [b, q] = m.pts[i], t = (e - a) / (b - a); return p + (q - p) * t; } return m.su; }
      if (m.k === "rubber") { const l = 1 + e; return (m.E / 3) * (l - 1 / l / l) + 18.6 * Math.pow(e / 6, 5); }
      if (e <= m.ey || m.ef <= m.ey) return m.E * e;
      if (e <= m.eu) { const x = (e - m.ey) / (m.eu - m.ey); if (m.yp) return x < 0.07 ? m.sy : m.sy + (m.su - m.sy) * (1 - Math.pow(1 - (x - 0.07) / 0.93, 2.4)); return m.sy + (m.su - m.sy) * (1 - Math.pow(1 - x, 2.4)); }
      const x = (e - m.eu) / (m.ef - m.eu); return m.su - (m.su - m.sf) * x * x; };
    let cur = "mild", e = 0, truth = false, zoom = false, shown = new Set(["mild"]), run = null, un = null;
    root.innerHTML = `<div class="lb-bar lb-chips">${Object.entries(MT).map(([k, m]) => `<button data-m="${k}"><i class="lb-sw" style="background:${m.col}"></i>${m.t}</button>`).join("")}</div>
      <div class="lb-grid"><div class="lb-host lb-main"></div><div class="lb-side"><div class="lb-host lb-mic lb-spec"></div><div class="lb-read"></div></div></div>
      <div class="lb-ctl"><button class="ot-btn is-main lb-pull">Pull</button><button class="ot-btn lb-unload">Unload</button><button class="ot-btn lb-reset">New sample</button><label class="lb-w">Strain <input type="range" class="lb-e" min="0" max="1000" value="0"><b class="lb-ev"></b></label>
      <label><input type="checkbox" class="lb-zoom"> Zoom on small strains</label><label><input type="checkbox" class="lb-true"> True stress</label><label><input type="checkbox" class="lb-cmp"> Keep curves to compare</label></div>`;
    const q = s => root.querySelector(s), M = () => MT[cur];
    let W, H; const L = 56, B = 40, TP = 14, RR = 16; let xm = 1, ym = 1;
    const main = canvas(q(".lb-main"), (g, w, h) => { W = w; H = h; const S = [...new Set([...shown, cur])].map(k => MT[k]);
      xm = zoom ? 0.02 : Math.max(...S.map(m => m.ef)) * 1.06; ym = Math.max(...S.map(m => { let v = 0; for (let i = 0; i <= 200; i++) { const x = Math.min(m.ef, xm) * i / 200, s = sig(m, x); v = Math.max(v, truth && m.k !== "brittle" && x <= (m.eu || 0) ? s * (1 + x) : s); } return v; })) * 1.12;
      const X = x => L + x / xm * (W - L - RR), Y = y => H - B - y / ym * (H - B - TP), step = v => { const r = v / 5, p = Math.pow(10, Math.floor(Math.log10(r))); return [1, 2, 5, 10].map(k => k * p).find(s => s >= r); };
      font(g, 11); g.lineWidth = 1; const sx = step(xm), sY = step(ym); g.textAlign = "center"; for (let x = 0; x <= xm; x += sx) { g.strokeStyle = line(); g.beginPath(); g.moveTo(X(x), TP); g.lineTo(X(x), H - B); g.stroke(); g.fillStyle = mut(); g.fillText(+(100 * x).toPrecision(3), X(x), H - B + 15); }
      g.textAlign = "right"; for (let y = 0; y <= ym; y += sY) { g.strokeStyle = line(); g.beginPath(); g.moveTo(L, Y(y)); g.lineTo(W - RR, Y(y)); g.stroke(); g.fillStyle = mut(); g.fillText(+y.toPrecision(3), L - 7, Y(y) + 4); }
      font(g, 12, 600); g.textAlign = "center"; g.fillText("Strain (%)", (L + W - RR) / 2, H - 6); g.save(); g.translate(14, (H - B) / 2); g.rotate(-Math.PI / 2); g.fillText(`${truth ? "True" : "Engineering"} stress (MPa)`, 0, 0); g.restore();
      g.save(); g.beginPath(); g.rect(L, TP, W - L - RR, H - TP - B); g.clip();
      for (const [k, m] of Object.entries(MT)) { if (!(shown.has(k) || k === cur)) continue; const me = k === cur, top = me ? e : m.ef; g.strokeStyle = m.col; g.lineJoin = "round";
        const path = (a, b, tr) => { g.beginPath(); for (let i = 0; i <= 500; i++) { const x = a + (b - a) * i / 500, s = sig(m, x); if (isNaN(s)) break; const y = tr ? s * (1 + x) : s; i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y)); } g.stroke(); };
        if (me) { g.globalAlpha = 0.22; g.lineWidth = 2; path(0, m.ef, false); g.globalAlpha = 1; }
        g.lineWidth = me ? 3 : 2; path(0, top, false); if (truth && (m.k === "metal")) { g.setLineDash([6, 4]); path(0, Math.min(top, m.eu), true); g.setLineDash([]); }
        if (me && un) { g.strokeStyle = acc(); g.setLineDash([5, 4]); g.beginPath(); g.moveTo(X(e), Y(sig(m, e))); g.lineTo(X(un.p), Y(0)); g.stroke(); g.setLineDash([]); g.fillStyle = acc(); g.beginPath(); g.arc(X(un.p), Y(0), 6, 0, 7); g.fill(); }
        if (me && e > 0) { const s = sig(m, e); g.fillStyle = m.col; g.beginPath(); g.arc(X(e), Y(s), 7, 0, 7); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 2; g.stroke(); } }
      g.restore();
    }, "Stress against strain");
    const spec = canvas(q(".lb-spec"), (g, w, h) => { const m = M(), br = e >= m.ef, cx = w / 2, cy = h / 2, base = Math.min(w * 0.3, 90), st = un ? un.p : e, ext = Math.min(1.25, m.ef > 1 ? st / m.ef * 1.2 : st * 1.6), l = Math.min(w * 0.43, base * (1 + ext)), r0 = h * 0.17, r = r0 / Math.sqrt(1 + Math.min(st, 1.6)), neck = m.k === "metal" && e > m.eu && m.ef > m.eu ? 0.55 * (e - m.eu) / (m.ef - m.eu) : 0, gap = br ? 9 : 0;
      const grd = g.createLinearGradient(0, cy - r0, 0, cy + r0); grd.addColorStop(0, m.col); grd.addColorStop(0.45, "#ffffff"); grd.addColorStop(1, m.col); g.fillStyle = mut();
      for (const s of [-1, 1]) { const x0 = cx + s * gap; g.fillStyle = grd; g.beginPath(); const rn = r * (1 - neck), wd = Math.min(26, l * 0.4);
        g.moveTo(x0, cy - rn); if (neck || br) g.quadraticCurveTo(x0 + s * wd * 0.4, cy - rn, x0 + s * wd, cy - r); g.lineTo(x0 + s * l, cy - r); g.lineTo(x0 + s * (l + 12), cy - r0 * 1.7); g.lineTo(x0 + s * (l + 30), cy - r0 * 1.7); g.lineTo(x0 + s * (l + 30), cy + r0 * 1.7); g.lineTo(x0 + s * (l + 12), cy + r0 * 1.7); g.lineTo(x0 + s * l, cy + r); if (neck || br) { g.lineTo(x0 + s * wd, cy + r); g.quadraticCurveTo(x0 + s * wd * 0.4, cy + rn, x0, cy + rn); } else g.lineTo(x0, cy + r);
        if (br && m.k === "metal" && neck) g.lineTo(x0 + (s < 0 ? 5 : 5), cy); g.closePath(); g.fill(); }
      g.fillStyle = mut(); font(g, 12, 600); g.textAlign = "center"; g.fillText(br ? (m.k === "metal" && m.ef - m.eu > 0.02 ? "Ductile fracture" : m.k === "metal" || m.k === "brittle" ? "Brittle fracture" : "Broken") : un ? "Unloaded" : neck > 0.02 ? "Necking" : e > m.ey && m.k === "metal" ? "Plastic" : e > 0 ? (m.k === "drawn" && e > 0.1 ? "Neck spreading (drawing)" : "Elastic") : "Ready", cx, h - 10);
    }, "The test piece");
    const upd = () => {
      const m = M(), s = sig(m, e), pl = m.k === "metal" || m.id === "iron" || cur === "iron" ? Math.max(0, e - s / m.E) : 0; let u = 0; for (let i = 1; i <= 400; i++) u += sig(m, e * (i - 0.5) / 400) * e / 400;
      q(".lb-e").value = 1000 * Math.sqrt(e / m.ef); q(".lb-ev").textContent = `${f(100 * e)}%`;
      root.querySelectorAll("[data-m]").forEach(b => { b.classList.toggle("on", b.dataset.m === cur); b.setAttribute("aria-pressed", b.dataset.m === cur); });
      q(".lb-read").innerHTML = `<b>${m.t}</b><table><tr><td>Stress now</td><td><b>${un ? 0 : f(s)} MPa</b></td></tr>${truth && e <= (m.eu || 0) ? `<tr><td>True stress</td><td>${f(s * (1 + e))} MPa</td></tr>` : ""}<tr><td>Young modulus</td><td>${m.E >= 1000 ? f(m.E / 1000) + " GPa" : m.E + " MPa"}</td></tr><tr><td>Energy absorbed</td><td>${f(u)} MJ m⁻³</td></tr>${un ? `<tr><td>Permanent strain</td><td><b>${f(100 * un.p)}%</b></td></tr>` : ""}</table>${e >= m.ef ? `<p>It broke at ${f(100 * m.ef)}% strain. The area under the curve is its toughness.</p>` : ""}`;
      main.go(); spec.go();
    };
    const stop = () => { if (run) { cancelAnimationFrame(run); run = null; } q(".lb-pull").textContent = "Pull"; };
    q(".lb-pull").onclick = () => { if (run) return stop(); if (e >= M().ef) e = 0; un = null; q(".lb-pull").textContent = "Pause"; const m = M(), top = zoom ? Math.min(m.ef, 0.02) : m.ef; if (e >= top) e = 0; const t0 = performance.now(), e0 = e; const st = n => { if (!root.isConnected) return; const x = Math.min(1, (n - t0) / 4500); e = e0 + (top - e0) * Math.pow(x, zoom ? 1 : 1.7); upd(); if (x < 1) run = requestAnimationFrame(st); else stop(); }; run = requestAnimationFrame(st); };
    q(".lb-unload").onclick = () => { stop(); const m = M(); if (e <= 0 || e >= m.ef) return; un = { p: m.k === "metal" || cur === "iron" ? Math.max(0, e - sig(m, e) / m.E) : m.k === "drawn" ? (e > 0.1 ? e * 0.9 : 0) : 0 }; upd(); };
    q(".lb-reset").onclick = () => { stop(); e = 0; un = null; upd(); };
    q(".lb-e").oninput = ev => { stop(); un = null; e = M().ef * Math.pow(ev.target.value / 1000, 2); upd(); };
    q(".lb-zoom").onchange = ev => { zoom = ev.target.checked; upd(); }; q(".lb-true").onchange = ev => { truth = ev.target.checked; upd(); };
    q(".lb-cmp").onchange = ev => { if (!ev.target.checked) shown = new Set([cur]); upd(); };
    root.querySelectorAll("[data-m]").forEach(b => b.onclick = () => { stop(); if (!q(".lb-cmp").checked) shown = new Set(); cur = b.dataset.m; shown.add(cur); e = 0; un = null; upd(); });
    upd();
    const st = () => ({ cur, e, un, m: M(), s: sig(M(), e), n: shown.size, truth });
    missions([
      { c: 3, t: "Load mild steel into its plastic region without necking (strain below 20%), then unload it. Leave a permanent strain of at least 5%.", h: "Drag the strain slider to about 10%, then press Unload.", why: "It unloads along a line parallel to the elastic part, so only the small elastic strain comes back.", ok: s => s.cur === "mild" && s.un && s.un.p >= 0.05 && s.e < 0.2 },
      { c: 3, t: "Stretch natural rubber to more than 300% and unload it. Show that it goes back.", h: "Choose rubber, pull it past 300%, press Unload.", why: "Rubber is elastic even at huge strains, though not Hookean.", ok: s => s.cur === "rubber" && s.un && s.e > 3 },
      { c: 3, t: "Find the steel with the highest strength, and break it.", h: "Try the three steels. One has been quenched but not tempered.", why: "It is the strongest but breaks at about 1% strain: strong is not the same as tough.", ok: s => s.cur === "tool" && s.e >= s.m.ef },
      { c: 3, t: "Stop aluminium exactly while it is necking, before it breaks.", h: "Necking starts at the peak of the curve, at 10% strain.", why: "Past the peak the engineering stress falls because the neck is thinner.", ok: s => s.cur === "al" && !s.un && s.e > 0.105 && s.e < s.m.ef },
      { c: 3, t: "Turn on true stress and stop copper just before necking, where its true stress is above 295 MPa.", h: "Copper necks at 38% strain. True stress = engineering stress × (1 + strain).", why: "True stress keeps rising because it uses the real, smaller area.", ok: s => s.cur === "cu" && s.truth && s.e <= 0.38 && s.s * (1 + s.e) > 295 },
      { c: 13, t: "Load HDPE until the neck is spreading along the sample (cold drawing).", h: "Go past the peak at 10% strain, on to the long flat part.", why: "Chains line up in the neck and strengthen it, so the neck spreads instead of breaking.", ok: s => s.cur === "hdpe" && s.e > 0.4 && s.e < s.m.ef },
    ], st);
  };

  // ================================================================ 3. unit cells
  const cell = () => {
    const a3 = Math.sqrt(3), corner = [[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 0, 1], [0, 1, 1], [1, 1, 1]], face = [[.5, .5, 0], [.5, .5, 1], [.5, 0, .5], [.5, 1, .5], [0, .5, .5], [1, .5, .5]], tet = [[.25, .25, .25], [.75, .75, .25], [.75, .25, .75], [.25, .75, .75]], edge = [[.5, 0, 0], [0, .5, 0], [0, 0, .5], [.5, 1, 0], [1, .5, 0], [1, 0, .5], [.5, 0, 1], [0, .5, 1], [0, 1, .5], [.5, 1, 1], [1, .5, 1], [1, 1, .5]];
    const A = (p, c, r) => p.map(x => ({ p: x, c, r })), P1 = "#6c5ce7", P2 = "#f59e0b", P3 = "#e5484d";
    const S = {
      sc: { t: "Simple cubic", at: A(corner, P1, .5), n: 1, cn: "6", apf: .5236, rel: "a = 2r", ex: "polonium", al: () => true }, bcc: { t: "BCC", at: [...A(corner, P1, a3 / 4), ...A([[.5, .5, .5]], P2, a3 / 4)], n: 2, cn: "8", apf: .6802, rel: "\\sqrt3\\,a = 4r", ex: "α-iron, chromium, tungsten", al: (h, k, l) => (h + k + l) % 2 === 0 },
      fcc: { t: "FCC", at: [...A(corner, P1, Math.SQRT2 / 4), ...A(face, P2, Math.SQRT2 / 4)], n: 4, cn: "12", apf: .7405, rel: "\\sqrt2\\,a = 4r", ex: "copper, aluminium, nickel, gold, γ-iron", al: (h, k, l) => new Set([h, k, l].map(x => Math.abs(x) % 2)).size === 1 },
      hcp: { t: "HCP", hex: true, n: 6, cn: "12", apf: .7405, rel: "a = 2r,\\ c/a = 1.633", ex: "magnesium, zinc, α-titanium" },
      dia: { t: "Diamond", at: [...A([...corner, ...face], P1, a3 / 8), ...A(tet, P2, a3 / 8)], n: 8, cn: "4", apf: .3401, rel: "\\sqrt3\\,a = 8r", ex: "carbon, silicon, germanium", bond: .44, al: (h, k, l) => { const o = [h, k, l].map(x => Math.abs(x) % 2); return o.every(x => x) || (o.every(x => !x) && (h + k + l) % 4 === 0); } },
      nacl: { t: "NaCl", at: [...A([...corner, ...face], "#16a34a", .32), ...A([...edge, [.5, .5, .5]], P3, .18)], n: "4 Na⁺ + 4 Cl⁻", cn: "6 : 6", apf: null, rel: "a = 2(r_+ + r_-)", ex: "NaCl, MgO, TiC", al: (h, k, l) => new Set([h, k, l].map(x => Math.abs(x) % 2)).size === 1 },
      cscl: { t: "CsCl", at: [...A(corner, "#16a34a", .44), ...A([[.5, .5, .5]], P3, .41)], n: "1 Cs⁺ + 1 Cl⁻", cn: "8 : 8", apf: null, rel: "\\sqrt3\\,a = 2(r_+ + r_-)", ex: "CsCl, CsBr", al: () => true },
      zns: { t: "Zinc blende", at: [...A([...corner, ...face], "#ca8a04", .3), ...A(tet, "#64748b", .13)], n: "4 Zn + 4 S", cn: "4 : 4", apf: null, rel: "\\sqrt3\\,a = 4(r_{Zn} + r_S)", ex: "ZnS, GaAs, SiC (cubic)", bond: .44, al: (h, k, l) => new Set([h, k, l].map(x => Math.abs(x) % 2)).size === 1 },
      pero: { t: "Perovskite", at: [...A(corner, "#16a34a", .3), ...A([[.5, .5, .5]], P3, .15), ...A(face, "#3b82f6", .26)], n: "1 A + 1 B + 3 O", cn: "12 (A), 6 (B)", apf: null, rel: "a = 2(r_B + r_O)", ex: "BaTiO₃, SrTiO₃", al: () => true } };
    { const p = [], h = [[0, 0]]; for (let i = 0; i < 6; i++) h.push([Math.cos(i * Math.PI / 3), Math.sin(i * Math.PI / 3)]); for (const z of [0, 1.633]) for (const [x, y] of h) p.push({ p: [x, y, z], c: P1, r: .5 }); for (let i = 0; i < 3; i++) { const t = Math.PI / 6 + i * 2 * Math.PI / 3; p.push({ p: [Math.cos(t) / a3, Math.sin(t) / a3, .8165], c: P2, r: .5 }); } S.hcp.at = p; }
    let k = "fcc", ry = 0.5, rx = 0.38, size = 0.45, rep = 1, hkl = [1, 1, 1], plane = false, spin = !matchMedia("(prefers-reduced-motion: reduce)").matches, a = 0.3615;
    root.innerHTML = `<div class="lb-bar">${seg("st", Object.entries(S).map(([q, s]) => [q, s.t]), k)}</div>
      <div class="lb-grid"><div class="lb-host lb-main lb-3d"></div><div class="lb-side"><div class="lb-read"></div></div></div>
      <div class="lb-ctl"><label>Atom size <input type="range" class="lb-sz" min="0.2" max="1" step="0.01" value="${size}"><b class="lb-szv"></b></label><label><input type="checkbox" class="lb-rep"> 2 × 2 × 2 cells</label><label class="lb-cub"><input type="checkbox" class="lb-pl"> Show plane</label>
      <span class="lb-cub lb-hkl">( ${["h", "k", "l"].map((n, i) => `<input type="number" min="-4" max="4" value="${hkl[i]}" data-i="${i}" aria-label="${n}">`).join("")} )</span><label class="lb-cub">a <input type="number" class="lb-a" min="0.2" max="0.8" step="0.0005" value="${a}"> nm</label><button class="ot-btn lb-spin"></button></div>`;
    const q = s => root.querySelector(s);
    const sub = (u, v) => u.map((x, i) => x - v[i]), dot = (u, v) => u[0] * v[0] + u[1] * v[1] + u[2] * v[2];
    const main = canvas(q(".lb-main"), (g, W, H) => {
      const s = S[k], n = rep, ctr = s.hex ? [0, 0, .8165] : [n / 2, n / 2, n / 2], sc = Math.min(W, H) / (s.hex ? 4.1 : 2.3 * n), cy = Math.cos(ry), sy = Math.sin(ry), cx = Math.cos(rx), sx = Math.sin(rx);
      // screen: x right, y up; crystal z is up
      const rot = p => { const [x, y, z] = sub(p, ctr), X = x * cy - y * sy, Y = x * sy + y * cy; return [X, z * cx + Y * sx, Y * cx - z * sx]; }, pr = p => { const r = rot(p), d = 6 * n; const m = d / (d + r[2]); return [W / 2 + r[0] * sc * m, H / 2 - r[1] * sc * m, r[2], m]; };
      const seen = new Map(); const N = s.hex ? 1 : n; for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) for (let l = 0; l < N; l++) for (const t of s.at) { const p = [t.p[0] + i, t.p[1] + j, t.p[2] + l], key = p.map(v => v.toFixed(3)).join(); if (!seen.has(key)) seen.set(key, { ...t, p }); }
      const it = []; for (const t of seen.values()) { const v = pr(t.p); it.push({ z: v[2], d: () => { const r = t.r * size * sc * v[3], gr = g.createRadialGradient(v[0] - r * .35, v[1] - r * .4, r * .1, v[0], v[1], r); gr.addColorStop(0, "#ffffff"); gr.addColorStop(.35, t.c); gr.addColorStop(1, t.c); g.fillStyle = gr; g.beginPath(); g.arc(v[0], v[1], r, 0, 7); g.fill(); g.strokeStyle = "rgba(20,15,50,.35)"; g.lineWidth = 1; g.stroke(); }, p: t.p }); }
      const ln = (p, w, w2, c) => { const u = pr(p), v = pr(w); it.push({ z: (u[2] + v[2]) / 2 + .02, d: () => { g.strokeStyle = c || mut(); g.lineWidth = w2 || 1.4; g.beginPath(); g.moveTo(u[0], u[1]); g.lineTo(v[0], v[1]); g.stroke(); } }); };
      if (s.hex) { for (let i = 0; i < 6; i++) { const p = [Math.cos(i * Math.PI / 3), Math.sin(i * Math.PI / 3)], r = [Math.cos((i + 1) * Math.PI / 3), Math.sin((i + 1) * Math.PI / 3)]; for (const z of [0, 1.633]) ln([...p, z], [...r, z]); ln([...p, 0], [...p, 1.633]); } }
      else for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) for (let l = 0; l < n; l++) for (const [p, r] of [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5], [2, 4], [2, 6], [3, 5], [3, 6], [4, 7], [5, 7], [6, 7]]) ln(corner[p].map((v, m) => v + [i, j, l][m]), corner[r].map((v, m) => v + [i, j, l][m]));
      if (s.bond && size < .8) { const L2 = [...seen.values()]; for (let i = 0; i < L2.length; i++) for (let j = i + 1; j < L2.length; j++) if (L2[i].c !== L2[j].c && Math.hypot(...sub(L2[i].p, L2[j].p)) < s.bond) ln(L2[i].p, L2[j].p, 3, "#9a97b5"); }
      const show = plane && !s.hex && hkl.some(v => v);
      if (show) { // the (hkl) plane nearest the origin, moved into the first cell for negative indices: h x + k y + l z = 1 with the origin shifted
        const off = hkl.map(v => v < 0 ? 1 : 0), D = 1 + dot(hkl, off), pts = [], F = p => dot(hkl, p) - D;
        for (const [p, r] of [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5], [2, 4], [2, 6], [3, 5], [3, 6], [4, 7], [5, 7], [6, 7]]) { const u = corner[p], v = corner[r], x = F(u), y = F(v); if (Math.abs(x) < 1e-9) pts.push(u); if (Math.abs(y) < 1e-9) pts.push(v); if (x * y < -1e-12) pts.push(u.map((m, i) => m + (v[i] - m) * x / (x - y))); }
        const uq = [...new Map(pts.map(p => [p.map(v => v.toFixed(4)).join(), p])).values()];
        if (uq.length >= 3) { const c0 = uq.reduce((m, p) => m.map((v, i) => v + p[i] / uq.length), [0, 0, 0]), nn = hkl, e1 = sub(uq[0], c0), e2 = [nn[1] * e1[2] - nn[2] * e1[1], nn[2] * e1[0] - nn[0] * e1[2], nn[0] * e1[1] - nn[1] * e1[0]];
          uq.sort((p, r) => Math.atan2(dot(sub(p, c0), e2) / Math.hypot(...e2), dot(sub(p, c0), e1) / Math.hypot(...e1)) - Math.atan2(dot(sub(r, c0), e2) / Math.hypot(...e2), dot(sub(r, c0), e1) / Math.hypot(...e1)));
          const z0 = rot(c0)[2], nr = sub(rot(c0.map((v, i) => v + nn[i])), rot(c0)); // draw what lies behind the plane first
          for (const t of it) if (t.p) t.back = (dot(nn, sub(t.p, c0))) * (nr[2] > 0 ? 1 : -1) > 1e-6; 
          const v = uq.map(pr); it.push({ z: z0, plane: true, d: () => { g.fillStyle = "rgba(14,165,198,.42)"; g.strokeStyle = "#0891b2"; g.lineWidth = 2; g.beginPath(); v.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); g.fill(); g.stroke(); } });
          const pl = it.find(t => t.plane), rest = it.filter(t => !t.plane).sort((x, y) => y.z - x.z), bk = rest.filter(t => t.p ? t.back : t.z > z0), fr = rest.filter(t => !(t.p ? t.back : t.z > z0)); [...bk, pl, ...fr].forEach(t => t.d()); } else it.sort((x, y) => y.z - x.z).forEach(t => t.d()); }
      else it.sort((x, y) => y.z - x.z).forEach(t => t.d());
      if (!s.hex) { font(g, 13, 700); g.fillStyle = ink(); g.textAlign = "center"; for (const [p, t] of [[[n * 1.3, 0, 0], "x"], [[0, n * 1.3, 0], "y"], [[0, 0, n * 1.24], "z"]]) { const v = pr(p); g.fillText(t, v[0], v[1] + 4); } }
    }, "Three-dimensional unit cell; drag to turn it");
    const bar = v => v < 0 ? `\\bar{${-v}}` : v;
    const upd = () => { const s = S[k], g = hkl[0] ** 2 + hkl[1] ** 2 + hkl[2] ** 2, d = a / Math.sqrt(g), sn = 0.1542 / 2 / d, al = s.al && s.al(...hkl);
      root.querySelectorAll(".lb-cub").forEach(x => x.style.display = s.hex ? "none" : ""); q(".lb-szv").textContent = size >= .995 ? "touching" : Math.round(100 * size) + "%"; q(".lb-spin").textContent = spin ? "Stop turning" : "Turn";
      q(".lb-read").innerHTML = `<b>${s.t}</b><table><tr><td>Atoms per cell</td><td><b>${s.n}</b></td></tr><tr><td>Coordination</td><td>${s.cn}</td></tr>${s.apf ? `<tr><td>Packing factor</td><td>${s.apf.toFixed(2)}</td></tr>` : ""}<tr><td>Geometry</td><td>${K(s.rel)}</td></tr><tr><td>Examples</td><td>${s.ex}</td></tr></table>` +
        (plane && !s.hex ? (g ? `<div class="lb-eq">${K(`d_{${hkl.map(bar).join("")}} = \\dfrac{${a}}{\\sqrt{${g}}} = ${f(d)}\\ \\text{nm}`)}</div><p>${al ? (sn < 1 ? `Allowed reflection: peak at <b>2θ = ${(2 * Math.asin(sn) * 180 / Math.PI).toFixed(1)}°</b> with Cu Kα X-rays.` : "Allowed, but the spacing is too small to diffract Cu Kα X-rays.") : "<b>Absent</b> from the X-ray pattern: waves from the other atoms in the cell cancel it."}</p>` : "<p>Choose at least one index that isn't 0.</p>") : ""); main.go(); };
    onSeg("st", v => { k = v; const A0 = { sc: .3352, bcc: .2866, fcc: .3615, dia: .5431, nacl: .5640, cscl: .4123, zns: .5409, pero: .3905 }; if (A0[v]) { a = A0[v]; q(".lb-a").value = a; } if (S[v].hex) { rep = 1; q(".lb-rep").checked = false; } q(".lb-rep").disabled = !!S[v].hex; upd(); });
    q(".lb-sz").oninput = e => { size = +e.target.value; upd(); }; q(".lb-rep").onchange = e => { rep = e.target.checked ? 2 : 1; upd(); }; q(".lb-pl").onchange = e => { plane = e.target.checked; upd(); };
    q(".lb-a").oninput = e => { const v = +e.target.value; if (v > 0.1) { a = v; upd(); } }; root.querySelectorAll(".lb-hkl input").forEach(i => i.oninput = () => { hkl[+i.dataset.i] = Math.max(-4, Math.min(4, parseInt(i.value) || 0)); plane = true; q(".lb-pl").checked = true; upd(); });
    q(".lb-spin").onclick = () => { spin = !spin; upd(); if (spin) requestAnimationFrame(tick); };
    let last = 0; const tick = t => { if (!root.isConnected || !spin) return; if (t - last > 30) { ry += .008; last = t; main.go(); } requestAnimationFrame(tick); }; if (spin) requestAnimationFrame(tick);
    let dr = null; main.cv.onpointerdown = e => { dr = [e.clientX, e.clientY, ry, rx]; spin = false; q(".lb-spin").textContent = "Turn"; main.cv.setPointerCapture(e.pointerId); }; main.cv.onpointermove = e => { if (!dr) return; ry = dr[2] - (e.clientX - dr[0]) * .009; rx = Math.max(-1.5, Math.min(1.5, dr[3] + (e.clientY - dr[1]) * .009)); main.go(); }; main.cv.onpointerup = main.cv.onpointercancel = () => { dr = null; };
    upd();
    const st = () => ({ k, size, rep, plane, hkl: hkl.slice(), fam: hkl.map(Math.abs).sort((x, y) => y - x).join(""), al: S[k].al && S[k].al(...hkl) });
    missions([
      { c: 7, t: "Show the metal structure with 2 atoms per cell, with its atoms touching.", h: "Its atoms touch along the body diagonal. Slide the atom size to the end.", why: "BCC has 2 atoms per cell and a packing factor of 0.68.", ok: s => s.k === "bcc" && s.size >= .99 },
      { c: 7, t: "Show a close-packed structure that is not cubic.", h: "Its layers stack ABAB.", why: "HCP has the same packing factor as FCC, 0.74.", ok: s => s.k === "hcp" },
      { c: 8, t: "In FCC, show a plane from the close-packed family.", h: "It cuts all three axes at the same distance.", why: "{111} planes are the slip planes of FCC metals.", ok: s => s.k === "fcc" && s.plane && s.fam === "111" },
      { c: 8, t: "In BCC, show a plane that gives no X-ray peak.", h: "BCC only shows peaks when h + k + l is even.", why: "Waves from the body-centre atoms cancel it.", ok: s => s.k === "bcc" && s.plane && s.hkl.some(v => v) && !s.al },
      { c: 8, t: "A plane cuts the axes of a cubic crystal at x = 1, y = ½ and never meets z. Show it.", h: "Take reciprocals of 1, ½ and infinity.", why: "The reciprocals are 1, 2, 0, so it is (120).", ok: s => s.k !== "hcp" && s.plane && s.hkl.join() === "1,2,0" },
      { c: 7, t: "Find the structure of silicon and show it as 2 × 2 × 2 cells.", h: "Each atom has only 4 neighbours.", why: "Diamond cubic is very open: its packing factor is only 0.34.", ok: s => s.k === "dia" && s.rep === 2 },
    ], st);
  };

  // ================================================================ 4. materials chart
  const chart = async () => {
    const D = await rj("_Data/materials.json", []), P = { rho: ["Density", "Mg m⁻³"], E: ["Young modulus", "GPa"], s: ["Strength", "MPa"], K: ["Fracture toughness", "MPa m^½"], T: ["Maximum use temperature", "°C"], a: ["Thermal expansion", "10⁻⁶ K⁻¹"] };
    const CC = { metal: "#3b82f6", ceramic: "#ea7a1e", polymer: "#db2777", elastomer: "#16a34a", composite: "#7c5cf0", natural: "#a16207" };
    const IX = { "E1": ["Light, stiff tie", "E/\\rho", "rho", "E", 1], "E2": ["Light, stiff beam", "E^{1/2}/\\rho", "rho", "E", 2], "E3": ["Light, stiff panel", "E^{1/3}/\\rho", "rho", "E", 3], "S1": ["Light, strong tie", "\\sigma/\\rho", "rho", "s", 1], "S2": ["Light, strong beam", "\\sigma^{2/3}/\\rho", "rho", "s", 1.5], "S3": ["Elastic energy stored", "\\sigma^2/E", "E", "s", .5], "K1": ["Tolerates long cracks", "K_{Ic}/\\sigma", "s", "K", 1], none: ["No index", "", null] };
    let x = "rho", y = "E", ix = "E2", hide = new Set(), sel = null, lim = 0;
    const opt = c => Object.entries(P).map(([k, [t]]) => `<option value="${k}" ${k === c ? "selected" : ""}>${t}</option>`).join("");
    root.innerHTML = `<div class="lb-bar lb-chips">${Object.entries(CC).map(([k, c]) => `<button data-c="${k}" class="on" aria-pressed="true"><i class="lb-sw" style="background:${c}"></i>${k[0].toUpperCase() + k.slice(1)}s</button>`.replace("naturals", "natural").replace("Naturals", "Natural")).join("")}</div>
      <div class="lb-grid"><div class="lb-host lb-main"></div><div class="lb-side"><div class="lb-read"></div></div></div>
      <div class="lb-ctl"><label>Job <select class="lb-ix">${Object.entries(IX).map(([k, v]) => `<option value="${k}" ${k === ix ? "selected" : ""}>${v[0]}</option>`).join("")}</select></label><label>Across <select class="lb-x">${opt(x)}</select></label><label>Up <select class="lb-y">${opt(y)}</select></label><label>Toughness at least <input type="range" class="lb-lim" min="0" max="30" step="1" value="0"><b class="lb-limv">0</b></label></div>`;
    const q = s => root.querySelector(s); let W, H, pts = []; const L = 58, B = 42, TP = 14, RR = 16;
    const live = () => D.filter(m => !hide.has(m.c) && m.K >= lim), val = m => { const I = IX[ix]; return I[2] ? Math.pow(m[I[3]], I[4] === .5 ? 2 : 1 / I[4]) / m[I[2]] : 0; };
    const main = canvas(q(".lb-main"), (g, w, h) => { W = w; H = h; const rng = k => { const v = D.map(m => m[k]); return [Math.log10(Math.min(...v)) - .12, Math.log10(Math.max(...v)) + .12]; }, rx = rng(x), ry = rng(y), X = v => L + (Math.log10(v) - rx[0]) / (rx[1] - rx[0]) * (W - L - RR), Y = v => H - B - (Math.log10(v) - ry[0]) / (ry[1] - ry[0]) * (H - B - TP);
      const lv = live().slice().sort((a, b) => val(b) - val(a)), top = IX[ix][2] ? lv.slice(0, 3) : [];
      font(g, 11); g.lineWidth = 1; for (const [r, F, ax] of [[rx, X, 0], [ry, Y, 1]]) for (let d = Math.floor(r[0]); d <= r[1]; d++) for (const m of (r[1] - r[0] < 2.6 ? [1, 2, 5] : [1])) { const v = m * 10 ** d, l = Math.log10(v); if (l < r[0] || l > r[1]) continue; g.strokeStyle = line(); g.fillStyle = mut(); g.beginPath(); if (ax) { g.moveTo(L, F(v)); g.lineTo(W - RR, F(v)); g.textAlign = "right"; g.fillText(+v.toPrecision(2), L - 7, F(v) + 4); } else { g.moveTo(F(v), TP); g.lineTo(F(v), H - B); g.textAlign = "center"; g.fillText(+v.toPrecision(2), F(v), H - B + 15); } g.stroke(); }
      font(g, 12, 600); g.textAlign = "center"; g.fillStyle = mut(); g.fillText(`${P[x][0]} (${P[x][1]})`, (L + W - RR) / 2, H - 6); g.save(); g.translate(14, (H - B) / 2); g.rotate(-Math.PI / 2); g.fillText(`${P[y][0]} (${P[y][1]})`, 0, 0); g.restore();
      g.save(); g.beginPath(); g.rect(L, TP, W - L - RR, H - TP - B); g.clip(); const I = IX[ix];
      if (I[2] === x && I[3] === y && lv[2]) { const m = lv[2], s = I[4]; g.setLineDash([7, 5]); g.strokeStyle = acc(); g.lineWidth = 2; g.beginPath(); const at = lx => Math.log10(m[y]) + s * (lx - Math.log10(m[x])); g.moveTo(X(10 ** rx[0]), Y(10 ** at(rx[0]))); g.lineTo(X(10 ** rx[1]), Y(10 ** at(rx[1]))); g.stroke(); g.setLineDash([]); }
      g.restore(); pts = []; for (const m of lv) { const px = X(m[x]), py = Y(m[y]), t = top.includes(m), on = sel === m.n; pts.push([px, py, m]); g.globalAlpha = t || on || !IX[ix][2] ? 1 : .55; g.fillStyle = CC[m.c]; g.beginPath(); g.arc(px, py, t || on ? 8 : 6, 0, 7); g.fill(); if (t || on) { g.strokeStyle = ink(); g.lineWidth = 2; g.stroke(); } g.globalAlpha = 1; }
      font(g, 12, 700); const used = []; for (const [px, py, m] of pts) if (top.includes(m) || sel === m.n) { const tw = g.measureText(m.n).width, right = px + 12 + tw < W - RR; let ty = py + 4; while (used.some(([a, b, c]) => Math.abs(b - ty) < 15 && !(a > px + 14 + tw || c < px - 14 - tw))) ty -= 15; used.push([right ? px + 12 : px - 12 - tw, ty, right ? px + 12 + tw : px - 12]); g.textAlign = right ? "left" : "right"; g.lineWidth = 4; g.strokeStyle = css("--z-card") || "#fff"; g.strokeText(m.n, px + (right ? 12 : -12), ty); g.fillStyle = ink(); g.fillText(m.n, px + (right ? 12 : -12), ty); }
    }, "Chart of material properties on logarithmic scales");
    const upd = () => { const I = IX[ix], lv = live().slice().sort((a, b) => val(b) - val(a)), m = D.find(d => d.n === sel);
      q(".lb-x").value = x; q(".lb-y").value = y; q(".lb-limv").textContent = lim; 
      q(".lb-read").innerHTML = (I[2] ? `<b>Best for: ${I[0].toLowerCase()}</b><p>Highest ${K(I[1])}</p><ol class="lb-rank">${lv.slice(0, 7).map(d => `<li><button data-n="${d.n}"><i class="lb-sw" style="background:${CC[d.c]}"></i>${d.n}</button><span>${f(val(d))}</span></li>`).join("")}</ol>` : "") + (m ? `<table class="lb-one"><tr><td colspan="2"><b>${m.n}</b></td></tr>${Object.entries(P).map(([k, [t, u]]) => `<tr><td>${t}</td><td>${m[k]} ${u}</td></tr>`).join("")}</table>` : "<p>Tap a dot to see its data. Materials above the dashed line beat it.</p>");
      q(".lb-read").querySelectorAll("[data-n]").forEach(b => b.onclick = () => { sel = b.dataset.n; upd(); }); main.go(); };
    q(".lb-ix").onchange = e => { ix = e.target.value; if (IX[ix][2]) { x = IX[ix][2]; y = IX[ix][3]; } upd(); }; q(".lb-x").onchange = e => { x = e.target.value; upd(); }; q(".lb-y").onchange = e => { y = e.target.value; upd(); }; q(".lb-lim").oninput = e => { lim = +e.target.value; upd(); };
    root.querySelectorAll("[data-c]").forEach(b => b.onclick = () => { const c = b.dataset.c; hide.has(c) ? hide.delete(c) : hide.add(c); b.classList.toggle("on", !hide.has(c)); b.setAttribute("aria-pressed", !hide.has(c)); upd(); });
    main.cv.onclick = e => { const r = main.cv.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top; let b = null, bd = 22; for (const [a, c, m] of pts) { const d = Math.hypot(a - px, c - py); if (d < bd) { bd = d; b = m; } } sel = b ? b.n : null; upd(); };
    upd();
    const st = () => ({ ix, x, y, sel, lim, hide, m: D.find(d => d.n === sel), top: live().slice().sort((a, b) => val(b) - val(a)).map(d => d.n) });
    missions([
      { c: 6, t: "Pick the best metal for a light, stiff beam.", h: "Set the job to a light, stiff beam, hide every family except metals, then tap the winner.", why: "Magnesium wins on E^½/ρ because its density is so low.", ok: s => s.ix === "E2" && s.m && s.m.n.startsWith("Magnesium") },
      { c: 6, t: "For a light, stiff tie, select any metal and check that the common structural metals score almost the same. Select titanium.", h: "Set the job to a light, stiff tie and tap Ti–6Al–4V.", why: "Steel, aluminium, magnesium and titanium all have E/ρ near 25.", ok: s => s.ix === "E1" && s.m && s.m.n.startsWith("Titanium") },
      { c: 6, t: "Ceramics have a high E/ρ but are brittle. Set a toughness limit that removes them all, and choose the best remaining material for a light, stiff panel.", h: "Raise the toughness limit above 10, choose the panel job, and select the top material.", why: "With a toughness limit, CFRP leads for panels.", ok: s => s.ix === "E3" && s.lim >= 10 && s.m && s.top[0] === s.m.n },
      { c: 6, t: "Find the best material for a spring that stores the most elastic energy per volume.", h: "Use the job “Elastic energy stored” and tap the leader.", why: "Rubbers win because their modulus is so low compared with their strength.", ok: s => s.ix === "S3" && s.m && s.top[0] === s.m.n },
      { c: 19, t: "Plot fracture toughness against strength and select a material that can be both strong (over 800 MPa) and tough (over 50).", h: "Use the job “Tolerates long cracks”, or set the axes yourself, and look at the top right.", why: "Tempered steels, titanium and superalloys combine both, which is why they are used in critical parts.", ok: s => s.x === "s" && s.y === "K" && s.m && s.m.s > 800 && s.m.K > 50 },
    ], st);
  };
  await ({ phase, tensile, cell, chart }[o.m] || phase)();
}
