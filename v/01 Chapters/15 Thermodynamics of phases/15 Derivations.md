---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "derivations"
tags: ["oc/ch15", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Trainers|Trainers]] **Derivations** [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Derivations|◀ 14]] [[16 Derivations|16 ▶]]

# 15 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 15, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Driving force at small undercooling

> [!given] Start
> $\Delta G = \Delta H - T\Delta S$ for freezing.

1. At $T_m$, $\Delta G = 0$, so $\Delta S = \Delta H/T_m$.
2. Assume $\Delta H$ and $\Delta S$ do not vary much near $T_m$.
3. Then $\Delta G = \Delta H\left(1 - \frac T{T_m}\right) = \Delta H\frac{T_m - T}{T_m}$.
4. For freezing $\Delta H = -L$.

> [!result] Result
> $\Delta G_v = -\frac{L\Delta T}{T_m}$

## Critical temperature of a regular solution

> [!given] Start
> $\Delta G_{mix} = \Omega x(1-x) + RT[x\ln x + (1-x)\ln(1-x)]$.

1. First derivative: $\Omega(1-2x) + RT\ln\frac{x}{1-x}$.
2. Second derivative: $-2\Omega + \frac{RT}{x(1-x)}$.
3. The spinodal is where this is zero: $T = \frac{2\Omega x(1-x)}{R}$.
4. This is largest at $x = \frac12$.

> [!result] Result
> $T_c = \frac{\Omega}{2R}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
