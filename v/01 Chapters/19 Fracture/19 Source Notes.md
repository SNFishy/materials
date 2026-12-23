---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "source"
tags: ["oc/ch19", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> **Source** [[19 Simple Notes|Simple]] [[19 Trainers|Trainers]] [[19 Derivations|Derivations]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Source Notes|◀ 18]] [[20 Source Notes|20 ▶]]

# 19 · Fracture

> [!lede]
> The full notes for chapter 19, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 19 · Source Notes
> Written for this site from a typical second-year materials course, checked against the MIT 3.11 module on fracture and the DOE handbook, with worked examples and exam links.
>
> **Read alongside:** Roylance, *Introduction to Fracture Mechanics* (MIT 3.11); DOE Material Science handbook, Module 4 (brittle fracture)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 19})
```

## Contents
[[#19.1 Ductile and brittle fracture|19.1]] · [[#19.2 Stress concentration|19.2]] · [[#19.3 Griffith's energy argument|19.3]] · [[#19.4 Fracture toughness|19.4]] · [[#19.5 Design against fracture|19.5]] · [[#19.6 Ductile–brittle transition|19.6]]

## 19.1 Ductile and brittle fracture

> [!sec]- Read 19.1
> **Ductile** fracture follows necking. Voids form at inclusions, grow and join; the surface shows a **cup and cone** and, under a microscope, **dimples**. **Brittle** fracture is fast with little plastic flow. It can run through grains (**transgranular cleavage**, shiny flat facets with river lines) or along boundaries (**intergranular**).


## 19.2 Stress concentration

> [!sec]- Read 19.2
> A notch or hole raises the local stress. For an elliptical hole of half-length $a$ and tip radius $\rho$, $\sigma_{max} = \sigma\left(1 + 2\sqrt{\frac a\rho}\right)$. For a circular hole ($a = \rho$) the factor is 3. Sharp cracks have huge factors, so rounding corners is one of the cheapest ways to make a part safer.


## 19.3 Griffith's energy argument

> [!sec]- Read 19.3
> A crack grows when the elastic energy released is at least the energy needed to make new surface. For a central crack of length $2a$ in plane stress, $\sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$. This works for glass. In metals plastic work $\gamma_p$ is much larger than $\gamma_s$, so the tougher form uses the **critical energy release rate** $G_c$: $\sigma_f = \sqrt{\frac{EG_c}{\pi a}}$.


## 19.4 Fracture toughness

> [!sec]- Read 19.4
> The **stress intensity factor** $K = Y\sigma\sqrt{\pi a}$ describes the stress near a crack tip. Fast fracture happens when $K$ reaches the **fracture toughness** $K_{Ic}$, in MPa m^½. $Y$ is a geometry factor: 1 for a central crack in a wide plate, 1.12 for an edge crack. Typical $K_{Ic}$: glass 0.7, alumina 3–5, PMMA about 1, aluminium alloys 20–45, steels 50–200.
>
> > [!example] Critical crack length
> > An aluminium alloy has $K_{Ic} = 30$ MPa m^½ and is stressed to 200 MPa with $Y = 1.12$. $a_c = \frac1\pi\left(\frac{30}{1.12\times200}\right)^2 = 5.7$ mm.


## 19.5 Design against fracture

> [!sec]- Read 19.5
> Any two of stress, crack size and toughness fix the third. Choose a safe stress for the largest crack that inspection could miss, or find how often to inspect. In a pressure vessel, **leak before break** means a crack grows through the wall and leaks before it is long enough to run.


## 19.6 Ductile–brittle transition

> [!sec]- Read 19.6
> BCC metals become brittle when cold, because it gets much harder for their dislocations to move. The **Charpy** test measures the energy to break a notched bar at different temperatures. The transition temperature is lowered by fine grains and low carbon, sulfur and phosphorus. Many wartime **Liberty ships** cracked in cold seas because of poor steel, welds without crack stoppers and sharp hatch corners. FCC metals usually show no transition.

## Key Terms

[[19 Definitions#Stress concentration factor|stress concentration factor]], [[19 Definitions#Fracture toughness|fracture toughness]], [[19 Definitions#Stress intensity factor|stress intensity factor]], [[19 Definitions#Energy release rate|energy release rate]], [[19 Definitions#Cleavage|cleavage]], [[19 Definitions#Intergranular fracture|intergranular fracture]], [[19 Definitions#Dimple|dimple]], [[19 Definitions#Charpy test|charpy test]], [[19 Definitions#Ductile–brittle transition temperature|ductile–brittle transition temperature]], [[19 Definitions#Leak before break|leak before break]]

## Summary

Materials break at stresses far below their bond strength because cracks concentrate stress, and toughness measures how well they resist this.

---
Worked problems are in [[19 Practice Questions]] and the chapter paper is [[19 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
