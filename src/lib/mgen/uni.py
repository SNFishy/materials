"""Chapters 7-27 (university) generators."""
from math import pi, sqrt, log, log10, exp, sin, cos, asin, radians, degrees
from .tpl import T, C, pool

NA, R, KB, KE, FA = 6.022e23, 8.314, 1.381e-23, 8.617e-5, 96485
FCC = {"copper": (0.1278, 63.55), "aluminium": (0.1431, 26.98), "nickel": (0.1246, 58.69), "silver": (0.1445, 107.87), "gold": (0.1442, 196.97), "lead": (0.1750, 207.2), "platinum": (0.1387, 195.08)}
BCC = {"iron": (0.1241, 55.85), "chromium": (0.1249, 52.00), "tungsten": (0.1371, 183.84), "molybdenum": (0.1363, 95.95), "vanadium": (0.1311, 50.94), "tantalum": (0.1430, 180.95)}
LAM = 0.1542

# ---------------------------------------------------------------- 7
T(7, "Lattice parameter (FCC)", {"m": list(FCC)}, "FCC «m» has an atomic radius of «r» nm. Find its lattice parameter in nm.", lambda m: {"r": FCC[m][0], "ans": 2 * sqrt(2) * FCC[m][0]}, "nm",
  ["Atoms touch along the face diagonal: $\\sqrt2a = 4r$", "$a = 2\\sqrt2\\times«r» = «ans»$ nm"], 2)
T(7, "Lattice parameter (BCC)", {"m": list(BCC)}, "BCC «m» has an atomic radius of «r» nm. Find its lattice parameter in nm.", lambda m: {"r": BCC[m][0], "ans": 4 / sqrt(3) * BCC[m][0]}, "nm",
  ["Atoms touch along the body diagonal: $\\sqrt3a = 4r$", "$a = 4\\times«r»/\\sqrt3 = «ans»$ nm"], 2)
T(7, "Theoretical density (FCC)", {"m": list(FCC)}, "Calculate the theoretical density in kg m⁻³ of FCC «m»: $r = «r»$ nm, $M = «M»$ g mol⁻¹.",
  lambda m: (lambda r, M: {"r": r, "M": M, "a": 2 * sqrt(2) * r, "ans": 4 * M * 1e-3 / ((2 * sqrt(2) * r * 1e-9) ** 3 * NA)})(*FCC[m]), "kg m⁻³",
  ["$n = 4$ and $a = 2\\sqrt2r = «a»$ nm", "$\\rho = \\dfrac{nM}{a^3N_A} = \\dfrac{4\\times«M»\\times10^{-3}}{(«a»\\times10^{-9})^3\\times6.022\\times10^{23}}$", "$\\rho = «ans»$ kg m⁻³"], 3)
T(7, "Theoretical density (BCC)", {"m": list(BCC)}, "Calculate the theoretical density in kg m⁻³ of BCC «m»: $r = «r»$ nm, $M = «M»$ g mol⁻¹.",
  lambda m: (lambda r, M: {"r": r, "M": M, "a": 4 / sqrt(3) * r, "ans": 2 * M * 1e-3 / ((4 / sqrt(3) * r * 1e-9) ** 3 * NA)})(*BCC[m]), "kg m⁻³",
  ["$n = 2$ and $a = 4r/\\sqrt3 = «a»$ nm", "$\\rho = \\dfrac{2\\times«M»\\times10^{-3}}{(«a»\\times10^{-9})^3\\times6.022\\times10^{23}}$", "$\\rho = «ans»$ kg m⁻³"], 3)
T(7, "Interstitial sites", {"r": [0.124, 0.125, 0.128, 0.13, 0.135, 0.139, 0.143, 0.145, 0.15], "k": ["octahedral", "tetrahedral"]}, "Find the radius in nm of the largest sphere that fits in the «k» hole of an FCC crystal of atoms with radius «r» nm.",
  lambda r, k: {"f": 0.414 if k == "octahedral" else 0.225, "ans": r * (0.414 if k == "octahedral" else 0.225)}, "nm", ["The hole has radius $«f»r$", "$= «ans»$ nm"], 2)
T(7, "Radius ratio", {"c": [0.059, 0.072, 0.074, 0.1, 0.102, 0.138, 0.152, 0.167], "a": [0.14, 0.181, 0.184, 0.196]}, "Find the cation:anion radius ratio for ions of radius «c» nm and «a» nm.",
  lambda c, a: {"ans": c / a} if c < a else None, "", ["$r_c/r_a = «c»/«a»$", "$= «ans»$"], 1)
C(7, "Metal structures", pool("Which of these metals is @ at room temperature?", {"FCC": ["copper", "aluminium", "nickel", "gold", "silver"], "BCC": ["iron", "tungsten", "chromium", "molybdenum"], "HCP": ["magnesium", "zinc", "titanium", "cobalt"]}, "# is @ at room temperature."))

# ---------------------------------------------------------------- 8
HKL = ["111", "200", "220", "311", "110", "211", "210", "100", "222", "310"]
sq = lambda s: sum(int(c) ** 2 for c in s)
T(8, "Plane spacing", {"p": HKL, "a": (0.28, 0.5, 0.005)}, "Find the spacing in nm of the («p») planes in a cubic crystal with $a = «a»$ nm.",
  lambda p, a: {"N": sq(p), "ans": a / sqrt(sq(p))}, "nm", ["$d = \\dfrac{a}{\\sqrt{h^2+k^2+l^2}} = \\dfrac{«a»}{\\sqrt{«N»}}$", "$d = «ans»$ nm"], 2)
T(8, "Bragg angle", {"p": HKL, "a": (0.28, 0.5, 0.005)}, "X-rays of wavelength 0.1542 nm fall on a cubic crystal with $a = «a»$ nm. Find the angle $2\\theta$ in degrees for the first-order «p» reflection (assume it is allowed).",
  lambda p, a: (lambda s: {"N": sq(p), "s": s, "d": a / sqrt(sq(p)), "ans": 2 * degrees(asin(s))} if s < 0.95 else None)(LAM * sqrt(sq(p)) / 2 / a), "°",
  ["$d = «a»/\\sqrt{«N»} = «d»$ nm", "$\\sin\\theta = \\dfrac{\\lambda}{2d} = «s»$", "$2\\theta = «ans»$°"], 3)
T(8, "Lattice parameter from a peak", {"p": ["111", "200", "220", "110", "211"], "t": (36.0, 98.0, 0.5)}, "A cubic metal gives its «p» peak at $2\\theta = «t»$° with $\\lambda = 0.1542$ nm. Find the lattice parameter in nm.",
  lambda p, t: (lambda a: {"N": sq(p), "h": t / 2, "ans": a} if 0.27 < a < 0.52 else None)(LAM * sqrt(sq(p)) / 2 / sin(radians(t / 2))), "nm",
  ["$\\theta = «h»$°", "$a = \\dfrac{\\lambda\\sqrt{«N»}}{2\\sin\\theta}$", "$a = «ans»$ nm"], 3)
T(8, "Angle between directions", {"a": ["100", "110", "111", "210", "211"], "b": ["100", "110", "111", "101", "011", "001", "112"]}, "Find the angle in degrees between [«a»] and [«b»] in a cubic crystal.",
  lambda a, b: (lambda d: {"d": d, "p": sq(a), "q": sq(b), "ans": degrees(__import__("math").acos(d / sqrt(sq(a) * sq(b))))} if a != b and d / sqrt(sq(a) * sq(b)) < 0.999 else None)(sum(int(x) * int(y) for x, y in zip(a, b))), "°",
  ["$\\cos\\theta = \\dfrac{\\mathbf u\\cdot\\mathbf v}{|\\mathbf u||\\mathbf v|} = \\dfrac{«d»}{\\sqrt{«p»}\\sqrt{«q»}}$", "$\\theta = «ans»$°"], 2)
T(8, "Crystallite size", {"b": [0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0], "t": (30, 80, 2)}, "A peak at $2\\theta = «t»$° is broadened by «b»°. Use the Scherrer equation with $K = 0.9$ and $\\lambda = 0.1542$ nm to find the crystallite size in nm.",
  lambda b, t: {"h": t / 2, "r": radians(b), "ans": 0.9 * LAM / (radians(b) * cos(radians(t / 2)))}, "nm", ["$\\beta = «b»\\times\\pi/180 = «r»$ rad and $\\theta = «h»$°", "$t = \\dfrac{0.9\\times0.1542}{«r»\\cos«h»^\\circ}$", "$t = «ans»$ nm"], 3)
C(8, "Reflection rules", [(f"Which reflection is allowed for {s}?", x, bad, ex) for s, good, bad, ex in [
  ("FCC", ["111", "200", "220", "311", "222"], ["110", "210", "100", "211"], "FCC needs h, k, l all odd or all even."), ("BCC", ["110", "200", "211", "220", "310"], ["111", "100", "210", "311"], "BCC needs h + k + l even.")] for x in good])

# ---------------------------------------------------------------- 9
T(9, "Vacancy fraction", {"Q": (0.7, 1.3, 0.05), "t": (700, 1400, 50)}, "The energy to form a vacancy is «Q» eV. Find the equilibrium fraction of vacant sites at «t» K. ($k = 8.617\\times10^{-5}$ eV K⁻¹)",
  lambda Q, t: {"x": Q / KE / t, "ans": exp(-Q / KE / t)}, "", ["$\\dfrac{Q_v}{kT} = \\dfrac{«Q»}{8.617\\times10^{-5}\\times«t»} = «x»$", "$n_v/N = e^{-«x»}$", "$= «ans»$"], 3)
T(9, "Atoms per cubic metre", {"m": [("copper", 8960, 63.55), ("aluminium", 2700, 26.98), ("iron", 7870, 55.85), ("nickel", 8900, 58.69), ("gold", 19300, 196.97), ("tungsten", 19300, 183.84), ("silver", 10500, 107.87), ("titanium", 4510, 47.87)]},
  "Find the number of atoms per m³ in «n» («rho» kg m⁻³, $M = «M»$ g mol⁻¹).", lambda m: {"n": m[0], "rho": m[1], "M": m[2], "ans": m[1] * NA / (m[2] * 1e-3)}, "m⁻³",
  ["$N = \\dfrac{\\rho N_A}{M}$", "$N = \\dfrac{«rho»\\times6.022\\times10^{23}}{«M»\\times10^{-3}}$", "$N = «ans»$ m⁻³"], 2)
