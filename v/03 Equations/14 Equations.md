---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 14
page: "eqns"
tags: ["oc/ch14", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Trainers|Trainers]] [[14 Derivations|Derivations]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] **Eqns** [[13 Equations|◀ 13]] [[15 Equations|15 ▶]]

# 14 · Equations

> [!hero] Chapter 14: Ceramics and glasses

> [!lede]
> Chapter 14: Ceramics and glasses

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Flexural strength, three-point bend
$$ \sigma = \frac{3FL}{2bd^2} $$
where $\sigma$ = flexural strength, $F$ = load at fracture, $L$ = distance between supports, $b$ = width of the bar, $d$ = depth of the bar.
Use it for a rectangular bar loaded at the centre.

### Weibull survival probability
$$ P_s = \exp\left[-\left(\frac{\sigma}{\sigma_0}\right)^m\right] $$
where $P_s$ = probability of survival, $\sigma$ = applied stress, $\sigma_0$ = characteristic strength, $m$ = Weibull modulus.
Use it for samples of the same volume as the test pieces.

### Weibull size effect
$$ \frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m} $$
where $\sigma_1$ = strength of a part of volume $V_1$, $\sigma_2$ = strength of a part of volume $V_2$.
Use it to scale from a small test bar to a large part at the same survival probability.

### Strength and porosity
$$ \sigma = \sigma_0e^{-nP} $$
where $P$ = volume fraction of pores, $n$ = an experimental constant of about 4 to 7.
Use it as an empirical guide.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
