---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 25
page: "source"
tags: ["oc/ch25", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> **Source** [[25 Simple Notes|Simple]] [[25 Trainers|Trainers]] [[25 Derivations|Derivations]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Source Notes|◀ 24]] [[26 Source Notes|26 ▶]]

# 25 · Composite theory

> [!lede]
> The full notes for chapter 25, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 25 · Source Notes
> Written for this site from a typical third-year materials course, checked against the MIT 3.11 modules on composites and laminates, with worked examples and exam links.
>
> **Read alongside:** Roylance, *Introduction to Composites* and *Laminated Composite Plates* (MIT 3.11)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 25})
```

## Contents
[[#25.1 Stiffness bounds|25.1]] · [[#25.2 Load sharing|25.2]] · [[#25.3 Axial strength|25.3]] · [[#25.4 Short fibres|25.4]] · [[#25.5 Off-axis loading and laminates|25.5]] · [[#25.6 Toughness|25.6]] · [[#25.7 Failure in service|25.7]]

## 25.1 Stiffness bounds

> [!sec]- Read 25.1
> Along the fibres, fibre and matrix have **equal strain** (the **Voigt** model): $E_1 = V_fE_f + (1-V_f)E_m$. Across the fibres they carry roughly **equal stress** (the **Reuss** model): $\frac1{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m}$. These are upper and lower bounds. Real transverse stiffness is a little above Reuss; the empirical **Halpin–Tsai** equations fit it better.
>
> > [!example] Glass–epoxy with 60% fibre
> > $E_f = 72$, $E_m = 3.5$ GPa. $E_1 = 0.6\times72 + 0.4\times3.5 = 44.6$ GPa. $\frac1{E_2} = \frac{0.6}{72} + \frac{0.4}{3.5}$, so $E_2 = 8.2$ GPa.


## 25.2 Load sharing

> [!sec]- Read 25.2
> The fibres carry a fraction $\frac{V_fE_f}{E_1}$ of an axial load. In the example that is 97%.


## 25.3 Axial strength

> [!sec]- Read 25.3
> If the fibres fail first, $\sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m'$, where $\sigma_m'$ is the matrix stress at the fibre failure strain. With too few fibres the matrix alone is stronger, so there is a **minimum** and a **critical** volume fraction below which fibres do not help.


## 25.4 Short fibres

> [!sec]- Read 25.4
> Load enters a fibre through shear at its surface. The **critical length** is $l_c = \frac{\sigma_fd}{2\tau}$, with $\tau$ the interface (or matrix) shear strength. Fibres shorter than $l_c$ pull out before they break. For aligned fibres longer than $l_c$ the average fibre stress at failure is $\sigma_f\left(1 - \frac{l_c}{2l}\right)$. Random fibres in a plane give roughly 3/8 of the aligned efficiency.


## 25.5 Off-axis loading and laminates

> [!sec]- Read 25.5
> Stiffness and strength fall quickly with angle. A single ply has three failure modes: fibre fracture, shear along the fibres, and transverse cracking. The **maximum stress** criterion takes whichever gives the lowest stress: $\frac{\sigma_{1u}}{\cos^2\theta}$, $\frac{\tau_{12u}}{\sin\theta\cos\theta}$ or $\frac{\sigma_{2u}}{\sin^2\theta}$. Real parts stack plies at several angles, e.g. [0/±45/90]ₛ. A **symmetric** stack avoids warping on cooling.


## 25.6 Toughness

> [!sec]- Read 25.6
> Both glass and epoxy are brittle, but the composite is tough because cracks are deflected along interfaces and fibres **pull out**. The pull-out energy is greatest when fibres are about $l_c$ long. So the interface should be strong enough to pass load but weak enough to deflect cracks.


## 25.7 Failure in service

> [!sec]- Read 25.7
> Watch for **delamination** between plies, often from impact that leaves no visible mark, fibre **microbuckling** in compression (compressive strength is usually lower than tensile), and water uptake that lowers the matrix $T_g$.

## Key Terms

[[25 Definitions#Voigt model|voigt model]], [[25 Definitions#Reuss model|reuss model]], [[25 Definitions#Volume fraction|volume fraction]], [[25 Definitions#Critical fibre length|critical fibre length]], [[25 Definitions#Laminate|laminate]], [[25 Definitions#Symmetric laminate|symmetric laminate]], [[25 Definitions#Pull-out|pull-out]], [[25 Definitions#Delamination|delamination]], [[25 Definitions#Prepreg|prepreg]]

## Summary

Simple models of load sharing between fibre and matrix predict a composite's stiffness, strength and how to make it tough.

---
Worked problems are in [[25 Practice Questions]] and the chapter paper is [[25 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 25})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