ALL = [("Cu", "Zn", 63.55, 65.38), ("Cu", "Ni", 63.55, 58.69), ("Al", "Cu", 26.98, 63.55), ("Fe", "C", 55.85, 12.01), ("Pb", "Sn", 207.2, 118.71), ("Ti", "Al", 47.87, 26.98)]
T(9, "Weight to atomic per cent", {"s": ALL, "w": [1, 2, 4, 5, 10, 15, 20, 30, 40]}, "An alloy of «A» with «w» wt% «B». Find the atomic per cent of «B». ($M$: «A» «ma», «B» «mb» g mol⁻¹)",
  lambda s, w: {"A": s[0], "B": s[1], "ma": s[2], "mb": s[3], "v": 100 - w, "p": w / s[3], "q": (100 - w) / s[2], "ans": 100 * (w / s[3]) / (w / s[3] + (100 - w) / s[2])} if not (s[1] == "C" and w > 5) else None, "at%",
  ["In 100 g: «B» $= «w»/«mb» = «p»$ mol, «A» $= «v»/«ma» = «q»$ mol", "$x_B = \\dfrac{«p»}{«p» + «q»}$", "$= «ans»$ at%"], 3)
T(9, "Energy to form a vacancy", {"Q": (0.7, 1.3, 0.05), "t": (800, 1300, 50)}, "At «t» K the fraction of vacant sites is «f». Find the vacancy formation energy in eV. ($k = 8.617\\times10^{-5}$ eV K⁻¹)",
  lambda Q, t: (lambda f: {"f": f, "ans": -KE * t * log(float(f"{f:.2e}"))})(exp(-Q / KE / t)), "eV", ["$Q_v = -kT\\ln(n_v/N)$", "$Q_v = -8.617\\times10^{-5}\\times«t»\\times\\ln(«f»)$", "$Q_v = «ans»$ eV"], 3)
C(9, "Types of defect", pool("Which of these is a @ defect?", {"point": ["vacancy", "interstitial atom", "substitutional atom", "Frenkel defect"], "line": ["edge dislocation", "screw dislocation"], "planar": ["grain boundary", "twin boundary", "stacking fault"], "volume": ["pore", "inclusion"]}, "A # is a @ defect."))

# ---------------------------------------------------------------- 10
T(10, "Fick's first law", {"D": [1e-10, 2e-10, 5e-10, 1e-9, 2e-11, 5e-11], "c": (0.5, 5.0, 0.5), "x": [1, 2, 3, 4, 5, 8]}, "In the steady state the concentration falls by «c» kg m⁻³ across a wall «x» mm thick. With $D = «D»$ m² s⁻¹, find the flux in kg m⁻² s⁻¹.",
  lambda D, c, x: {"ans": D * c / (x * 1e-3)}, "kg m⁻² s⁻¹", ["$J = -D\\dfrac{dc}{dx}$", "$J = «D»\\times\\dfrac{«c»}{«x»\\times10^{-3}}$", "$J = «ans»$ kg m⁻² s⁻¹"], 2)
T(10, "Arrhenius equation", {"D": [1e-5, 2e-5, 2.3e-5, 5e-5, 7.8e-5, 1e-4], "Q": (80, 290, 10), "t": (700, 1500, 50)}, "$D_0 = «D»$ m² s⁻¹ and $Q = «Q»$ kJ mol⁻¹. Find $D$ in m² s⁻¹ at «t» K.",
  lambda D, Q, t: {"x": Q * 1000 / R / t, "ans": D * exp(-Q * 1000 / R / t)}, "m² s⁻¹", ["$Q/RT = «Q»000/(8.314\\times«t») = «x»$", "$D = «D»\\times e^{-«x»}$", "$D = «ans»$ m² s⁻¹"], 3)
T(10, "Activation energy", {"a": (800, 1200, 50), "b": (900, 1400, 50), "k": [2, 3, 5, 8, 10, 15, 20, 40, 60, 100]}, "A diffusion coefficient is «k» times larger at «b» K than at «a» K. Find the activation energy in kJ mol⁻¹.",
  lambda a, b, k: (lambda Q: {"y": 1 / a - 1 / b, "ans": Q} if 60 < Q < 350 else None)(R * log(k) / (1 / a - 1 / b) / 1000) if b > a else None, "kJ mol⁻¹",
  ["$Q = \\dfrac{R\\ln(D_2/D_1)}{1/T_1 - 1/T_2}$", "$1/T_1 - 1/T_2 = «y»$ K⁻¹", "$Q = \\dfrac{8.314\\ln«k»}{«y»}$ J mol⁻¹ $= «ans»$ kJ mol⁻¹"], 3)
T(10, "Diffusion distance", {"D": [1e-14, 5e-14, 1e-13, 1e-12, 1e-11, 3e-11], "t": [1, 2, 4, 5, 8, 10, 24, 48]}, "Estimate the diffusion distance $\\sqrt{Dt}$ in μm after «t» h with $D = «D»$ m² s⁻¹.",
  lambda D, t: {"s": t * 3600, "ans": sqrt(D * t * 3600) * 1e6}, "μm", ["$t = «s»$ s", "$x = \\sqrt{«D»\\times«s»}$ m", "$x = «ans»$ μm"], 2)
T(10, "Square-root rule", {"t": (1, 12, 1), "a": [0.2, 0.3, 0.4, 0.5, 0.6, 0.8], "b": [0.5, 0.7, 0.9, 1.0, 1.2, 1.5]}, "A «a» mm carburised layer takes «t» h. How many hours does a «b» mm layer take at the same temperature?",
  lambda t, a, b: {"ans": t * (b / a) ** 2} if b > a else None, "h", ["$x \\propto \\sqrt t$, so $t \\propto x^2$", "$t_2 = «t»\\times(«b»/«a»)^2$", "$t_2 = «ans»$ h"], 2)

# ---------------------------------------------------------------- 11
T(11, "Schmid's law", {"s": (5, 100, 5), "p": (20, 65, 5), "l": (30, 70, 5)}, "A crystal is pulled with «s» MPa. The slip-plane normal is at «p»° to the load and the slip direction at «l»°. Find the resolved shear stress in MPa.",
  lambda s, p, l: {"m": cos(radians(p)) * cos(radians(l)), "ans": s * cos(radians(p)) * cos(radians(l))} if p + l >= 90 else None, "MPa", ["$\\tau = \\sigma\\cos\\phi\\cos\\lambda$", "Schmid factor $= \\cos«p»^\\circ\\cos«l»^\\circ = «m»$", "$\\tau = «ans»$ MPa"], 2)
T(11, "Yield of a single crystal", {"t": [0.5, 0.6, 0.8, 1.0, 1.5, 5.7, 20, 28], "p": (25, 65, 5), "l": (30, 70, 5)}, "A crystal has a critical resolved shear stress of «t» MPa. Its only active system has $\\phi = «p»$° and $\\lambda = «l»$°. Find the tensile yield stress in MPa.",
  lambda t, p, l: {"m": cos(radians(p)) * cos(radians(l)), "ans": t / (cos(radians(p)) * cos(radians(l)))} if p + l >= 90 else None, "MPa", ["$\\cos\\phi\\cos\\lambda = «m»$", "$\\sigma_y = \\dfrac{\\tau_c}{\\cos\\phi\\cos\\lambda}$", "$\\sigma_y = «ans»$ MPa"], 2)
T(11, "Hall–Petch", {"s": (20, 150, 5), "k": [0.07, 0.11, 0.14, 0.31, 0.5, 0.6, 0.74], "d": [2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 64, 100]}, "A metal has $\\sigma_0 = «s»$ MPa and $k_y = «k»$ MPa m^½. Find its yield stress in MPa for a grain size of «d» μm.",
  lambda s, k, d: {"h": k / sqrt(d * 1e-6), "ans": s + k / sqrt(d * 1e-6)}, "MPa", ["$\\sigma_y = \\sigma_0 + k_yd^{-1/2}$", "$k_yd^{-1/2} = «k»/\\sqrt{«d»\\times10^{-6}} = «h»$ MPa", "$\\sigma_y = «ans»$ MPa"], 3)
T(11, "Dislocation hardening", {"a": [0.3], "G": [26, 45, 80], "b": [0.25, 0.256, 0.286], "p": [1e12, 5e12, 1e13, 5e13, 1e14, 5e14, 1e15, 2e15]}, "Find the increase in shear yield stress in MPa from a dislocation density of «p» m⁻² with $\\alpha = «a»$, $G = «G»$ GPa and $b = «b»$ nm.",
  lambda a, G, b, p: {"ans": a * G * 1e9 * b * 1e-9 * sqrt(p) / 1e6}, "MPa", ["$\\Delta\\tau = \\alpha Gb\\sqrt\\rho$", "$= «a»\\times«G»\\times10^9\\times«b»\\times10^{-9}\\times\\sqrt{«p»}$ Pa", "$= «ans»$ MPa"], 3)
T(11, "Orowan bowing", {"G": [26, 45, 76, 80], "b": [0.25, 0.256, 0.286], "L": (30, 300, 10)}, "Hard particles are «L» nm apart in a metal with $G = «G»$ GPa and $b = «b»$ nm. Estimate the Orowan shear stress in MPa.",
  lambda G, b, L: {"ans": G * 1000 * b / L}, "MPa", ["$\\tau = Gb/L$", "$\\tau = «G»\\times10^9\\times«b»/«L»$ Pa", "$\\tau = «ans»$ MPa"], 2)
