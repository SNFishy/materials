"""Data trainers shared with the sister apps: Constants and Data, Higher or Lower, Unit Conversions, Rearrange It, Scaling Laws."""
import math, re
import matdata


def num(x, s=3):
    """A number as LaTeX: plain when readable, otherwise a power of ten."""
    if x == 0:
        return "0"
    a = abs(x)
    if 1e-3 <= a < 1e5:
        d = max(0, s - 1 - math.floor(math.log10(a)))
        t = f"{x:.{d}f}"
        return "$" + (t.rstrip("0").rstrip(".") if "." in t else t) + "$"
    m, e = f"{x:.{s - 1}e}".split("e")
    m = m.rstrip("0").rstrip(".") if "." in m else m
    return f"$10^{{{int(e)}}}$" if m == "1" else f"${m}\\times10^{{{int(e)}}}$"


# (question, value, unit, tolerance, shown answer, chapter, note)
CONSTANTS = [
    ("the Boltzmann constant $k$", 1.381e-23, "J K⁻¹", .01, "", 9, "Use it with energies per atom."),
    ("the Boltzmann constant $k$ in electronvolts", 8.617e-5, "eV K⁻¹", .01, "", 26, "Handy when the energy is given in eV."),
    ("the Avogadro constant $N_A$", 6.022e23, "mol⁻¹", .01, "", 7, "Atoms in one mole."),
    ("the gas constant $R$", 8.314, "J mol⁻¹ K⁻¹", .01, "8.314", 10, "$R = N_Ak$. Use it with energies per mole."),
    ("the elementary charge $e$", 1.602e-19, "C", .01, "", 4, "Also the number of joules in one electronvolt."),
    ("the Faraday constant $F$", 96485, "C mol⁻¹", .01, "$96\\,500$", 21, "$F = N_Ae$: the charge on one mole of electrons."),
    ("the Planck constant $h$", 6.626e-34, "J s", .01, "", 27, "Used for photon energies and electron wavelengths."),
    ("the speed of light $c$", 2.998e8, "m s⁻¹", .01, "", 26, "Used with $E = hc/\\lambda$."),
    ("the permittivity of free space $\\varepsilon_0$", 8.854e-12, "F m⁻¹", .01, "", 4, "Appears in Coulomb's law and in capacitance."),
    ("the mass of an electron $m_e$", 9.109e-31, "kg", .01, "", 27, "Used for the electron wavelength in a microscope."),
    ("the atomic mass unit $u$", 1.661e-27, "kg", .01, "", 7, "$1/N_A$ of a gram."),
    ("the gravitational field strength $g$ at the Earth's surface", 9.81, "N kg⁻¹", .02, "9.81", 1, "Turns a mass into a weight."),
    ("the wavelength of copper Kα X-rays", 0.1542, "nm", .015, "0.154", 8, "The usual source in laboratory diffraction."),
    ("the melting point of iron", 1538, "°C", .01, "1538", 7, "1811 K."), ("the melting point of copper", 1085, "°C", .01, "1085", 7, "1358 K."),
    ("the melting point of aluminium", 660, "°C", .01, "660", 7, "933 K. Low, so it creeps at modest temperatures."), ("the melting point of lead", 327, "°C", .01, "327", 12, "One end of the lead–tin diagram."),
    ("the melting point of tin", 232, "°C", .01, "232", 12, "The other end of the lead–tin diagram."), ("the melting point of tungsten", 3422, "°C", .015, "3422", 7, "The highest of any metal."),
    ("the melting point of nickel", 1455, "°C", .01, "1455", 12, "The top end of the copper–nickel diagram."), ("the melting point of titanium", 1668, "°C", .01, "1668", 18, "1941 K."),
    ("the melting point of magnesium", 650, "°C", .015, "650", 18, "Close to aluminium's."), ("the melting point of silicon", 1414, "°C", .01, "1414", 26, "Crystals are pulled from the melt just above this."),
    ("the temperature where iron changes from BCC to FCC on heating", 912, "°C", .01, "912", 12, "Ferrite becomes austenite."), ("the temperature where iron changes from FCC back to BCC on heating", 1394, "°C", .01, "1394", 12, "Austenite becomes δ-ferrite."),
    ("the eutectoid temperature of steel", 727, "°C", .01, "727", 12, "Austenite becomes pearlite below it."), ("the eutectic temperature of iron–carbon", 1147, "°C", .01, "1147", 12, "Cast irons finish freezing here."),
    ("the eutectic temperature of lead–tin", 183, "°C", .015, "183", 12, "Why it was used as solder."), ("the temperature where titanium changes from HCP to BCC", 882, "°C", .01, "882", 18, "The β transus of pure titanium."),
    ("the Curie temperature of iron", 770, "°C", .01, "770", 26, "Above it iron is no longer ferromagnetic."),
    ("the eutectoid carbon content of steel", 0.76, "wt% C", .06, "0.76", 12, "Some books give 0.77 or 0.8."), ("the most carbon that austenite can hold", 2.14, "wt% C", .03, "2.14", 12, "At 1147 °C. The dividing line between steels and cast irons."),
    ("the most carbon that ferrite can hold", 0.022, "wt% C", .1, "0.022", 12, "At 727 °C."), ("the carbon content of cementite", 6.70, "wt% C", .01, "6.70", 12, "Fe₃C."),
    ("the eutectic carbon content of iron–carbon", 4.30, "wt% C", .01, "4.30", 12, "At 1147 °C."), ("the tin content of the lead–tin eutectic", 61.9, "wt% Sn", .01, "61.9", 12, "At 183 °C."),
    ("the packing factor of FCC", 0.7405, "", .015, "0.74", 7, "The same as HCP: both are close packed."), ("the packing factor of BCC", 0.6802, "", .015, "0.68", 7, "$\\sqrt3\\pi/8$."),
    ("the packing factor of simple cubic", 0.5236, "", .015, "0.52", 7, "$\\pi/6$."), ("the packing factor of the diamond cubic structure", 0.3401, "", .02, "0.34", 7, "$\\sqrt3\\pi/16$: very open."),
    ("the lattice parameter of copper", 0.3615, "nm", .015, "0.361", 7, "FCC."), ("the lattice parameter of aluminium", 0.4049, "nm", .015, "0.405", 7, "FCC."), ("the lattice parameter of ferrite (α-iron)", 0.2866, "nm", .015, "0.287", 7, "BCC."),
    ("the lattice parameter of nickel", 0.3524, "nm", .015, "0.352", 7, "FCC."), ("the lattice parameter of silicon", 0.5431, "nm", .015, "0.543", 7, "Diamond cubic, 8 atoms per cell."),
    ("the band gap of silicon at room temperature", 1.12, "eV", .03, "1.12", 26, "Absorbs light up to about 1100 nm."), ("the band gap of germanium at room temperature", 0.66, "eV", .04, "0.66", 26, "Smaller than silicon's, so more carriers."),
    ("the band gap of gallium arsenide at room temperature", 1.42, "eV", .03, "1.42", 26, "A direct gap."), ("the band gap of gallium nitride at room temperature", 3.4, "eV", .03, "3.4", 26, "Wide and direct: blue and white LEDs."),
    ("the typical glass transition temperature of PMMA", 105, "°C", .1, "about 105", 13, "Glassy at room temperature."), ("the typical glass transition temperature of polystyrene", 100, "°C", .1, "about 100", 13, "Glassy and brittle at room temperature."),
    ("the typical glass transition temperature of polycarbonate", 150, "°C", .1, "about 150", 13, "Glassy but tough."), ("Poisson's ratio for a material that keeps constant volume, such as rubber", 0.5, "", .02, "0.5", 2, "Most metals are near 0.3."),
]
D_PICK = {"Mild steel": 1, "Aluminium 1100": 1, "Copper (annealed)": 1, "Titanium Ti–6Al–4V": 18, "Tungsten": 1, "Lead": 1, "Alumina": 14, "HDPE": 5, "Soda–lime glass": 14, "CFRP (along fibres)": 25, "Magnesium AZ91": 18}
E_PICK = {"Mild steel": 2, "Aluminium 1100": 2, "Copper (annealed)": 2, "Titanium Ti–6Al–4V": 18, "Tungsten": 2, "Alumina": 14, "Silicon carbide": 14, "Soda–lime glass": 14, "PMMA": 13, "CFRP (along fibres)": 25, "Concrete": 6, "Magnesium AZ91": 18}


