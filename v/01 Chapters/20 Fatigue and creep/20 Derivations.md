---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "derivations"
tags: ["oc/ch20", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Trainers|Trainers]] **Derivations** [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Derivations|◀ 19]] [[21 Derivations|21 ▶]]

# 20 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 20, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Cycles to failure from the Paris law

> [!given] Start
> $\frac{da}{dN} = C(Y\Delta\sigma\sqrt{\pi a})^m$ with constant $Y$ and $m \ne 2$.

1. Separate the variables: $dN = \frac{da}{C(Y\Delta\sigma\sqrt\pi)^ma^{m/2}}$.
2. Integrate from $a_0$ to $a_f$.
3. $\int a^{-m/2}da = \frac{a^{1-m/2}}{1-m/2}$.
4. Substitute the limits.

> [!result] Result
> $N_f = \frac{a_f^{1-m/2} - a_0^{1-m/2}}{C(Y\Delta\sigma\sqrt\pi)^m(1-m/2)}$

## Activation energy for creep

> [!given] Start
> $\dot\varepsilon = A\sigma^ne^{-Q/RT}$ measured at $T_1$ and $T_2$ for one stress.

1. Divide the rates: $\frac{\dot\varepsilon_2}{\dot\varepsilon_1} = \exp\left[\frac QR\left(\frac1{T_1}-\frac1{T_2}\right)\right]$.
2. Take logarithms.
3. Rearrange for $Q$.

> [!result] Result
> $Q = \frac{R\ln(\dot\varepsilon_2/\dot\varepsilon_1)}{1/T_1 - 1/T_2}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