T(11, "Cold work", {"a": (6, 30, 1), "b": (4, 28, 1)}, "A rod is drawn from «a» mm to «b» mm diameter. Find the percentage cold work.",
  lambda a, b: {"ans": 100 * (1 - (b / a) ** 2)} if 0.5 < b / a < 0.96 else None, "%", ["$\\%CW = \\left(1 - \\dfrac{d^2}{d_0^2}\\right)\\times100$", "$= «ans»$ %"], 2)

# ---------------------------------------------------------------- 12
T(12, "Lever rule: liquid", {"c": (22, 70, 2), "l": (15, 80, 1), "s": (15, 90, 1)}, "An alloy with «c» wt% B lies in an α + L region. The liquid contains «l» wt% B and the solid «s» wt% B. Find the weight fraction of liquid.",
  lambda c, l, s: {"ans": (s - c) / (s - l)} if s - l >= 10 and l + 2 <= c <= s - 2 else ({"ans": (c - s) / (l - s)} if l - s >= 10 and s + 2 <= c <= l - 2 else None), "",
  ["Use the arm opposite the liquid: $W_L = \\dfrac{|C_\\alpha - C_0|}{|C_\\alpha - C_L|}$", "$W_L = \\dfrac{|«s» - «c»|}{|«s» - «l»|}$", "$W_L = «ans»$"], 2)
T(12, "Eutectic fraction (Pb–Sn)", {"c": (20, 60, 1)}, "A Pb–«c» wt% Sn alloy is cooled slowly. Find the weight fraction that freezes as eutectic mixture. (At 183 °C: α 18.3, eutectic 61.9 wt% Sn)",
  lambda c: {"ans": (c - 18.3) / (61.9 - 18.3)}, "", ["Just above 183 °C the liquid has the eutectic composition", "$W_e = \\dfrac{«c» - 18.3}{61.9 - 18.3}$", "$W_e = «ans»$"], 2)
T(12, "Pearlite fraction", {"c": (0.1, 0.74, 0.02)}, "A slowly cooled steel contains «c» wt% C. Find the weight fraction of pearlite just below 727 °C. (Ferrite 0.022, eutectoid 0.76 wt% C)",
  lambda c: {"ans": (c - 0.022) / 0.738}, "", ["$W_p = \\dfrac{C_0 - 0.022}{0.76 - 0.022}$", "$W_p = «ans»$"], 2)
T(12, "Total ferrite", {"c": (0.1, 1.4, 0.05)}, "Find the total weight fraction of ferrite in a steel with «c» wt% C just below 727 °C. (Ferrite 0.022, cementite 6.70 wt% C)",
  lambda c: {"ans": (6.70 - c) / 6.678}, "", ["Tie line from ferrite to cementite", "$W_\\alpha = \\dfrac{6.70 - «c»}{6.70 - 0.022}$", "$W_\\alpha = «ans»$"], 2)
T(12, "Grain-boundary cementite", {"c": (0.8, 1.8, 0.05)}, "Find the weight fraction of cementite that forms before pearlite in a slowly cooled steel with «c» wt% C. (Eutectoid 0.76, cementite 6.70 wt% C)",
  lambda c: {"ans": (c - 0.76) / 5.94}, "", ["Just above 727 °C: austenite (0.76) and cementite (6.70)", "$W = \\dfrac{«c» - 0.76}{6.70 - 0.76}$", "$W = «ans»$"], 2)
T(12, "Mass of a phase", {"m": (100, 900, 50), "c": (30, 60, 2), "l": (62, 80, 2), "s": (10, 26, 2)}, "«m» g of an alloy with «c» wt% B has solid with «s» wt% B and liquid with «l» wt% B. Find the mass of solid in g.",
  lambda m, c, l, s: {"w": (l - c) / (l - s), "ans": m * (l - c) / (l - s)}, "g", ["$W_s = \\dfrac{«l» - «c»}{«l» - «s»} = «w»$", "$m_s = «w»\\times«m»$", "$m_s = «ans»$ g"], 3)

# ---------------------------------------------------------------- 13
POLY = [("polythene", 28.05), ("PVC", 62.50), ("polystyrene", 104.15), ("polypropylene", 42.08), ("PTFE", 100.02), ("PMMA", 100.12)]
T(13, "Degree of polymerisation", {"p": POLY, "M": (20, 500, 10)}, "Find the average number of repeat units in «n» with $M_n = «M»$ kg mol⁻¹. (Repeat unit «u» g mol⁻¹)",
  lambda p, M: {"n": p[0], "u": p[1], "ans": M * 1000 / p[1]}, "", ["$n = M_n/m = «M»000/«u»$", "$n = «ans»$"], 2)
T(13, "Number-average molar mass", {"a": (10, 40, 5), "b": (50, 120, 10), "x": (0.2, 0.8, 0.05)}, "A polymer has a number fraction «x» of chains with $M = «a»$ kg mol⁻¹ and the rest with $M = «b»$ kg mol⁻¹. Find $M_n$ in kg mol⁻¹.",
  lambda a, b, x: {"y": 1 - x, "ans": x * a + (1 - x) * b}, "kg mol⁻¹", ["$M_n = \\sum x_iM_i$", "$M_n = «x»\\times«a» + «y»\\times«b»$", "$M_n = «ans»$ kg mol⁻¹"], 2)
T(13, "Weight-average molar mass", {"a": (10, 40, 5), "b": (50, 120, 10), "x": (0.2, 0.8, 0.05)}, "A polymer has a number fraction «x» of chains with $M = «a»$ kg mol⁻¹ and the rest with $M = «b»$ kg mol⁻¹. Find $M_w$ in kg mol⁻¹.",
  lambda a, b, x: {"y": 1 - x, "n": x * a + (1 - x) * b, "s": x * a * a + (1 - x) * b * b, "ans": (x * a * a + (1 - x) * b * b) / (x * a + (1 - x) * b)}, "kg mol⁻¹",
  ["$M_w = \\dfrac{\\sum x_iM_i^2}{\\sum x_iM_i}$", "$= \\dfrac{«s»}{«n»}$", "$M_w = «ans»$ kg mol⁻¹"], 3)
T(13, "Crystallinity from density", {"s": (0.92, 0.985, 0.005)}, "A polythene sample has density «s» g cm⁻³. Find its weight per cent crystallinity. (Crystal 0.998, amorphous 0.870 g cm⁻³)",
  lambda s: {"ans": 100 * 0.998 * (s - 0.870) / (s * 0.128)}, "%", ["$\\%c = \\dfrac{\\rho_c(\\rho_s - \\rho_a)}{\\rho_s(\\rho_c - \\rho_a)}\\times100$", "$= \\dfrac{0.998(«s» - 0.870)}{«s»\\times0.128}\\times100$", "$= «ans»$ %"], 3)
T(13, "Rubber modulus", {"M": (1, 20, 1), "t": (280, 380, 10), "r": [900, 920, 950]}, "Find the shear modulus in MPa of an ideal rubber at «t» K with density «r» kg m⁻³ and $M_c = «M»$ kg mol⁻¹.",
  lambda M, t, r: {"ans": r * R * t / M / 1e6}, "MPa", ["$G = \\rho RT/M_c$", "$G = «r»\\times8.314\\times«t»/«M»$ Pa", "$G = «ans»$ MPa"], 2)
T(13, "Random coil", {"n": [100, 400, 900, 1000, 1600, 2500, 5000, 10000], "l": [0.154, 0.3, 0.5, 1.0]}, "A freely jointed chain has «n» links of length «l» nm. Find its root-mean-square end-to-end distance in nm.",
  lambda n, l: {"ans": l * sqrt(n)}, "nm", ["$r_{rms} = l\\sqrt n = «l»\\sqrt{«n»}$", "$= «ans»$ nm"], 2)

# ---------------------------------------------------------------- 14
T(14, "Flexural strength", {"F": (200, 2000, 50), "L": [30, 40, 50, 60], "b": [6, 8, 10, 12], "d": [3, 4, 5, 6]}, "A ceramic bar «b» mm wide and «d» mm deep breaks at «F» N in three-point bending on supports «L» mm apart. Find its flexural strength in MPa.",
  lambda F, L, b, d: (lambda s: {"ans": s} if 40 < s < 1000 else None)(1.5 * F * L / b / d ** 2), "MPa", ["$\\sigma = \\dfrac{3FL}{2bd^2}$", "$\\sigma = \\dfrac{3\\times«F»\\times«L»}{2\\times«b»\\times«d»^2}$ N mm⁻²", "$\\sigma = «ans»$ MPa"], 2)
T(14, "Weibull survival", {"m": [5, 8, 10, 12, 15, 20], "s": (200, 600, 20), "f": [0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.05]}, "A ceramic has $\\sigma_0 = «s»$ MPa and $m = «m»$. Find the probability that a standard sample survives «t» MPa.",
  lambda m, s, f: {"t": round(s * f), "x": (round(s * f) / s) ** m, "ans": exp(-(round(s * f) / s) ** m)}, "", ["$P_s = \\exp[-(\\sigma/\\sigma_0)^m]$", "$(«t»/«s»)^{«m»} = «x»$", "$P_s = «ans»$"], 2)
T(14, "Safe stress", {"m": [5, 8, 10, 12, 15, 20], "s": (200, 600, 20), "p": [0.9, 0.95, 0.99, 0.999]}, "A ceramic has $\\sigma_0 = «s»$ MPa and $m = «m»$. Find the stress in MPa at which a fraction «p» of samples survive.",
  lambda m, s, p: {"y": -log(p), "ans": s * (-log(p)) ** (1 / m)}, "MPa", ["$\\sigma = \\sigma_0(-\\ln P_s)^{1/m}$", "$-\\ln«p» = «y»$", "$\\sigma = «ans»$ MPa"], 3)
T(14, "Size effect", {"m": [5, 8, 10, 12, 15, 20], "s": (200, 600, 20), "v": [5, 10, 20, 50, 100, 200]}, "Small test bars have a strength of «s» MPa ($m = «m»$). Estimate the strength in MPa, at the same survival probability, of a part with «v» times the volume.",
  lambda m, s, v: {"ans": s * v ** (-1 / m)}, "MPa", ["$\\dfrac{\\sigma_2}{\\sigma_1} = \\left(\\dfrac{V_1}{V_2}\\right)^{1/m}$", "$\\sigma_2 = «s»\\times«v»^{-1/«m»}$", "$\\sigma_2 = «ans»$ MPa"], 2)
