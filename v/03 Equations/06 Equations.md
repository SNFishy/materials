---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 6
page: "eqns"
tags: ["oc/ch06", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Trainers|Trainers]] [[06 Derivations|Derivations]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] **Eqns** [[05 Equations|◀ 5]] [[07 Equations|7 ▶]]

# 6 · Equations

> [!hero] Chapter 6: Choosing materials

> [!lede]
> Chapter 6: Choosing materials

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Specific stiffness
$$ M = \frac{E}{\rho} $$
where $M$ = performance index, $E$ = Young modulus, $\rho$ = density.
Use it for a light, stiff tie.

### Index for a light, stiff beam
$$ M = \frac{E^{1/2}}{\rho} $$
where $M$ = performance index.
Use it for bending when the section can grow in both directions.

### Index for a light, stiff panel
$$ M = \frac{E^{1/3}}{\rho} $$
where $M$ = performance index.
Use it for bending when only the thickness can change.

### Factor of safety
$$ S = \frac{\sigma_f}{\sigma_w} $$
where $S$ = factor of safety, $\sigma_f$ = failure stress, $\sigma_w$ = maximum working stress.
Use it to set the allowed stress.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