def constants():
    out = []
    for q, v, u, tol, shown, c, note in CONSTANTS:
        s = shown or num(v)
        out.append({"c": c, "q": f"What is {q}?", "ans": v, "tol": tol, "unit": u, "ans_text": f"{s} {u}".strip(), "work": [note]})
    M = {m["n"]: m for m in matdata.JSON}
    for n, c in D_PICK.items():
        v = M[n]["rho"]
        out.append({"c": c, "q": f"Roughly what is the density of **{n}**?", "ans": v, "tol": .06, "unit": "g cm⁻³", "ans_text": f"about {v:g} g cm⁻³", "work": [f"That is about {num(v * 1000)} kg m⁻³. 1 g cm⁻³ is the same as 1 Mg m⁻³."]})
    for n, c in E_PICK.items():
        v = M[n]["E"]
        out.append({"c": c, "q": f"Roughly what is the Young modulus of **{n}**?", "ans": v, "tol": .12, "unit": "GPa", "ans_text": f"about {v:g} GPa", "work": ["A typical value: books differ by a few per cent."]})
    return out


# (key, question, unit, chapter, note)
PROPS = [("E", "Which is **stiffer** (higher Young modulus)?", "GPa", 2, "Stiffness comes from the bonds, so heat treatment hardly changes it."), ("rho", "Which is **denser**?", "g cm⁻³", 1, "Density depends on atomic mass and packing."),
         ("s", "Which is **stronger**?", "MPa", 3, "Typical strength: yield for metals, breaking strength for brittle materials."), ("K", "Which is **tougher** (higher fracture toughness)?", "MPa m^½", 19, "Metals blunt cracks by yielding; glasses and ceramics cannot."),
         ("a", "Which **expands more** when heated?", "× 10⁻⁶ K⁻¹", 4, "Weak bonds give large expansion."), ("T", "Which can be used at the **higher temperature**?", "°C", 6, "Approximate maximum service temperature."),
         ("Er", "Which has the higher **specific stiffness** $E/\\rho$?", "MJ kg⁻¹", 6, "This decides a light, stiff tie."), ("sr", "Which has the higher **specific strength** $\\sigma/\\rho$?", "kJ kg⁻¹", 6, "This decides a light, strong tie.")]


