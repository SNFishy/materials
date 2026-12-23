---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 20
page: "eqns"
tags: ["oc/ch20", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Trainers|Trainers]] [[20 Derivations|Derivations]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] **Eqns** [[19 Equations|◀ 19]] [[21 Equations|21 ▶]]

# 20 · Equations

> [!hero] Chapter 20: Fatigue and creep

> [!lede]
> Chapter 20: Fatigue and creep

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Stress amplitude and mean
$$ \sigma_a = \frac{\sigma_{max} - \sigma_{min}}{2},\quad \sigma_m = \frac{\sigma_{max} + \sigma_{min}}{2} $$
where $\sigma_a$ = stress amplitude, $\sigma_m$ = mean stress, $\sigma_{max}$ = largest stress in the cycle.
Use it to describe any constant-amplitude cycle.

### Goodman relation
$$ \sigma_a = \sigma_{fl}\left(1 - \frac{\sigma_m}{\sigma_{UTS}}\right) $$
where $\sigma_{fl}$ = fatigue limit for zero mean stress, $\sigma_{UTS}$ = ultimate tensile strength.
Use it to allow for a tensile mean stress.

### Miner's rule
$$ \sum_i\frac{n_i}{N_i} = 1 $$
where $n_i$ = cycles applied at level $i$, $N_i$ = cycles to failure at level $i$.
Use it as an estimate for mixed loading.

### Paris law
$$ \frac{da}{dN} = C(\Delta K)^m $$
where $a$ = crack length, $N$ = number of cycles, $\Delta K$ = range of stress intensity factor, $m$ = Paris exponent, $C$ = Paris constant.
Use it between the threshold and fast fracture.

### Steady-state creep rate
$$ \dot\varepsilon = A\sigma^n\exp\left(-\frac{Q}{RT}\right) $$
where $\dot\varepsilon$ = creep strain rate, $n$ = stress exponent, $Q$ = activation energy for creep.
Use it to compare temperatures and stresses.

### Larson–Miller parameter
$$ P = T(C + \log_{10}t_r) $$
where $P$ = Larson–Miller parameter, $t_r$ = rupture time in hours, $C$ = a constant of about 20.
Use it with $T$ in kelvin, at a fixed stress.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
