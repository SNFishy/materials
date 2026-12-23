---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 8
page: "derivations"
tags: ["oc/ch08", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Trainers|Trainers]] **Derivations** [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Derivations|◀ 7]] [[09 Derivations|9 ▶]]

# 8 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 8, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Bragg's law

> [!given] Start
> Two rays reflect from neighbouring planes a distance $d$ apart at angle $\theta$.

1. The lower ray travels an extra distance on the way in: $d\sin\theta$.
2. It travels the same extra distance on the way out.
3. The total path difference is $2d\sin\theta$.
4. Constructive interference needs a whole number of wavelengths.

> [!result] Result
> $n\lambda = 2d\sin\theta$

## Peak ratios for a cubic crystal

> [!given] Start
> $\lambda = 2d\sin\theta$ and $d = a/\sqrt{h^2+k^2+l^2}$.

1. Substitute for $d$: $\sin\theta = \frac{\lambda\sqrt{h^2+k^2+l^2}}{2a}$.
2. Square both sides.
3. $\frac{\lambda^2}{4a^2}$ is the same for every peak.
4. So the ratios of $\sin^2\theta$ equal the ratios of $h^2+k^2+l^2$.

> [!result] Result
> $\sin^2\theta = \frac{\lambda^2}{4a^2}(h^2+k^2+l^2)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
