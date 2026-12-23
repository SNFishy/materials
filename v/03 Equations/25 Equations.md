---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 25
page: "eqns"
tags: ["oc/ch25", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Trainers|Trainers]] [[25 Derivations|Derivations]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] **Eqns** [[24 Equations|◀ 24]] [[26 Equations|26 ▶]]

# 25 · Equations

> [!hero] Chapter 25: Composite theory

> [!lede]
> Chapter 25: Composite theory

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Axial modulus (Voigt)
$$ E_1 = V_fE_f + (1-V_f)E_m $$
where $E_1$ = modulus along the fibres, $V_f$ = fibre volume fraction, $E_f$ = fibre modulus, $E_m$ = matrix modulus.
Use it for aligned continuous fibres loaded along their length.

### Transverse modulus (Reuss)
$$ \frac{1}{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m} $$
where $E_2$ = modulus across the fibres.
Use it as a lower bound.

### Axial strength
$$ \sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m' $$
where $\sigma_1$ = strength along the fibres, $\sigma_f$ = fibre strength, $\sigma_m'$ = matrix stress when the fibres fail.
Use it above the critical volume fraction.

### Critical fibre length
$$ l_c = \frac{\sigma_fd}{2\tau} $$
where $l_c$ = critical fibre length, $d$ = fibre diameter, $\tau$ = interface shear strength.
Use it to decide whether short fibres will be fully loaded.

### Load carried by fibres
$$ \frac{F_f}{F} = \frac{V_fE_f}{E_1} $$
where $F_f$ = load in the fibres, $F$ = total load.
Use it for equal-strain loading.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
