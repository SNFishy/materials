"""Chapters 1-6 (A-level) generators."""
from math import pi, sqrt, log
from .tpl import T, C, pool

DENS = {"aluminium": 2700, "copper": 8960, "steel": 7850, "titanium": 4500, "lead": 11300, "nickel": 8900, "magnesium": 1740}
MOD = {"steel": 210, "copper": 125, "aluminium": 70, "titanium": 115, "brass": 100, "tungsten": 400}

# ---------------------------------------------------------------- 1
T(1, "Density", {"m": list(DENS), "a": (1.0, 5.0, 0.5), "b": (0.5, 2.0, 0.1), "t": [1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0]},
  "A «m» sheet measures «a» m by «b» m and is «t» mm thick. Find its mass in kg. (Density of «m»: «rho» kg m⁻³)",
  lambda m, a, b, t: {"rho": DENS[m], "V": a * b * t * 1e-3, "ans": DENS[m] * a * b * t * 1e-3}, "kg",
  ["$V = «a»\\times«b»\\times«t»\\times10^{-3} = «V»$ m³", "$m = \\rho V = «rho»\\times«V»$", "$m = «ans»$ kg"], 3)
T(1, "Density", {"V": (5, 80, 5), "m": (20, 600, 5)}, "A sample of volume «V» cm³ has mass «m» g. Find its density in kg m⁻³.",
  lambda V, m: {"d": m / V, "ans": 1000 * m / V} if 1.5 < m / V < 12 else None, "kg m⁻³",
  ["$\\rho = \\dfrac{«m»}{«V»} = «d»$ g cm⁻³", "$1$ g cm⁻³ is 1000 kg m⁻³, so $\\rho = «ans»$ kg m⁻³"], 2)
T(1, "Density of alloys", {"f": (10, 60, 5), "x": [8960, 7850, 8900], "y": [7140, 2700, 11300, 7290]},
  "An alloy is «f»% by volume a metal of density «y» kg m⁻³; the rest has density «x» kg m⁻³. Estimate its density in kg m⁻³.",
  lambda f, x, y: {"g": 1 - f / 100, "h": f / 100, "ans": x * (1 - f / 100) + y * f / 100}, "kg m⁻³",
  ["Volumes add, so $\\rho = f_1\\rho_1 + f_2\\rho_2$", "$\\rho = «g»\\times«x» + «h»\\times«y»$", "$\\rho = «ans»$ kg m⁻³"], 3)
T(1, "Hooke's law", {"k": (20, 500, 10), "x": (10, 200, 5)}, "A spring of stiffness «k» N m⁻¹ is stretched by «x» mm. Find the force in N.",
  lambda k, x: {"ans": k * x / 1000}, "N", ["$F = k\\Delta L$ with $\\Delta L = «x»\\times10^{-3}$ m", "$F = «ans»$ N"], 2)
T(1, "Springs in series", {"a": (20, 200, 10), "b": (20, 200, 10), "F": (2, 20, 1)},
  "Springs of stiffness «a» N m⁻¹ and «b» N m⁻¹ are joined end to end and a «F» N load is hung from them. Find the total extension in mm.",
  lambda a, b, F: {"k": a * b / (a + b), "ans": 1000 * F * (a + b) / (a * b)}, "mm",
  ["$\\frac1k = \\frac1{«a»} + \\frac1{«b»}$, so $k = «k»$ N m⁻¹", "$\\Delta L = F/k = «F»/«k»$ m", "$\\Delta L = «ans»$ mm"], 3)
T(1, "Elastic energy", {"k": (50, 800, 25), "x": (20, 150, 5)}, "Find the energy in J stored in a spring of stiffness «k» N m⁻¹ stretched by «x» mm.",
  lambda k, x: {"ans": 0.5 * k * (x / 1000) ** 2}, "J", ["$E = \\frac12k(\\Delta L)^2$", "$E = \\frac12\\times«k»\\times(«x»\\times10^{-3})^2$", "$E = «ans»$ J"], 2)

# ---------------------------------------------------------------- 2
T(2, "Tensile stress", {"F": (50, 900, 10), "d": [0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0]}, "A wire of diameter «d» mm carries «F» N. Find the tensile stress in MPa.",
  lambda F, d: {"A": pi * d * d / 4, "ans": F / (pi * d * d / 4)} if F / d ** 2 < 900 else None, "MPa", ["$A = \\pi d^2/4 = «A»$ mm²", "$\\sigma = F/A = «F»/«A»$ N mm⁻²", "$\\sigma = «ans»$ MPa"], 3)
