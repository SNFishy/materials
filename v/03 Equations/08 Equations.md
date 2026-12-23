---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 8
page: "eqns"
tags: ["oc/ch08", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Trainers|Trainers]] [[08 Derivations|Derivations]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] **Eqns** [[07 Equations|◀ 7]] [[09 Equations|9 ▶]]

# 8 · Equations

> [!hero] Chapter 8: Miller indices and X-ray diffraction

> [!lede]
> Chapter 8: Miller indices and X-ray diffraction

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Interplanar spacing, cubic
$$ d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}} $$
where $d_{hkl}$ = spacing of the planes, $a$ = lattice parameter.
Use it for cubic crystals only.

### Bragg's law
$$ n\lambda = 2d\sin\theta $$
where $\lambda$ = X-ray wavelength, $d$ = plane spacing, $\theta$ = angle between beam and plane, $n$ = order of the reflection.
Use it to turn a peak angle into a spacing.

### Lattice parameter from a peak
$$ a = \frac{\lambda\sqrt{h^2+k^2+l^2}}{2\sin\theta} $$
where $a$ = lattice parameter.
Use it for a first-order peak of a cubic crystal.

### Scherrer equation
$$ t = \frac{K\lambda}{\beta\cos\theta} $$
where $t$ = crystallite size, $\beta$ = extra peak width in radians, $K$ = shape factor of about 0.9.
Use it for crystallites smaller than about 100 nm.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
