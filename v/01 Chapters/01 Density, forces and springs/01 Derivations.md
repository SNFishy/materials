---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "derivations"
tags: ["oc/ch01", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] [[01 Trainers|Trainers]] **Derivations** [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Derivations|2 ▶]]

# 1 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 1, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Energy stored in a stretched spring

> [!given] Start
> Hooke's law, $F = kx$.

1. The work done over a small extension $dx$ is $dE = F\,dx$.
2. Substitute Hooke's law: $dE = kx\,dx$.
3. Integrate from 0 to $\Delta L$: $E = \int_0^{\Delta L} kx\,dx$.
4. Evaluate: $E = \frac12 k(\Delta L)^2$, and with $F = k\Delta L$ this is $\frac12 F\Delta L$.

> [!result] Result
> $E = \frac12 k(\Delta L)^2$

## Stiffness of two springs in series

> [!given] Start
> The same force $F$ acts in both springs.

1. The extensions are $\Delta L_1 = F/k_1$ and $\Delta L_2 = F/k_2$.
2. The total extension is $\Delta L = \Delta L_1 + \Delta L_2$.
3. Write the total as $F/k = F/k_1 + F/k_2$.
4. Divide every term by $F$.

> [!result] Result
> $\frac1k = \frac1{k_1} + \frac1{k_2}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
