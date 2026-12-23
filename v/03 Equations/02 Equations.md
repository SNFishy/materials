---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 2
page: "eqns"
tags: ["oc/ch02", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Trainers|Trainers]] [[02 Derivations|Derivations]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] **Eqns** [[01 Equations|◀ 1]] [[03 Equations|3 ▶]]

# 2 · Equations

> [!hero] Chapter 2: Stress, strain and the Young modulus

> [!lede]
> Chapter 2: Stress, strain and the Young modulus

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Tensile stress
$$ \sigma = \frac{F}{A} $$
where $\sigma$ = tensile stress, $F$ = force, $A$ = cross-sectional area.
Use it to compare loads on samples of different size.

### Tensile strain
$$ \varepsilon = \frac{\Delta L}{L} $$
where $\varepsilon$ = tensile strain, $\Delta L$ = extension, $L$ = original length.
Use it to compare extensions of samples of different length.

### Young modulus
$$ E = \frac{\sigma}{\varepsilon} = \frac{FL}{A\,\Delta L} $$
where $E$ = Young modulus, $L$ = original length.
Use it in the straight part of the graph.

### Elastic energy per unit volume
$$ u = \tfrac12\sigma\varepsilon = \frac{\sigma^2}{2E} $$
where $u$ = energy stored per unit volume.
Use it in the linear region only.

### Isotropic elastic constants
$$ G = \frac{E}{2(1+\nu)} $$
where $G$ = shear modulus, $\nu$ = Poisson's ratio.
Use it for a material with the same properties in all directions.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
