---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 27
page: "source"
tags: ["oc/ch27", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> **Source** [[27 Simple Notes|Simple]] [[27 Trainers|Trainers]] [[27 Derivations|Derivations]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Source Notes|◀ 26]]

# 27 · Characterisation and failure analysis

> [!lede]
> The full notes for chapter 27, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 27 · Source Notes
> Written for this site from a typical third-year materials course, with failure-investigation practice drawn from the DOE and damage-tolerance handbooks, with worked examples and exam links.
>
> **Read alongside:** DoITPoMS packages on microscopy; the Damage Tolerant Design Handbook (inspection)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 27})
```

## Contents
[[#27.1 Choosing a technique|27.1]] · [[#27.2 Optical microscopy|27.2]] · [[#27.3 Electron microscopy|27.3]] · [[#27.4 Diffraction and scanning probes|27.4]] · [[#27.5 Spectroscopy and thermal analysis|27.5]] · [[#27.6 Mechanical tests|27.6]] · [[#27.7 Investigating a failure|27.7]] · [[#27.8 Reading the evidence|27.8]]

## 27.1 Choosing a technique

> [!sec]- Read 27.1
> Ask three things: what do I want to know (shape, structure, composition), at what scale, and can I damage the sample? A good plan starts with the least destructive method.


## 27.2 Optical microscopy

> [!sec]- Read 27.2
> Polished and etched metal shows grains because grain boundaries and different phases etch at different rates. Resolution is limited by diffraction to about $d = \frac{0.61\lambda}{NA}$, roughly 0.2–0.3 μm. Grain size is found by the **linear intercept** method: total line length ÷ number of boundaries crossed.


## 27.3 Electron microscopy

> [!sec]- Read 27.3
> Electrons at 200 kV have a wavelength of 2.5 pm, far shorter than light. The **SEM** scans a beam over a surface: **secondary electrons** show shape, with great depth of field, and **backscattered electrons** show atomic-number contrast. **EDX** identifies elements by their characteristic X-rays. **EBSD** maps crystal orientation. The **TEM** passes electrons through a foil about 100 nm thick and shows dislocations, precipitates and even columns of atoms.
>
> > [!example] Wavelength of an electron
> > For $V = 100$ kV without relativity $\lambda = \frac{h}{\sqrt{2m_eeV}} = 3.88$ pm. With the relativistic correction it is 3.70 pm.


## 27.4 Diffraction and scanning probes

> [!sec]- Read 27.4
> XRD (chapter 8) identifies phases, measures lattice parameters, residual stress and texture. **AFM** drags or taps a fine tip over the surface to map height at the nanometre scale, even on insulators.


## 27.5 Spectroscopy and thermal analysis

> [!sec]- Read 27.5
> **XPS** gives the composition and chemical state of the top few nanometres. **FTIR** and **Raman** spectroscopy identify bonds, and so polymers. **DSC** measures heat flow and shows $T_g$, melting and crystallisation. **TGA** follows mass on heating. DSC crystallinity is $\frac{\Delta H_m}{\Delta H_m^{100\%}}$.


## 27.6 Mechanical tests

> [!sec]- Read 27.6
> Tensile, hardness, Charpy, fatigue and creep tests appear in earlier chapters. **Vickers** hardness is $HV = \frac{1.854F}{d^2}$ ($F$ in kgf, $d$ in mm). For many metals the yield stress in MPa is very roughly $3.3HV$ or less, depending on work hardening. **Nanoindentation** does the same on thin films.


## 27.7 Investigating a failure

> [!sec]- Read 27.7
> 1. Collect history: loads, environment, age, maintenance. 2. Photograph everything before touching it. **Never push the broken faces together.** 3. Examine by eye for beach marks, chevrons, corrosion and the origin. 4. Use SEM and EDX at the origin. 5. Cut sections for microstructure and hardness. 6. Check the composition against the specification. 7. Compare calculated stresses with the evidence. 8. Decide the root cause and how to prevent a repeat.


## 27.8 Reading the evidence

> [!sec]- Read 27.8
> | You see | It suggests |
> |---|---|
> | Beach marks, striations | fatigue |
> | Dimples, necking | ductile overload |
> | Flat facets, chevrons | brittle fracture |
> | Branching cracks, little deformation | stress-corrosion cracking |
> | Cracks along boundaries, voids, hot service | creep |
> | Smooth grain faces in high-strength steel | hydrogen or temper embrittlement |

## Key Terms

[[27 Definitions#Resolution|resolution]], [[27 Definitions#Scanning electron microscope|scanning electron microscope]], [[27 Definitions#Transmission electron microscope|transmission electron microscope]], [[27 Definitions#Backscattered electron|backscattered electron]], [[27 Definitions#Energy-dispersive X-ray spectroscopy|energy-dispersive x-ray spectroscopy]], [[27 Definitions#Electron backscatter diffraction|electron backscatter diffraction]], [[27 Definitions#Differential scanning calorimetry|differential scanning calorimetry]], [[27 Definitions#X-ray photoelectron spectroscopy|x-ray photoelectron spectroscopy]], [[27 Definitions#Fractography|fractography]], [[27 Definitions#Root cause|root cause]]

## Summary

Microscopes, diffraction and spectroscopy reveal structure and composition, and a careful sequence of them explains why something broke.

---
Worked problems are in [[27 Practice Questions]] and the chapter paper is [[27 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 27})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
