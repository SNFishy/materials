---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 11
page: "eqns"
tags: ["oc/ch11", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Trainers|Trainers]] [[11 Derivations|Derivations]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] **Eqns** [[10 Equations|◀ 10]] [[12 Equations|12 ▶]]

# 11 · Equations

> [!hero] Chapter 11: Dislocations and strengthening

> [!lede]
> Chapter 11: Dislocations and strengthening

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Schmid's law
$$ \tau = \sigma\cos\phi\cos\lambda $$
where $\tau$ = resolved shear stress, $\sigma$ = applied tensile stress, $\phi$ = angle between load and plane normal, $\lambda$ = angle between load and slip direction.
Use it for single crystals.

### Hall–Petch equation
$$ \sigma_y = \sigma_0 + \frac{k_y}{\sqrt d} $$
where $\sigma_y$ = yield stress, $\sigma_0$ = friction stress, $k_y$ = strengthening coefficient, $d$ = grain diameter.
Use it for grain sizes down to roughly 20 nm.

### Dislocation (Taylor) hardening
$$ \tau = \tau_0 + \alpha Gb\sqrt\rho $$
where $\alpha$ = constant of about 0.3, $G$ = shear modulus, $b$ = Burgers vector length, $\rho$ = dislocation density.
Use it for work-hardened metals.

### Orowan stress
$$ \tau = \frac{Gb}{L} $$
where $L$ = spacing between obstacles.
Use it as an estimate for hard particles that dislocations cannot cut.

### Percentage cold work
$$ \%CW = \frac{A_0 - A}{A_0}\times100 $$
where $A_0$ = original cross-sectional area, $A$ = final cross-sectional area.
Use it to describe how much a metal has been deformed.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
