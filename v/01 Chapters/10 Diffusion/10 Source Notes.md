---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 10
page: "source"
tags: ["oc/ch10", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> **Source** [[10 Simple Notes|Simple]] [[10 Trainers|Trainers]] [[10 Derivations|Derivations]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Source Notes|◀ 9]] [[11 Source Notes|11 ▶]]

# 10 · Diffusion

> [!lede]
> The full notes for chapter 10, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 10 · Source Notes
> Written for this site from a typical first-year materials course, with worked examples and exam links.
>
> **Read alongside:** MIT 3.091 (diffusion lectures and problems)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 10})
```

## Contents
[[#10.1 How atoms move|10.1]] · [[#10.2 Fick's first law|10.2]] · [[#10.3 Temperature|10.3]] · [[#10.4 Fick's second law|10.4]] · [[#10.5 The square-root rule|10.5]] · [[#10.6 Fast paths and uses|10.6]]

## 10.1 How atoms move

> [!sec]- Read 10.1
> In **vacancy diffusion** an atom hops into a neighbouring empty site. In **interstitial diffusion** a small atom hops between gaps, with no need for a vacancy, so carbon moves in iron far faster than iron itself. Each jump needs enough thermal energy to squeeze between neighbours. The jumps are random; the net flow appears because more atoms leave a crowded region than enter it.


## 10.2 Fick's first law

> [!sec]- Read 10.2
> In the **steady state** (concentration at each point does not change), $J = -D\frac{dc}{dx}$. The **flux** $J$ is the amount crossing unit area per second, and $D$ is the **diffusion coefficient** in m² s⁻¹. The minus sign means flow is down the gradient. An example is hydrogen passing through the wall of a steel tank.
>
> > [!example] Gas through a wall
> > $D = 2.0\times10^{-10}$ m² s⁻¹, and $c$ falls by 1.5 kg m⁻³ across 3.0 mm. $J = 2.0\times10^{-10}\times\frac{1.5}{3.0\times10^{-3}} = 1.0\times10^{-7}$ kg m⁻² s⁻¹.


## 10.3 Temperature

> [!sec]- Read 10.3
> $D = D_0\exp\left(-\frac{Q}{RT}\right)$. A plot of $\ln D$ against $1/T$ is a straight line of gradient $-Q/R$: an **Arrhenius plot**. A high activation energy $Q$ means a steep line and a strong dependence on temperature.


## 10.4 Fick's second law

> [!sec]- Read 10.4
> When concentration changes with time, $\frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2}$. For a thick solid whose surface is held at $c_s$, starting from uniform $c_0$, $\frac{c - c_0}{c_s - c_0} = 1 - \text{erf}\left(\frac{x}{2\sqrt{Dt}}\right)$.


## 10.5 The square-root rule

> [!sec]- Read 10.5
> The useful idea is the **diffusion distance**, $x \approx \sqrt{Dt}$. To diffuse twice as far takes four times as long. For the same result at a different temperature, keep $Dt$ constant.


## 10.6 Fast paths and uses

> [!sec]- Read 10.6
> Diffusion is faster along dislocations, grain boundaries and surfaces than through the lattice. These paths matter most at lower temperatures and in fine-grained materials. Diffusion controls **carburising** (hardening a steel surface with carbon), doping silicon, sintering, creep, and joining by diffusion bonding.

## Key Terms

[[10 Definitions#Diffusion|diffusion]], [[10 Definitions#Vacancy diffusion|vacancy diffusion]], [[10 Definitions#Interstitial diffusion|interstitial diffusion]], [[10 Definitions#Flux|flux]], [[10 Definitions#Diffusion coefficient|diffusion coefficient]], [[10 Definitions#Activation energy|activation energy]], [[10 Definitions#Carburising|carburising]], [[10 Definitions#Steady state|steady state]]

## Summary

Atoms in solids move by random jumps, giving a net flow down a concentration gradient that speeds up exponentially with temperature.

---
Worked problems are in [[10 Practice Questions]] and the chapter paper is [[10 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 10})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
