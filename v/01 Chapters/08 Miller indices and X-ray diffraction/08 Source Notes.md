---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 8
page: "source"
tags: ["oc/ch08", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> **Source** [[08 Simple Notes|Simple]] [[08 Trainers|Trainers]] [[08 Derivations|Derivations]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Source Notes|◀ 7]] [[09 Source Notes|9 ▶]]

# 8 · Miller indices and X-ray diffraction

> [!lede]
> The full notes for chapter 8, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 8 · Source Notes
> Written for this site from a typical first-year materials course, with worked examples and exam links.
>
> **Read alongside:** Averill & Eldredge §12.3 (X-ray diffraction); try the Unit Cell Viewer lab in plane mode

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 8})
```

## Contents
[[#8.1 Directions|8.1]] · [[#8.2 Planes|8.2]] · [[#8.3 Spacing and angles in cubic crystals|8.3]] · [[#8.4 Bragg's law|8.4]] · [[#8.5 Which peaks appear|8.5]] · [[#8.6 What a diffraction pattern tells you|8.6]]

## 8.1 Directions

> [!sec]- Read 8.1
> A direction $[uvw]$ is the vector from the origin in units of the cell edges, reduced to the smallest whole numbers. A negative index is written with a bar, $[\bar110]$. Angle brackets $\langle110\rangle$ mean the whole **family** of equivalent directions.


## 8.2 Planes

> [!sec]- Read 8.2
> To index a plane: find its intercepts on the axes in units of $a$, $b$, $c$; take **reciprocals**; clear fractions. A plane parallel to an axis has an intercept at infinity, so its index is 0. Round brackets $(hkl)$ mean one plane and curly brackets $\{hkl\}$ a family. If the plane passes through the origin, move the origin. In cubic crystals only, the direction $[hkl]$ is perpendicular to the plane $(hkl)$.
>
> > [!example] Index a plane
> > Intercepts at $x = \frac12a$, $y = b$, parallel to $z$. Reciprocals: 2, 1, 0. The plane is $(210)$.


## 8.3 Spacing and angles in cubic crystals

> [!sec]- Read 8.3
> Neighbouring $(hkl)$ planes are separated by $d_{hkl} = \frac{a}{\sqrt{h^2+k^2+l^2}}$. The angle between two directions follows from the dot product: $\cos\theta = \frac{u_1u_2 + v_1v_2 + w_1w_2}{\sqrt{u_1^2+v_1^2+w_1^2}\sqrt{u_2^2+v_2^2+w_2^2}}$. Low-index planes are widely spaced and densely packed.


## 8.4 Bragg's law

> [!sec]- Read 8.4
> X-rays reflected from parallel planes reinforce when the extra path is a whole number of wavelengths: $n\lambda = 2d\sin\theta$. Here $\theta$ is the angle between the beam and the **plane**, not the normal. Diffractometers plot intensity against $2\theta$. The most common source is Cu Kα, with $\lambda = 0.1542$ nm.


## 8.5 Which peaks appear

> [!sec]- Read 8.5
> Extra atoms in the cell cancel some reflections (**systematic absences**). Simple cubic shows all; **BCC** shows only planes with $h+k+l$ **even**; **FCC** only planes with $h, k, l$ **all odd or all even**. So the ratios of $\sin^2\theta$ for successive peaks run 2, 4, 6, 8… for BCC and 3, 4, 8, 11, 12… for FCC.


## 8.6 What a diffraction pattern tells you

> [!sec]- Read 8.6
> Peak positions give the lattice parameter and the phases present. Peak widths increase when crystallites are very small, as in the Scherrer equation $t = \frac{K\lambda}{\beta\cos\theta}$, with $K \approx 0.9$ and $\beta$ in radians. Changed intensities show **texture**. Shifted peaks show elastic strain or a change of composition. A broad hump shows an amorphous material.

## Key Terms

[[08 Definitions#Miller indices|miller indices]], [[08 Definitions#Direction indices|direction indices]], [[08 Definitions#Family of planes|family of planes]], [[08 Definitions#Interplanar spacing|interplanar spacing]], [[08 Definitions#Bragg's law|bragg's law]], [[08 Definitions#Systematic absence|systematic absence]], [[08 Definitions#Texture|texture]]

## Summary

Miller indices name planes and directions, and Bragg's law turns the angles of X-ray peaks into the spacing of those planes.

---
Worked problems are in [[08 Practice Questions]] and the chapter paper is [[08 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 8})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