T(14, "Porosity", {"s": (200, 600, 20), "n": [4, 5, 6, 7], "p": (2, 25, 1)}, "A fully dense ceramic has strength «s» MPa. Estimate the strength in MPa at «p»% porosity using $\\sigma = \\sigma_0e^{-nP}$ with $n = «n»$.",
  lambda s, n, p: {"ans": s * exp(-n * p / 100), "f": p / 100}, "MPa", ["$\\sigma = «s»\\,e^{-«n»\\times«f»}$", "$\\sigma = «ans»$ MPa"], 2)

# ---------------------------------------------------------------- 15
MELT = [("nickel", 1728, 2.35), ("copper", 1358, 1.85), ("aluminium", 933, 1.07), ("iron", 1811, 1.95), ("silver", 1235, 1.10), ("gold", 1337, 1.24)]
T(15, "Driving force", {"m": MELT, "d": (5, 200, 5)}, "Find the size of the driving force for freezing «n» in MJ m⁻³ at an undercooling of «d» K. ($T_m = «T»$ K, $L = «L»\\times10^9$ J m⁻³)",
  lambda m, d: {"n": m[0], "T": m[1], "L": m[2], "ans": m[2] * 1000 * d / m[1]}, "MJ m⁻³", ["$|\\Delta G_v| = \\dfrac{L\\Delta T}{T_m}$", "$= \\dfrac{«L»\\times10^9\\times«d»}{«T»}$ J m⁻³", "$= «ans»$ MJ m⁻³"], 2)
T(15, "Entropy of mixing", {"x": (0.05, 0.5, 0.025)}, "Find the ideal molar entropy of mixing in J mol⁻¹ K⁻¹ for a binary alloy with $x_B = «x»$.",
  lambda x: {"y": 1 - x, "ans": -R * (x * log(x) + (1 - x) * log(1 - x))}, "J mol⁻¹ K⁻¹", ["$\\Delta S = -R(x_A\\ln x_A + x_B\\ln x_B)$", "$= -8.314(«y»\\ln«y» + «x»\\ln«x»)$", "$= «ans»$ J mol⁻¹ K⁻¹"], 2)
T(15, "Critical temperature", {"o": (6, 40, 1)}, "A regular solution has $\\Omega = «o»$ kJ mol⁻¹. Find the critical temperature of its miscibility gap in K.",
  lambda o: {"ans": o * 1000 / 2 / R}, "K", ["$T_c = \\Omega/2R = «o»000/(2\\times8.314)$", "$T_c = «ans»$ K"], 2)
T(15, "Free energy of mixing", {"o": (-15, 20, 1), "x": [0.1, 0.2, 0.25, 0.3, 0.4, 0.5], "t": (400, 1500, 100)}, "A regular solution has $\\Omega = «o»$ kJ mol⁻¹. Find $\\Delta G_{mix}$ in J mol⁻¹ at $x_B = «x»$ and «t» K.",
  lambda o, x, t: (lambda h, s: {"h": h, "s": s, "ans": h - t * s} if abs(h - t * s) > 100 and o else None)(o * 1000 * x * (1 - x), -R * (x * log(x) + (1 - x) * log(1 - x))), "J mol⁻¹",
  ["$\\Delta H = \\Omega x(1-x) = «h»$ J mol⁻¹", "$\\Delta S = «s»$ J mol⁻¹ K⁻¹", "$\\Delta G = \\Delta H - T\\Delta S = «ans»$ J mol⁻¹"], 4)

# ---------------------------------------------------------------- 16
T(16, "Critical radius", {"m": MELT, "g": [0.1, 0.13, 0.18, 0.2, 0.25, 0.3], "d": (10, 250, 10)}, "Find the critical radius in nm for homogeneous nucleation of solid «n» at an undercooling of «d» K. ($\\gamma = «g»$ J m⁻², $L = «L»\\times10^9$ J m⁻³, $T_m = «T»$ K)",
  lambda m, g, d: {"n": m[0], "T": m[1], "L": m[2], "G": m[2] * 1e9 * d / m[1], "ans": 2 * g * m[1] / (m[2] * d)}, "nm", ["$|\\Delta G_v| = L\\Delta T/T_m = «G»$ J m⁻³", "$r^* = \\dfrac{2\\gamma}{|\\Delta G_v|}$", "$r^* = «ans»$ nm"], 3)
T(16, "Nucleation barrier", {"g": [0.1, 0.15, 0.2, 0.25, 0.3], "G": [1e8, 1.5e8, 2e8, 2.5e8, 3e8, 4e8]}, "Find the barrier to homogeneous nucleation in units of $10^{-19}$ J for $\\gamma = «g»$ J m⁻² and $|\\Delta G_v| = «G»$ J m⁻³.",
  lambda g, G: {"ans": 16 * pi * g ** 3 / 3 / G ** 2 * 1e19}, "× 10⁻¹⁹ J", ["$\\Delta G^* = \\dfrac{16\\pi\\gamma^3}{3\\Delta G_v^2}$", "$= \\dfrac{16\\pi\\times«g»^3}{3\\times(«G»)^2}$ J", "$= «ans»\\times10^{-19}$ J"], 3)
T(16, "Avrami fraction", {"k": [1e-7, 5e-7, 1e-6, 2e-6, 5e-6], "n": [3], "t": (40, 160, 10)}, "A transformation follows $y = 1 - e^{-kt^n}$ with $k = «k»$ s⁻³ and $n = «n»$. Find the fraction transformed after «t» s.",
  lambda k, n, t: (lambda y: {"x": k * t ** n, "ans": y} if 0.03 < y < 0.99 else None)(1 - exp(-k * t ** n)), "", ["$kt^n = «x»$", "$y = 1 - e^{-«x»}$", "$y = «ans»$"], 2)
T(16, "Avrami time", {"h": (20, 500, 20), "n": [1, 2, 3, 4], "y": [0.1, 0.25, 0.75, 0.9, 0.95, 0.99]}, "A transformation is half complete after «h» s, with Avrami exponent «n». Find the time in s for a fraction «y» to transform.",
  lambda h, n, y: {"q": log(1 - y) / log(0.5), "ans": h * (log(1 - y) / log(0.5)) ** (1 / n)}, "s", ["$\\left(\\dfrac{t}{t_{1/2}}\\right)^n = \\dfrac{\\ln(1-y)}{\\ln0.5} = «q»$", "$t = «h»\\times«q»^{1/«n»}$", "$t = «ans»$ s"], 3)
T(16, "Coarsening", {"a": (5, 30, 5), "b": (20, 80, 5), "t": [2, 5, 10, 20, 24, 50], "u": [50, 100, 200, 500, 1000]}, "Precipitates grow from a mean radius of «a» nm to «b» nm in «t» h. Predict the mean radius in nm after «u» h in total.",
  lambda a, b, t, u: {"K": (b ** 3 - a ** 3) / t, "ans": (a ** 3 + (b ** 3 - a ** 3) / t * u) ** (1 / 3)} if b > 1.3 * a and u > t else None, "nm", ["$K = \\dfrac{«b»^3 - «a»^3}{«t»} = «K»$ nm³ h⁻¹", "$r^3 = «a»^3 + «K»\\times«u»$", "$r = «ans»$ nm"], 3)

# ---------------------------------------------------------------- 17
T(17, "Martensite fraction", {"M": (150, 420, 10), "t": [-80, 0, 20, 25, 50, 100]}, "A steel with $M_s = «M»$ °C is quenched to «t» °C. Use Koistinen–Marburger to find the fraction of martensite.",
  lambda M, t: {"d": M - t, "ans": 1 - exp(-0.011 * (M - t))} if M - t > 30 else None, "", ["$M_s - T = «d»$", "$f = 1 - e^{-0.011\\times«d»}$", "$f = «ans»$"], 2)
T(17, "Martensite start temperature", {"C": (0.1, 0.9, 0.05), "m": (0.3, 1.5, 0.1), "n": [0, 0.5, 1.0, 1.8, 3.0], "c": [0, 0.5, 0.8, 1.0]}, "Estimate $M_s$ in °C for a steel with «C»% C, «m»% Mn, «n»% Ni and «c»% Cr, using $M_s = 539 - 423C - 30.4Mn - 17.7Ni - 12.1Cr$.",
  lambda C, m, n, c: {"ans": 539 - 423 * C - 30.4 * m - 17.7 * n - 12.1 * c}, "°C", ["$M_s = 539 - 423\\times«C» - 30.4\\times«m» - 17.7\\times«n» - 12.1\\times«c»$", "$M_s = «ans»$ °C"], 2)
T(17, "Carbon equivalent", {"C": (0.08, 0.4, 0.02), "m": (0.5, 1.6, 0.1), "c": [0, 0.1, 0.2, 0.5, 1.0], "n": [0, 0.15, 0.3, 0.6]}, "Find the carbon equivalent (wt%) of a steel with «C»% C, «m»% Mn, «c»% Cr and «n»% Ni.",
  lambda C, m, c, n: {"ans": C + m / 6 + c / 5 + n / 15}, "", ["$CE = C + \\frac{Mn}{6} + \\frac{Cr+Mo+V}{5} + \\frac{Ni+Cu}{15}$", "$CE = «C» + \\frac{«m»}{6} + \\frac{«c»}{5} + \\frac{«n»}{15}$", "$CE = «ans»$"], 2)
T(17, "Carbon content from pearlite", {"p": (10, 95, 5)}, "A slowly cooled steel is «p»% pearlite by weight; the rest is ferrite. Find its carbon content in wt%. (Ferrite 0.022, pearlite 0.76 wt% C)",
  lambda p: {"f": p / 100, "g": 1 - p / 100, "ans": 0.76 * p / 100 + 0.022 * (1 - p / 100)}, "wt%", ["Add the carbon in each part", "$C_0 = «f»\\times0.76 + «g»\\times0.022$", "$C_0 = «ans»$ wt%"], 2)