def higher(R):
    M = [dict(m, Er=m["E"] / m["rho"], sr=m["s"] / m["rho"]) for m in matdata.JSON]
    out = []
    for k, q, u, c, note in PROPS:
        seen, tries = set(), 0
        while len(seen) < 30 and tries < 3000:
            tries += 1
            x, y = R.sample(M, 2)
            if x[k] < y[k]:
                x, y = y, x
            # far enough apart that the answer does not hang on which book you use, close enough to need thought
            r = x[k] / y[k]
            if r < 1.4 or r > 60 or (x["n"], y["n"]) in seen:
                continue
            seen.add((x["n"], y["n"]))
            f = lambda v: f"{float(f'{v:.3g}'):g}"
            out.append({"c": c, "q": q, "opts": [x["n"], y["n"]], "ans": 0, "ex": f"{x['n']}: about {f(x[k])} {u}. {y['n']}: about {f(y[k])} {u}. {note}"})
    return out


# (from, to, factor or function, values, chapter, method)
CONV = [
    ("MPa", "Pa", 1e6, [35, 60, 215, 250, 500, 750, 1030], 2, "Mega means $10^6$."), ("GPa", "MPa", 1e3, [0.2, 2.4, 16, 70, 114, 210, 380], 2, "$1$ GPa $= 1000$ MPa."), ("N mm⁻²", "MPa", 1, [12, 48, 155, 275, 420], 2, "$1$ N mm⁻² $= 10^6$ N m⁻² $= 1$ MPa: the same number."),
    ("g cm⁻³", "kg m⁻³", 1e3, [0.92, 1.6, 2.7, 4.43, 7.85, 8.96, 19.3], 1, "$1$ g cm⁻³ $= 10^{-3}$ kg $\\div 10^{-6}$ m³ $= 1000$ kg m⁻³."), ("kg m⁻³", "g cm⁻³", 1e-3, [950, 1190, 2500, 6050, 8190, 11300], 1, "Divide by 1000."),
    ("mm²", "m²", 1e-6, [0.5, 2.4, 12, 78.5, 150], 2, "$1$ mm $= 10^{-3}$ m, so $1$ mm² $= 10^{-6}$ m²."), ("mm³", "m³", 1e-9, [25, 400, 1500, 8200], 1, "Cube the length factor: $(10^{-3})^3 = 10^{-9}$."), ("cm³", "m³", 1e-6, [3.5, 40, 250, 900], 1, "Cube the length factor: $(10^{-2})^3 = 10^{-6}$."),
    ("°C", "K", lambda x: x + 273.15, [-40, 25, 183, 450, 727, 1100], 10, "Add 273. Rates and diffusion need kelvin."), ("K", "°C", lambda x: x - 273.15, [77, 350, 600, 933, 1358], 10, "Subtract 273."),
    ("nm", "m", 1e-9, [0.154, 0.287, 0.405, 25, 150], 7, "Nano means $10^{-9}$."), ("μm", "m", 1e-6, [0.8, 5, 25, 60, 180], 11, "Micro means $10^{-6}$. Hall–Petch needs grain size in metres."), ("Å", "nm", 0.1, [1.54, 2.87, 3.61, 4.05, 5.43], 8, "$1$ Å $= 10^{-10}$ m $= 0.1$ nm."),
    ("eV", "J", 1.602e-19, [0.66, 0.9, 1.12, 1.42, 3.4], 26, "Multiply by $e = 1.602\\times10^{-19}$."), ("eV per atom", "kJ mol⁻¹", 96.485, [0.75, 0.98, 1.3, 2.5], 9, "Multiply by $e N_A = 96.5$ kJ mol⁻¹ per eV."), ("kJ mol⁻¹", "eV per atom", 1 / 96.485, [80, 148, 240, 284], 9, "Divide by 96.5."),
    ("cm² s⁻¹", "m² s⁻¹", 1e-4, [0.23, 2.5e-7, 6e-9, 3.1e-11], 10, "$(10^{-2})^2 = 10^{-4}$."), ("h", "s", 3600, [0.5, 2, 8, 10, 24], 10, "60 × 60 = 3600."), ("% strain", "strain (a decimal)", .01, [0.12, 0.2, 2.5, 18, 45], 2, "Divide by 100 before you use it in $\\sigma = E\\varepsilon$."),
    ("microstrain", "strain (a decimal)", 1e-6, [150, 480, 1200, 2500], 2, "Micro means $10^{-6}$."), ("MPa m^½", "Pa m^½", 1e6, [0.7, 4, 25, 60, 140], 19, "Only the MPa changes."), ("MPa mm^½", "MPa m^½", 10 ** -1.5, [100, 950, 1500, 2200], 19, "$1$ mm^½ $= (10^{-3})^{1/2}$ m^½ $= 0.0316$ m^½."),
    ("kJ m⁻²", "J m⁻²", 1e3, [0.2, 1.5, 12, 90], 19, "Kilo means $10^3$."), ("mJ m⁻²", "J m⁻²", 1e-3, [20, 180, 450, 850], 16, "Milli means $10^{-3}$."), ("MJ m⁻³", "J m⁻³", 1e6, [0.15, 2.2, 45, 110], 3, "Mega means $10^6$. This is energy absorbed per unit volume."),
    ("μA cm⁻²", "A m⁻²", 1e-2, [1.5, 12, 80, 250], 21, "$10^{-6}\\div10^{-4} = 10^{-2}$."), ("mA cm⁻²", "A m⁻²", 10, [0.15, 2, 35], 21, "$10^{-3}\\div10^{-4} = 10$."), ("cm⁻³", "m⁻³", 1e6, [1e10, 5e15, 2.5e16, 1e18], 26, "There are $10^6$ cm³ in 1 m³."),
    ("cm⁻²", "m⁻²", 1e4, [1e6, 3e8, 5e10], 9, "There are $10^4$ cm² in 1 m². Dislocation densities use both."), ("% per hour", "s⁻¹", .01 / 3600, [0.001, 0.02, 0.5, 2], 20, "Divide by 100, then by 3600."), ("kN", "N", 1e3, [0.6, 4.5, 22, 160], 1, "Kilo means $10^3$."),
    ("kg mol⁻¹", "g mol⁻¹", 1e3, [28, 65, 104, 250], 13, "Polymer molar masses are often quoted in kg mol⁻¹."), ("mPa s", "Pa s", 1e-3, [0.9, 18, 350], 24, "Milli means $10^{-3}$."), ("m s⁻¹", "mm per year", 1e3 * 365.25 * 86400, [3e-12, 1.5e-11, 4e-11], 21, "Multiply by the seconds in a year, $3.16\\times10^7$, then by 1000."),
]


