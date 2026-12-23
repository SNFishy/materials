"""Every Rearrange It answer must satisfy its equation, and no wrong option may."""
import sys, os, re, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
import sympy as sp
from sympy.parsing.latex import parse_latex
from trextra import REARRANGE
R = random.Random(4); bad = 0
def P(t):
    t = re.sub(r"\\[a-zA-Z]+|d", lambda m: "z" if m.group(0) == "d" else m.group(0), t)   # sympy reads d as a differential
    t = re.sub(r"\\left|\\right", "", t)
    t = re.sub(r"\\exp\(((?:[^()]|\([^()]*\))*)\)", r"e^{\1}", t)
    t = re.sub(r"(?<![a-z])([A-Za-z0-9])\(", r"\1\\cdot (", t)   # V(1 - x) is a product, not a function
    t = re.sub(r"(\\(?:gamma|tau|sigma|rho|pi)(?:_[a-zA-Z])?|_[a-zA-Z0-9])\(", r"\1\\cdot (", t)
    t = re.sub(r"\\(sin|cos)\\theta", r" \\cdot \\\1(\\theta)", t)
    return parse_latex(t).subs(sp.Symbol("pi"), sp.pi).subs(sp.Symbol("e"), sp.E)
def rhs(s): return P(s.split("=", 1)[1])
for c, e, v, a, w in REARRANGE:
    l, r = (P(x) for x in e.split("=", 1)); var = P(v); D = l - r
    assert var in D.free_symbols, (e, v, D.free_symbols)
    tries = 0
    # pick every quantity on the right (the target included), work out the left, then see whether the answer gives the target back
    left = next(iter(l.free_symbols))
    def worst(ans):
        out = []
        for _ in range(6):
            sub = {q: sp.Float(R.uniform(.55, .95)) for q in r.free_symbols}
            want = sub[var] if var in sub else None
            got_l = [z for z in sp.solve(l - r.subs(sub).evalf(), left) if z.is_real and z > 0] or [z for z in sp.solve(l - r.subs(sub).evalf(), left) if z.is_real]
            full = {**sub, left: got_l[0]}
            if want is None: want = got_l[0]
            full.pop(var, None)
            v_ = ans.subs(full).evalf()
            if v_.free_symbols or v_.atoms(sp.Function): raise SystemExit(f'cannot evaluate {e} | {ans} | {v_}')
            out.append(abs(complex(v_) - complex(want)))
        return out
    good = worst(rhs(a))
    if max(good) > 1e-9: bad += 1; print("WRONG ANSWER", c, e, a, good[:2])
    if len({a, *w}) != 4: bad += 1; print("DUP", e)
    for x in w:
        if min(worst(rhs(x))) < 1e-6: bad += 1; print("WRONG OPTION IS RIGHT", e, x)
print(len(REARRANGE), "rearrangements,", bad, "bad")
