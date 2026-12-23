---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 22
page: "eqns"
tags: ["oc/ch22", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Trainers|Trainers]] [[22 Derivations|Derivations]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] **Eqns** [[21 Equations|◀ 21]] [[23 Equations|23 ▶]]

# 22 · Equations

> [!hero] Chapter 22: Crystal plasticity and texture

> [!lede]
> Chapter 22: Crystal plasticity and texture

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Peach–Koehler force
$$ \frac FL = \tau b $$
where $F$ = force on the dislocation, $L$ = length of the line, $\tau$ = resolved shear stress, $b$ = Burgers vector length.
Use it for glide on the slip plane.

### Dislocation line energy
$$ U \approx \tfrac12Gb^2 $$
where $U$ = energy per unit length, $G$ = shear modulus.
Use it as an estimate; a factor between ½ and 1 is common.

### Taylor relation for polycrystals
$$ \sigma_y = M\tau_c $$
where $\sigma_y$ = yield stress of the polycrystal, $M$ = Taylor factor, $\tau_c$ = critical resolved shear stress.
Use it with $M = 3.06$ for FCC without texture.

### Von Mises stress
$$ \sigma_{vM} = \sqrt{\tfrac12\left[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2\right]} $$
where $\sigma_{vM}$ = von Mises stress, $\sigma_1$ = first principal stress.
Use it to predict yield of ductile metals.

### Tresca stress
$$ \sigma_T = \sigma_{max} - \sigma_{min} $$
where $\sigma_T$ = Tresca equivalent stress, $\sigma_{max}$ = largest principal stress, $\sigma_{min}$ = smallest principal stress.
Use it for a slightly safer estimate of yield.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