def conversions():
    out = []
    for a, b, f, vals, c, how in CONV:
        for v in vals:
            r = f(v) if callable(f) else v * f
            t = num(r, 4)
            out.append({"c": c, "tag": f"{a} → {b}", "q": f"Convert {num(v, 4)} {a} to **{b}**.", "ans": r, "tol": .012 if b not in ("K", "°C") else .004, "unit": b, "ans_text": f"{t} {b}", "work": [how, f"{num(v, 4)} {a} = {t} {b}"]})
    return out


# (chapter, equation, variable, right, [three wrong])
REARRANGE = [
    (1, r"\rho = \frac{m}{V}", "V", r"V = \frac{m}{\rho}", [r"V = m\rho", r"V = \frac{\rho}{m}", r"V = \frac{1}{m\rho}"]),
    (1, r"\frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2}", "k", r"k = \frac{k_1k_2}{k_1 + k_2}", [r"k = k_1 + k_2", r"k = \frac{k_1 + k_2}{k_1k_2}", r"k = \frac{k_1k_2}{k_1 - k_2}"]),
    (1, r"U = \frac{F^2}{2k}", "F", r"F = \sqrt{2kU}", [r"F = 2kU", r"F = \sqrt{\frac{2U}{k}}", r"F = \sqrt{\frac{kU}{2}}"]),
    (2, r"E = \frac{FL}{Ax}", "x", r"x = \frac{FL}{AE}", [r"x = \frac{AE}{FL}", r"x = \frac{FA}{LE}", r"x = \frac{FLE}{A}"]),
    (2, r"E = \frac{FL}{Ax}", "A", r"A = \frac{FL}{Ex}", [r"A = \frac{Ex}{FL}", r"A = \frac{FLx}{E}", r"A = \frac{Fx}{EL}"]),
    (2, r"\sigma = \frac{4F}{\pi d^2}", "d", r"d = \sqrt{\frac{4F}{\pi\sigma}}", [r"d = \frac{4F}{\pi\sigma}", r"d = \sqrt{\frac{\pi\sigma}{4F}}", r"d = \sqrt{\frac{F}{4\pi\sigma}}"]),
    (2, r"u = \frac{\sigma^2}{2E}", r"\sigma", r"\sigma = \sqrt{2Eu}", [r"\sigma = 2Eu", r"\sigma = \sqrt{\frac{2u}{E}}", r"\sigma = \sqrt{\frac{Eu}{2}}"]),
    (2, r"G = \frac{E}{2(1 + \nu)}", r"\nu", r"\nu = \frac{E}{2G} - 1", [r"\nu = \frac{E}{2G} + 1", r"\nu = \frac{2G}{E} - 1", r"\nu = \frac{E - G}{2}"]),
    (3, r"s = K\varepsilon^n", r"\varepsilon", r"\varepsilon = \left(\frac{s}{K}\right)^{1/n}", [r"\varepsilon = \left(\frac{s}{K}\right)^{n}", r"\varepsilon = \left(\frac{K}{s}\right)^{1/n}", r"\varepsilon = \frac{s}{nK}"]),
    (3, r"s = K\varepsilon^n", "n", r"n = \frac{\ln(s/K)}{\ln\varepsilon}", [r"n = \frac{\ln\varepsilon}{\ln(s/K)}", r"n = \ln\left(\frac{s}{K\varepsilon}\right)", r"n = \frac{\ln s}{\ln(K\varepsilon)}"]),
    (5, r"\rho_c = V\rho_f + (1 - V)\rho_m", "V", r"V = \frac{\rho_c - \rho_m}{\rho_f - \rho_m}", [r"V = \frac{\rho_c - \rho_f}{\rho_f - \rho_m}", r"V = \frac{\rho_c}{\rho_f + \rho_m}", r"V = \frac{\rho_f - \rho_m}{\rho_c - \rho_m}"]),
    (7, r"a = \frac{4r}{\sqrt{3}}", "r", r"r = \frac{\sqrt{3}a}{4}", [r"r = \frac{4a}{\sqrt{3}}", r"r = \frac{a}{4\sqrt{3}}", r"r = \frac{3a}{4}"]),
    (7, r"\rho = \frac{nM}{a^3N}", "a", r"a = \left(\frac{nM}{\rho N}\right)^{1/3}", [r"a = \frac{nM}{\rho N}", r"a = \left(\frac{\rho N}{nM}\right)^{1/3}", r"a = \left(\frac{nMN}{\rho}\right)^{1/3}"]),
    (8, r"\lambda = 2d\sin\theta", r"\theta", r"\theta = \sin^{-1}\left(\frac{\lambda}{2d}\right)", [r"\theta = \sin^{-1}\left(\frac{2d}{\lambda}\right)", r"\theta = \frac{\lambda}{2d}", r"\theta = \sin^{-1}\left(\frac{2\lambda}{d}\right)"]),
    (8, r"t = \frac{K\lambda}{\beta\cos\theta}", r"\beta", r"\beta = \frac{K\lambda}{t\cos\theta}", [r"\beta = \frac{t\cos\theta}{K\lambda}", r"\beta = \frac{K\lambda\cos\theta}{t}", r"\beta = \frac{Kt}{\lambda\cos\theta}"]),
    (9, r"f = \exp\left(-\frac{Q}{kT}\right)", "T", r"T = -\frac{Q}{k\ln f}", [r"T = \frac{Q}{k\ln f}", r"T = -\frac{k\ln f}{Q}", r"T = -\frac{Q\ln f}{k}"]),
    (10, r"D = D_0\exp\left(-\frac{Q}{RT}\right)", "Q", r"Q = RT\ln\left(\frac{D_0}{D}\right)", [r"Q = RT\ln\left(\frac{D}{D_0}\right)", r"Q = \frac{1}{RT}\ln\left(\frac{D_0}{D}\right)", r"Q = \frac{\ln(D_0/D)}{R}"]),
    (10, r"D = D_0\exp\left(-\frac{Q}{RT}\right)", "T", r"T = \frac{Q}{R\ln(D_0/D)}", [r"T = \frac{Q}{R\ln(D/D_0)}", r"T = \frac{R\ln(D_0/D)}{Q}", r"T = \frac{Q\ln(D_0/D)}{R}"]),
    (10, r"x = \sqrt{Dt}", "t", r"t = \frac{x^2}{D}", [r"t = \frac{x}{D}", r"t = \frac{D}{x^2}", r"t = x^2D"]),
    (11, r"\sigma_y = \sigma_0 + \frac{k}{\sqrt{d}}", "d", r"d = \left(\frac{k}{\sigma_y - \sigma_0}\right)^2", [r"d = \left(\frac{\sigma_y - \sigma_0}{k}\right)^2", r"d = \sqrt{\frac{k}{\sigma_y - \sigma_0}}", r"d = \left(\frac{k}{\sigma_y + \sigma_0}\right)^2"]),
    (11, r"\tau = \alpha Gb\sqrt{\rho}", r"\rho", r"\rho = \left(\frac{\tau}{\alpha Gb}\right)^2", [r"\rho = \frac{\tau}{\alpha Gb}", r"\rho = \left(\frac{\alpha Gb}{\tau}\right)^2", r"\rho = \sqrt{\frac{\tau}{\alpha Gb}}"]),
    (11, r"\tau = \frac{Gb}{L}", "L", r"L = \frac{Gb}{\tau}", [r"L = \frac{\tau}{Gb}", r"L = \frac{G\tau}{b}", r"L = Gb\tau"]),
    (12, r"W = \frac{C_0 - C_L}{C_S - C_L}", "C_0", r"C_0 = C_L + W(C_S - C_L)", [r"C_0 = C_S + W(C_S - C_L)", r"C_0 = W(C_S - C_L)", r"C_0 = C_L - W(C_S - C_L)"]),
    (13, r"G = \frac{\rho RT}{M}", "M", r"M = \frac{\rho RT}{G}", [r"M = \frac{G}{\rho RT}", r"M = \frac{G\rho}{RT}", r"M = \rho RTG"]),
    (14, r"\sigma = \frac{3FL}{2bd^2}", "F", r"F = \frac{2\sigma bd^2}{3L}", [r"F = \frac{3\sigma L}{2bd^2}", r"F = \frac{2\sigma bd}{3L}", r"F = \frac{2\sigma L}{3bd^2}"]),
    (14, r"\sigma = \frac{3FL}{2bd^2}", "d", r"d = \sqrt{\frac{3FL}{2b\sigma}}", [r"d = \frac{3FL}{2b\sigma}", r"d = \sqrt{\frac{2b\sigma}{3FL}}", r"d = \sqrt{\frac{3F\sigma}{2bL}}"]),
    (15, r"g = H - TS", "T", r"T = \frac{H - g}{S}", [r"T = \frac{g - H}{S}", r"T = \frac{H + g}{S}", r"T = \frac{S}{H - g}"]),
    (16, r"r = \frac{2\gamma T_m}{LU}", "U", r"U = \frac{2\gamma T_m}{Lr}", [r"U = \frac{Lr}{2\gamma T_m}", r"U = \frac{2\gamma r}{LT_m}", r"U = \frac{2\gamma T_mr}{L}"]),
    (16, r"y = 1 - \exp(-kt^n)", "t", r"t = \left(-\frac{\ln(1 - y)}{k}\right)^{1/n}", [r"t = \left(-\frac{\ln(1 - y)}{k}\right)^{n}", r"t = \left(-\frac{\ln y}{k}\right)^{1/n}", r"t = \left(-k\ln(1 - y)\right)^{1/n}"]),
    (19, r"K = Y\sigma\sqrt{\pi a}", "a", r"a = \frac{1}{\pi}\left(\frac{K}{Y\sigma}\right)^2", [r"a = \pi\left(\frac{K}{Y\sigma}\right)^2", r"a = \frac{1}{\pi}\left(\frac{Y\sigma}{K}\right)^2", r"a = \frac{1}{\pi}\sqrt{\frac{K}{Y\sigma}}"]),
    (19, r"K = Y\sigma\sqrt{\pi a}", r"\sigma", r"\sigma = \frac{K}{Y\sqrt{\pi a}}", [r"\sigma = \frac{KY}{\sqrt{\pi a}}", r"\sigma = \frac{K\sqrt{\pi a}}{Y}", r"\sigma = \frac{K}{Y\pi a}"]),
    (19, r"\sigma = \sqrt{\frac{2E\gamma}{\pi a}}", r"\gamma", r"\gamma = \frac{\pi a\sigma^2}{2E}", [r"\gamma = \frac{2E\sigma^2}{\pi a}", r"\gamma = \frac{\pi a\sigma}{2E}", r"\gamma = \frac{\sigma^2}{2\pi aE}"]),
    (20, r"\sigma_a = \sigma_f\left(1 - \frac{\sigma_m}{\sigma_U}\right)", r"\sigma_m", r"\sigma_m = \sigma_U\left(1 - \frac{\sigma_a}{\sigma_f}\right)", [r"\sigma_m = \sigma_f\left(1 - \frac{\sigma_a}{\sigma_U}\right)", r"\sigma_m = \sigma_U\left(1 - \frac{\sigma_f}{\sigma_a}\right)", r"\sigma_m = \sigma_U\left(1 + \frac{\sigma_a}{\sigma_f}\right)"]),
    (20, r"P = T(C + \log_{10}t)", "T", r"T = \frac{P}{C + \log_{10}t}", [r"T = \frac{P}{C} + \log_{10}t", r"T = P(C + \log_{10}t)", r"T = \frac{P - C}{\log_{10}t}"]),
    (21, r"m = \frac{ItM}{nF}", "I", r"I = \frac{mnF}{tM}", [r"I = \frac{mM}{tnF}", r"I = \frac{tM}{mnF}", r"I = \frac{mnFt}{M}"]),
    (21, r"x^2 = kt", "x", r"x = \sqrt{kt}", [r"x = kt", r"x = \frac{k}{\sqrt{t}}", r"x = \frac{kt}{2}"]),
    (23, r"r = \frac{1}{2\pi}\left(\frac{K}{\sigma}\right)^2", "K", r"K = \sigma\sqrt{2\pi r}", [r"K = \frac{\sigma}{\sqrt{2\pi r}}", r"K = \sigma\sqrt{\frac{r}{2\pi}}", r"K = 2\pi r\sigma"]),
    (24, r"s = s_0\exp\left(-\frac{t}{\tau}\right)", "t", r"t = \tau\ln\left(\frac{s_0}{s}\right)", [r"t = \tau\ln\left(\frac{s}{s_0}\right)", r"t = \frac{1}{\tau}\ln\left(\frac{s_0}{s}\right)", r"t = \tau\left(s_0 - s\right)"]),
    (25, r"\frac{1}{E} = \frac{V}{E_f} + \frac{1 - V}{E_m}", "E", r"E = \frac{E_fE_m}{VE_m + (1 - V)E_f}", [r"E = VE_f + (1 - V)E_m", r"E = \frac{E_fE_m}{VE_f + (1 - V)E_m}", r"E = \frac{VE_m + (1 - V)E_f}{E_fE_m}"]),
    (25, r"L = \frac{\sigma d}{2\tau}", r"\tau", r"\tau = \frac{\sigma d}{2L}", [r"\tau = \frac{2L}{\sigma d}", r"\tau = \frac{2\sigma d}{L}", r"\tau = \frac{\sigma L}{2d}"]),
    (26, r"\sigma = nq\mu", r"\mu", r"\mu = \frac{\sigma}{nq}", [r"\mu = \sigma nq", r"\mu = \frac{nq}{\sigma}", r"\mu = \frac{\sigma q}{n}"]),
    (26, r"Z = \frac{S^2\sigma T}{\kappa}", "S", r"S = \sqrt{\frac{Z\kappa}{\sigma T}}", [r"S = \frac{Z\kappa}{\sigma T}", r"S = \sqrt{\frac{\sigma T}{Z\kappa}}", r"S = \sqrt{\frac{Z\sigma T}{\kappa}}"]),
    (27, r"H = \frac{1.854F}{d^2}", "d", r"d = \sqrt{\frac{1.854F}{H}}", [r"d = \frac{1.854F}{H}", r"d = \sqrt{\frac{H}{1.854F}}", r"d = \sqrt{1.854FH}"]),
]


