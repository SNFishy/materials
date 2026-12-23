---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "derivations"
tags: ["oc/ch22", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Trainers|Trainers]] **Derivations** [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Derivations|◀ 21]] [[23 Derivations|23 ▶]]

# 22 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 22, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Stress to operate a Frank–Read source

> [!given] Start
> A segment of length $L$ is pinned at both ends, with line tension $T \approx \frac12Gb^2$.

1. Under shear stress $\tau$ it bows to radius $R$; the force per length is $\tau b$.
2. Balance with line tension: $\tau b = \frac TR$, so $\tau = \frac{Gb}{2R}$.
3. The stress is greatest when $R$ is least: a semicircle with $R = L/2$.
4. Substitute $R = L/2$.

> [!result] Result
> $\tau \approx \frac{Gb}{L}$

## Von Mises yield in pure shear

> [!given] Start
> Pure shear $k$ has principal stresses $k$, 0 and $-k$.

1. Substitute into von Mises: $\sigma_{vM} = \sqrt{\frac12[k^2 + k^2 + 4k^2]}$.
2. Simplify: $\sigma_{vM} = \sqrt3\,k$.
3. Set equal to $\sigma_y$.

> [!result] Result
> $k = \frac{\sigma_y}{\sqrt3} = 0.577\sigma_y$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
