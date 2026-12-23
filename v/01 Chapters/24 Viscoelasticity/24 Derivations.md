---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 24
page: "derivations"
tags: ["oc/ch24", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Trainers|Trainers]] **Derivations** [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Derivations|◀ 23]] [[25 Derivations|25 ▶]]

# 24 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 24, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Stress relaxation of a Maxwell element

> [!given] Start
> Spring and dashpot in series: strains add.

1. Differentiate: $\dot\varepsilon = \frac{\dot\sigma}{E} + \frac\sigma\eta$.
2. At constant strain $\dot\varepsilon = 0$, so $\frac{\dot\sigma}{E} = -\frac\sigma\eta$.
3. Separate: $\frac{d\sigma}{\sigma} = -\frac{E}{\eta}dt$.
4. Integrate from $\sigma_0$ at $t = 0$.

> [!result] Result
> $\sigma = \sigma_0e^{-t/\tau}$ with $\tau = \eta/E$

## Creep of a Kelvin–Voigt element

> [!given] Start
> Spring and dashpot in parallel: stresses add.

1. $\sigma_0 = E\varepsilon + \eta\dot\varepsilon$.
2. Rearrange: $\dot\varepsilon = \frac{\sigma_0 - E\varepsilon}{\eta}$.
3. Separate and integrate from $\varepsilon = 0$: $-\frac1E\ln\left(1 - \frac{E\varepsilon}{\sigma_0}\right) = \frac t\eta$.
4. Rearrange for $\varepsilon$.

> [!result] Result
> $\varepsilon = \frac{\sigma_0}{E}(1 - e^{-t/\tau})$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