# plain letters above keep the equations checkable by tools/rearrcheck.py; the page shows the usual symbols
SHOW = {(3, "s"): r"\sigma_t", (16, "U"): r"\Delta T", (15, "g"): r"\Delta G", (15, "H"): r"\Delta H", (15, "S"): r"\Delta S", (24, "s"): r"\sigma", (25, "L"): "l_c", (20, "t"): "t_r"}


def _show(c, tex):
    def f(m):
        r = SHOW.get((c, m.group(0)))
        return m.group(0) if r is None else r + (" " if r[0] == "\\" else "")
    return re.sub(r"\\[a-zA-Z]+|_\{[^}]*\}|_.|[A-Za-z]", f, tex)


def rearrange():
    rows = [(c, _show(c, e), _show(c, v).strip(), _show(c, a), [_show(c, x) for x in w]) for c, e, v, a, w in REARRANGE]
    return [{"c": c, "q": f"Rearrange $${e}$$ to make ${v}$ the subject.", "opts": [f"$${a}$$"] + [f"$${x}$$" for x in w], "ans": 0, "ex": f"$${a}$$"} for c, e, v, a, w in rows]


# (quantity, depends on, exponent, chapter)
SCALING = [
    ("the mass of a cube", "its side length", 3, 1), ("the extension of a spring", "its stiffness (same load)", -1, 1), ("the elastic energy in a spring", "its extension", 2, 1), ("the elastic energy in a spring", "its stiffness (same load)", -1, 1),
    ("the stress in a wire", "its diameter (same load)", -2, 2), ("the extension of a wire", "its length (same load)", 1, 2), ("the extension of a wire", "its diameter (same load)", -2, 2), ("the elastic energy per unit volume", "the stress", 2, 2),
    ("the elastic energy per unit volume", "the Young modulus (same stress)", -1, 2), ("the thermal expansion of a rod", "its length", 1, 4), ("the force between two ions", "their separation", -2, 4), ("the force between two ions", "the charge on each of them", 2, 4),
    ("the mass of a light, stiff beam", "the Young modulus of the material (same density)", -0.5, 6), ("the density of a crystal", "its lattice parameter (same atoms)", -3, 7), ("the planar spacing $d_{hkl}$", "the lattice parameter", 1, 8), ("the broadening of a diffraction peak", "the crystallite size", -1, 8),
    ("the distance atoms diffuse", "the time", 0.5, 10), ("the time needed for diffusion", "the depth wanted", 2, 10), ("the distance atoms diffuse", "the diffusion coefficient", 0.5, 10), ("the steady-state diffusion flux", "the thickness of the wall", -1, 10),
    ("the grain-size part of the yield stress (Hall–Petch)", "the grain size", -0.5, 11), ("the hardening from dislocations", "the dislocation density", 0.5, 11), ("the Orowan stress", "the particle spacing", -1, 11),
    ("the modulus of a rubber", "the molar mass between cross-links", -1, 13), ("the stress in a bend test", "the thickness of the bar (same load)", -2, 14), ("the stress in a bend test", "the width of the bar (same load)", -1, 14),
    ("the critical radius of a nucleus", "the undercooling", -1, 16), ("the nucleation barrier", "the undercooling", -2, 16), ("the nucleation barrier", "the interfacial energy", 3, 16), ("the radius of a well-coarsened precipitate", "the time", 1 / 3, 16),
    ("the Griffith fracture stress", "the crack length", -0.5, 19), ("the stress intensity factor", "the crack length (same stress)", 0.5, 19), ("the critical crack length", "the applied stress", -2, 19), ("the critical crack length", "the fracture toughness", 2, 19),
    ("the fatigue crack growth rate when $m = 3$", "the stress range", 3, 20), ("the fatigue crack growth rate when $m = 4$", "the range of $K$", 4, 20), ("the creep rate when $n = 5$", "the stress", 5, 20), ("the creep rate in Coble creep", "the grain size", -3, 20), ("the creep rate in Nabarro–Herring creep", "the grain size", -2, 20),
    ("the mass of metal lost to corrosion", "the corrosion current", 1, 21), ("the thickness of a parabolic oxide layer", "the time", 0.5, 21), ("the time for an oxide layer to grow", "its thickness (parabolic growth)", 2, 21),
    ("the energy of a dislocation line", "the size of the Burgers vector", 2, 22), ("the crack-tip stress", "the distance from the tip", -0.5, 23), ("the plastic zone size", "the yield stress", -2, 23), ("the plastic zone size", "$K$", 2, 23), ("the thickness needed for a valid toughness test", "the yield stress (same toughness)", -2, 23), ("the crack-tip opening", "$K$", 2, 23),
    ("the relaxation time of a Maxwell model", "the viscosity", 1, 24), ("the relaxation time of a Maxwell model", "the modulus", -1, 24), ("the critical fibre length", "the fibre diameter", 1, 25), ("the critical fibre length", "the interface shear strength", -1, 25),
    ("the electrical conductivity", "the carrier mobility", 1, 26), ("the wavelength emitted by an LED", "the band gap", -1, 26), ("the thermoelectric figure of merit", "the Seebeck coefficient", 2, 26), ("the wavelength of electrons in a microscope (ignoring relativity)", "the voltage", -0.5, 27), ("the Vickers hardness", "the diagonal of the dent (same load)", -2, 27),
]


