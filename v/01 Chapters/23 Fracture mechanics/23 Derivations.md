---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "derivations"
tags: ["oc/ch23", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Trainers|Trainers]] **Derivations** [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Derivations|◀ 22]] [[24 Derivations|24 ▶]]

# 23 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 23, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Estimate of the plastic zone size

> [!given] Start
> Ahead of the crack $\sigma_{yy} = \frac{K}{\sqrt{2\pi r}}$.

1. The material yields where $\sigma_{yy} = \sigma_y$ in plane stress.
2. Set $r = r_p$: $\sigma_y = \frac{K}{\sqrt{2\pi r_p}}$.
3. Square and rearrange.

> [!result] Result
> $r_p = \frac1{2\pi}\left(\frac K{\sigma_y}\right)^2$

## Energy release rate from compliance

> [!given] Start
> A specimen of compliance $C$ and thickness $B$ is held at fixed displacement $u = CF$.

1. The stored energy is $U = \frac{u^2}{2C}$.
2. As the crack grows, $dU = -\frac{u^2}{2C^2}dC$.
3. Replace $u = CF$: $dU = -\frac{F^2}{2}dC$.
4. The new area is $B\,da$, and $G = -\frac{1}{B}\frac{dU}{da}$.

> [!result] Result
> $G = \frac{F^2}{2B}\frac{dC}{da}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
