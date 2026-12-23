---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 21
page: "eqns"
tags: ["oc/ch21", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Trainers|Trainers]] [[21 Derivations|Derivations]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] **Eqns** [[20 Equations|◀ 20]] [[22 Equations|22 ▶]]

# 21 · Equations

> [!hero] Chapter 21: Corrosion and degradation

> [!lede]
> Chapter 21: Corrosion and degradation

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Faraday's law for corrosion
$$ m = \frac{ItM}{nF} $$
where $m$ = mass of metal lost, $I$ = current, $t$ = time, $M$ = molar mass, $n$ = electrons per metal atom, $F$ = Faraday constant.
Use it to turn a corrosion current into mass lost.

### Penetration rate
$$ r = \frac{iM}{nF\rho} $$
where $r$ = thickness lost per unit time, $i$ = current density, $\rho$ = density of the metal.
Use it for uniform corrosion.

### Nernst equation at 25 °C
$$ E = E^\circ + \frac{0.0592}{n}\log_{10}[M^{n+}] $$
where $E$ = electrode potential, $E^\circ$ = standard electrode potential.
Use it for a metal dipping in a solution of its own ions.

### Pilling–Bedworth ratio
$$ PB = \frac{M_{ox}\,\rho_m}{a\,M_m\,\rho_{ox}} $$
where $PB$ = Pilling–Bedworth ratio, $M_{ox}$ = molar mass of the oxide, $\rho_m$ = density of the metal, $a$ = metal atoms per formula unit of oxide.
Use it to judge whether an oxide film may protect.

### Parabolic oxidation
$$ x^2 = k_pt $$
where $x$ = oxide thickness, $k_p$ = parabolic rate constant.
Use it for a dense oxide that grows by diffusion.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
