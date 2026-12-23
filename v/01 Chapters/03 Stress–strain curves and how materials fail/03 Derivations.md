---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "derivations"
tags: ["oc/ch03", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Trainers|Trainers]] **Derivations** [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Derivations|◀ 2]] [[04 Derivations|4 ▶]]

# 3 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 3, step by step. Practise putting the steps in order in [[Build the Derivation]].

## True stress from engineering stress

> [!given] Start
> Plastic deformation keeps the volume constant.

1. Constant volume: $A L = A_0 L_0$.
2. So $\frac{A_0}{A} = \frac{L}{L_0} = 1+\varepsilon$.
3. True stress is $\sigma_t = \frac FA = \frac{F}{A_0}\cdot\frac{A_0}{A}$.
4. Substitute the ratio of areas.

> [!result] Result
> $\sigma_t = \sigma(1+\varepsilon)$

## Necking condition (Considère)

> [!given] Start
> At maximum load $dF = 0$ with $F = \sigma_tA$.

1. Differentiate: $\sigma_t\,dA + A\,d\sigma_t = 0$.
2. Constant volume gives $-\frac{dA}{A} = d\varepsilon_t$.
3. So necking starts when $\frac{d\sigma_t}{d\varepsilon_t} = \sigma_t$.
4. For $\sigma_t = K\varepsilon_t^{\,n}$ the left side is $nK\varepsilon_t^{\,n-1}$.
5. Set this equal to $K\varepsilon_t^{\,n}$ and cancel.

> [!result] Result
> $\varepsilon_t = n$ at necking

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
