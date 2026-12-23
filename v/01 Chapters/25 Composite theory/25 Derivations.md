---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 25
page: "derivations"
tags: ["oc/ch25", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Trainers|Trainers]] **Derivations** [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Derivations|◀ 24]] [[26 Derivations|26 ▶]]

# 25 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 25, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Axial modulus

> [!given] Start
> Fibres and matrix have the same strain $\varepsilon$.

1. Loads add: $\sigma_1A = \sigma_fA_f + \sigma_mA_m$.
2. Divide by $A$: $\sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m$.
3. Use $\sigma = E\varepsilon$ for each part.
4. Cancel the common strain.

> [!result] Result
> $E_1 = V_fE_f + (1-V_f)E_m$

## Transverse modulus

> [!given] Start
> Fibres and matrix carry the same stress $\sigma$.

1. Extensions add: $\varepsilon_2 = V_f\varepsilon_f + (1-V_f)\varepsilon_m$.
2. Use $\varepsilon = \sigma/E$ for each part.
3. Cancel the common stress.

> [!result] Result
> $\frac1{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m}$

## Critical fibre length

> [!given] Start
> A fibre of diameter $d$ is loaded by shear stress $\tau$ on its surface.

1. Over a length $l/2$ from one end, the shear force is $\tau\pi d\frac l2$.
2. This balances the tension at the middle: $\sigma\frac{\pi d^2}{4}$.
3. Set $\sigma = \sigma_f$ when $l = l_c$.
4. Rearrange for $l_c$.

> [!result] Result
> $l_c = \frac{\sigma_fd}{2\tau}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
