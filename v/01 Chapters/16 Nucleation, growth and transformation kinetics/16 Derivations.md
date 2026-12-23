---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 16
page: "derivations"
tags: ["oc/ch16", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Trainers|Trainers]] **Derivations** [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Derivations|◀ 15]] [[17 Derivations|17 ▶]]

# 16 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 16, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Critical radius and barrier

> [!given] Start
> $\Delta G(r) = \frac43\pi r^3\Delta G_v + 4\pi r^2\gamma$.

1. Differentiate: $\frac{d\Delta G}{dr} = 4\pi r^2\Delta G_v + 8\pi r\gamma$.
2. Set to zero at the maximum: $r\Delta G_v + 2\gamma = 0$.
3. So $r^* = -\frac{2\gamma}{\Delta G_v}$.
4. Substitute back into $\Delta G(r)$.

> [!result] Result
> $\Delta G^* = \frac{16\pi\gamma^3}{3\Delta G_v^2}$

## Finding the Avrami exponent from data

> [!given] Start
> $y = 1 - \exp(-kt^n)$.

1. Rearrange: $1 - y = \exp(-kt^n)$.
2. Take logs: $-\ln(1-y) = kt^n$.
3. Take logs again: $\ln[-\ln(1-y)] = \ln k + n\ln t$.
4. Plot the left side against $\ln t$.

> [!result] Result
> The gradient is $n$ and the intercept is $\ln k$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