C(17, "Microstructures of steel", [("Which product forms from austenite without diffusion?", "martensite", ["pearlite", "ferrite", "cementite", "bainite"], "Martensite forms by shear."),
  ("Which phase of iron is FCC?", "austenite", ["ferrite", "δ-iron", "cementite", "martensite"], "Austenite (γ) is FCC."), ("Which has the lowest carbon content?", "ferrite", ["austenite", "cementite", "pearlite", "martensite in tool steel"], "Ferrite holds at most 0.022 wt% C."),
  ("Which treatment restores toughness to quenched steel?", "tempering", ["quenching again", "cold rolling", "carburising", "shot peening"], "Carbides form and carbon leaves the lattice."), ("Which element makes steel stainless?", "chromium", ["carbon", "manganese", "silicon", "sulfur"], "It forms a passive oxide film.")])

# ---------------------------------------------------------------- 18
T(18, "Specific strength", {"m": [("Ti–6Al–4V", 4.43, 900), ("7075-T6", 2.80, 500), ("6061-T6", 2.70, 275), ("2024-T3", 2.78, 345), ("AZ91", 1.81, 150), ("Inconel 718", 8.19, 1030), ("AISI 4340 steel", 7.85, 860)]}, "Find the specific strength in kJ kg⁻¹ of «n» (yield stress «s» MPa, density «r» Mg m⁻³).",
  lambda m: {"n": m[0], "r": m[1], "s": m[2], "ans": m[2] / m[1]}, "kJ kg⁻¹", ["$\\sigma_y/\\rho = \\dfrac{«s»\\times10^6}{«r»\\times10^3}$ J kg⁻¹", "$= «ans»$ kJ kg⁻¹"], 2)
T(18, "Particle spacing", {"G": [26, 45, 76], "b": [0.256, 0.286, 0.25], "t": (50, 400, 10)}, "What gap between particles in nm gives an Orowan stress of «t» MPa in an alloy with $G = «G»$ GPa and $b = «b»$ nm?",
  lambda G, b, t: {"ans": G * 1000 * b / t}, "nm", ["$L = Gb/\\Delta\\tau$", "$L = «G»\\times10^3\\times«b»/«t»$ nm", "$L = «ans»$ nm"], 2)
T(18, "Lattice misfit", {"a": [0.3560, 0.3570, 0.3580, 0.3590], "b": [0.3565, 0.3575, 0.3585, 0.3595, 0.3600]}, "The lattice parameters of γ and γ′ are «a» nm and «b» nm. Find the misfit in per cent.",
  lambda a, b: {"d": b - a, "ans": 200 * (b - a) / (a + b)} if b > a + 0.0004 else None, "%", ["$\\delta = \\dfrac{2(a_{\\gamma'} - a_\\gamma)}{a_{\\gamma'} + a_\\gamma}$", "$= «ans»$ %"], 2)
T(18, "Weight saving", {"V": (0.5, 20.0, 0.5), "m": [("aluminium", 2700), ("magnesium", 1740), ("titanium", 4500)]}, "A «V» litre steel part (7850 kg m⁻³) is replaced by one of the same volume in «n» («r» kg m⁻³). Find the mass saved in kg.",
  lambda V, m: {"n": m[0], "r": m[1], "d": 7850 - m[1], "ans": V / 1000 * (7850 - m[1])}, "kg", ["$\\Delta m = V(\\rho_1 - \\rho_2) = «V»\\times10^{-3}\\times«d»$", "$= «ans»$ kg"], 2)
C(18, "Aluminium alloys", [(f"Which aluminium series has {x} as its main alloying addition?", s, [t for t in ("1xxx", "2xxx", "3xxx", "5xxx", "6xxx", "7xxx") if t != s], f"{s} alloys use {x}.") for s, x in [("2xxx", "copper"), ("3xxx", "manganese"), ("5xxx", "magnesium"), ("6xxx", "magnesium and silicon"), ("7xxx", "zinc")]])

# ---------------------------------------------------------------- 19
T(19, "Stress concentration", {"s": (20, 200, 10), "a": (1, 20, 1), "r": [0.1, 0.2, 0.5, 1.0, 2.0]}, "An elliptical hole has half-length «a» mm and tip radius «r» mm. Find the maximum stress in MPa when the plate carries «s» MPa.",
  lambda s, a, r: {"k": 1 + 2 * sqrt(a / r), "ans": s * (1 + 2 * sqrt(a / r))} if a >= r else None, "MPa", ["$\\sigma_{max} = \\sigma\\left(1 + 2\\sqrt{a/\\rho}\\right)$", "Factor $= 1 + 2\\sqrt{«a»/«r»} = «k»$", "$\\sigma_{max} = «ans»$ MPa"], 2)
T(19, "Griffith equation", {"E": [70, 80, 300, 380], "g": [0.3, 0.5, 1.0, 1.5], "a": [1, 2, 5, 10, 20, 50, 100]}, "A brittle solid has $E = «E»$ GPa, $\\gamma_s = «g»$ J m⁻² and an internal crack of half-length «a» μm. Find its fracture stress in MPa (plane stress).",
  lambda E, g, a: {"ans": sqrt(2 * E * 1e9 * g / (pi * a * 1e-6)) / 1e6}, "MPa", ["$\\sigma_f = \\sqrt{\\dfrac{2E\\gamma_s}{\\pi a}}$", "$= \\sqrt{\\dfrac{2\\times«E»\\times10^9\\times«g»}{\\pi\\times«a»\\times10^{-6}}}$ Pa", "$= «ans»$ MPa"], 3)
T(19, "Critical crack length", {"K": (20, 120, 5), "s": (100, 500, 25), "Y": [1.0, 1.12]}, "A metal has $K_{Ic} = «K»$ MPa m^½ and carries «s» MPa. With $Y = «Y»$ find the critical crack length $a_c$ in mm.",
  lambda K, s, Y: (lambda a: {"ans": a} if 0.5 < a < 300 else None)(1000 / pi * (K / Y / s) ** 2), "mm", ["$a_c = \\dfrac1\\pi\\left(\\dfrac{K_{Ic}}{Y\\sigma}\\right)^2$", "$= \\dfrac1\\pi\\left(\\dfrac{«K»}{«Y»\\times«s»}\\right)^2$ m", "$= «ans»$ mm"], 3)
T(19, "Fracture stress", {"K": (20, 120, 5), "a": (1, 30, 1), "Y": [1.0, 1.12]}, "Find the stress in MPa at which a crack of length $a = «a»$ mm runs in a metal with $K_{Ic} = «K»$ MPa m^½ ($Y = «Y»$).",
  lambda K, a, Y: {"ans": K / Y / sqrt(pi * a / 1000)}, "MPa", ["$\\sigma = \\dfrac{K_{Ic}}{Y\\sqrt{\\pi a}}$ with $a = «a»\\times10^{-3}$ m", "$\\sigma = «ans»$ MPa"], 2)
T(19, "Leak before break", {"K": (50, 200, 10), "p": (2, 15, 1), "r": [0.3, 0.5, 0.8, 1.0], "t": [10, 15, 20, 25, 30]}, "A vessel has radius «r» m, wall «t» mm, pressure «p» MPa and $K_{Ic} = «K»$ MPa m^½. Find its critical crack length in mm, taking $Y = 1$.",
  lambda K, p, r, t: (lambda s: {"s": s, "ans": 1000 / pi * (K / s) ** 2} if 60 < s < 600 else None)(p * r * 1000 / t), "mm", ["Hoop stress $\\sigma = pr/t = «s»$ MPa", "$a_c = \\dfrac1\\pi\\left(\\dfrac{«K»}{«s»}\\right)^2$ m", "$a_c = «ans»$ mm; compare it with the «t» mm wall"], 3)

# ---------------------------------------------------------------- 20
T(20, "Goodman relation", {"f": (100, 500, 10), "u": (300, 1200, 50), "m": (20, 400, 20)}, "A metal has a fatigue limit of «f» MPa and UTS of «u» MPa. Use Goodman to find the safe stress amplitude in MPa at a mean stress of «m» MPa.",
  lambda f, u, m: {"q": 1 - m / u, "ans": f * (1 - m / u)} if m < 0.7 * u and 0.25 < f / u < 0.55 else None, "MPa", ["$\\sigma_a = \\sigma_{fl}(1 - \\sigma_m/\\sigma_{UTS})$", "$= «f»\\times«q»$", "$= «ans»$ MPa"], 2)
T(20, "Miner's rule", {"n": [10000, 20000, 25000, 40000, 50000], "N": [100000, 125000, 200000], "M": [8000, 20000, 30000, 50000, 60000]}, "A part survives «n» cycles at a stress where its life is «N» cycles. How many more cycles does Miner's rule allow at a second stress where its life is «M» cycles?",
  lambda n, N, M: {"d": n / N, "g": 1 - n / N, "ans": (1 - n / N) * M}, "cycles", ["Life used $= «n»/«N» = «d»$", "Remaining cycles $= «g»\\times«M»$", "$= «ans»$"], 2)
T(20, "Paris law growth rate", {"C": [1e-12, 5e-12, 1e-11, 2e-11], "m": [3], "s": (50, 200, 10), "a": (1, 20, 1)}, "A crack of length $a = «a»$ mm sees a stress range of «s» MPa ($Y = 1$). With $C = «C»$ and $m = «m»$ (m per cycle, MPa m^½), find the growth rate in nm per cycle.",
  lambda C, m, s, a: (lambda K: {"K": K, "ans": C * K ** m * 1e9})(s * sqrt(pi * a / 1000)), "nm", ["$\\Delta K = \\Delta\\sigma\\sqrt{\\pi a} = «K»$ MPa m^½", "$da/dN = «C»\\times«K»^{«m»}$ m", "$= «ans»$ nm per cycle"], 3)
