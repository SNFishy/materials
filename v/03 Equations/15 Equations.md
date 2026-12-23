---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 15
page: "eqns"
tags: ["oc/ch15", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Trainers|Trainers]] [[15 Derivations|Derivations]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] **Eqns** [[14 Equations|◀ 14]] [[16 Equations|16 ▶]]

# 15 · Equations

> [!hero] Chapter 15: Thermodynamics of phases

> [!lede]
> Chapter 15: Thermodynamics of phases

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Gibbs free energy
$$ \Delta G = \Delta H - T\Delta S $$
where $\Delta G$ = change in Gibbs free energy, $\Delta H$ = enthalpy change, $\Delta S$ = entropy change, $T$ = absolute temperature.
Use it to decide whether a change is favourable.

### Driving force at small undercooling
$$ \Delta G_v = -\frac{L\,\Delta T}{T_m} $$
where $\Delta G_v$ = free energy change per unit volume, $L$ = latent heat per unit volume, $\Delta T$ = undercooling, $T_m$ = melting temperature.
Use it when $\Delta T$ is small compared with $T_m$.

### Ideal entropy of mixing
$$ \Delta S_{mix} = -R(x_A\ln x_A + x_B\ln x_B) $$
where $\Delta S_{mix}$ = molar entropy of mixing, $x_A$ = mole fraction of A.
Use it for ideal and regular solutions.

### Regular solution
$$ \Delta G_{mix} = \Omega x_Ax_B + RT(x_A\ln x_A + x_B\ln x_B) $$
where $\Omega$ = interaction parameter, $R$ = gas constant.
Use it to predict clustering or ordering.

### Critical temperature of a miscibility gap
$$ T_c = \frac{\Omega}{2R} $$
where $T_c$ = temperature above which the solution is single phase.
Use it for a symmetrical regular solution with $\Omega > 0$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