T(2, "Extension of a wire", {"m": list(MOD), "L": (1.0, 5.0, 0.5), "F": (20, 300, 10), "A": [0.2, 0.3, 0.5, 0.8, 1.0, 1.5]},
  "A «m» wire ($E = «E»$ GPa) is «L» m long with cross-sectional area «A» mm². Find its extension in mm under a load of «F» N.",
  lambda m, L, F, A: {"E": MOD[m], "s": F / A, "e": F / A / (MOD[m] * 1000), "ans": F / A / (MOD[m] * 1000) * L * 1000} if F / A < 400 else None, "mm",
  ["$\\sigma = «F»/«A» = «s»$ MPa", "$\\varepsilon = \\sigma/E = «e»$", "$\\Delta L = \\varepsilon L = «ans»$ mm"], 3)
T(2, "Young modulus", {"L": (1.0, 4.0, 0.25), "F": (20, 200, 10), "A": [0.2, 0.25, 0.4, 0.5], "E": (60, 220, 10)},
  "A wire «L» m long with cross-sectional area «A» mm² extends by «dx» mm when loaded with «F» N. Find its Young modulus in GPa.",
  lambda L, F, A, E: (lambda dx: {"dx": dx, "s": F / A, "e": dx / 1000 / L, "ans": F / A / (dx / L)})(round(F * L / (A * E), 2)) if F * L / (A * E) > 0.5 else None, "GPa",
  ["$\\sigma = «s»$ MPa", "$\\varepsilon = \\Delta L/L = «e»$", "$E = \\sigma/\\varepsilon = «ans»$ GPa"], 3)
T(2, "Energy per unit volume", {"s": (50, 500, 10), "E": [70, 100, 125, 210]}, "A metal with $E = «E»$ GPa is loaded elastically to «s» MPa. Find the energy stored per unit volume in kJ m⁻³.",
  lambda s, E: {"ans": s * s / (2 * E)}, "kJ m⁻³", ["$u = \\dfrac{\\sigma^2}{2E}$", "$u = \\dfrac{(«s»\\times10^6)^2}{2\\times«E»\\times10^9}$ J m⁻³", "$u = «ans»$ kJ m⁻³"], 3)
T(2, "Shear modulus", {"E": (60, 220, 5), "v": [0.25, 0.28, 0.3, 0.33, 0.35]}, "An isotropic metal has $E = «E»$ GPa and Poisson's ratio «v». Find its shear modulus in GPa.",
  lambda E, v: {"ans": E / 2 / (1 + v)}, "GPa", ["$G = \\dfrac{E}{2(1+\\nu)}$", "$G = «ans»$ GPa"], 2)

# ---------------------------------------------------------------- 3
T(3, "True stress", {"s": (200, 600, 10), "e": (0.02, 0.25, 0.01)}, "Before necking, a bar is at an engineering stress of «s» MPa and engineering strain «e». Find the true stress in MPa.",
  lambda s, e: {"ans": s * (1 + e)}, "MPa", ["$\\sigma_t = \\sigma(1+\\varepsilon)$", "$\\sigma_t = «ans»$ MPa"], 2)
T(3, "True strain", {"a": (50, 100, 5), "b": (52, 140, 1)}, "A gauge length grows uniformly from «a» mm to «b» mm. Find the true strain.",
  lambda a, b: {"ans": log(b / a)} if 1.03 < b / a < 1.45 else None, "", ["$\\varepsilon_t = \\ln(L/L_0) = \\ln(«b»/«a»)$", "$\\varepsilon_t = «ans»$"], 2)
T(3, "Permanent strain", {"E": [70, 125, 210, 115], "s": (150, 600, 10), "e": (0.008, 0.05, 0.001)},
  "A metal ($E = «E»$ GPa) is loaded to «s» MPa, where the total strain is «e», then unloaded. Find the permanent strain.",
  lambda E, s, e: {"el": s / E / 1000, "ans": e - s / E / 1000} if e > 1.5 * s / E / 1000 else None, "",
  ["It unloads along a line of gradient $E$", "Elastic strain recovered $= «s»/(«E»\\times10^3) = «el»$", "Permanent strain $= «e» - «el» = «ans»$"], 3)
T(3, "Ductility", {"a": [25, 50, 80, 100], "b": (26, 160, 1)}, "A test piece of gauge length «a» mm measures «b» mm after fracture. Find the percentage elongation.",
  lambda a, b: {"ans": 100 * (b - a) / a} if 1.04 < b / a < 1.6 else None, "%", ["$\\%EL = \\dfrac{«b» - «a»}{«a»}\\times100$", "$= «ans»$ %"], 2)