T(20, "Paris law life", {"C": [1e-12, 5e-12, 1e-11], "s": (50, 200, 10), "a": [0.5, 1, 2, 3], "f": [10, 15, 20, 30]}, "With $m = 4$, $Y = 1$ and $C = «C»$ (m per cycle, MPa m^½), find the number of cycles for a crack to grow from «a» mm to «f» mm at a stress range of «s» MPa.",
  lambda C, s, a, f: {"p": 1000 / a - 1000 / f, "q": s ** 4 * pi ** 2, "ans": (1000 / a - 1000 / f) / (C * s ** 4 * pi ** 2)}, "cycles",
  ["$N = \\dfrac{1/a_0 - 1/a_f}{C\\pi^2\\Delta\\sigma^4}$ for $m = 4$", "$1/a_0 - 1/a_f = «p»$ m⁻¹ and $\\pi^2\\Delta\\sigma^4 = «q»$", "$N = «ans»$"], 4)
T(20, "Creep rate and temperature", {"Q": (150, 450, 10), "a": (700, 1100, 50), "d": [10, 20, 25, 50, 100]}, "Creep has $Q = «Q»$ kJ mol⁻¹. By what factor does the steady creep rate rise when the temperature goes from «a» K to «b» K at the same stress?",
  lambda Q, a, d: (lambda k: {"b": a + d, "x": Q * 1000 / R * (1 / a - 1 / (a + d)), "ans": k} if k < 1000 else None)(exp(Q * 1000 / R * (1 / a - 1 / (a + d)))), "",
  ["$\\dfrac{\\dot\\varepsilon_2}{\\dot\\varepsilon_1} = \\exp\\left[\\dfrac QR\\left(\\dfrac1{T_1} - \\dfrac1{T_2}\\right)\\right]$", "$= e^{«x»}$", "$= «ans»$"], 3)
T(20, "Larson–Miller", {"a": (850, 1200, 50), "t": [10, 50, 100, 200, 500, 1000], "d": [20, 25, 30, 40, 50]}, "An alloy ruptures after «t» h at «a» K. Use Larson–Miller with $C = 20$ to estimate its life in hours at «b» K under the same stress.",
  lambda a, t, d: (lambda P: {"b": a - d, "P": P, "l": P / (a - d) - 20, "ans": 10 ** (P / (a - d) - 20)})(a * (20 + log10(t))), "h", ["$P = T(20 + \\log t) = «P»$", "$\\log t_2 = «P»/«b» - 20 = «l»$", "$t_2 = «ans»$ h"], 3)

# ---------------------------------------------------------------- 21
MET = [("iron", 55.85, 2, 7870), ("zinc", 65.38, 2, 7140), ("aluminium", 26.98, 3, 2700), ("magnesium", 24.31, 2, 1740), ("nickel", 58.69, 2, 8900), ("copper", 63.55, 2, 8960)]
T(21, "Faraday's law", {"m": MET, "I": [1, 2, 5, 10, 20, 50], "d": [1, 5, 7, 10, 30, 100, 365]}, "A corrosion current of «I» mA flows from «n» for «d» days. Find the mass lost in g. ($M = «M»$ g mol⁻¹, $n = «z»$, $F = 96\\,485$ C mol⁻¹)",
  lambda m, I, d: {"n": m[0], "M": m[1], "z": m[2], "s": d * 86400, "ans": I * 1e-3 * d * 86400 * m[1] / m[2] / FA}, "g", ["$t = «s»$ s", "$m = \\dfrac{ItM}{nF} = \\dfrac{«I»\\times10^{-3}\\times«s»\\times«M»}{«z»\\times96485}$", "$m = «ans»$ g"], 3)
T(21, "Penetration rate", {"m": MET, "i": [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0]}, "«n» corrodes uniformly at «i» A m⁻². Find the thickness lost in mm per year. ($M = «M»$ g mol⁻¹, $n = «z»$, $\\rho = «r»$ kg m⁻³, 1 year $= 3.156\\times10^7$ s)",
  lambda m, i: {"n": m[0].capitalize(), "M": m[1], "z": m[2], "r": m[3], "v": i * m[1] * 1e-3 / m[2] / FA / m[3], "ans": i * m[1] * 1e-3 / m[2] / FA / m[3] * 3.156e10}, "mm",
  ["$r = \\dfrac{iM}{nF\\rho}$", "$r = «v»$ m s⁻¹", "$r = «ans»$ mm per year"], 3)
POT = [("Mg", -2.37, 2), ("Al", -1.66, 3), ("Zn", -0.76, 2), ("Fe", -0.44, 2), ("Ni", -0.25, 2), ("Sn", -0.14, 2), ("Cu", 0.34, 2), ("Ag", 0.80, 1)]
T(21, "Cell potential", {"a": POT, "b": POT}, "Find the standard cell potential in V when «x» ($E^\\circ = «p»$ V) and «y» ($E^\\circ = «q»$ V) are joined.",
  lambda a, b: {"x": a[0], "y": b[0], "p": str(a[1]), "q": str(b[1]), "ans": abs(a[1] - b[1]), "lo": min(a, b, key=lambda s: s[1])[0]} if a[1] < b[1] else None, "V", ["The more negative metal, «lo», is the anode", "$E = E_{cathode} - E_{anode} = «q» - («p»)$", "$E = «ans»$ V"], 2)
T(21, "Nernst equation", {"a": POT, "c": [1e-6, 1e-5, 1e-4, 1e-3, 0.01, 0.1]}, "Find the electrode potential in V at 25 °C of «x» in a solution with metal-ion concentration «c» mol dm⁻³. ($E^\\circ = «p»$ V, $n = «z»$)",
  lambda a, c: {"x": a[0], "p": str(a[1]), "z": a[2], "l": log10(c), "ans": a[1] + 0.0592 / a[2] * log10(c)} if abs(a[1] + 0.0592 / a[2] * log10(c)) > 0.05 else None, "V", ["$E = E^\\circ + \\dfrac{0.0592}{n}\\log_{10}[M^{n+}]$", "$E = «p» + \\dfrac{0.0592}{«z»}\\times(«l»)$", "$E = «ans»$ V"], 2)
T(21, "Parabolic oxidation", {"x": [0.5, 1, 2, 3, 5], "t": [1, 2, 5, 10], "u": [20, 50, 100, 200, 500, 1000]}, "A protective oxide is «x» μm thick after «t» h. How thick in μm is it after «u» h?",
  lambda x, t, u: {"ans": x * sqrt(u / t)}, "μm", ["$x^2 = k_pt$, so $x \\propto \\sqrt t$", "$x_2 = «x»\\sqrt{«u»/«t»}$", "$x_2 = «ans»$ μm"], 2)
OX = [("MgO", 40.30, 3.58, 1, 24.31, 1.74), ("Al₂O₃", 101.96, 3.95, 2, 26.98, 2.70), ("Cr₂O₃", 151.99, 5.22, 2, 52.00, 7.19), ("NiO", 74.69, 6.67, 1, 58.69, 8.90), ("TiO₂", 79.87, 4.23, 1, 47.87, 4.51), ("ZrO₂", 123.22, 5.68, 1, 91.22, 6.52), ("Cu₂O", 143.09, 6.00, 2, 63.55, 8.96), ("CaO", 56.08, 3.34, 1, 40.08, 1.55)]
T(21, "Pilling–Bedworth ratio", {"o": OX}, "Find the Pilling–Bedworth ratio of «n». (Oxide: $M = «M»$ g mol⁻¹, «r» g cm⁻³; metal: $M = «m»$ g mol⁻¹, «s» g cm⁻³)",
  lambda o: {"n": o[0], "M": o[1], "r": o[2], "a": o[3], "m": o[4], "s": o[5], "ans": o[1] * o[5] / (o[3] * o[4] * o[2])}, "", ["«a» metal atom(s) per formula unit", "$PB = \\dfrac{«M»\\times«s»}{«a»\\times«m»\\times«r»}$", "$PB = «ans»$"], 3)

# ---------------------------------------------------------------- 22
T(22, "Taylor factor", {"t": (5, 120, 5)}, "A random FCC polycrystal has a critical resolved shear stress of «t» MPa. Estimate its yield stress in MPa.", lambda t: {"ans": 3.06 * t}, "MPa", ["$\\sigma_y = M\\tau_c$ with $M = 3.06$", "$\\sigma_y = «ans»$ MPa"], 2)
T(22, "Von Mises stress", {"a": (100, 400, 20), "b": (-100, 200, 20), "c": [-50, 0, 0, 0, 50]}, "The principal stresses are «a», «b» and «c» MPa. Find the von Mises stress in MPa.",
  lambda a, b, c: {"s": (a - b) ** 2 + (b - c) ** 2 + (c - a) ** 2, "ans": sqrt(((a - b) ** 2 + (b - c) ** 2 + (c - a) ** 2) / 2)} if a > b else None, "MPa", ["$\\sigma_{vM} = \\sqrt{\\frac12[(\\sigma_1-\\sigma_2)^2 + (\\sigma_2-\\sigma_3)^2 + (\\sigma_3-\\sigma_1)^2]}$", "Sum of squares $= «s»$ MPa²", "$\\sigma_{vM} = «ans»$ MPa"], 3)
T(22, "Tresca stress", {"a": (100, 400, 20), "b": (-150, 90, 10), "c": [0]}, "The principal stresses are «a», «b» and «c» MPa. Find the Tresca equivalent stress in MPa.",
  lambda a, b, c: {"l": min(b, c), "ans": a - min(b, c)}, "MPa", ["Largest «a» MPa, smallest «l» MPa", "$\\sigma_T = \\sigma_{max} - \\sigma_{min} = «ans»$ MPa"], 2)
T(22, "Peach–Koehler force", {"t": (5, 200, 5), "b": [0.25, 0.256, 0.286, 0.248]}, "Find the force per unit length in mN m⁻¹ on a dislocation with $b = «b»$ nm under a resolved shear stress of «t» MPa.",
  lambda t, b: {"ans": t * b}, "mN m⁻¹", ["$F/L = \\tau b = «t»\\times10^6\\times«b»\\times10^{-9}$ N m⁻¹", "$= «ans»$ mN m⁻¹"], 2)
