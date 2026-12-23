"""usage: rawtex.py <site>: every LaTeX command in the data files must sit inside $...$."""
import json, glob, re, sys
bad = {}
def chk(s, where):
    t = re.sub(r"\$\$.*?\$\$|\$[^$]*\$", "", s, flags=re.S)
    if re.search(r"\\[a-zA-Z]{2}|\^\{|_\{|\$", t): bad.setdefault(where, []).append(s[:140])
def walk(o, w):
    if isinstance(o, str): chk(o, w)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("chk", "latex", "tex", "units") and not (k == "ans" and "chk" in o): walk(v, w)
    elif isinstance(o, list):
        for v in o: walk(v, w)
for f in glob.glob(sys.argv[1] + "/v/_Data/**/*.json", recursive=True):
    if not f.endswith("pchk.json"): walk(json.load(open(f)), f.split("_Data/")[1])
print("raw LaTeX in", sum(map(len, bad.values())), "strings"); [print(k, len(v), v[0]) for k, v in bad.items()]