def _f(x):
    for s, v in (("½", 1 / 2), ("⅓", 1 / 3), ("¼", 1 / 4), ("⅛", 1 / 8), ("1/9", 1 / 9), ("1/16", 1 / 16), ("1/27", 1 / 27), ("1/64", 1 / 64), ("1/32", 1 / 32), ("1/81", 1 / 81), ("1/256", 1 / 256)):
        if abs(x - v) < 1e-9:
            return s
    return f"{float(f'{x:.3g}'):g}"


def scaling():
    out = []
    for qty, dep, ex, ch in SCALING:
        for k in (2, 3, 4, 0.5):
            f = k ** ex
            cand = []
            for e2 in (-ex, ex * 2, ex / 2, 1, ex + 1, 2, -1):
                w = k ** e2
                if abs(w - 1) > 1e-9 and all(_f(w) != _f(z) for z in cand + [f]):
                    cand.append(w)
            wrong = cand[:3]
            p = {0.5: "1/2", -0.5: "-1/2", 1 / 3: "1/3"}.get(ex, f"{ex:g}")
            law = "It is proportional to" if ex == 1 else "It is inversely proportional to" if ex == -1 else "It varies as the power " + f"${p}$ of"
            out.append({"c": ch, "q": f"If {dep} is multiplied by **{_f(k)}** and nothing else changes, what happens to {qty}?", "opts": [f"× {_f(f)}"] + [f"× {_f(w)}" for w in wrong], "ans": 0,
                        "ex": f"{law} {dep}, so the factor is ${('0.5' if k == .5 else k)}^{{{p}}}$ = {_f(f)}."})
    return out
