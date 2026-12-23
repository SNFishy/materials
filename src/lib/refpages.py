"""Reference pages: All Definitions, All Equations (formulae), Derivation Index, the Formula Book and the Statistical Tables;
plus _Data/explore.json (chapter mind maps built from the Simple Notes)."""
import re
import texfix
import matdata
from pagekit import fm, site, dv, back, subnav, lede, about, pagefoot, join, cards
from hubs import SUB


def _ref(title, kind, folder_lede):
    return join(fm(["oc-wide", "oc-site"], [f"oc/{kind.lower()}"]), site("Chapters"),
                back([["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [None, title]]), subnav(SUB["Chapters"], kind if kind != "Equations" else "Formulae"),
                f"# {title}", lede(folder_lede), dv("reference", {"kind": kind}), pagefoot([("Chapters", "← Back to Chapters"), ("00 Home", "⌂ Home")]))


def _sheet(title, lede_txt, body, label, about_txt):
    return join(fm(["oc-wide", "oc-site", "oc-datasheet"], ["oc/datasheet"]), site("Look Up"),
                back([["00 Home", "⌂ Home"], ["Look Up", "Look Up"], [None, title]]), subnav(SUB["Look Up"], label),
                f"# {title}", lede(lede_txt), about(about_txt), body, pagefoot([("Look Up", "← Back to Look Up"), ("00 Home", "⌂ Home")]))


def _tab(groups):
    out = []
    for g, rows in groups:
        out.append(f"## {g}\n| Result | Formula | Chapter |\n|---|---|---|\n" + "\n".join(f"| {n} | ${f.replace('|', chr(92) + 'vert ')}$ | [[{c:02d} Equations\\|{c}]] |" for n, f, c in rows))
    return "\n\n".join(out)


def _book(CHS, parts):
    out = []
    for name, a, b in parts:
        rows = [f"| {e['name']} | ${e['latex'].replace('|', chr(92) + 'vert ')}$ | [[{n:02d} Equations\\|{n}]] |" for n in range(a, b + 1) if n in CHS for e in CHS[n]["eqns"]]
        out.append(f"## {name}\n| Formula | | Chapter |\n|---|---|---|\n" + "\n".join(rows))
    return "\n\n".join(out)


def pages(CHS, S):
    out = {}
    out["02 Definitions/All Definitions.md"] = _ref("All Definitions", "Definitions", "One chapter of definitions at a time. Pick a chapter chip, or search every chapter at once.")
    out["03 Equations/All Equations.md"] = _ref("All Equations", "Equations", "Every formula in the course with what each symbol means and when to use it. Pick a chapter or search them all.")
    rows = []
    for n, C in sorted(CHS.items()):
        if C["derivs"]:
            rows.append(f"## Chapter {n} · {C['title']}\n" + "\n".join(f"- [[{n:02d} Derivations#{d['name']}|{d['name']}]] → {d['goal']}" for d in C["derivs"]))
    out["04 Derivations/Derivation Index.md"] = join(fm(["oc-wide", "oc-site"], ["oc/derivations"]), site("Chapters"), back([["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [None, "Derivation Index"]]),
                                                subnav(SUB["Chapters"], "Derivations"), "# Derivation Index", lede(f"All {S['derivs']} derivations and derivations, chapter by chapter. Practise them in [[Build the Derivation]]."),
                                                "\n\n".join(rows), pagefoot([("Chapters", "← Back to Chapters"), ("00 Home", "⌂ Home")]))
    out["05 Formulae/Formula Book.md"] = _sheet("Formula Book", "Every formula in the course on one page, by level, with the chapter that teaches it.", _book(CHS, S["parts"]), "Formula Book",
                                                "Exam boards and universities differ in what they give you: check your own data sheet to see which of these you must learn.")
    out["05 Formulae/Materials Data.md"] = _sheet("Materials Data", "Typical room-temperature properties of 47 materials. Compare them on the [[Materials Chart]].", matdata.table(), "Materials Data",
                                                  "Rounded, typical values for learning, not for design. Strength means yield stress for metals, tensile strength for polymers and composites, and bending or tensile strength for ceramics and wood.")
    return out


def explore_json(CHS):
    mind = {}
    strip = lambda s: re.sub(r"\[\[[^|\]]*\|([^\]]+)\]\]", r"\1", s).replace("[[", "").replace("]]", "").replace("**", "")
    for n, C in sorted(CHS.items()):
        br, links = [], []
        for h, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", C["simple"], flags=re.S | re.M):
            if re.match(r"Common mistakes", h):
                continue
            if re.match(r"Links to related", h):
                for m in re.finditer(r"^- \[\[(\d+) Simple Notes\|[^·]*· ([^\]]+)\]\]:\s*(.+)$", body, flags=re.M):
                    links.append({"n": int(m.group(1)), "t": m.group(2).strip(), "why": m.group(3).strip()})
                continue
            pts = [strip(re.sub(r"^- ", "", x)).strip() for x in body.split("\n") if x.startswith("- ")]
            leaves = [m.group(1) for m in re.finditer(r"\[\[[^|\]]*\|([^\]]+)\]\]", body)][:3] or [texfix.trunc(p, 30) for p in pts[:2]]
            t = re.sub(r"\s*\(\d+\.\d+\)\s*$", "", h)
            br.append({"t": t, "h": h, "leaves": leaves, "pts": pts})
        mind[str(n)] = {"title": C["title"], "page": f"{n:02d} Simple Notes", "branches": br, "links": links}
    return {"mind": mind, "motd": [], "timeline": []}
