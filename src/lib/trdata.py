"""Question pools for the generic trainer engine: _Data/tr/<id>.json {title, mode, about, items}.
The calculation drills are lazy: the trainer file only lists how many questions each chapter has, and the questions
themselves are read from _Data/drill/NN.json when they are needed."""
import random, re
import texfix, trextra
from registry import DRILL_SETS

COMMAND_WORDS = [
    ("State", "Give a short answer or fact. No explanation is needed."), ("Define", "Give the exact meaning of the term, usually in one sentence."), ("Describe", "Say what happens or what something looks like, without giving reasons."),
    ("Explain", "Give reasons, linking cause to effect with 'because' or 'so'."), ("Calculate", "Work out a numerical answer, showing the working and the unit."), ("Show that", "The answer is given: every step to it must be shown, to one more significant figure than the value quoted."),
    ("Estimate", "Use sensible approximations and say that the result is approximate."), ("Determine", "Work out the answer from the data given, and show how."), ("Derive", "Start from stated principles and reach the equation, with every step."),
    ("Suggest", "Apply what you know to a new situation. More than one answer may be right."), ("Compare", "Give similarities and differences, point by point, for both things."), ("Evaluate", "Weigh up evidence for and against, then reach a conclusion."),
    ("Discuss", "Give a balanced account of several points, with reasons."), ("Justify", "Give the reasons that support a choice or an answer."), ("Sketch", "Draw the shape and label the key features. It need not be to scale."), ("Deduce", "Draw a conclusion from what has just been shown."),
]

METHODS = [
    ("A bolt has curved beach marks starting at a thread root. What caused it to fail?", "Fatigue", 20), ("A stainless pipe in hot salty water has fine branching cracks and almost no deformation. What is the likely cause?", "Stress-corrosion cracking", 21),
    ("A turbine blade has slowly become longer and has small voids along its grain boundaries. What happened?", "Creep", 20), ("A fracture surface is covered in dimples and the bar has necked. What kind of failure is this?", "Ductile overload", 19),
    ("A ship plate cracked on a freezing day, with flat, shiny facets and chevrons. What kind of failure is this?", "Brittle cleavage fracture", 19), ("A high-strength steel bolt cracks a day after electroplating, along its grain boundaries. What is the likely cause?", "Hydrogen embrittlement", 21),
    ("A stainless steel weld corrodes in a narrow band on each side. What is the likely cause?", "Sensitisation (chromium carbides at grain boundaries)", 17), ("Steel screws in a brass plate rust away quickly at sea. What is the likely cause?", "Galvanic corrosion", 21),
    ("A CFRP panel has no surface mark after an impact but fails later in compression. What is the likely cause?", "Delamination", 25), ("A clear plastic has whitened bands with fine fibrils across them. What are they?", "Crazes", 13),
    ("A plastic clip gradually loses its grip over months at constant shape. What is happening?", "Stress relaxation", 24), ("An aluminium alloy left at its ageing temperature too long is weaker. What happened?", "Overageing", 11),
    ("A casting has compositions that vary from the centre to the edge of each grain. What is this called?", "Coring", 12), ("A deep-drawn cup has a wavy rim. What caused it?", "Crystallographic texture (earing)", 22),
    ("A ceramic part passes in small test bars but a large part breaks at a lower stress. What explains this?", "The Weibull size effect", 14), ("A metal wire becomes harder each time it is bent. What is happening?", "Work hardening", 11),
    ("A powder compact becomes dense at high temperature without melting. What process is this?", "Sintering", 14), ("Fine precipitates grow while others vanish during long heating. What process is this?", "Ostwald ripening", 16),
    ("An alloy separates everywhere at once with no nucleation barrier. What process is this?", "Spinodal decomposition", 15), ("Steel becomes very hard almost instantly on quenching, with no change of composition. What transformation is this?", "Martensitic transformation", 16),
    ("A bent wire springs back to its first shape when warmed. What effect is this?", "Shape memory", 26), ("A plate holds a small crack that reaches its critical length and runs at once. What property has been exceeded?", "Fracture toughness", 19),
    ("A small hole forms in stainless steel in seawater while the rest looks perfect. What is this?", "Pitting corrosion", 21), ("Cold-worked brass becomes soft with new, equal-sized grains after heating. What has happened?", "Recrystallisation", 11),
]

