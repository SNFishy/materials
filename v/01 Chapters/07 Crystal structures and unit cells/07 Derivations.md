---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 7
page: "derivations"
tags: ["oc/ch07", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Trainers|Trainers]] **Derivations** [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Derivations|◀ 6]] [[08 Derivations|8 ▶]]

# 7 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 7, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Packing factor of FCC

> [!given] Start
> 4 atoms per cell, touching along the face diagonal.

1. The face diagonal is $\sqrt2a = 4r$, so $a = 2\sqrt2r$.
2. The cell volume is $a^3 = 16\sqrt2\,r^3$.
3. The atoms fill $4\times\frac43\pi r^3 = \frac{16}{3}\pi r^3$.
4. Divide the filled volume by the cell volume.

> [!result] Result
> $APF = \frac{\pi}{3\sqrt2} = 0.74$

## Packing factor of BCC

> [!given] Start
> 2 atoms per cell, touching along the body diagonal.

1. The body diagonal is $\sqrt3a = 4r$, so $a = \frac{4r}{\sqrt3}$.
2. The cell volume is $a^3 = \frac{64r^3}{3\sqrt3}$.
3. The atoms fill $2\times\frac43\pi r^3 = \frac83\pi r^3$.
4. Divide the filled volume by the cell volume.

> [!result] Result
> $APF = \frac{\sqrt3\,\pi}{8} = 0.68$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
