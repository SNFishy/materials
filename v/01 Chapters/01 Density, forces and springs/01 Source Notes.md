---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "source"
tags: ["oc/ch01", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> **Source** [[01 Simple Notes|Simple]] [[01 Trainers|Trainers]] [[01 Derivations|Derivations]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Source Notes|2 ▶]]

# 1 · Density, forces and springs

> [!lede]
> The full notes for chapter 1, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 1 · Source Notes
> Written for this site from the A-level Physics topics shared by the main UK exam boards, with worked examples and exam links.
>
> **Read alongside:** DOE Material Science handbook, Module 2 (stress and strain); OpenStax *College Physics 2e* §5.3 Elasticity

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 1})
```

## Contents
[[#1.1 Density|1.1]] · [[#1.2 Density of mixtures and alloys|1.2]] · [[#1.3 Hooke's law|1.3]] · [[#1.4 Springs in series and parallel|1.4]] · [[#1.5 Elastic strain energy|1.5]]

## 1.1 Density

> [!sec]- Read 1.1
> **Density** is mass per unit volume, $\rho = \frac{m}{V}$, measured in kg m⁻³. It is a property of the material, not of the object: a steel pin and a steel girder have the same density. To convert, 1 g cm⁻³ = 1000 kg m⁻³. Typical values are 1000 for water, 2700 for aluminium, 7850 for steel and 11 300 for lead.
>
> > [!example] Mass of an aluminium sheet
> > A sheet 2.0 m × 1.0 m × 3.0 mm has $V = 6.0\times10^{-3}$ m³, so $m = 2700 \times 6.0\times10^{-3} = 16$ kg.


## 1.2 Density of mixtures and alloys

> [!sec]- Read 1.2
> For an **alloy** made by mixing, add the masses and add the volumes: $\rho = \frac{m_1 + m_2}{V_1 + V_2}$. If the **volume fractions** are $f_1$ and $f_2$, this becomes $\rho = f_1\rho_1 + f_2\rho_2$. This assumes the volumes simply add, which is a good approximation but not exact, because atoms pack differently in the alloy.


## 1.3 Hooke's law

> [!sec]- Read 1.3
> For small loads the extension of a spring or wire is proportional to the force: $F = k\,\Delta L$. The constant $k$ is the **stiffness** (spring constant) in N m⁻¹. The law holds up to the **limit of proportionality**. The **elastic limit** is slightly further on: beyond it the object does not return to its original length when the load is removed.


## 1.4 Springs in series and parallel

> [!sec]- Read 1.4
> In **parallel** each spring takes a share of the load and all stretch equally, so $k = k_1 + k_2$. In **series** each spring carries the full load and the extensions add, so $\frac1k = \frac1{k_1} + \frac1{k_2}$. Two identical springs are twice as stiff side by side and half as stiff end to end. The same idea returns in chapter 25, where fibres and matrix act in parallel or in series.


## 1.5 Elastic strain energy

> [!sec]- Read 1.5
> The work done stretching an object is the area under its force–extension graph. If Hooke's law holds this is a triangle: $E = \frac12 F\Delta L = \frac12 k(\Delta L)^2$. The energy is stored as **elastic strain energy** and is recovered on unloading. If the object has deformed **plastically**, some of the work has gone into moving atoms past each other and is lost as heat.
>
> > [!example] Energy in a spring
> > A spring with $k = 40$ N m⁻¹ is stretched by 0.15 m. $E = \frac12 \times 40 \times 0.15^2 = 0.45$ J.

## Key Terms

[[01 Definitions#Density|density]], [[01 Definitions#Hooke's law|hooke's law]], [[01 Definitions#Stiffness|stiffness]], [[01 Definitions#Limit of proportionality|limit of proportionality]], [[01 Definitions#Elastic limit|elastic limit]], [[01 Definitions#Elastic strain energy|elastic strain energy]], [[01 Definitions#Alloy|alloy]]

## Summary

Density is mass per unit volume, and below its limit of proportionality a spring stretches in proportion to the force on it.

---
Worked problems are in [[01 Practice Questions]] and the chapter paper is [[01 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
