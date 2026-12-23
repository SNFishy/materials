---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "derivations"
tags: ["oc/ch19", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Trainers|Trainers]] **Derivations** [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Derivations|◀ 18]] [[20 Derivations|20 ▶]]

# 19 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 19, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Griffith's fracture stress

> [!given] Start
> A crack of length $2a$ in a plate of unit thickness under stress $\sigma$.

1. Elastic energy released: $U_e = -\frac{\pi\sigma^2a^2}{E}$.
2. Surface energy needed: $U_s = 4a\gamma_s$ (two surfaces, each $2a$ long).
3. The crack is just unstable when $\frac{d}{da}(U_e + U_s) = 0$.
4. So $\frac{2\pi\sigma^2a}{E} = 4\gamma_s$.

> [!result] Result
> $\sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$

## Leak-before-break condition

> [!given] Start
> Hoop stress $\sigma = \frac{pr}{t}$ in a thin vessel of wall thickness $t$.

1. Fast fracture occurs at $a_c = \frac1\pi\left(\frac{K_{Ic}}{\sigma}\right)^2$, taking $Y \approx 1$.
2. A crack leaks when $a = t$.
3. Leak before break needs $a_c > t$.
4. Substitute $a_c$.

> [!result] Result
> $\left(\frac{K_{Ic}}{\sigma}\right)^2 > \pi t$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
