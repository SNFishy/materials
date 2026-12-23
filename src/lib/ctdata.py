"""What a chapter's Trainers tab needs: _Data/ct/NN.json. The 40 activities are built from it in the browser (engine-new/ctrain)."""
import re
import texfix

def plain(s):
    """Text without links or bold/italic stars; stars inside $...$ (as in r^*) stay."""
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", str(s))
    return re.sub(r"(\$[^$]*\$)|\*+", lambda m: m.group(1) or "", s).strip()


def _notes(C):
    """The notes as short points: every sentence of every section, without callouts, tables and displayed equations."""
    out = []
    for h, body in re.findall(r"^## \d+\.\d+ (.+?)$(.*?)(?=^## |\Z)", C["source"], flags=re.S | re.M):
        body = re.sub(r"\$\$.*?\$\$", "", body, flags=re.S)
        lines = [re.sub(r"^\s*[-*]\s+|^\s*\d+\.\s+", "", l) for l in body.split("\n") if l.strip() and not re.match(r"\s*(>|\||#|```)", l)]
        pts = [plain(x) for l in lines for x in texfix.split_sentences(l, ".", 30)]
        pts = [p for p in pts if 35 <= len(p) <= 260 and p.count("$") % 2 == 0 and not re.match(r"(It|This|That|These|They|Its|So|But|Then|Here|Both) ", p)]
        if pts:
            out.append({"h": h, "b": pts})
    return out


def chapter(C, cards, drill, parts):
    from trdata import _parse_where
    skip = {"Name the term", "Derivation idea", "True or false", "Common mistakes"}
    topics = list(dict.fromkeys(x["tag"] for x in drill if x.get("k") != "mcq"))
    units = sorted({x["ans"].split("\\ ", 1)[1] for x in drill if x.get("chk") and "\\ " in x["ans"]})
    return {"n": C["n"], "title": C["title"], "level": next(i for i, p in enumerate(parts) if p[1] <= C["n"] <= p[2]),
            "defs": [[plain(t), plain(d)] for t, d in C["defs"]], "cards": [[plain(q), plain(a), deck] for deck, q, a in cards if deck not in skip], "notes": _notes(C),
            "eqns": [{"n": e["name"], "tex": e["latex"], "use": plain(e["use"] or ""), "syms": _parse_where(e["where"])} for e in C["eqns"] if e["latex"]],
            "mistakes": [[plain(w), plain(r)] for w, r in C["mistakes"]], "topics": topics, "units": units}
