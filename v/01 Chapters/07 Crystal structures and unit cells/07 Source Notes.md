---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 7
page: "source"
tags: ["oc/ch07", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> **Source** [[07 Simple Notes|Simple]] [[07 Trainers|Trainers]] [[07 Derivations|Derivations]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Source Notes|◀ 6]] [[08 Source Notes|8 ▶]]

# 7 · Crystal structures and unit cells

> [!lede]
> The full notes for chapter 7, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 7 · Source Notes
> Written for this site from a typical first-year materials course, with worked values checked against Averill and Eldredge (chapter 12) and the DOE Material Science handbook, with worked examples and exam links.
>
> **Read alongside:** Averill & Eldredge §12.2 and §12.3; try the Unit Cell Viewer lab

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 7})
```

## Contents
[[#7.1 Lattice, motif and unit cell|7.1]] · [[#7.2 The three metal structures|7.2]] · [[#7.3 Close packing|7.3]] · [[#7.4 Theoretical density|7.4]] · [[#7.5 Holes between atoms|7.5]] · [[#7.6 Ionic and covalent crystals|7.6]] · [[#7.7 Polymorphism|7.7]]

## 7.1 Lattice, motif and unit cell

> [!sec]- Read 7.1
> A **lattice** is a repeating array of points. A **motif** is the group of atoms placed at each point. Together they make the crystal. The **unit cell** is a box that repeats to fill space; its edges are the **lattice parameters** $a$, $b$, $c$. There are 7 crystal systems and 14 **Bravais lattices**. Atoms on a face are shared by 2 cells, on an edge by 4 and at a corner by 8.


## 7.2 The three metal structures

> [!sec]- Read 7.2
> | Structure | Atoms per cell | Coordination number | $a$ and $r$ | Packing factor | Examples |
> |---|---|---|---|---|---|
> | FCC | 4 | 12 | $a = 2\sqrt2\,r$ | 0.74 | Al, Cu, Ni, Au, γ-Fe |
> | BCC | 2 | 8 | $a = \frac{4r}{\sqrt3}$ | 0.68 | α-Fe, Cr, W, Mo |
> | HCP | 6 (hexagonal prism) | 12 | $a = 2r$, $\frac ca = 1.633$ | 0.74 | Mg, Zn, α-Ti, Co |
>
> In FCC atoms touch along the **face diagonal**; in BCC along the **body diagonal**. Simple cubic, with packing factor 0.52, is rare: polonium is the standard example.


## 7.3 Close packing

> [!sec]- Read 7.3
> FCC and HCP are both **close-packed**: the densest way to stack equal spheres. The layers are identical and only the order differs: ABCABC… for FCC and ABABAB… for HCP. The close-packed planes are {111} in FCC and (0001) in HCP. Real HCP metals differ a little from the ideal $c/a$: magnesium is 1.624 and zinc 1.856.


## 7.4 Theoretical density

> [!sec]- Read 7.4
> $\rho = \frac{nM}{V_cN_A}$, where $n$ is the number of atoms per cell. It is a powerful check: if the measured density is a little lower than this, the crystal contains vacancies or pores.
>
> > [!example] Density of iron
> > BCC iron has $a = 0.2866$ nm. $\rho = \frac{2\times55.85\times10^{-3}}{(0.2866\times10^{-9})^3\times6.022\times10^{23}} = 7880$ kg m⁻³. The measured value is about 7870.


## 7.5 Holes between atoms

> [!sec]- Read 7.5
> Small atoms fit in **interstitial sites**. FCC has one large **octahedral** hole per atom (radius $0.414r$) and two **tetrahedral** holes per atom ($0.225r$). In BCC the largest hole is tetrahedral ($0.291r$). FCC is packed more densely but has bigger individual holes, which is why γ-iron dissolves far more carbon than α-iron.


## 7.6 Ionic and covalent crystals

> [!sec]- Read 7.6
> Most simple ionic crystals are close-packed anions with cations in the holes. The **radius ratio** $r_c/r_a$ suggests the coordination: 0.225–0.414 tetrahedral, 0.414–0.732 octahedral (NaCl), above 0.732 cubic (CsCl). It is a guide with many exceptions. **Diamond cubic** (C, Si, Ge) has 8 atoms per cell and a packing factor of only 0.34, because its directional bonds matter more than close packing.


## 7.7 Polymorphism

> [!sec]- Read 7.7
> Some elements change structure with temperature. Pure iron is BCC (α) up to 912 °C, FCC (γ) to 1394 °C, then BCC (δ) until it melts at 1538 °C. Titanium changes from HCP to BCC at 882 °C. These changes make heat treatment possible.

## Key Terms

[[07 Definitions#Lattice|lattice]], [[07 Definitions#Motif|motif]], [[07 Definitions#Unit cell|unit cell]], [[07 Definitions#Lattice parameter|lattice parameter]], [[07 Definitions#Coordination number|coordination number]], [[07 Definitions#Atomic packing factor|atomic packing factor]], [[07 Definitions#Close-packed|close-packed]], [[07 Definitions#Interstitial site|interstitial site]], [[07 Definitions#Polymorphism|polymorphism]]

## Summary

Most metals pack as FCC, BCC or HCP, and the unit cell alone gives the coordination number, packing factor and density.

---
Worked problems are in [[07 Practice Questions]] and the chapter paper is [[07 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 7})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
