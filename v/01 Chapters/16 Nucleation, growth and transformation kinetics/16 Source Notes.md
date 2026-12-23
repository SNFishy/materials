---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 16
page: "source"
tags: ["oc/ch16", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> **Source** [[16 Simple Notes|Simple]] [[16 Trainers|Trainers]] [[16 Derivations|Derivations]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Source Notes|◀ 15]] [[17 Source Notes|17 ▶]]

# 16 · Nucleation, growth and transformation kinetics

> [!lede]
> The full notes for chapter 16, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 16 · Source Notes
> Written for this site from a typical second-year materials course, with worked examples and exam links.
>
> **Read alongside:** DoITPoMS packages on solidification and phase transformations; Bhadeshia's teaching pages

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 16})
```

## Contents
[[#16.1 The nucleation barrier|16.1]] · [[#16.2 Heterogeneous nucleation|16.2]] · [[#16.3 Solidification structures|16.3]] · [[#16.4 Overall rate|16.4]] · [[#16.5 TTT diagrams|16.5]] · [[#16.6 Transformations without diffusion|16.6]] · [[#16.7 Coarsening|16.7]]

## 16.1 The nucleation barrier

> [!sec]- Read 16.1
> A small sphere of new phase gains volume free energy but must pay for its surface: $\Delta G = \frac43\pi r^3\Delta G_v + 4\pi r^2\gamma$, with $\Delta G_v$ negative. The curve has a maximum at the **critical radius** $r^* = -\frac{2\gamma}{\Delta G_v}$, of height $\Delta G^* = \frac{16\pi\gamma^3}{3\Delta G_v^2}$. Clusters smaller than $r^*$ shrink; larger ones grow. Because $\Delta G_v \propto \Delta T$, more undercooling gives a smaller radius and a much lower barrier.
>
> > [!example] Critical radius
> > $\gamma = 0.25$ J m⁻² and $\Delta G_v = -1.4\times10^8$ J m⁻³. $r^* = \frac{2\times0.25}{1.4\times10^8} = 3.6$ nm.


## 16.2 Heterogeneous nucleation

> [!sec]- Read 16.2
> In practice nuclei form on mould walls, impurities, grain boundaries or dislocations, which supply part of the surface. The critical radius is unchanged but the barrier is multiplied by $S(\theta) = \frac14(2+\cos\theta)(1-\cos\theta)^2$, where $\theta$ is the wetting angle. Foundries add **inoculants** (grain refiners) such as TiB₂ to aluminium to give many nuclei and fine grains.


## 16.3 Solidification structures

> [!sec]- Read 16.3
> A casting often has a fine **chill zone** at the wall, **columnar** grains growing inwards against the heat flow, and an **equiaxed** centre. In alloys, solute builds up ahead of the freezing front. If the liquid there is below its own freezing temperature (**constitutional undercooling**) the front breaks up into tree-like **dendrites**. The secondary arm spacing gets smaller with faster cooling.


## 16.4 Overall rate

> [!sec]- Read 16.4
> The fraction transformed at constant temperature often follows the **Avrami** equation, $y = 1 - \exp(-kt^n)$. The curve is S-shaped. The exponent $n$, usually 1–4, depends on how nuclei form and on the shape of growth.


## 16.5 TTT diagrams

> [!sec]- Read 16.5
> Just below the equilibrium temperature the driving force is small, so nucleation is slow. Far below it, diffusion is slow. In between the change is fastest. Plotting start and finish times against temperature gives **C-curves**: a time–temperature–transformation (**TTT**) diagram. A **CCT** diagram does the same for continuous cooling.


## 16.6 Transformations without diffusion

> [!sec]- Read 16.6
> If cooling misses the nose of the C-curve, some alloys transform by **shear**: atoms move together by less than one atomic spacing. This is a **martensitic** transformation. It is very fast, keeps the composition unchanged, and the amount depends on temperature, not time.


## 16.7 Coarsening

> [!sec]- Read 16.7
> After a transformation, large particles grow while small ones dissolve, to cut the total interface: **Ostwald ripening**. For diffusion control $\bar r^3 - \bar r_0^3 = Kt$.

## Key Terms

[[16 Definitions#Nucleation|nucleation]], [[16 Definitions#Critical radius|critical radius]], [[16 Definitions#Homogeneous nucleation|homogeneous nucleation]], [[16 Definitions#Heterogeneous nucleation|heterogeneous nucleation]], [[16 Definitions#Inoculant|inoculant]], [[16 Definitions#Dendrite|dendrite]], [[16 Definitions#Constitutional undercooling|constitutional undercooling]], [[16 Definitions#Avrami equation|avrami equation]], [[16 Definitions#TTT diagram|ttt diagram]], [[16 Definitions#Martensitic transformation|martensitic transformation]], [[16 Definitions#Ostwald ripening|ostwald ripening]]

## Summary

New phases must first overcome a surface-energy barrier to nucleate, then grow at a rate set by diffusion, giving C-shaped transformation curves.

---
Worked problems are in [[16 Practice Questions]] and the chapter paper is [[16 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 16})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
