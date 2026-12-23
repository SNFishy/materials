---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 6
page: "source"
tags: ["oc/ch06", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> **Source** [[06 Simple Notes|Simple]] [[06 Trainers|Trainers]] [[06 Derivations|Derivations]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Source Notes|◀ 5]] [[07 Source Notes|7 ▶]]

# 6 · Choosing materials

> [!lede]
> The full notes for chapter 6, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 6 · Source Notes
> Written for this site from A-level Design & Technology and Engineering content, extended with the standard materials-selection method taught in first-year engineering, with worked examples and exam links.
>
> **Read alongside:** try the Materials Chart lab; MIL-HDBK-5J for design values of aerospace alloys

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 6})
```

## Contents
[[#6.1 Function, limits, objective|6.1]] · [[#6.2 Specific properties|6.2]] · [[#6.3 Performance indices|6.3]] · [[#6.4 Factor of safety|6.4]] · [[#6.5 Cost, life cycle and the environment|6.5]]

## 6.1 Function, limits, objective

> [!sec]- Read 6.1
> Start by asking what the part must **do** (carry a load, conduct heat), which **limits** it must meet (does not melt, does not break, safe with food), and what should be made as small or large as possible: the **objective** (mass, cost, carbon footprint). First screen out materials that fail a limit, then rank what is left.


## 6.2 Specific properties

> [!sec]- Read 6.2
> For anything that moves, weight matters. The **specific stiffness** is $E/\rho$ and the **specific strength** is $\sigma/\rho$. Steel, aluminium, titanium and magnesium all have nearly the same specific stiffness, about 25–27 MJ kg⁻¹. That is why swapping steel for aluminium does not save weight in a simple tie rod designed for stiffness.


## 6.3 Performance indices

> [!sec]- Read 6.3
> Different shapes give different best combinations. For a light, stiff **tie** (pulled) maximise $E/\rho$. For a light, stiff **beam** (bent) with a cross-section that can grow in both directions, maximise $E^{1/2}/\rho$. For a light, stiff **panel**, maximise $E^{1/3}/\rho$. The lower the power on $E$, the more a low density helps, so aluminium, wood and CFRP win for beams and panels.
>
> > [!example] Steel or aluminium for a light, stiff beam?
> > With $E$ in GPa and $\rho$ in Mg m⁻³: steel $\sqrt{210}/7.85 = 1.85$; aluminium $\sqrt{70}/2.7 = 3.10$. The aluminium beam is lighter for the same stiffness.


## 6.4 Factor of safety

> [!sec]- Read 6.4
> The **factor of safety** is the failure stress divided by the working stress. It allows for uncertain loads, flaws, wear and variation between batches. Typical values run from about 1.5 in aircraft, where weight matters and loads are well known, to 5 or more for lifting gear.


## 6.5 Cost, life cycle and the environment

> [!sec]- Read 6.5
> The cheapest material per kilogram is not always the cheapest part. Compare **cost per part**, including making it. A **life-cycle assessment** adds up the effects of extracting, making, using and disposing of a product. Recycling aluminium takes only about 5% of the energy needed to make it from ore. For a car most of the energy is used while driving, so light materials can pay back their extra manufacturing energy.

## Key Terms

[[06 Definitions#Function|function]], [[06 Definitions#Constraint|constraint]], [[06 Definitions#Performance index|performance index]], [[06 Definitions#Specific stiffness|specific stiffness]], [[06 Definitions#Specific strength|specific strength]], [[06 Definitions#Factor of safety|factor of safety]], [[06 Definitions#Life-cycle assessment|life-cycle assessment]]

## Summary

A good choice comes from turning the job into limits and a performance index, then comparing materials on a chart.

---
Worked problems are in [[06 Practice Questions]] and the chapter paper is [[06 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 6})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