T(22, "Frank–Read source", {"G": [26, 45, 76, 80], "b": [0.25, 0.256, 0.286], "L": [0.1, 0.2, 0.3, 0.5, 1.0, 2.0]}, "Find the shear stress in MPa needed to operate a Frank–Read source «L» μm long ($G = «G»$ GPa, $b = «b»$ nm).",
  lambda G, b, L: {"ans": G * b / L}, "MPa", ["$\\tau \\approx Gb/L$", "$= \\dfrac{«G»\\times10^9\\times«b»\\times10^{-9}}{«L»\\times10^{-6}}$ Pa", "$= «ans»$ MPa"], 2)
T(22, "Dislocation energy", {"G": [26, 45, 76, 80], "b": [0.25, 0.256, 0.286], "p": [1e14, 5e14, 1e15, 5e15, 1e16]}, "Taking $U = \\frac12Gb^2$ per unit length, find the stored energy in kJ m⁻³ for a dislocation density of «p» m⁻² ($G = «G»$ GPa, $b = «b»$ nm).",
  lambda G, b, p: {"u": 0.5 * G * 1e9 * (b * 1e-9) ** 2, "ans": 0.5 * G * 1e9 * (b * 1e-9) ** 2 * p / 1000}, "kJ m⁻³", ["$U = \\frac12Gb^2 = «u»$ J m⁻¹", "Energy per volume $= U\\rho = «u»\\times«p»$ J m⁻³", "$= «ans»$ kJ m⁻³"], 3)

# ---------------------------------------------------------------- 23
T(23, "Plastic zone", {"K": (10, 100, 5), "y": (200, 1500, 50), "c": ["plane stress", "plane strain"]}, "Estimate the plastic zone size in mm in «c» for $K = «K»$ MPa m^½ and $\\sigma_y = «y»$ MPa.",
  lambda K, y, c: (lambda f: {"f": f, "g": "2" if f == 2 else "6", "ans": 1000 / (f * pi) * (K / y) ** 2})(2 if c == "plane stress" else 6), "mm", ["$r_p = \\dfrac{1}{«g»\\pi}\\left(\\dfrac{K}{\\sigma_y}\\right)^2$ in «c»", "$r_p = «ans»$ mm"], 2)
T(23, "Valid test thickness", {"K": (20, 150, 5), "y": (300, 1500, 50)}, "Find the minimum thickness in mm for a valid $K_{Ic}$ test on a metal with $K_{Ic} = «K»$ MPa m^½ and $\\sigma_y = «y»$ MPa.",
  lambda K, y: {"ans": 2500 * (K / y) ** 2}, "mm", ["$B \\ge 2.5(K_{Ic}/\\sigma_y)^2$", "$B = 2.5(«K»/«y»)^2$ m", "$B = «ans»$ mm"], 2)
T(23, "Stress near a crack tip", {"K": (5, 80, 5), "r": [0.1, 0.2, 0.5, 1.0, 2.0]}, "Find the elastic opening stress in MPa at «r» mm ahead of a crack with $K_I = «K»$ MPa m^½.",
  lambda K, r: {"ans": K / sqrt(2 * pi * r / 1000)}, "MPa", ["$\\sigma_{yy} = \\dfrac{K_I}{\\sqrt{2\\pi r}}$", "$\\sigma_{yy} = «ans»$ MPa"], 2)
T(23, "Energy release rate", {"K": (1, 120, 1), "E": [70, 115, 210, 380, 3], "v": [0.3]}, "Find the energy release rate in kJ m⁻² for $K = «K»$ MPa m^½ in plane strain ($E = «E»$ GPa, $\\nu = «v»$).",
  lambda K, E, v: {"ans": K * K * (1 - v * v) / E}, "kJ m⁻²", ["$G = \\dfrac{K^2(1-\\nu^2)}{E}$", "$G = \\dfrac{(«K»\\times10^6)^2\\times0.91}{«E»\\times10^9}$ J m⁻²", "$G = «ans»$ kJ m⁻²"], 3)
T(23, "Crack-tip opening", {"K": (40, 200, 10), "E": [70, 210], "y": (250, 900, 50)}, "Estimate the crack-tip opening displacement in μm for $K = «K»$ MPa m^½, $E = «E»$ GPa and $\\sigma_y = «y»$ MPa (plane stress).",
  lambda K, E, y: {"ans": K * K / (E * 1000 * y) * 1e6}, "μm", ["$\\delta = \\dfrac{K^2}{E\\sigma_y}$", "$\\delta = «ans»$ μm"], 2)

# ---------------------------------------------------------------- 24
T(24, "Maxwell relaxation", {"s": (1.0, 20.0, 0.5), "T": [10, 20, 50, 100, 200, 500], "t": [5, 10, 20, 30, 50, 100, 200]}, "A Maxwell element with relaxation time «T» h starts at «s» MPa under constant strain. Find the stress in MPa after «t» h.",
  lambda s, T, t: {"x": t / T, "ans": s * exp(-t / T)} if t / T < 4 else None, "MPa", ["$\\sigma = \\sigma_0e^{-t/\\tau}$", "$\\sigma = «s»\\,e^{-«x»}$", "$\\sigma = «ans»$ MPa"], 2)
T(24, "Relaxation time", {"a": (2.0, 20.0, 0.5), "f": [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], "t": [1, 2, 5, 10, 24, 48, 100]}, "The stress in a strained polymer falls from «a» MPa to «b» MPa in «t» h. Find the Maxwell relaxation time in h.",
  lambda a, f, t: (lambda b: {"b": b, "ans": t / log(a / b)})(round(a * f, 2)), "h", ["$\\tau = \\dfrac{t}{\\ln(\\sigma_0/\\sigma)}$", "$\\tau = \\dfrac{«t»}{\\ln(«a»/«b»)}$", "$\\tau = «ans»$ h"], 2)
T(24, "Kelvin–Voigt creep", {"s": (1, 20, 1), "E": [0.5, 1.0, 1.5, 2.0, 3.0], "T": [10, 20, 50, 100], "t": [5, 10, 20, 40, 100]}, "A Kelvin–Voigt solid ($E = «E»$ GPa, $\\tau = «T»$ min) is loaded with «s» MPa. Find the strain in per cent after «t» min.",
  lambda s, E, T, t: {"m": s / E / 10, "x": t / T, "ans": s / E / 10 * (1 - exp(-t / T))}, "%", ["Final strain $\\sigma_0/E = «m»$ %", "$\\varepsilon = «m»(1 - e^{-«x»})$", "$\\varepsilon = «ans»$ %"], 3)
T(24, "WLF equation", {"d": (5, 80, 5)}, "Use the WLF equation (17.4, 51.6) to find $\\log_{10}a_T$ at $T_g + «d»$ °C.", lambda d: {"e": 51.6 + d, "ans": -17.4 * d / (51.6 + d)}, "", ["$\\log_{10}a_T = \\dfrac{-17.4\\times«d»}{51.6 + «d»}$", "$= «ans»$"], 2)
T(24, "Loss tangent", {"w": [0.1, 0.5, 1, 2, 5, 10, 20, 50], "T": [0.01, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0]}, "Find $\\tan\\delta$ for a Maxwell element with $\\tau = «T»$ s at angular frequency «w» rad s⁻¹.",
  lambda w, T: {"ans": 1 / (w * T)}, "", ["$\\tan\\delta = \\dfrac{E''}{E'} = \\dfrac{1}{\\omega\\tau}$", "$= «ans»$"], 2)
T(24, "Standard linear solid", {"g": [2.0, 2.5, 3.0, 3.5], "r": [0.1, 0.2, 0.5, 1.0], "T": [10, 20, 40, 60], "t": [5, 10, 30, 60, 120]}, "A standard linear solid has $E_g = «g»$ GPa, $E_r = «r»$ GPa and $\\tau = «T»$ min. Find its relaxation modulus in GPa after «t» min.",
  lambda g, r, T, t: {"d": g - r, "x": t / T, "ans": r + (g - r) * exp(-t / T)}, "GPa", ["$E(t) = E_r + (E_g - E_r)e^{-t/\\tau}$", "$= «r» + «d»e^{-«x»}$", "$= «ans»$ GPa"], 2)

# ---------------------------------------------------------------- 25
T(25, "Axial modulus", {"V": (0.3, 0.7, 0.05), "f": [72, 86, 124, 230, 390], "m": [2.5, 3.0, 3.5, 4.0]}, "Find $E_1$ in GPa for aligned fibres with $V_f = «V»$, $E_f = «f»$ GPa, $E_m = «m»$ GPa.",
  lambda V, f, m: {"g": 1 - V, "ans": V * f + (1 - V) * m}, "GPa", ["$E_1 = V_fE_f + (1-V_f)E_m$", "$E_1 = «ans»$ GPa"], 2)
T(25, "Transverse modulus", {"V": (0.3, 0.7, 0.05), "f": [72, 86, 124, 230, 390], "m": [2.5, 3.0, 3.5, 4.0]}, "Use the equal-stress model to find $E_2$ in GPa for $V_f = «V»$, $E_f = «f»$ GPa, $E_m = «m»$ GPa.",
  lambda V, f, m: {"g": 1 - V, "s": V / f + (1 - V) / m, "ans": 1 / (V / f + (1 - V) / m)}, "GPa", ["$\\dfrac1{E_2} = \\dfrac{«V»}{«f»} + \\dfrac{«g»}{«m»}$", "$= «s»$ GPa⁻¹", "$E_2 = «ans»$ GPa"], 3)
T(25, "Load carried by fibres", {"V": (0.2, 0.7, 0.05), "f": [72, 124, 230, 390], "m": [2.5, 3.0, 3.5, 4.0]}, "What percentage of an axial load is carried by the fibres when $V_f = «V»$, $E_f = «f»$ GPa and $E_m = «m»$ GPa?",
  lambda V, f, m: {"E": V * f + (1 - V) * m, "ans": 100 * V * f / (V * f + (1 - V) * m)}, "%", ["$E_1 = «E»$ GPa", "Share $= \\dfrac{V_fE_f}{E_1} = \\dfrac{«V»\\times«f»}{«E»}$", "$= «ans»$ %"], 3)
