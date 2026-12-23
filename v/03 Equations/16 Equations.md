---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 16
page: "eqns"
tags: ["oc/ch16", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Trainers|Trainers]] [[16 Derivations|Derivations]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] **Eqns** [[15 Equations|◀ 15]] [[17 Equations|17 ▶]]

# 16 · Equations

> [!hero] Chapter 16: Nucleation, growth and transformation kinetics

> [!lede]
> Chapter 16: Nucleation, growth and transformation kinetics

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Critical radius
$$ r^* = -\frac{2\gamma}{\Delta G_v} = \frac{2\gamma T_m}{L\,\Delta T} $$
where $r^*$ = critical radius, $\gamma$ = interface energy, $\Delta G_v$ = free energy change per unit volume, $L$ = latent heat per unit volume.
Use it for homogeneous or heterogeneous nucleation.

### Nucleation barrier
$$ \Delta G^* = \frac{16\pi\gamma^3}{3\,\Delta G_v^2} $$
where $\Delta G^*$ = energy barrier for homogeneous nucleation, $\gamma$ = interface energy.
Use it for a spherical nucleus.

### Avrami equation
$$ y = 1 - \exp(-kt^n) $$
where $y$ = fraction transformed, $k$ = rate constant, $t$ = time, $n$ = Avrami exponent.
Use it at constant temperature.

### Coarsening
$$ \bar r^3 - \bar r_0^3 = Kt $$
where $\bar r$ = mean particle radius, $\bar r_0$ = starting mean radius, $K$ = coarsening rate constant.
Use it when diffusion through the matrix controls growth.

### Nucleation rate
$$ I = I_0\exp\left(-\frac{\Delta G^* + Q}{kT}\right) $$
where $I$ = nucleation rate, $Q$ = activation energy for atomic movement, $k$ = Boltzmann constant.
Use it to explain why the rate peaks at an intermediate temperature.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
