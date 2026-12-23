---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "derivations"
tags: ["oc/ch14", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Trainers|Trainers]] **Derivations** [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Derivations|◀ 13]] [[15 Derivations|15 ▶]]

# 14 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 14, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Weibull size effect

> [!given] Start
> Survival of volume $V$: $P_s = \exp\left[-\frac V{V_0}\left(\frac\sigma{\sigma_0}\right)^m\right]$.

1. Two parts have the same survival probability when their exponents are equal.
2. So $V_1\sigma_1^m = V_2\sigma_2^m$.
3. Rearrange: $\left(\frac{\sigma_1}{\sigma_2}\right)^m = \frac{V_2}{V_1}$.
4. Take the $m$th root.

> [!result] Result
> $\frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m}$

## Straight-line Weibull plot

> [!given] Start
> $P_s = \exp[-(\sigma/\sigma_0)^m]$.

1. Invert: $\frac1{P_s} = \exp[(\sigma/\sigma_0)^m]$.
2. Take logs once: $\ln\frac1{P_s} = \left(\frac\sigma{\sigma_0}\right)^m$.
3. Take logs again: $\ln\ln\frac1{P_s} = m\ln\sigma - m\ln\sigma_0$.
4. Plot $\ln\ln(1/P_s)$ against $\ln\sigma$.

> [!result] Result
> A straight line of gradient $m$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
