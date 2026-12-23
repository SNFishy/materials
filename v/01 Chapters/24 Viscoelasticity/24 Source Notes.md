---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 24
page: "source"
tags: ["oc/ch24", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> **Source** [[24 Simple Notes|Simple]] [[24 Trainers|Trainers]] [[24 Derivations|Derivations]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Source Notes|◀ 23]] [[25 Source Notes|25 ▶]]

# 24 · Viscoelasticity

> [!lede]
> The full notes for chapter 24, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 24 · Source Notes
> Written for this site from a typical third-year materials course, checked against the MIT 3.11 module on linear viscoelasticity, with worked examples and exam links.
>
> **Read alongside:** Roylance, *Engineering Viscoelasticity* (MIT 3.11); Bower §3.6

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 24})
```

## Contents
[[#24.1 Creep and stress relaxation|24.1]] · [[#24.2 Spring and dashpot models|24.2]] · [[#24.3 Many relaxation times|24.3]] · [[#24.4 Dynamic loading|24.4]] · [[#24.5 Time–temperature superposition|24.5]] · [[#24.6 Boltzmann superposition|24.6]] · [[#24.7 Design|24.7]]

## 24.1 Creep and stress relaxation

> [!sec]- Read 24.1
> Hold a polymer at constant stress and its strain grows: **creep**, described by the **creep compliance** $J(t) = \varepsilon(t)/\sigma_0$. Hold it at constant strain and the stress falls: **stress relaxation**, described by the **relaxation modulus** $E(t) = \sigma(t)/\varepsilon_0$. In general $J(t)$ is not exactly $1/E(t)$.


## 24.2 Spring and dashpot models

> [!sec]- Read 24.2
> A **spring** has $\sigma = E\varepsilon$; a **dashpot** has $\sigma = \eta\dot\varepsilon$. In series they make the **Maxwell** model, whose stress relaxes as $\sigma = \sigma_0e^{-t/\tau}$ with **relaxation time** $\tau = \eta/E$. In parallel they make the **Kelvin–Voigt** model, which creeps as $\varepsilon = \frac{\sigma_0}{E}(1 - e^{-t/\tau})$. Maxwell gives poor creep, Kelvin–Voigt cannot relax. The **standard linear solid**, a spring in parallel with a Maxwell arm, does both: $E(t) = E_r + (E_g - E_r)e^{-t/\tau}$.
>
> > [!example] Relaxing gasket
> > $\tau = 200$ h (Maxwell) and starting stress 5.0 MPa. After 100 h: $\sigma = 5.0e^{-0.5} = 3.0$ MPa.


## 24.3 Many relaxation times

> [!sec]- Read 24.3
> A real polymer has a wide spread of relaxation times, so the **generalised Maxwell** (Wiechert) model uses many arms: $E(t) = E_r + \sum E_ie^{-t/\tau_i}$.


## 24.4 Dynamic loading

> [!sec]- Read 24.4
> Under a sinusoidal strain the stress leads by a phase angle $\delta$. The **storage modulus** $E'$ measures energy stored and the **loss modulus** $E''$ energy lost, with $\tan\delta = E''/E'$. For a Maxwell element $E' = \frac{E\omega^2\tau^2}{1+\omega^2\tau^2}$ and $E'' = \frac{E\omega\tau}{1+\omega^2\tau^2}$. The loss is greatest when $\omega\tau = 1$. Energy lost per cycle per volume is $\pi\varepsilon_0^2E''$. **DMA** (dynamic mechanical analysis) finds $T_g$ from the peak in $\tan\delta$.


## 24.5 Time–temperature superposition

> [!sec]- Read 24.5
> Heating a polymer has the same effect as waiting longer. Curves measured at different temperatures can be slid along the log-time axis by a **shift factor** $a_T$ to make one **master curve**. Near and above $T_g$ the **WLF** equation gives $\log_{10}a_T = \frac{-17.4(T - T_g)}{51.6 + (T - T_g)}$, using average constants. Below $T_g$ an Arrhenius form is often used.


## 24.6 Boltzmann superposition

> [!sec]- Read 24.6
> In **linear** viscoelasticity the effects of separate loads add: $\varepsilon(t) = \int_{-\infty}^tJ(t-t')\frac{d\sigma}{dt'}dt'$. This holds only for small strains, usually below about 1%.


## 24.7 Design

> [!sec]- Read 24.7
> Use the modulus for the *lifetime* and temperature of the part, not the short-term value. A clip that fits today may be loose next year. Damping can be good: high $\tan\delta$ rubbers absorb vibration, while a low $\tan\delta$ tyre wastes less fuel.

## Key Terms

[[24 Definitions#Viscoelastic|viscoelastic]], [[24 Definitions#Stress relaxation|stress relaxation]], [[24 Definitions#Creep compliance|creep compliance]], [[24 Definitions#Relaxation time|relaxation time]], [[24 Definitions#Maxwell model|maxwell model]], [[24 Definitions#Kelvin–Voigt model|kelvin–voigt model]], [[24 Definitions#Standard linear solid|standard linear solid]], [[24 Definitions#Storage modulus|storage modulus]], [[24 Definitions#Loss modulus|loss modulus]], [[24 Definitions#Shift factor|shift factor]], [[24 Definitions#WLF equation|wlf equation]]

## Summary

Polymers respond partly like springs and partly like thick liquids, so their stiffness depends on time and temperature.

---
Worked problems are in [[24 Practice Questions]] and the chapter paper is [[24 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 24})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
