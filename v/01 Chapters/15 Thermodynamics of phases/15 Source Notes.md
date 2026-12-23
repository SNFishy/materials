---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "source"
tags: ["oc/ch15", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> **Source** [[15 Simple Notes|Simple]] [[15 Trainers|Trainers]] [[15 Derivations|Derivations]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Source Notes|◀ 14]] [[16 Source Notes|16 ▶]]

# 15 · Thermodynamics of phases

> [!lede]
> The full notes for chapter 15, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 15 · Source Notes
> Written for this site from a typical second-year materials course, with worked examples and exam links.
>
> **Read alongside:** Averill & Eldredge, chapter 18 (free energy); MIT 3.091 for the background chemistry

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 15})
```

## Contents
[[#15.1 Gibbs free energy|15.1]] · [[#15.2 Melting and driving force|15.2]] · [[#15.3 Mixing: the ideal solution|15.3]] · [[#15.4 The regular solution|15.4]] · [[#15.5 Common tangents|15.5]] · [[#15.6 Spinodal decomposition|15.6]]

## 15.1 Gibbs free energy

> [!sec]- Read 15.1
> At constant temperature and pressure a system moves towards the lowest **Gibbs free energy**, $G = H - TS$. A change can happen by itself if $\Delta G < 0$. At low temperature the enthalpy term wins and ordered, strongly bonded phases are stable. At high temperature the entropy term wins and disordered phases, such as liquids, are stable.


## 15.2 Melting and driving force

> [!sec]- Read 15.2
> At the melting point $G_{solid} = G_{liquid}$, so $\Delta S_f = \frac{L}{T_m}$. For a small **undercooling** $\Delta T = T_m - T$, the driving force for freezing is $\Delta G_v \approx -\frac{L\,\Delta T}{T_m}$. This result is used throughout chapter 16.
>
> > [!example] Driving force for freezing nickel
> > $L = 2.35\times10^9$ J m⁻³, $T_m = 1728$ K, $\Delta T = 100$ K. $\Delta G_v = -\frac{2.35\times10^9\times100}{1728} = -1.4\times10^8$ J m⁻³.


## 15.3 Mixing: the ideal solution

> [!sec]- Read 15.3
> Mixing raises the entropy. For mole fractions $x_A$ and $x_B$, $\Delta S_{mix} = -R(x_A\ln x_A + x_B\ln x_B)$, with a maximum of $R\ln2 = 5.76$ J mol⁻¹ K⁻¹ at 50:50. In an **ideal solution** $\Delta H_{mix} = 0$, so mixing always lowers $G$.


## 15.4 The regular solution

> [!sec]- Read 15.4
> Real atoms have preferences. In a **regular solution** $\Delta H_{mix} = \Omega x_Ax_B$. If $\Omega < 0$ unlike atoms attract and the alloy tends to order. If $\Omega > 0$ like atoms cluster, and below a critical temperature $T_c = \frac{\Omega}{2R}$ the alloy separates into two phases: a **miscibility gap**.


## 15.5 Common tangents

> [!sec]- Read 15.5
> Plot $G$ against composition for each phase. Where two curves share a **common tangent**, the tangent points are the compositions of the two phases in equilibrium. There, each component has the same **chemical potential** in both phases. Repeating this at each temperature draws the phase diagram. Three curves touching one tangent give a eutectic.


## 15.6 Spinodal decomposition

> [!sec]- Read 15.6
> Inside a miscibility gap, where $\frac{\partial^2G}{\partial x^2} < 0$, any small fluctuation lowers the free energy, so the alloy unmixes everywhere at once with no nucleation barrier. This is **spinodal decomposition**. Between the spinodal and the edge of the gap, nucleation is needed.

## Key Terms

[[15 Definitions#Gibbs free energy|gibbs free energy]], [[15 Definitions#Undercooling|undercooling]], [[15 Definitions#Latent heat|latent heat]], [[15 Definitions#Ideal solution|ideal solution]], [[15 Definitions#Regular solution|regular solution]], [[15 Definitions#Miscibility gap|miscibility gap]], [[15 Definitions#Common tangent|common tangent]], [[15 Definitions#Chemical potential|chemical potential]], [[15 Definitions#Spinodal decomposition|spinodal decomposition]]

## Summary

The stable state is the one with the lowest Gibbs free energy, and common tangents to free-energy curves generate phase diagrams.

---
Worked problems are in [[15 Practice Questions]] and the chapter paper is [[15 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
