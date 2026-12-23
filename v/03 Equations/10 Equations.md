---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 10
page: "eqns"
tags: ["oc/ch10", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Trainers|Trainers]] [[10 Derivations|Derivations]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] **Eqns** [[09 Equations|◀ 9]] [[11 Equations|11 ▶]]

# 10 · Equations

> [!hero] Chapter 10: Diffusion

> [!lede]
> Chapter 10: Diffusion

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Fick's first law
$$ J = -D\frac{dc}{dx} $$
where $J$ = flux, $D$ = diffusion coefficient, $c$ = concentration.
Use it in the steady state.

### Fick's second law
$$ \frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2} $$
where $c$ = concentration, $t$ = time.
Use it when concentration changes with time and $D$ is constant.

### Arrhenius equation for diffusion
$$ D = D_0\exp\left(-\frac{Q}{RT}\right) $$
where $D_0$ = pre-exponential factor, $Q$ = activation energy, $R$ = gas constant, $T$ = absolute temperature.
Use it to find $D$ at any temperature.

### Constant surface concentration
$$ \frac{c - c_0}{c_s - c_0} = 1 - \text{erf}\left(\frac{x}{2\sqrt{Dt}}\right) $$
where $c_0$ = starting concentration, $c_s$ = surface concentration, $x$ = depth.
Use it for carburising a thick piece.

### Diffusion distance
$$ x \approx \sqrt{Dt} $$
where $x$ = characteristic distance.
Use it for quick estimates and scaling.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
