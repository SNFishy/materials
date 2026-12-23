---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 23
page: "eqns"
tags: ["oc/ch23", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Trainers|Trainers]] [[23 Derivations|Derivations]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] **Eqns** [[22 Equations|◀ 22]] [[24 Equations|24 ▶]]

# 23 · Equations

> [!hero] Chapter 23: Fracture mechanics

> [!lede]
> Chapter 23: Fracture mechanics

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Crack-tip stress
$$ \sigma_{yy} = \frac{K_I}{\sqrt{2\pi r}} $$
where $\sigma_{yy}$ = opening stress ahead of the crack, $K_I$ = mode I stress intensity factor, $r$ = distance from the tip.
Use it close to the tip but outside the plastic zone.

### Plastic zone in plane stress
$$ r_p = \frac{1}{2\pi}\left(\frac{K}{\sigma_y}\right)^2 $$
where $r_p$ = plastic zone size, $\sigma_y$ = yield stress.
Use it for thin sheet; divide by 3 for plane strain.

### Thickness for a valid test
$$ B \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 $$
where $B$ = specimen thickness, $K_{Ic}$ = plane-strain fracture toughness.
Use it to check that a toughness value is plane strain.

### Energy release rate from compliance
$$ G = \frac{F^2}{2B}\frac{dC}{da} $$
where $G$ = energy release rate, $F$ = load, $C$ = compliance, $a$ = crack length.
Use it to measure toughness without a stress analysis.

### Crack-tip opening displacement
$$ \delta = \frac{K^2}{E\sigma_y} $$
where $\delta$ = crack-tip opening displacement, $E$ = Young modulus.
Use it as a plane-stress estimate.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
