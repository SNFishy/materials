---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "source"
tags: ["oc/ch14", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> **Source** [[14 Simple Notes|Simple]] [[14 Trainers|Trainers]] [[14 Derivations|Derivations]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Source Notes|◀ 13]] [[15 Source Notes|15 ▶]]

# 14 · Ceramics and glasses

> [!lede]
> The full notes for chapter 14, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 14 · Source Notes
> Written for this site from a typical first-year materials course, checked against Averill and Eldredge (section 12.9) and the MIT 3.11 module on statistics of fracture, with worked examples and exam links.
>
> **Read alongside:** Averill & Eldredge §12.9; Roylance, *Statistics of Fracture* (MIT 3.11)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 14})
```

## Contents
[[#14.1 Structure and bonding|14.1]] · [[#14.2 Glass|14.2]] · [[#14.3 Processing|14.3]] · [[#14.4 Strength|14.4]] · [[#14.5 Weibull statistics|14.5]] · [[#14.6 Making ceramics tougher|14.6]]

## 14.1 Structure and bonding

> [!sec]- Read 14.1
> Ceramics are bonded ionically, covalently or a mixture. Slip is difficult: ionic crystals resist bringing like charges together, and covalent bonds are directional. **Silicates** are built from SiO₄ tetrahedra joined at corners: isolated in olivine, in chains, sheets in clay and mica, or a full network in quartz.


## 14.2 Glass

> [!sec]- Read 14.2
> **Glass** forms when a liquid cools too fast to crystallise. Pure silica is a random network of tetrahedra. **Network modifiers** such as Na₂O and CaO break some links and lower the working temperature. Glass is worked by viscosity: the **working point** is $10^3$ Pa s, the **softening point** $4\times10^6$ Pa s and the **annealing point** $10^{12}$ Pa s. Above $T_g$ viscosity falls smoothly as temperature rises.


## 14.3 Processing

> [!sec]- Read 14.3
> Most ceramics melt too high to cast, so powder is shaped (pressing, slip casting) and fired. In **sintering**, atoms diffuse to the necks between particles, pores shrink and the part becomes dense. The driving force is the reduction of surface area. Fine powder sinters faster.


## 14.4 Strength

> [!sec]- Read 14.4
> Ceramics are usually tested in bending because they are hard to grip in tension. For a rectangular bar in three-point bending the **flexural strength** is $\sigma = \frac{3FL}{2bd^2}$. Pores reduce both strength and stiffness; for example $\sigma = \sigma_0e^{-nP}$ for a pore fraction $P$.


## 14.5 Weibull statistics

> [!sec]- Read 14.5
> Strength depends on the worst flaw, so samples vary. The **Weibull** probability of survival is $P_s = \exp\left[-\left(\frac{\sigma}{\sigma_0}\right)^m\right]$ for a fixed volume. The **Weibull modulus** $m$ measures reliability: about 5–20 for ceramics and up to about 100 for metals. A larger volume is weaker, because it is more likely to hold a bad flaw: $\frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m}$.
>
> > [!example] Survival at half the characteristic stress
> > With $m = 10$ and $\sigma = 0.5\sigma_0$, $P_s = \exp(-0.5^{10}) = 0.99902$. About 1 in 1000 fails.


## 14.6 Making ceramics tougher

> [!sec]- Read 14.6
> **Transformation toughening**: in partly stabilised zirconia, stress at a crack tip makes tetragonal grains change to monoclinic; they expand and squeeze the crack. Fibres and whiskers bridge cracks. Glass can be **tempered** (heat) or **ion-exchanged** (K⁺ replacing smaller Na⁺) to put its surface in compression.

## Key Terms

[[14 Definitions#Glass|glass]], [[14 Definitions#Network modifier|network modifier]], [[14 Definitions#Sintering|sintering]], [[14 Definitions#Flexural strength|flexural strength]], [[14 Definitions#Weibull modulus|weibull modulus]], [[14 Definitions#Characteristic strength|characteristic strength]], [[14 Definitions#Transformation toughening|transformation toughening]], [[14 Definitions#Refractory|refractory]]

## Summary

Ceramics are hard and heat-resistant but brittle, so their strength is controlled by the largest flaw and must be treated statistically.

---
Worked problems are in [[14 Practice Questions]] and the chapter paper is [[14 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
