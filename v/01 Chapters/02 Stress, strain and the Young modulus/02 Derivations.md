---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "derivations"
tags: ["oc/ch02", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Trainers|Trainers]] **Derivations** [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Derivations|◀ 1]] [[03 Derivations|3 ▶]]

# 2 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 2, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Extension of a loaded wire

> [!given] Start
> $E = \sigma/\varepsilon$.

1. Write the stress as $\sigma = F/A$.
2. Write the strain as $\varepsilon = \Delta L/L$.
3. Substitute: $E = \frac{F/A}{\Delta L/L} = \frac{FL}{A\Delta L}$.
4. Rearrange to make $\Delta L$ the subject.

> [!result] Result
> $\Delta L = \frac{FL}{AE}$

## Elastic energy per unit volume

> [!given] Start
> Energy stored $W = \frac12F\Delta L$.

1. The volume of the wire is $V = AL$.
2. Divide: $\frac WV = \frac{F\Delta L}{2AL}$.
3. Group the terms: $\frac12\cdot\frac FA\cdot\frac{\Delta L}{L}$.
4. Recognise stress and strain, then use $\varepsilon = \sigma/E$.

> [!result] Result
> $u = \frac12\sigma\varepsilon = \frac{\sigma^2}{2E}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