FACTS = [
    ("structure", [("Crystal structure of copper?", "FCC", 7), ("Crystal structure of iron at room temperature?", "BCC", 7), ("Crystal structure of magnesium?", "HCP", 7), ("Crystal structure of silicon?", "Diamond cubic", 7), ("Crystal structure of martensite in steel?", "Body-centred tetragonal", 17), ("Crystal structure of MgO?", "Rock salt (NaCl) type", 7),
      ("Crystal structure of austenite?", "FCC", 17), ("Crystal structure of ferrite?", "BCC", 17), ("Crystal structure of titanium at room temperature?", "HCP", 7), ("Crystal structure of tungsten?", "BCC", 7), ("Crystal structure of aluminium?", "FCC", 7), ("Crystal structure of nickel?", "FCC", 7)]),
    ("temperature", [("Eutectoid temperature of iron–carbon?", "727 °C", 12), ("Temperature at which pure iron becomes FCC on heating?", "912 °C", 7), ("Melting point of iron?", "1538 °C", 7), ("Eutectic temperature of lead–tin?", "183 °C", 12), ("Eutectic temperature of iron–carbon?", "1147 °C", 12), ("α to β transition of pure titanium?", "882 °C", 18), ("Melting point of aluminium?", "660 °C", 18), ("Melting point of copper?", "1085 °C", 12), ("Curie temperature of iron?", "770 °C", 26)]),
    ("composition", [("Eutectoid carbon content of steel?", "0.76 wt% C", 12), ("Maximum carbon in austenite?", "2.14 wt% C", 12), ("Maximum carbon in ferrite?", "0.022 wt% C", 12), ("Carbon content of cementite?", "6.70 wt% C", 12), ("Eutectic carbon content of iron–carbon?", "4.30 wt% C", 12), ("Minimum chromium in stainless steel?", "about 10.5 wt% Cr", 17), ("Eutectic composition of lead–tin?", "61.9 wt% Sn", 12), ("Main additions in 304 stainless steel?", "about 18% Cr, 8% Ni", 17)]),
    ("number", [("Packing factor of FCC?", "0.74", 7), ("Packing factor of BCC?", "0.68", 7), ("Packing factor of simple cubic?", "0.52", 7), ("Packing factor of diamond cubic?", "0.34", 7), ("Largest Schmid factor?", "0.5", 11), ("Taylor factor of random FCC?", "3.06", 22), ("Ideal c/a ratio of HCP?", "1.633", 7), ("Stress concentration at a round hole?", "3", 19), ("Fraction of ceramic samples surviving at σ₀?", "0.37", 14)]),
    ("modulus", [("Young modulus of steel?", "210 GPa", 2), ("Young modulus of aluminium?", "70 GPa", 2), ("Young modulus of diamond?", "about 1000 GPa", 2), ("Young modulus of copper?", "about 120 GPa", 2), ("Young modulus of titanium?", "about 115 GPa", 18), ("Young modulus of alumina?", "about 380 GPa", 14), ("Young modulus of epoxy?", "about 3 GPa", 25)]),
]

UNITS = [
    ("stress", "Pa", 2), ("strain", "no unit", 2), ("stiffness of a spring", "N m⁻¹", 1), ("density", "kg m⁻³", 1), ("fracture toughness", "MPa m^½", 19), ("energy release rate", "J m⁻²", 19), ("diffusion coefficient", "m² s⁻¹", 10), ("diffusion flux", "kg m⁻² s⁻¹", 10),
    ("dislocation density", "m⁻²", 9), ("activation energy", "J mol⁻¹", 10), ("viscosity", "Pa s", 14), ("Hall–Petch coefficient", "MPa m^½", 11), ("elastic energy per unit volume", "J m⁻³", 2), ("electrical conductivity", "S m⁻¹", 26), ("mobility", "m² V⁻¹ s⁻¹", 26),
    ("corrosion current density", "A m⁻²", 21), ("thermal expansion coefficient", "K⁻¹", 4), ("thermal conductivity", "W m⁻¹ K⁻¹", 26), ("creep strain rate", "s⁻¹", 20), ("specific stiffness", "J kg⁻¹", 6), ("creep compliance", "Pa⁻¹", 24), ("molar mass", "g mol⁻¹", 13), ("molar entropy", "J mol⁻¹ K⁻¹", 15),
]


