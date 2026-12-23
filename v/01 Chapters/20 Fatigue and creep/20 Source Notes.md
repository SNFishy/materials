---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "source"
tags: ["oc/ch20", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> **Source** [[20 Simple Notes|Simple]] [[20 Trainers|Trainers]] [[20 Derivations|Derivations]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Source Notes|◀ 19]] [[21 Source Notes|21 ▶]]

# 20 · Fatigue and creep

> [!lede]
> The full notes for chapter 20, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 20 · Source Notes
> Written for this site from a typical second-year materials course, checked against the MIT 3.11 module on fatigue, with worked examples and exam links.
>
> **Read alongside:** Roylance, *Fatigue* and *Dislocation Basis of Yield and Creep* (MIT 3.11); the Damage Tolerant Design Handbook

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 20})
```

## Contents
[[#20.1 What fatigue is|20.1]] · [[#20.2 Describing the cycle|20.2]] · [[#20.3 S–N curves|20.3]] · [[#20.4 Mean stress and mixed loading|20.4]] · [[#20.5 Crack growth|20.5]] · [[#20.6 Resisting fatigue|20.6]] · [[#20.7 Creep|20.7]] · [[#20.8 Predicting creep life|20.8]]

## 20.1 What fatigue is

> [!sec]- Read 20.1
> **Fatigue** is failure under repeated loading at stresses that may be well below the yield stress. It has three stages: a crack **initiates**, usually at the surface; it **grows** a little each cycle; then the remaining section breaks quickly. The surface shows **beach marks** by eye and finer **striations** under a microscope.


## 20.2 Describing the cycle

> [!sec]- Read 20.2
> Mean stress $\sigma_m = \frac{\sigma_{max}+\sigma_{min}}{2}$, stress range $\Delta\sigma = \sigma_{max} - \sigma_{min}$, amplitude $\sigma_a = \frac{\Delta\sigma}{2}$ and stress ratio $R = \frac{\sigma_{min}}{\sigma_{max}}$. Fully reversed loading has $R = -1$.


## 20.3 S–N curves

> [!sec]- Read 20.3
> Plot stress amplitude against cycles to failure. Many steels show a **fatigue limit**, a stress below which they do not normally fail; aluminium alloys do not, so a **fatigue strength** at a stated life is quoted. For high-cycle fatigue **Basquin's law** is $\sigma_a = \sigma_f'(2N_f)^b$. For low-cycle fatigue, where each cycle is plastic, the **Coffin–Manson** law is $\frac{\Delta\varepsilon_p}{2} = \varepsilon_f'(2N_f)^c$.


## 20.4 Mean stress and mixed loading

> [!sec]- Read 20.4
> A tensile mean stress shortens life. The **Goodman** line is $\sigma_a = \sigma_{fl}\left(1 - \frac{\sigma_m}{\sigma_{UTS}}\right)$. For a mixture of loads **Miner's rule** adds the fractions of life used: failure is expected when $\sum\frac{n_i}{N_i} = 1$. It ignores the order of loading, so it is only a guide.


## 20.5 Crack growth

> [!sec]- Read 20.5
> In the steady region growth follows the **Paris law**, $\frac{da}{dN} = C(\Delta K)^m$, with $\Delta K = Y\Delta\sigma\sqrt{\pi a}$ and $m$ about 2–4 for most metals. Below a **threshold** $\Delta K_{th}$ cracks hardly grow. Integrating gives the number of cycles to grow from a detectable size to the critical size. This is **damage-tolerant** design.


## 20.6 Resisting fatigue

> [!sec]- Read 20.6
> Avoid sharp corners, polish surfaces, and put the surface in compression by **shot peening** or carburising. Avoid corrosion, which removes the benefit of a fatigue limit.


## 20.7 Creep

> [!sec]- Read 20.7
> **Creep** is slow plastic strain under constant load, important above about 0.3–0.4 of the melting temperature in kelvin. It has a primary stage (slowing), a **secondary** or steady stage and a tertiary stage (speeding up to rupture). The steady rate is $\dot\varepsilon = A\sigma^n\exp\left(-\frac{Q}{RT}\right)$. For **dislocation creep** $n$ is about 3–8. For **diffusion creep** $n = 1$, with rates proportional to $d^{-2}$ (**Nabarro–Herring**, through grains) or $d^{-3}$ (**Coble**, along boundaries).


## 20.8 Predicting creep life

> [!sec]- Read 20.8
> Short, hot tests can predict long lives with the **Larson–Miller parameter** $P = T(C + \log_{10}t_r)$, with $C \approx 20$, $T$ in kelvin and $t_r$ in hours. For a given stress $P$ is constant. Coarse grains or single crystals, stable precipitates and a high melting point all resist creep.

## Key Terms

[[20 Definitions#Fatigue|fatigue]], [[20 Definitions#Fatigue limit|fatigue limit]], [[20 Definitions#Stress ratio|stress ratio]], [[20 Definitions#Beach marks|beach marks]], [[20 Definitions#Striation|striation]], [[20 Definitions#Miner's rule|miner's rule]], [[20 Definitions#Paris law|paris law]], [[20 Definitions#Creep|creep]], [[20 Definitions#Steady-state creep|steady-state creep]], [[20 Definitions#Larson–Miller parameter|larson–miller parameter]], [[20 Definitions#Shot peening|shot peening]]

## Summary

Repeated loads grow cracks slowly and hot loads stretch metals slowly, so parts can fail in time at stresses that look safe.

---
Worked problems are in [[20 Practice Questions]] and the chapter paper is [[20 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 20})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
