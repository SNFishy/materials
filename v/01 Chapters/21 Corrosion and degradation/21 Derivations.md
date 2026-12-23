---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "derivations"
tags: ["oc/ch21", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Trainers|Trainers]] **Derivations** [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Derivations|◀ 20]] [[22 Derivations|22 ▶]]

# 21 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 21, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Parabolic growth of an oxide

> [!given] Start
> An oxide of thickness $x$ grows as ions diffuse through it.

1. The concentration difference $\Delta c$ across the film is fixed.
2. Fick's first law gives the flux $J = \frac{D\Delta c}{x}$.
3. The growth rate is proportional to the flux: $\frac{dx}{dt} = \frac kx$.
4. Separate and integrate from $x = 0$: $\frac{x^2}{2} = kt$.

> [!result] Result
> $x^2 = k_pt$ with $k_p = 2k$

## Penetration rate from current density

> [!given] Start
> $m = \frac{ItM}{nF}$.

1. Divide by the area: $\frac mA = \frac{itM}{nF}$.
2. The thickness lost is $\frac{m}{A\rho}$.
3. Divide by the time.

> [!result] Result
> $r = \frac{iM}{nF\rho}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
