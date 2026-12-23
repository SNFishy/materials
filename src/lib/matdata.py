"""Typical room-temperature properties used by the Materials Chart lab and the Materials Data page.
Rounded, typical values for learning, not design. E GPa, rho Mg/m3, sy MPa (yield; tensile strength for ceramics and polymers
without a clear yield), K fracture toughness MPa m^0.5, Tmax approx. maximum use temperature in C, a expansion 1e-6/K."""
M = [
    # name, class, rho, E, strength, K, Tmax, alpha
    ("Mild steel", "metal", 7.85, 210, 250, 140, 400, 12), ("Stainless steel 304", "metal", 8.0, 193, 215, 200, 800, 17), ("Quenched and tempered steel", "metal", 7.85, 207, 1000, 80, 400, 12),
    ("Grey cast iron", "metal", 7.2, 110, 200, 12, 400, 11), ("Aluminium 1100", "metal", 2.71, 69, 35, 35, 150, 23.6), ("Aluminium 6061-T6", "metal", 2.70, 69, 275, 29, 150, 23.6), ("Aluminium 7075-T6", "metal", 2.80, 71, 500, 25, 120, 23.4),
    ("Copper (annealed)", "metal", 8.96, 120, 60, 100, 250, 17), ("Brass 70/30", "metal", 8.53, 110, 110, 90, 200, 20), ("Titanium Ti–6Al–4V", "metal", 4.43, 114, 900, 60, 400, 8.6),
    ("Magnesium AZ91", "metal", 1.81, 45, 150, 14, 120, 26), ("Nickel superalloy 718", "metal", 8.19, 200, 1030, 100, 700, 13), ("Tungsten", "metal", 19.3, 400, 750, 10, 1500, 4.5), ("Lead", "metal", 11.3, 16, 8, 12, 80, 29),
    ("Alumina", "ceramic", 3.95, 380, 350, 4, 1600, 8), ("Silicon carbide", "ceramic", 3.2, 410, 400, 4, 1500, 4.3), ("Silicon nitride", "ceramic", 3.2, 310, 700, 6, 1200, 3.2), ("Zirconia (toughened)", "ceramic", 6.05, 205, 900, 9, 800, 10.5),
    ("Soda–lime glass", "ceramic", 2.5, 70, 50, 0.7, 400, 9), ("Silica glass", "ceramic", 2.2, 73, 60, 0.7, 1000, 0.55), ("Silicon", "ceramic", 2.33, 160, 150, 0.9, 600, 2.6), ("Concrete", "ceramic", 2.4, 30, 3, 0.4, 300, 11), ("Brick", "ceramic", 1.9, 15, 5, 0.4, 1000, 6), ("Diamond", "ceramic", 3.52, 1050, 1200, 5, 700, 1.1),
    ("LDPE", "polymer", 0.92, 0.2, 10, 1.6, 80, 180), ("HDPE", "polymer", 0.95, 1.0, 27, 1.8, 100, 130), ("Polypropylene", "polymer", 0.90, 1.4, 32, 3.5, 100, 110), ("PVC (rigid)", "polymer", 1.4, 3.0, 50, 2.5, 60, 70), ("Polystyrene", "polymer", 1.05, 3.0, 45, 0.9, 75, 75),
    ("PMMA", "polymer", 1.19, 3.0, 70, 1.1, 80, 70), ("Polycarbonate", "polymer", 1.2, 2.4, 62, 2.9, 120, 68), ("Nylon 6,6", "polymer", 1.14, 2.8, 75, 3.0, 110, 80), ("PET", "polymer", 1.38, 2.9, 60, 4.5, 80, 65), ("PEEK", "polymer", 1.31, 3.7, 95, 3.5, 250, 47), ("Epoxy", "polymer", 1.2, 3.2, 60, 0.7, 130, 58),
    ("Natural rubber", "elastomer", 0.93, 0.0015, 22, 0.2, 70, 200), ("Silicone rubber", "elastomer", 1.15, 0.005, 7, 0.3, 230, 270), ("Polyurethane rubber", "elastomer", 1.15, 0.02, 35, 0.4, 80, 160),
    ("CFRP (along fibres)", "composite", 1.6, 135, 1500, 30, 150, 0.5), ("CFRP (quasi-isotropic)", "composite", 1.6, 55, 550, 25, 150, 3), ("GFRP (along fibres)", "composite", 2.0, 40, 1000, 25, 140, 7), ("GFRP (chopped mat)", "composite", 1.5, 8, 100, 10, 120, 28),
    ("Oak (along grain)", "natural", 0.7, 12, 60, 6, 120, 5), ("Pine (along grain)", "natural", 0.5, 10, 40, 4, 120, 5), ("Balsa (along grain)", "natural", 0.15, 3.5, 12, 0.9, 120, 5), ("Cortical bone", "natural", 1.9, 18, 120, 4, 50, 27), ("Cork", "natural", 0.17, 0.03, 0.6, 0.08, 120, 180),
]
KEYS = ("n", "c", "rho", "E", "s", "K", "T", "a")
JSON = [dict(zip(KEYS, m)) for m in M]


def table():
    out = []
    for c, t in (("metal", "Metals"), ("ceramic", "Ceramics and glasses"), ("polymer", "Polymers"), ("elastomer", "Elastomers"), ("composite", "Composites"), ("natural", "Natural materials")):
        rows = [f"| {n} | {r:g} | {E:g} | {s:g} | {K:g} | {T} | {a:g} | {E / r:.2g} | {s / r:.3g} |" for n, k, r, E, s, K, T, a in M if k == c]
        out.append(f"## {t}\n| Material | Density (Mg m⁻³) | $E$ (GPa) | Strength (MPa) | $K_{{Ic}}$ (MPa m^½) | Max use (°C) | $\\alpha$ (10⁻⁶ K⁻¹) | $E/\\rho$ | $\\sigma/\\rho$ |\n|---|---|---|---|---|---|---|---|---|\n" + "\n".join(rows))
    return "\n\n".join(out)
