---
cssclasses: ["oc-wide", "oc-site", "oc-datasheet"]
tags: ["oc/datasheet"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] **[[Look Up|Look Up]]** [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Look Up", "Look Up"], [null, "Materials Data"]]})
```

> [!subnav]
> [[Look Up|Overview]] [[Formula Book|Formula Book]] **Materials Data** [[Spec Checklist|Spec]] [[All Equations|Formulae]] [[All Definitions|Definitions]] [[Free Books|Free Books]]

# Materials Data

> [!lede]
> Typical room-temperature properties of 47 materials. Compare them on the [[Materials Chart]].

> [!about]- How this page works
> Rounded, typical values for learning, not for design. Strength means yield stress for metals, tensile strength for polymers and composites, and bending or tensile strength for ceramics and wood.

## Metals
| Material | Density (Mg m⁻³) | $E$ (GPa) | Strength (MPa) | $K_{Ic}$ (MPa m^½) | Max use (°C) | $\alpha$ (10⁻⁶ K⁻¹) | $E/\rho$ | $\sigma/\rho$ |
|---|---|---|---|---|---|---|---|---|
| Mild steel | 7.85 | 210 | 250 | 140 | 400 | 12 | 27 | 31.8 |
| Stainless steel 304 | 8 | 193 | 215 | 200 | 800 | 17 | 24 | 26.9 |
| Quenched and tempered steel | 7.85 | 207 | 1000 | 80 | 400 | 12 | 26 | 127 |
| Grey cast iron | 7.2 | 110 | 200 | 12 | 400 | 11 | 15 | 27.8 |
| Aluminium 1100 | 2.71 | 69 | 35 | 35 | 150 | 23.6 | 25 | 12.9 |
| Aluminium 6061-T6 | 2.7 | 69 | 275 | 29 | 150 | 23.6 | 26 | 102 |
| Aluminium 7075-T6 | 2.8 | 71 | 500 | 25 | 120 | 23.4 | 25 | 179 |
| Copper (annealed) | 8.96 | 120 | 60 | 100 | 250 | 17 | 13 | 6.7 |
| Brass 70/30 | 8.53 | 110 | 110 | 90 | 200 | 20 | 13 | 12.9 |
| Titanium Ti–6Al–4V | 4.43 | 114 | 900 | 60 | 400 | 8.6 | 26 | 203 |
| Magnesium AZ91 | 1.81 | 45 | 150 | 14 | 120 | 26 | 25 | 82.9 |
| Nickel superalloy 718 | 8.19 | 200 | 1030 | 100 | 700 | 13 | 24 | 126 |
| Tungsten | 19.3 | 400 | 750 | 10 | 1500 | 4.5 | 21 | 38.9 |
| Lead | 11.3 | 16 | 8 | 12 | 80 | 29 | 1.4 | 0.708 |

## Ceramics and glasses
| Material | Density (Mg m⁻³) | $E$ (GPa) | Strength (MPa) | $K_{Ic}$ (MPa m^½) | Max use (°C) | $\alpha$ (10⁻⁶ K⁻¹) | $E/\rho$ | $\sigma/\rho$ |
|---|---|---|---|---|---|---|---|---|
| Alumina | 3.95 | 380 | 350 | 4 | 1600 | 8 | 96 | 88.6 |
| Silicon carbide | 3.2 | 410 | 400 | 4 | 1500 | 4.3 | 1.3e+02 | 125 |
| Silicon nitride | 3.2 | 310 | 700 | 6 | 1200 | 3.2 | 97 | 219 |
| Zirconia (toughened) | 6.05 | 205 | 900 | 9 | 800 | 10.5 | 34 | 149 |
| Soda–lime glass | 2.5 | 70 | 50 | 0.7 | 400 | 9 | 28 | 20 |
| Silica glass | 2.2 | 73 | 60 | 0.7 | 1000 | 0.55 | 33 | 27.3 |
| Silicon | 2.33 | 160 | 150 | 0.9 | 600 | 2.6 | 69 | 64.4 |
| Concrete | 2.4 | 30 | 3 | 0.4 | 300 | 11 | 12 | 1.25 |
| Brick | 1.9 | 15 | 5 | 0.4 | 1000 | 6 | 7.9 | 2.63 |
| Diamond | 3.52 | 1050 | 1200 | 5 | 700 | 1.1 | 3e+02 | 341 |

## Polymers
| Material | Density (Mg m⁻³) | $E$ (GPa) | Strength (MPa) | $K_{Ic}$ (MPa m^½) | Max use (°C) | $\alpha$ (10⁻⁶ K⁻¹) | $E/\rho$ | $\sigma/\rho$ |
|---|---|---|---|---|---|---|---|---|
| LDPE | 0.92 | 0.2 | 10 | 1.6 | 80 | 180 | 0.22 | 10.9 |
| HDPE | 0.95 | 1 | 27 | 1.8 | 100 | 130 | 1.1 | 28.4 |
| Polypropylene | 0.9 | 1.4 | 32 | 3.5 | 100 | 110 | 1.6 | 35.6 |
| PVC (rigid) | 1.4 | 3 | 50 | 2.5 | 60 | 70 | 2.1 | 35.7 |
| Polystyrene | 1.05 | 3 | 45 | 0.9 | 75 | 75 | 2.9 | 42.9 |
| PMMA | 1.19 | 3 | 70 | 1.1 | 80 | 70 | 2.5 | 58.8 |
| Polycarbonate | 1.2 | 2.4 | 62 | 2.9 | 120 | 68 | 2 | 51.7 |
| Nylon 6,6 | 1.14 | 2.8 | 75 | 3 | 110 | 80 | 2.5 | 65.8 |
| PET | 1.38 | 2.9 | 60 | 4.5 | 80 | 65 | 2.1 | 43.5 |
| PEEK | 1.31 | 3.7 | 95 | 3.5 | 250 | 47 | 2.8 | 72.5 |
| Epoxy | 1.2 | 3.2 | 60 | 0.7 | 130 | 58 | 2.7 | 50 |

## Elastomers
| Material | Density (Mg m⁻³) | $E$ (GPa) | Strength (MPa) | $K_{Ic}$ (MPa m^½) | Max use (°C) | $\alpha$ (10⁻⁶ K⁻¹) | $E/\rho$ | $\sigma/\rho$ |
|---|---|---|---|---|---|---|---|---|
| Natural rubber | 0.93 | 0.0015 | 22 | 0.2 | 70 | 200 | 0.0016 | 23.7 |
| Silicone rubber | 1.15 | 0.005 | 7 | 0.3 | 230 | 270 | 0.0043 | 6.09 |
| Polyurethane rubber | 1.15 | 0.02 | 35 | 0.4 | 80 | 160 | 0.017 | 30.4 |

## Composites
| Material | Density (Mg m⁻³) | $E$ (GPa) | Strength (MPa) | $K_{Ic}$ (MPa m^½) | Max use (°C) | $\alpha$ (10⁻⁶ K⁻¹) | $E/\rho$ | $\sigma/\rho$ |
|---|---|---|---|---|---|---|---|---|
| CFRP (along fibres) | 1.6 | 135 | 1500 | 30 | 150 | 0.5 | 84 | 938 |
| CFRP (quasi-isotropic) | 1.6 | 55 | 550 | 25 | 150 | 3 | 34 | 344 |
| GFRP (along fibres) | 2 | 40 | 1000 | 25 | 140 | 7 | 20 | 500 |
| GFRP (chopped mat) | 1.5 | 8 | 100 | 10 | 120 | 28 | 5.3 | 66.7 |

## Natural materials
| Material | Density (Mg m⁻³) | $E$ (GPa) | Strength (MPa) | $K_{Ic}$ (MPa m^½) | Max use (°C) | $\alpha$ (10⁻⁶ K⁻¹) | $E/\rho$ | $\sigma/\rho$ |
|---|---|---|---|---|---|---|---|---|
| Oak (along grain) | 0.7 | 12 | 60 | 6 | 120 | 5 | 17 | 85.7 |
| Pine (along grain) | 0.5 | 10 | 40 | 4 | 120 | 5 | 20 | 80 |
| Balsa (along grain) | 0.15 | 3.5 | 12 | 0.9 | 120 | 5 | 23 | 80 |
| Cortical bone | 1.9 | 18 | 120 | 4 | 50 | 27 | 9.5 | 63.2 |
| Cork | 0.17 | 0.03 | 0.6 | 0.08 | 120 | 180 | 0.18 | 3.53 |

> [!pagefoot]
> [[Look Up|← Back to Look Up]] [[00 Home|⌂ Home]]
