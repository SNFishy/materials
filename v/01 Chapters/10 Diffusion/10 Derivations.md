---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 10
page: "derivations"
tags: ["oc/ch10", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Trainers|Trainers]] **Derivations** [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Derivations|◀ 9]] [[11 Derivations|11 ▶]]

# 10 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 10, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Fick's second law

> [!given] Start
> Consider a thin slice between $x$ and $x + dx$.

1. The rate of build-up in the slice is flux in minus flux out: $J(x) - J(x+dx) = -\frac{\partial J}{\partial x}dx$.
2. This equals the rate of change of amount per unit area: $\frac{\partial c}{\partial t}dx$.
3. So $\frac{\partial c}{\partial t} = -\frac{\partial J}{\partial x}$.
4. Substitute Fick's first law with constant $D$.

> [!result] Result
> $\frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2}$

## Activation energy from two measurements

> [!given] Start
> $D_1 = D_0e^{-Q/RT_1}$ and $D_2 = D_0e^{-Q/RT_2}$.

1. Divide: $\frac{D_2}{D_1} = \exp\left[-\frac QR\left(\frac1{T_2} - \frac1{T_1}\right)\right]$.
2. Take logarithms: $\ln\frac{D_2}{D_1} = \frac QR\left(\frac1{T_1} - \frac1{T_2}\right)$.
3. Rearrange for $Q$.

> [!result] Result
> $Q = \frac{R\ln(D_2/D_1)}{1/T_1 - 1/T_2}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