T(3, "Work hardening law", {"K": (300, 1200, 50), "n": [0.1, 0.15, 0.2, 0.25, 0.3, 0.45], "e": [0.05, 0.08, 0.1, 0.12, 0.15]},
  "A metal follows $\\sigma_t = K\\varepsilon_t^{\\,n}$ with $K = «K»$ MPa and $n = «n»$. Find the true stress in MPa at a true strain of «e».",
  lambda K, n, e: {"ans": K * e ** n}, "MPa", ["$\\sigma_t = «K»\\times«e»^{«n»}$", "$\\sigma_t = «ans»$ MPa"], 2)

# ---------------------------------------------------------------- 4
T(4, "Thermal expansion", {"a": [12, 17, 23, 9, 1.2], "L": (0.5, 40.0, 0.5), "t": (10, 300, 5)}, "A rod «L» m long has $\\alpha = «a»\\times10^{-6}$ K⁻¹. Find its increase in length in mm when heated by «t» K.",
  lambda a, L, t: {"ans": a * 1e-6 * L * t * 1000}, "mm", ["$\\Delta L = \\alpha L\\Delta T$", "$\\Delta L = «a»\\times10^{-6}\\times«L»\\times«t»$ m", "$\\Delta L = «ans»$ mm"], 2)
T(4, "Thermal stress", {"a": [12, 17, 23], "E": [210, 125, 70], "t": (10, 120, 5)}, "A bar ($E = «E»$ GPa, $\\alpha = «a»\\times10^{-6}$ K⁻¹) is held between rigid walls and heated by «t» K. Find the compressive stress in MPa, assuming it stays elastic.",
  lambda a, E, t: {"e": a * 1e-6 * t, "ans": E * 1000 * a * 1e-6 * t}, "MPa", ["The blocked strain is $\\alpha\\Delta T = «e»$", "$\\sigma = E\\alpha\\Delta T$", "$\\sigma = «ans»$ MPa"], 3)
T(4, "Ionic attraction", {"z": [1, 2, 3], "r": [0.21, 0.24, 0.28, 0.31, 0.36]}, "Two ions of charge $+«z»e$ and $-«z»e$ are «r» nm apart. Find the attractive force in nN. ($e = 1.60\\times10^{-19}$ C, $\\frac{1}{4\\pi\\varepsilon_0} = 8.99\\times10^9$ N m² C⁻²)",
  lambda z, r: {"ans": 8.99e9 * (z * 1.6e-19) ** 2 / (r * 1e-9) ** 2 * 1e9}, "nN", ["$F = \\dfrac{q_1q_2}{4\\pi\\varepsilon_0r^2}$", "$F = \\dfrac{8.99\\times10^9\\times(«z»\\times1.60\\times10^{-19})^2}{(«r»\\times10^{-9})^2}$ N", "$F = «ans»$ nN"], 3)
T(4, "Modulus from bond stiffness", {"S": (10, 200, 5), "r": [0.15, 0.2, 0.25, 0.3]}, "Estimate the Young modulus in GPa of a solid with bond stiffness «S» N m⁻¹ and atomic spacing «r» nm.",
  lambda S, r: {"ans": S / r}, "GPa", ["$E \\approx S_0/r_0 = «S»/(«r»\\times10^{-9})$ Pa", "$E \\approx «ans»$ GPa"], 2)
C(4, "Types of bonding", pool("Which of these is a solid with @ structure?", {"a giant metallic": ["copper", "tungsten", "magnesium"], "a giant ionic": ["sodium chloride", "magnesium oxide", "calcium fluoride"],
  "a giant covalent": ["diamond", "silicon dioxide", "silicon"], "a simple molecular": ["iodine", "ice", "solid carbon dioxide"]}, "# has @ structure."))

# ---------------------------------------------------------------- 5
T(5, "Composite density", {"V": (0.2, 0.7, 0.05), "f": [1800, 2540, 1450], "m": [1150, 1200, 1300]}, "A composite has fibre volume fraction «V», fibres of density «f» kg m⁻³ and a matrix of density «m» kg m⁻³. Find its density in kg m⁻³.",
  lambda V, f, m: {"g": 1 - V, "ans": V * f + (1 - V) * m}, "kg m⁻³", ["$\\rho_c = V_f\\rho_f + (1-V_f)\\rho_m$", "$\\rho_c = «V»\\times«f» + «g»\\times«m»$", "$\\rho_c = «ans»$ kg m⁻³"], 2)
