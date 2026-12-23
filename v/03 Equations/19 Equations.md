---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 19
page: "eqns"
tags: ["oc/ch19", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Trainers|Trainers]] [[19 Derivations|Derivations]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] **Eqns** [[18 Equations|◀ 18]] [[20 Equations|20 ▶]]

# 19 · Equations

> [!hero] Chapter 19: Fracture

> [!lede]
> Chapter 19: Fracture

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Stress at an elliptical hole
$$ \sigma_{max} = \sigma\left(1 + 2\sqrt{\frac a\rho}\right) $$
where $\sigma_{max}$ = largest stress at the hole, $\sigma$ = applied stress, $a$ = half-length of the hole, $\rho$ = radius of the tip.
Use it for a hole in a wide plate.

### Griffith equation
$$ \sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}} $$
where $\sigma_f$ = fracture stress, $\gamma_s$ = surface energy, $a$ = half-length of an internal crack.
Use it for ideally brittle solids in plane stress.

### Stress intensity factor
$$ K = Y\sigma\sqrt{\pi a} $$
where $K$ = stress intensity factor, $Y$ = geometry factor, $\sigma$ = applied stress, $a$ = crack length (half-length if internal).
Use it to predict fast fracture when $K = K_{Ic}$.

### Critical crack length
$$ a_c = \frac1\pi\left(\frac{K_{Ic}}{Y\sigma}\right)^2 $$
where $a_c$ = critical crack length, $K_{Ic}$ = fracture toughness.
Use it to set inspection limits.

### Toughness and energy
$$ K_{Ic}^2 = \frac{EG_c}{1 - \nu^2} $$
where $G_c$ = critical energy release rate, $\nu$ = Poisson's ratio.
Use it in plane strain; drop the $1-\nu^2$ for plane stress.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