def _parse_where(where):
    """'where $T$ = time, $d$ = distance' → [(sym, meaning)]"""
    w = re.sub(r"^where\s*", "", where or "")
    out = []
    for m in re.finditer(r"(\$[^$]+\$(?:\s*(?:and|,)\s*\$[^$]+\$)*)\s*(?:=|is|are)\s*(.+?)(?=,\s*\$|\.\s*$|\.\s+[A-Z]|$)", w):
        meaning = m.group(2).strip().rstrip(".")
        if 3 <= len(meaning) <= 120:
            out.append((m.group(1).strip(), meaning))
    return out


def _nostar(o):
    """The trainer cards render $...$ and **bold** but not *italic*, so single stars outside maths are dropped."""
    if isinstance(o, str):
        return re.sub(r"(\$[^$]*\$|\*\*)|\*", lambda m: m.group(1) or "", o)
    if isinstance(o, dict):
        return {k: _nostar(v) for k, v in o.items()}
    return [_nostar(x) for x in o] if isinstance(o, (list, tuple)) else o


def build(chapters, cards_by_ch, drills):
    R = random.Random(19)
    T = {}
    allc = sorted(chapters)

    def put(k, title, mode, about, items, **extra):
        for i, it in enumerate(items):
            it.setdefault("id", f"{k}-{i}")
        items = [_nostar(it) for it in items]
        T[k] = {"title": title, "mode": mode, "about": about, "items": items, **extra}

    # ---- Recall
    put("t-flip", "Flashcard Flip", "flip", "Every flashcard in the course. Think of the answer, flip, then rate yourself.",
        [{"c": n, "q": q, "a": a, "tag": deck} for n in allc for deck, q, a in cards_by_ch[n]])
    put("t-define", "Define It", "type", "You get the term; write the definition. It is auto-marked against the key words and you can change the mark.",
        [{"c": n, "q": f"Define: **{t}**", "a": d, "pts": texfix.split_sentences(d, ".;", 8)[:3] or [d], "rows": 3} for n in allc for t, d in chapters[n]["defs"]])
    eqs = [(n, e) for n in allc for e in chapters[n]["eqns"] if e["latex"]]
    items = []
    for n, e in eqs:
        near = [x for m, x in eqs if x["name"] != e["name"] and abs(m - n) <= 3] or [x for m, x in eqs if x["name"] != e["name"]]
        R.shuffle(near)
        if len(near) < 3:
            continue
        items.append({"c": n, "q": f"Which is the formula for **{e['name']}**?", "opts": [f"$${e['latex']}$$"] + [f"$${x['latex']}$$" for x in near[:3]], "ans": 0, "ex": e["use"] or ""})
    put("t-eqrecall", "Formula Recall", "mcq", "Pick the right formula from four. The wrong options are real formulae from nearby chapters.", items)
    pairs = [(n, e, s, m) for n, e in eqs for s, m in _parse_where(e["where"])]
    items = []
    for n, e, s, m in pairs:
        others = list({mm for _, _, ss, mm in pairs if mm != m})
        R.shuffle(others)
        if len(others) >= 3:
            items.append({"c": n, "q": f"In $${e['latex']}$$ what does {s} stand for?", "opts": [m] + others[:3], "ans": 0, "ex": f"From {e['name']}."})
    put("t-symbols", "Notation", "mcq", "Every symbol in every formula: what it means.", items)
    items = []
    for g, rows in FACTS:
        for q, a_, ch in rows:
            wr = list(dict.fromkeys(b_ for _, b_, _ in rows if b_ != a_)); R.shuffle(wr)
            if len(wr) >= 3:
                items.append({"c": ch, "q": q, "opts": [a_] + wr[:3], "ans": 0, "ex": f"{q.rstrip('?')}: {a_}."})
    put("t-results", "Key Facts", "mcq", "Structures, temperatures, compositions and values worth knowing by heart.", items)
    items = []
    for q, u, ch in UNITS:
        wr = list(dict.fromkeys(x for _, x, _ in UNITS if x != u)); R.shuffle(wr)
        items.append({"c": ch, "q": f"What is the usual unit of **{q}**?", "opts": [u] + wr[:3], "ans": 0, "ex": f"{q[0].upper() + q[1:]}: {u}."})
        same = [x for x, y, _ in UNITS if y == u]; other = [x for x, y, _ in UNITS if y != u]; R.shuffle(other)
        items.append({"c": ch, "q": f"Which quantity is measured in **{u}**?", "opts": [q] + other[:3], "ans": 0, "ex": f"{q[0].upper() + q[1:]}: {u}."})
    put("t-exact", "Units", "mcq", "Match quantities to their units, both ways round.", items)
    items = []
    for n in allc:
        for line in chapters[n]["source"].split("\n"):
            for m in re.finditer(r"\*\*([^*$]{3,40})\*\*", line):
                sent = re.sub(r"^[-*>\s]+", "", line).strip()
                if len(sent) < 50 or len(sent) > 320:
                    continue
                q = sent.replace(m.group(0), "_____", 1).replace("**", "")
                items.append({"c": n, "q": q, "a": m.group(1), "alts": [], "ex": sent.replace("**", "")})
    seen = set()
    items = [x for x in items if not (x["q"] in seen or seen.add(x["q"]))]
    put("t-cloze", "Fill the Gap", "cloze", "A sentence from the notes with the key word missing. Type it: spelling slips are forgiven.", items)
    put("t-tf", "True or False", "tf", "Quick-fire statements from every chapter, each with the reason.",
        [{"c": n, "s": t["s"], "t": t["t"], "ex": t["ex"]} for n in allc for t in chapters[n]["tf"]])
    mcqs = [{"c": n, "q": m["q"], "opts": m["opts"], "ans": m["ans"], "ex": m["ex"]} for n in allc for m in chapters[n]["mcq"]]
    gen_mcq = [{"c": n, "q": d["q"], "opts": d["opts"], "ans": d["ans"], "ex": d["ex"], "tag": d["tag"]} for n in allc for d in drills.get(n, []) if d.get("k") == "mcq"]
    put("t-speed", "Speed Round", "speed", "60 seconds. Answer as many multiple-choice questions as you can.", [dict(x) for x in mcqs + gen_mcq])
    # ---- Understanding
    put("t-why", "Explain Why", "type", "Write the explanation. It is auto-marked against the model answer's key points; you can change the mark.",
        [{"c": n, "q": w["q"], "a": w["a"], "pts": texfix.split_sentences(w["a"], ".", 10), "rows": 5} for n in allc for w in chapters[n]["why"]])
    # Derivation Gaps: each derivation with one step blanked; the other choices are steps from other derivations nearby
    gaps = []
    for n in allc:
        for d in chapters[n]["derivs"]:
            st = d["steps"]
            if len(st) < 3:
                continue
            near = [x for m in (n, n - 1, n + 1, n - 2, n + 2) if m in chapters for dd in chapters[m]["derivs"] if dd is not d for x in dd["steps"]]
            for i, s0 in enumerate(st):
                rr = random.Random(f"gap{n}-{d['name']}-{i}")
                pool = [x for x in dict.fromkeys(near) if x != s0 and x not in st]
                pool.sort(key=lambda x: abs(len(x) - len(s0)) + rr.random() * 25)
                if len(pool) < 3:
                    continue
                shown = "\n".join(f"{j + 1}. " + ("▢ ______" if j == i else x) for j, x in enumerate(st))
                gaps.append({"c": n, "q": f"**{d['name']}**" + (f"\nStart: {d['start']}" if d.get("start") else "") + "\n" + shown + "\nWhich step fills the gap?",
                             "opts": [s0] + pool[:3], "ans": 0, "ex": "The full derivation: " + " → ".join(st)})
    put("t-gaps", "Derivation Gaps", "mcq", "Each derivation is shown with one step missing. Pick the step that fills the gap; the other choices are steps from nearby derivations. Then read the full derivation.", gaps)
    put("t-explain", "Long Answers", "type", "Long exam-style questions that ask you to explain, interpret or criticise. Write in full sentences: each mark point is auto-marked and you can change the mark.",
        [{"c": n, "q": e["q"], "a": " ".join(m.replace("✓", "").strip() for m in e["ms"]), "pts": [m.replace("✓", "").strip() for m in e["ms"]], "rows": 8} for n in allc for e in chapters[n].get("explain", [])])
    put("t-concept", "Concept Check", "mcq", "Multiple choice on the ideas in every chapter, with the reason for the right answer.", [dict(x) for x in mcqs + gen_mcq])
    put("t-oddone", "Odd One Out", "mcq", "Which one doesn't belong? Read the reason after you choose.",
        [{"c": n, "q": "Which is the odd one out?", "opts": [o["odd"]] + [x for x in o["items"] if x != o["odd"]], "ans": 0, "ex": o["why"]} for n in allc for o in chapters[n]["oddone"]])
    put("t-classify", "Sort It", "classify", "Put each item into its group, then check. Eight items per round.",
        [{"c": n, "name": cl["name"], "cats": cl["cats"], "items": cl["items"]} for n in allc for cl in chapters[n]["classify"]])
    put("t-order", "Put It in Order", "order", "Click the steps in the right order.",
        [{"c": n, "name": o["name"], "steps": o["steps"]} for n in allc for o in chapters[n]["order"]])
    items = []
    for n in allc:
        cs = chapters[n]["cause"]
        for i, (a, b) in enumerate(cs):
            others = [y for j, (x, y) in enumerate(cs) if j != i]
            R.shuffle(others)
            if len(others) >= 3:
                items.append({"c": n, "q": f"What follows? **{a}**", "opts": [b] + others[:3], "ans": 0, "ex": f"{a} ⇒ {b}."})
    put("t-cause", "Cause and Effect", "mcq", "Match each condition to what follows from it. The wrong options are real consequences from the same chapter.", items)
    put("t-mistake", "Spot the Mistake", "type", "Each statement is wrong. Write what is wrong and the correct version.",
        [{"c": n, "q": f"What is wrong with this statement? *\"{w}\"*", "a": r, "pts": [r], "rows": 3} for n in allc for w, r in chapters[n]["mistakes"]])
    items = []
    for q, m, ch in METHODS:
        others = list({mm for _, mm, c2 in METHODS if mm != m and abs(c2 - ch) <= 40} or {mm for _, mm, _ in METHODS if mm != m})
        R.shuffle(others)
        items.append({"c": ch, "q": q, "opts": [m] + others[:3], "ans": 0, "ex": m + "."})
    put("t-method", "Name the Failure", "mcq", "Read the evidence and name the mechanism, process or technique.", items)
    put("t-derive", "Build the Derivation", "order", "Click the steps of each derivation or derivation in order. Start and result are shown.",
        [{"c": n, "name": d["name"], "steps": d["steps"], "start": d["start"], "goal": d["goal"]} for n in allc for d in chapters[n]["derivs"]])
    items = []
    for n in allc:
        C = chapters[n]
        items.append({"c": n, "q": C["teach"] or f"Explain chapter {n} to a friend.", "a": C["meta"].get("oneline", ""), "pts": [p for x in C["spec"] for p in x["pts"]][:6], "rows": 8})
        for h, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", C["simple"], flags=re.S | re.M):
            bl = [re.sub(r"\[\[[^|\]]*\|([^\]]+)\]\]", r"\1", re.sub(r"^- ", "", x)).replace("[[", "").replace("]]", "") for x in body.split("\n") if x.startswith("- ")]
            if len(bl) >= 2 and not re.search(r"mistake|related|links", h, re.I):
                items.append({"c": n, "q": f"Explain in your own words: **{re.sub(r' *\(\d+\.\d+\)', '', h)}** (chapter {n})", "a": " ".join(bl), "pts": bl[:5], "rows": 6})
    put("t-teach", "Teach It Back", "type", "Explain a topic as if teaching a friend. It is auto-marked against the key points from the Simple Notes.", items)
    # ---- Calculation: lazy drills over _Data/drill/NN.json
    counts = {n: len(drills.get(n, [])) for n in allc}
    about = {"t-drill": "Every question type in the course with fresh numbers: {n:,} questions. Type the number, with or without its unit; working shown after each answer.",
             "t-pure": "Density, springs, stress and strain, thermal expansion, composites and selection.", "t-y1": "Unit cells, Bragg's law, vacancies, diffusion, strengthening, phase diagrams, polymers and ceramics.",
             "t-y2": "Thermodynamics, nucleation, steels, light alloys, fracture, fatigue, creep and corrosion.", "t-y3": "Crystal plasticity, fracture mechanics, viscoelasticity, composites, functional materials and characterisation.",
             "t-crystal": "Unit cells, planes and X-rays, defects, diffusion and slip.", "t-alloy": "Strengthening, phase diagrams, thermodynamics, transformations, steels and light alloys.",
             "t-poly": "Polymers, ceramics and glasses, viscoelasticity and composites.", "t-fail": "Tensile behaviour, fracture, fatigue, creep, corrosion and the techniques used to investigate them."}
    titles = {k: page for k, page, *_ in __import__("registry").TRAINERS}
    for k, chs in DRILL_SETS.items():
        chs = [c for c in (chs or allc) if c in counts]
        lazy = {str(c): counts[c] for c in chs if counts[c]}
        T[k] = {"title": titles[k], "mode": "maths", "about": about[k].format(n=sum(lazy.values())), "items": [], "lazy": lazy, "n": sum(lazy.values())}
    # ---- the data trainers the sister apps have
    put("t-constants", "Constants and Data", "numeric", "Type the value from memory. Constants need to be close; typical material properties have a wider margin because books differ.", trextra.constants())
    put("t-higher", "Higher or Lower", "mcq", "Two real materials, one property. Pick the one with the higher value, then see both numbers.", trextra.higher(random.Random(7)))
    put("t-units", "Unit Conversions", "numeric", "The conversions that cost marks: stresses, densities, areas, crystal sizes, energies and fracture units.", trextra.conversions())
    put("t-rearrange", "Rearrange It", "mcq", "Make the letter asked for the subject of the equation.", trextra.rearrange())
    put("t-scaling", "Scaling Laws", "mcq", "Proportional reasoning: one thing changes, so what happens to the other?", trextra.scaling())
    # ---- Exam practice
    items = []
    for w, d in COMMAND_WORDS:
        others = R.sample([x for x in COMMAND_WORDS if x[0] != w], 3)
        items.append({"c": None, "q": f"What does **{w}** ask you to do?", "opts": [d] + [o[1] for o in others], "ans": 0, "ex": f"{w}: {d}"})
        items.append({"c": None, "q": f"Which command word means: {d}", "opts": [w] + [o[0] for o in others], "ans": 0, "ex": f"{w}: {d}"})
    put("t-command", "Command Words", "mcq", "What each exam command word is asking for.", items)
    items = []
    for n in allc:
        for s in chapters[n]["short"]:
            ms = [m.replace("✓", "").strip() for m in s["ms"]]
            of = len(ms)
            for got in sorted({0 if of > 1 else 1, max(0, of - 1), of}):
                keep = sorted(R.sample(range(of), got)) if got else []
                if got == 0:
                    ans = "This is a " + chapters[n]["title"].lower() + " question, so you use the usual method from that chapter to get the answer."
                    why = "No mark point is made: the answer repeats the question without the required steps."
                else:
                    ans = " ".join(ms[i][0].upper() + ms[i][1:] + ("" if ms[i].endswith(".") else ".") for i in keep)
                    miss = [ms[i] for i in range(of) if i not in keep]
                    why = "Each point made earns its mark." + (f" Missing: {'; '.join(miss)}." if miss else " Every point is there.")
                items.append({"c": n, "q": re.sub(r"\s*\[\d+\]\s*$", "", s["q"]), "ans": ans, "ms": s["ms"], "of": of, "got": got, "why": why})
    put("t-examiner", "Mark It Yourself", "mark", "Be the examiner: read the student's answer and the mark scheme, then award the mark.", items)
    return T