T(5, "Composite stiffness", {"V": (0.2, 0.7, 0.05), "f": [72, 124, 230, 390], "m": [2.5, 3.0, 3.5, 4.0]}, "Fibres of modulus «f» GPa make up a volume fraction «V» of a composite with matrix modulus «m» GPa. Find the modulus along the fibres in GPa.",
  lambda V, f, m: {"g": 1 - V, "ans": V * f + (1 - V) * m}, "GPa", ["$E_c = V_fE_f + (1-V_f)E_m$", "$E_c = «V»\\times«f» + «g»\\times«m»$", "$E_c = «ans»$ GPa"], 2)
T(5, "Alloy composition", {"m": (20, 900, 10), "w": [2, 4, 5, 8, 10, 18, 30, 35]}, "An alloy contains «w»% by mass of one element. What mass in g of that element is in «m» g of the alloy?",
  lambda m, w: {"ans": m * w / 100}, "g", ["$m_X = \\frac{«w»}{100}\\times«m»$", "$= «ans»$ g"], 1)
T(5, "Making an alloy", {"m": (100, 900, 50), "w": [10, 20, 30, 40]}, "How many grams of the second metal must be melted with «m» g of a pure metal to make an alloy with «w»% by mass of the second metal?",
  lambda m, w: {"ans": m * w / (100 - w), "p": 100 - w}, "g", ["The «m» g is «p»% of the alloy", "$x = «m»\\times\\dfrac{«w»}{«p»}$", "$x = «ans»$ g"], 3)
C(5, "Families of materials", pool("Which of these is @?", {"a thermoplastic": ["polythene", "nylon", "PVC", "polystyrene"], "a thermoset": ["epoxy resin", "Bakelite"], "a ceramic": ["alumina", "silicon carbide", "porcelain"],
  "a composite": ["fibreglass", "plywood", "reinforced concrete"], "an alloy": ["brass", "bronze", "duralumin"]}, "# is @."))

# ---------------------------------------------------------------- 6
T(6, "Factor of safety", {"y": (200, 900, 10), "S": [1.5, 2, 2.5, 3, 4, 5], "A": (20, 400, 10)}, "A rod of area «A» mm² fails at «y» MPa. Find the largest load in kN for a factor of safety of «S».",
  lambda y, S, A: {"w": y / S, "ans": y / S * A / 1000}, "kN", ["$\\sigma_w = «y»/«S» = «w»$ MPa", "$F = \\sigma_wA = «w»\\times«A»$ N", "$F = «ans»$ kN"], 3)
T(6, "Specific stiffness", {"E": (40, 400, 5), "r": (1.5, 9.0, 0.1)}, "Find the specific stiffness in MJ kg⁻¹ of a material with $E = «E»$ GPa and density «r» Mg m⁻³.",
  lambda E, r: {"ans": E / r}, "MJ kg⁻¹", ["$E/\\rho = \\dfrac{«E»\\times10^9}{«r»\\times10^3}$ J kg⁻¹", "$= «ans»$ MJ kg⁻¹"], 2)
T(6, "Beam index", {"E": (10, 400, 5), "r": (0.6, 8.0, 0.1)}, "Find the index $E^{1/2}/\\rho$ for a light, stiff beam with $E = «E»$ GPa and $\\rho = «r»$ Mg m⁻³ (use these units).",
  lambda E, r: {"ans": sqrt(E) / r}, "", ["$M = \\sqrt{«E»}/«r»$", "$M = «ans»$"], 2)
T(6, "Comparing masses", {"a": [210], "p": [7.85], "E": [70, 45, 115, 130, 12], "r": [2.7, 1.74, 4.5, 1.6, 0.6]}, "Two square beams have the same length and bending stiffness. One is steel ($E = «a»$ GPa, $\\rho = «p»$ Mg m⁻³); the other has $E = «E»$ GPa and $\\rho = «r»$ Mg m⁻³. Find the mass of the second as a fraction of the steel beam's mass.",
  lambda a, p, E, r: {"ans": (r / p) * sqrt(a / E)}, "", ["For fixed bending stiffness $m \\propto \\rho/E^{1/2}$", "$\\dfrac{m_2}{m_1} = \\dfrac{«r»}{«p»}\\sqrt{\\dfrac{«a»}{«E»}}$", "$= «ans»$"], 3)
