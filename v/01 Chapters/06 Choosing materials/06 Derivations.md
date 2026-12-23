---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 6
page: "derivations"
tags: ["oc/ch06", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Trainers|Trainers]] **Derivations** [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Derivations|◀ 5]] [[07 Derivations|7 ▶]]

# 6 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 6, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Index for a light, stiff tie

> [!given] Start
> Stiffness of a tie, $k = \frac{EA}{L}$.

1. Rearrange for the free variable: $A = \frac{kL}{E}$.
2. Mass is $m = \rho AL$.
3. Substitute $A$: $m = kL^2\cdot\frac{\rho}{E}$.
4. $k$ and $L$ are fixed, so mass is least when $\rho/E$ is least.

> [!result] Result
> Maximise $M = E/\rho$

## Index for a light, stiff square beam

> [!given] Start
> Bending stiffness is proportional to $EI$, with $I = \frac{b^4}{12}$ and $A = b^2$.

1. So $I = A^2/12$ and stiffness $S \propto EA^2$.
2. Rearrange: $A \propto (S/E)^{1/2}$.
3. Mass is $m = \rho AL$.
4. Substitute: $m \propto \frac{\rho}{E^{1/2}}$ for fixed $S$ and $L$.

> [!result] Result
> Maximise $M = E^{1/2}/\rho$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
