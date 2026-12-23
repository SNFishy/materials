---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 26
page: "eqns"
tags: ["oc/ch26", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Trainers|Trainers]] [[26 Derivations|Derivations]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] **Eqns** [[25 Equations|◀ 25]] [[27 Equations|27 ▶]]

# 26 · Equations

> [!hero] Chapter 26: Electronic, magnetic and functional materials

> [!lede]
> Chapter 26: Electronic, magnetic and functional materials

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Electrical conductivity
$$ \sigma = ne\mu $$
where $\sigma$ = conductivity, $n$ = carriers per unit volume, $e$ = elementary charge, $\mu$ = mobility.
Use it for one type of carrier; add the terms for electrons and holes.

### Intrinsic carrier concentration
$$ n_i = \sqrt{N_cN_v}\exp\left(-\frac{E_g}{2kT}\right) $$
where $n_i$ = intrinsic carrier concentration, $E_g$ = band gap, $N_c$ = effective density of states in the conduction band.
Use it for a pure semiconductor.

### Law of mass action
$$ np = n_i^2 $$
where $n$ = electron concentration, $p$ = hole concentration.
Use it at equilibrium, doped or not.

### Photon wavelength from the band gap
$$ \lambda = \frac{hc}{E_g} $$
where $\lambda$ = wavelength of light, $h$ = Planck constant, $c$ = speed of light.
Use it as $\lambda$ (nm) $= 1240/E_g$ (eV).

### Thermoelectric figure of merit
$$ ZT = \frac{S^2\sigma T}{\kappa} $$
where $S$ = Seebeck coefficient, $\kappa$ = thermal conductivity, $T$ = absolute temperature.
Use it to compare thermoelectric materials.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
