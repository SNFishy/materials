"""Table-driven question templates for materials science.

T(ch, topic, params, question, F, unit, steps, marks) registers one generator:
  params   {name: list of values | (lo, hi, step)}
  question text with «name» placeholders
  F        function of the params returning {"ans": value, ...intermediate values}; return None to reject a draw
  steps    worked solution lines with «name» placeholders («ans» is the answer)
Every answer is a number in the stated unit, accepted within 1.5% so early rounding is not punished.
C(ch, topic, rows) registers a multiple-choice generator: rows of (question, right, [wrong, ...], explanation)."""
import math, re
from .core import gen, mcq, fmt, num, Q

TOL = 0.015


def tx(v, sf=3):
    """A number as LaTeX: 0.0123, 218, 1.2\\times10^{-5}."""
    if isinstance(v, str):
        return v
    if v == 0:
        return "0"
    if isinstance(v, int) and abs(v) < 100000:
        return str(v)
    a = abs(v)
    if 1e-3 <= a < 1e5:
        return fmt(float(v), sf)
    e = math.floor(math.log10(a) + 1e-12)
    m = v / 10 ** e
    s = f"{m:.{sf - 1}f}"
    if abs(float(s)) >= 10:
        e += 1
        s = f"{m / 10:.{sf - 1}f}"
    return f"{s}\\times10^{{{e}}}"


def given(v):
    """A question value: shown as written, without rounding surprises."""
    if isinstance(v, str):
        return v
    if isinstance(v, int) and abs(v) < 100000:
        return str(v)
    if 1e-3 <= abs(v) < 1e5:
        return f"{v:.6g}"
    return tx(v, 2) if abs(v / 10 ** math.floor(math.log10(abs(v))) * 10 % 1) < 1e-6 else tx(v, 3)


_SUP = str.maketrans("⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "-0123456789")


def utex(u):
    """A unit as LaTeX: 'kg m⁻³' -> \\ \\text{kg m}^{-3}."""
    if not u:
        return ""
    if u.startswith("×"):
        return "\\times10^{-19}\\ \\text{J}"
    out = re.sub(r"[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "}^{" + m.group(0).translate(_SUP) + "}\\text{", u.replace("%", "\\%"))
    return ("\\ \\text{" + out + "}").replace("\\text{}", "")


_n = [0]


def T(ch, topic, params, question, F, unit, steps, marks=2):
    _n[0] += 1

    def pick(r, spec):
        if isinstance(spec, tuple):
            lo, hi, st = spec
            v = lo + st * r.randint(0, int(round((hi - lo) / st)))
            return int(v) if isinstance(lo, int) and isinstance(st, int) else round(v, 10)
        return r.choice(spec)

    def f(r):
        p = {k: pick(r, s) for k, s in params.items()}
        o = F(**p)
        if not o or not math.isfinite(o["ans"]):
            return None
        q = re.sub(r"«(\w+)»", lambda m: given(p[m.group(1)]) if m.group(1) in p and m.group(1) not in o else given(o[m.group(1)]), question)
        shown = set(re.findall(r"«(\w+)»", question))
        w = [re.sub(r"«(\w+)»", lambda m: (given if m.group(1) in shown else tx)(o[m.group(1)]) if m.group(1) in o else given(p[m.group(1)]), s) for s in steps]
        a = o["ans"]
        u = f" {unit}" if unit else ""
        ans = tx(a) + utex(unit)
        need = max(0, marks - 1)
        body = w[:-1] if len(w) > 1 else w
        pts = [x + " ✓" for x in body[:need]]
        while len(pts) < need:
            pts.append("Correct substitution ✓")
        if len(body) > need and need:
            pts[-1] = body[-1] + " ✓"
        pts.append(f"Answer: ${tx(a)}${u} ✓")
        return Q(q, ans, num(a, tol=TOL), f"{a:.4g}", w, marks=marks, ms=pts, hint=w[0])
    f.__name__ = f"m{ch:02d}_{_n[0]}"
    gen(ch, topic)(f)


def C(ch, topic, rows):
    _n[0] += 1

    def f(r):
        q, right, wrongs, ex = r.choice(rows)
        return dict(mcq(q, right, r.sample(wrongs, 3), ex, r), kind="mcq", marks=1)
    f.__name__ = f"c{ch:02d}_{_n[0]}"
    gen(ch, topic)(f)


def pool(prompt, groups, ex):
    """MCQ rows 'which of these is <group>?' from {group: [members]}."""
    rows = []
    for g, ms in groups.items():
        others = [x for h, v in groups.items() if h != g for x in v]
        if len(others) >= 3:
            rows += [(prompt.replace("@", g), m, others, ex.replace("@", g).replace("#", m)) for m in ms]
    return rows