T(25, "Critical fibre length", {"s": [1.5, 2.0, 2.4, 3.5, 4.0, 4.5], "d": [6, 7, 8, 10, 12, 15], "t": (10, 80, 5)}, "Fibres have strength «s» GPa, diameter «d» μm and interface shear strength «t» MPa. Find the critical length in mm.",
  lambda s, d, t: {"ans": s * d / 2 / t}, "mm", ["$l_c = \\dfrac{\\sigma_fd}{2\\tau}$", "$= \\dfrac{«s»\\times10^9\\times«d»\\times10^{-6}}{2\\times«t»\\times10^6}$ m", "$= «ans»$ mm"], 2)
T(25, "Axial strength", {"V": (0.3, 0.7, 0.05), "s": [1800, 2400, 3500, 4000], "m": (20, 60, 5)}, "Find the axial strength in MPa of a composite with $V_f = «V»$, fibre strength «s» MPa and matrix stress «m» MPa at fibre failure.",
  lambda V, s, m: {"g": 1 - V, "ans": V * s + (1 - V) * m}, "MPa", ["$\\sigma_1 = V_f\\sigma_f + (1-V_f)\\sigma_m'$", "$= «V»\\times«s» + «g»\\times«m»$", "$= «ans»$ MPa"], 2)
T(25, "Short-fibre efficiency", {"c": [0.2, 0.3, 0.4, 0.5, 0.8, 1.0], "l": [1, 2, 3, 5, 6, 10], "s": [2000, 2400, 3500]}, "Aligned fibres of strength «s» MPa are «l» mm long; the critical length is «c» mm. Find the average fibre stress at failure in MPa.",
  lambda c, l, s: {"ans": s * (1 - c / 2 / l)} if l > c else None, "MPa", ["$\\bar\\sigma_f = \\sigma_f\\left(1 - \\dfrac{l_c}{2l}\\right)$", "$= «s»\\left(1 - \\dfrac{«c»}{2\\times«l»}\\right)$", "$= «ans»$ MPa"], 2)

# ---------------------------------------------------------------- 26
T(26, "Conductivity", {"n": [1e20, 5e20, 1e21, 5e21, 1e22, 2e22, 5e22, 1e23], "m": [0.135, 0.048, 0.85, 0.04, 0.39]}, "Find the conductivity in S m⁻¹ of a semiconductor with «n» carriers per m³ of mobility «m» m² V⁻¹ s⁻¹.",
  lambda n, m: {"ans": n * 1.602e-19 * m}, "S m⁻¹", ["$\\sigma = ne\\mu$", "$\\sigma = «n»\\times1.60\\times10^{-19}\\times«m»$", "$\\sigma = «ans»$ S m⁻¹"], 2)
T(26, "Photon wavelength", {"E": (0.6, 5.6, 0.1)}, "Find the longest wavelength in nm absorbed by a material with band gap «E» eV.", lambda E: {"ans": 1240 / E}, "nm", ["$\\lambda = hc/E_g = 1240/«E»$", "$\\lambda = «ans»$ nm"], 2)
T(26, "Intrinsic conduction", {"E": [0.67, 0.9, 1.12, 1.42], "a": [280, 300, 320], "d": [20, 30, 40, 50, 60]}, "By what factor does the intrinsic carrier concentration of a semiconductor with $E_g = «E»$ eV rise from «a» K to «b» K? (Ignore changes in $N_cN_v$; $k = 8.617\\times10^{-5}$ eV K⁻¹)",
  lambda E, a, d: {"b": a + d, "x": E / 2 / KE * (1 / a - 1 / (a + d)), "ans": exp(E / 2 / KE * (1 / a - 1 / (a + d)))}, "", ["$\\dfrac{n_2}{n_1} = \\exp\\left[\\dfrac{E_g}{2k}\\left(\\dfrac1{T_1} - \\dfrac1{T_2}\\right)\\right]$", "$= e^{«x»}$", "$= «ans»$"], 3)
T(26, "Law of mass action", {"N": [1e20, 5e20, 1e21, 2e21, 5e21, 1e22, 1e23]}, "Silicon ($n_i = 1.0\\times10^{16}$ m⁻³ at 300 K) is doped with «N» donors per m³. Find the hole concentration in m⁻³.",
  lambda N: {"ans": 1e32 / N}, "m⁻³", ["$n \\approx N_d = «N»$ m⁻³", "$p = n_i^2/n$", "$p = «ans»$ m⁻³"], 2)
T(26, "Thermoelectric figure of merit", {"S": (100, 300, 10), "s": [5e4, 8e4, 1e5, 1.2e5], "k": [1.0, 1.2, 1.5, 2.0, 2.5], "t": (300, 900, 50)}, "Find $ZT$ for $S = «S»$ μV K⁻¹, $\\sigma = «s»$ S m⁻¹, $\\kappa = «k»$ W m⁻¹ K⁻¹ at «t» K.",
  lambda S, s, k, t: (lambda z: {"ans": z} if z < 3 else None)((S * 1e-6) ** 2 * s * t / k), "", ["$ZT = \\dfrac{S^2\\sigma T}{\\kappa}$", "$ZT = \\dfrac{(«S»\\times10^{-6})^2\\times«s»\\times«t»}{«k»}$", "$ZT = «ans»$"], 2)
T(26, "Capacitance", {"e": [3.9, 10, 25, 100, 1200], "A": [1, 2, 5, 10], "d": [0.1, 0.5, 1, 2, 5, 10]}, "Find the capacitance in nF of a capacitor with plates of area «A» cm² and a dielectric «d» μm thick with $\\varepsilon_r = «e»$. ($\\varepsilon_0 = 8.85\\times10^{-12}$ F m⁻¹)",
  lambda e, A, d: {"ans": 8.85e-12 * e * A * 1e-4 / (d * 1e-6) * 1e9}, "nF", ["$C = \\dfrac{\\varepsilon_0\\varepsilon_rA}{d}$", "$C = \\dfrac{8.85\\times10^{-12}\\times«e»\\times«A»\\times10^{-4}}{«d»\\times10^{-6}}$ F", "$C = «ans»$ nF"], 2)

# ---------------------------------------------------------------- 27
T(27, "Vickers hardness", {"F": [0.5, 1, 5, 10, 20, 30, 50], "d": (0.05, 0.7, 0.01)}, "A Vickers indent made with «F» kgf has a mean diagonal of «d» mm. Find the hardness number.",
  lambda F, d: (lambda h: {"ans": h} if 40 < h < 1200 else None)(1.854 * F / d ** 2), "", ["$HV = \\dfrac{1.854F}{d^2}$", "$HV = \\dfrac{1.854\\times«F»}{«d»^2}$", "$HV = «ans»$"], 2)
T(27, "Electron wavelength", {"V": [1, 2, 5, 10, 15, 20, 30, 40, 50]}, "Find the wavelength in pm of electrons accelerated through «V» kV, ignoring relativity. ($h = 6.63\\times10^{-34}$ J s, $m_e = 9.11\\times10^{-31}$ kg, $e = 1.60\\times10^{-19}$ C)",
  lambda V: {"ans": 6.626e-34 / sqrt(2 * 9.109e-31 * 1.602e-19 * V * 1000) * 1e12}, "pm", ["$\\lambda = \\dfrac{h}{\\sqrt{2m_eeV}}$", "$\\lambda = «ans»$ pm"], 2)
T(27, "Optical resolution", {"w": (400, 700, 20), "N": [0.25, 0.4, 0.65, 0.8, 0.95, 1.3, 1.4]}, "Find the smallest detail in nm that a lens of numerical aperture «N» can resolve with light of wavelength «w» nm.",
  lambda w, N: {"ans": 0.61 * w / N}, "nm", ["$d = 0.61\\lambda/NA$", "$d = 0.61\\times«w»/«N» = «ans»$ nm"], 2)
T(27, "Grain size", {"L": (1.0, 8.0, 0.5), "N": (40, 260, 10)}, "Test lines of total true length «L» mm cross «N» grain boundaries. Find the mean linear intercept in μm.",
  lambda L, N: {"ans": L * 1000 / N}, "μm", ["$\\bar l = L_T/N = «L»/«N»$ mm", "$\\bar l = «ans»$ μm"], 2)
T(27, "Crystallinity from DSC", {"m": (30, 180, 5), "c": [0, 0, 5, 10, 15, 20], "p": [("PET", 140), ("polythene", 293), ("polypropylene", 207), ("PEEK", 130)]}, "A DSC run on «n» gives a melting enthalpy of «m» J g⁻¹ and a crystallisation peak on heating of «c» J g⁻¹. Find the original crystallinity in per cent. (Fully crystalline: «H» J g⁻¹)",
  lambda m, c, p: {"n": p[0], "H": p[1], "d": m - c, "ans": 100 * (m - c) / p[1]} if 10 < 100 * (m - c) / p[1] < 85 else None, "%", ["Original crystals: $«m» - «c» = «d»$ J g⁻¹", "$X_c = «d»/«H»$", "$X_c = «ans»$ %"], 2)
C(27, "Choosing a technique", [(f"Which technique would you use to {w}?", t, [x for x in ("XRD", "TEM", "EDX", "DSC", "FTIR", "XPS", "AFM", "EBSD", "TGA") if x != t], f"{t} is designed for this.") for t, w in
  [("XRD", "find which crystalline phases are in a powder"), ("TEM", "see individual dislocations"), ("EDX", "find which elements are in an inclusion seen in the SEM"), ("DSC", "measure a polymer's glass transition from heat flow"),
   ("FTIR", "identify an unknown plastic from its bonds"), ("XPS", "find the chemical state of the top few nanometres"), ("AFM", "map surface height at the nanometre scale"), ("EBSD", "map grain orientations in the SEM"), ("TGA", "follow the mass of a sample as it is heated")]])
