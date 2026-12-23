---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "source"
tags: ["oc/ch23", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> **Source** [[23 Simple Notes|Simple]] [[23 Trainers|Trainers]] [[23 Derivations|Derivations]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Source Notes|◀ 22]] [[24 Source Notes|24 ▶]]

# 23 · Fracture mechanics

> [!lede]
> The full notes for chapter 23, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 23 · Source Notes
> Written for this site from a typical third-year materials course, checked against Bower, *Applied Mechanics of Solids* (chapter 9) and the MIT 3.11 module, with worked examples and exam links.
>
> **Read alongside:** Bower, *Applied Mechanics of Solids* §9.3–9.5; Roylance, *Introduction to Fracture Mechanics* (MIT 3.11)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 23})
```

## Contents
[[#23.1 Crack-tip stress field|23.1]] · [[#23.2 The plastic zone|23.2]] · [[#23.3 Measuring $K_{Ic}$|23.3]] · [[#23.4 Energy release rate|23.4]] · [[#23.5 When plasticity is large|23.5]] · [[#23.6 R-curves and toughening|23.6]] · [[#23.7 Damage-tolerant design|23.7]]

## 23.1 Crack-tip stress field

> [!sec]- Read 23.1
> Close to the tip of a crack in an elastic solid, the stress always has the same form: ahead of the crack in mode I, $\sigma_{yy} = \frac{K_I}{\sqrt{2\pi r}}$. Only $K$ depends on the load and shape. There are three **modes**: I opening, II sliding, III tearing. Stress intensity factors for the same mode simply add.


## 23.2 The plastic zone

> [!sec]- Read 23.2
> The elastic stress would be infinite at $r = 0$, so metals yield there. The size of the plastic zone is about $r_p = \frac{1}{2\pi}\left(\frac K{\sigma_y}\right)^2$ in **plane stress** (thin sheet) and about one third of that in **plane strain** (thick section). Linear elastic fracture mechanics (**LEFM**) works only if this zone is small compared with the crack and the part.
>
> > [!example] Size of a plastic zone
> > $K = 30$ MPa m^½ and $\sigma_y = 400$ MPa. $r_p = \frac1{2\pi}\left(\frac{30}{400}\right)^2 = 0.90$ mm in plane stress.


## 23.3 Measuring $K_{Ic}$

> [!sec]- Read 23.3
> Toughness falls as thickness increases, then levels off at the plane-strain value $K_{Ic}$. For a valid test the thickness, crack length and remaining ligament must all be at least $2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2$. Specimens (compact tension or bend) are fatigue pre-cracked so that the tip is sharp.


## 23.4 Energy release rate

> [!sec]- Read 23.4
> $G$ is the energy released per unit area of crack advance. From the **compliance** $C = u/F$ of a specimen of thickness $B$, $G = \frac{F^2}{2B}\frac{dC}{da}$. It is linked to $K$ by $G = \frac{K^2}{E'}$, with $E' = E$ in plane stress and $\frac E{1-\nu^2}$ in plane strain.


## 23.5 When plasticity is large

> [!sec]- Read 23.5
> For tough materials LEFM fails. Two other measures are used. The **J-integral** is a path-independent energy measure that equals $G$ when the material is elastic. The **crack-tip opening displacement** (CTOD) is $\delta \approx \frac{K^2}{E\sigma_y}$ in plane stress.


## 23.6 R-curves and toughening

> [!sec]- Read 23.6
> In some materials resistance rises as the crack grows: an **R-curve**. Then a crack is unstable only when $G \ge R$ and $\frac{dG}{da} \ge \frac{dR}{da}$. The rise can come from crack bridging, fibre pull-out, transformation or microcracking behind or around the tip.


## 23.7 Damage-tolerant design

> [!sec]- Read 23.7
> Assume the part contains a crack just too small for inspection to find. Calculate its growth with the Paris law to the critical length, and inspect at least twice in that time. Methods of **non-destructive testing** include dye penetrant, magnetic particle, eddy current, ultrasonic and X-ray inspection. Reliability is described by a **probability of detection** curve.

## Key Terms

[[23 Definitions#Mode I|mode i]], [[23 Definitions#Plane strain|plane strain]], [[23 Definitions#Plane stress|plane stress]], [[23 Definitions#Plastic zone|plastic zone]], [[23 Definitions#Compliance|compliance]], [[23 Definitions#J-integral|j-integral]], [[23 Definitions#Crack-tip opening displacement|crack-tip opening displacement]], [[23 Definitions#R-curve|r-curve]], [[23 Definitions#Damage tolerance|damage tolerance]], [[23 Definitions#Non-destructive testing|non-destructive testing]]

## Summary

Stress fields, plastic zones and energy release turn crack behaviour into numbers that can be measured and designed with.

---
Worked problems are in [[23 Practice Questions]] and the chapter paper is [[23 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 23})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
