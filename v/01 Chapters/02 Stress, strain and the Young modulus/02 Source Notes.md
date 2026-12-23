---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "source"
tags: ["oc/ch02", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> **Source** [[02 Simple Notes|Simple]] [[02 Trainers|Trainers]] [[02 Derivations|Derivations]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Source Notes|◀ 1]] [[03 Source Notes|3 ▶]]

# 2 · Stress, strain and the Young modulus

> [!lede]
> The full notes for chapter 2, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 2 · Source Notes
> Written for this site from the A-level Physics topics shared by the main UK exam boards, with values checked against the free handbooks in the source list, with worked examples and exam links.
>
> **Read alongside:** Roylance, *Introduction to Elastic Response* (MIT 3.11); DOE Material Science handbook, Module 2

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 2})
```

## Contents
[[#2.1 Tensile stress|2.1]] · [[#2.2 Tensile strain|2.2]] · [[#2.3 The Young modulus|2.3]] · [[#2.4 Measuring the Young modulus|2.4]] · [[#2.5 Energy per unit volume|2.5]] · [[#2.6 Shear and Poisson's ratio|2.6]]

## 2.1 Tensile stress

> [!sec]- Read 2.1
> **Tensile stress** is the force per unit cross-sectional area, $\sigma = \frac FA$, in pascals (1 Pa = 1 N m⁻²). A thick wire and a thin wire of the same metal break at different forces but at about the same stress. Engineering stresses are usually in MPa, and 1 MPa = 1 N mm⁻².


## 2.2 Tensile strain

> [!sec]- Read 2.2
> **Tensile strain** is the extension per unit original length, $\varepsilon = \frac{\Delta L}{L}$. It is a ratio, so it has no units, though it is often given as a percentage. Metals stay elastic only up to strains of about 0.1–0.5%; rubber can reach several hundred per cent.


## 2.3 The Young modulus

> [!sec]- Read 2.3
> Below the limit of proportionality stress is proportional to strain. The constant is the **Young modulus** $E = \frac{\sigma}{\varepsilon} = \frac{FL}{A\,\Delta L}$, in Pa. It measures the stiffness of the material. Typical values: diamond about 1000 GPa, steel 210 GPa, copper 120–130 GPa, aluminium 70 GPa, glass 70 GPa, nylon 2–4 GPa, rubber 0.001–0.1 GPa.
>
> > [!example] Extension of a steel wire
> > A 2.0 m wire of diameter 0.50 mm holds 80 N. $A = \pi(0.25\times10^{-3})^2 = 1.96\times10^{-7}$ m². $\Delta L = \frac{FL}{AE} = \frac{80\times2.0}{1.96\times10^{-7}\times2.1\times10^{11}} = 3.9$ mm.


## 2.4 Measuring the Young modulus

> [!sec]- Read 2.4
> Use a long, thin wire so the extension is large enough to measure. Measure the diameter with a **micrometer** in several places and directions, measure the original length with a tape, then add loads and read the extension on a vernier scale. Plot stress against strain: the gradient of the straight part is $E$. The diameter usually dominates the uncertainty, because it is small and is squared. Wear eye protection and keep feet clear in case the wire snaps.


## 2.5 Energy per unit volume

> [!sec]- Read 2.5
> The area under a stress–strain graph is the energy stored **per unit volume**. In the linear region it is $\frac12\sigma\varepsilon = \frac{\sigma^2}{2E}$, in J m⁻³. A material that can store a lot of elastic energy has a high strength and a low modulus.


## 2.6 Shear and Poisson's ratio

> [!sec]- Read 2.6
> A sideways force gives a **shear stress** $\tau = F/A$ and a shear strain $\gamma$ (an angle), with **shear modulus** $G = \tau/\gamma$. A stretched bar also gets thinner. **Poisson's ratio** is $\nu = -\frac{\text{sideways strain}}{\text{lengthways strain}}$, about 0.3 for most metals and close to 0.5 for rubber. For a material that is the same in every direction, $G = \frac{E}{2(1+\nu)}$. This section goes a little beyond most A-level courses.

## Key Terms

[[02 Definitions#Tensile stress|tensile stress]], [[02 Definitions#Tensile strain|tensile strain]], [[02 Definitions#Young modulus|young modulus]], [[02 Definitions#Shear modulus|shear modulus]], [[02 Definitions#Poisson's ratio|poisson's ratio]], [[02 Definitions#Ultimate tensile strength|ultimate tensile strength]], [[02 Definitions#Strain energy density|strain energy density]]

## Summary

Stress and strain remove the shape of the sample, so their ratio, the Young modulus, is a property of the material itself.

---
Worked problems are in [[02 Practice Questions]] and the chapter paper is [[02 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 2})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
