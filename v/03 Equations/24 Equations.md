---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 24
page: "eqns"
tags: ["oc/ch24", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Trainers|Trainers]] [[24 Derivations|Derivations]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] **Eqns** [[23 Equations|◀ 23]] [[25 Equations|25 ▶]]

# 24 · Equations

> [!hero] Chapter 24: Viscoelasticity

> [!lede]
> Chapter 24: Viscoelasticity

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Maxwell stress relaxation
$$ \sigma(t) = \sigma_0e^{-t/\tau},\quad \tau = \frac\eta E $$
where $\sigma_0$ = starting stress, $\tau$ = relaxation time, $\eta$ = viscosity of the dashpot, $E$ = modulus of the spring.
Use it for a simple estimate of relaxation.

### Kelvin–Voigt creep
$$ \varepsilon(t) = \frac{\sigma_0}{E}\left(1 - e^{-t/\tau}\right) $$
where $\varepsilon$ = strain, $\sigma_0$ = constant stress, $\tau$ = retardation time.
Use it for recoverable (delayed elastic) creep.

### Standard linear solid
$$ E(t) = E_r + (E_g - E_r)e^{-t/\tau} $$
where $E_r$ = relaxed (long-time) modulus, $E_g$ = glassy (short-time) modulus.
Use it when the stress relaxes to a value above zero.

### Loss tangent
$$ \tan\delta = \frac{E''}{E'} $$
where $\delta$ = phase angle, $E''$ = loss modulus, $E'$ = storage modulus.
Use it to measure damping.

### WLF equation
$$ \log_{10}a_T = \frac{-17.4(T - T_g)}{51.6 + (T - T_g)} $$
where $a_T$ = shift factor, $T$ = temperature, $T_g$ = glass transition temperature.
Use it from $T_g$ to about $T_g + 100$ °C.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
