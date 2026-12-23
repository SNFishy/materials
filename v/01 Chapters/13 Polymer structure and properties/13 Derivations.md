---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 13
page: "derivations"
tags: ["oc/ch13", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] [[13 Trainers|Trainers]] **Derivations** [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Derivations|◀ 12]] [[14 Derivations|14 ▶]]

# 13 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 13, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Crystallinity from density

> [!given] Start
> A sample of mass $m_s$ and volume $V_s$ has crystalline mass $m_c$.

1. Volumes add: $V_s = V_c + V_a$.
2. Masses: $\rho_sV_s = \rho_cV_c + \rho_a(V_s - V_c)$.
3. Solve for the volume fraction: $\frac{V_c}{V_s} = \frac{\rho_s - \rho_a}{\rho_c - \rho_a}$.
4. Convert to mass: $\frac{m_c}{m_s} = \frac{\rho_cV_c}{\rho_sV_s}$.

> [!result] Result
> $\%c = \frac{\rho_c(\rho_s-\rho_a)}{\rho_s(\rho_c-\rho_a)}\times100$

## Size of a random coil

> [!given] Start
> A chain of $n$ freely jointed links $\mathbf l_i$, each of length $l$.

1. The end-to-end vector is $\mathbf r = \sum\mathbf l_i$.
2. So $\langle r^2\rangle = \sum\langle l_i^2\rangle + \sum_{i\ne j}\langle\mathbf l_i\cdot\mathbf l_j\rangle$.
3. The directions are independent, so the cross terms average to zero.
4. That leaves $\langle r^2\rangle = nl^2$.

> [!result] Result
> $r_{rms} = l\sqrt n$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
