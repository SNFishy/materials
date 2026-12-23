---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 12
page: "source"
tags: ["oc/ch12", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> **Source** [[12 Simple Notes|Simple]] [[12 Trainers|Trainers]] [[12 Derivations|Derivations]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Source Notes|◀ 11]] [[13 Source Notes|13 ▶]]

# 12 · Phase diagrams

> [!lede]
> The full notes for chapter 12, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 12 · Source Notes
> Written for this site from a typical first-year materials course, with worked examples and exam links.
>
> **Read alongside:** try the Phase Diagram lab; Averill & Eldredge §11.7 for single-component diagrams

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 12})
```

## Contents
[[#12.1 Phases and components|12.1]] · [[#12.2 Gibbs phase rule|12.2]] · [[#12.3 Reading a binary diagram|12.3]] · [[#12.4 Isomorphous systems|12.4]] · [[#12.5 Eutectic systems|12.5]] · [[#12.6 Other reactions|12.6]] · [[#12.7 Iron and carbon|12.7]]

## 12.1 Phases and components

> [!sec]- Read 12.1
> A **phase** is a region with uniform structure and composition. **Components** are the elements or compounds the system is made from. A **solid solution** is one phase even though it contains two elements. The **solubility limit** is the most solute a phase can hold; beyond it a second phase appears.


## 12.2 Gibbs phase rule

> [!sec]- Read 12.2
> At constant pressure $F = C - P + 1$, where $F$ is the number of **degrees of freedom**, $C$ of components and $P$ of phases. In a binary system one phase has $F = 2$; two phases have $F = 1$; three phases have $F = 0$, so three phases can coexist only at one fixed temperature and with fixed compositions.


## 12.3 Reading a binary diagram

> [!sec]- Read 12.3
> In a two-phase region draw a horizontal **tie line**. Its ends give the **compositions** of the two phases. The **lever rule** gives their amounts: the fraction of a phase is the length of the *opposite* arm divided by the whole line, e.g. $W_L = \frac{C_\alpha - C_0}{C_\alpha - C_L}$.
>
> > [!example] Lever rule
> > An alloy with 35% B at a temperature where liquid has 25% B and solid has 43% B. $W_L = \frac{43 - 35}{43 - 25} = 0.44$, so 44% is liquid and 56% solid.


## 12.4 Isomorphous systems

> [!sec]- Read 12.4
> Copper and nickel are completely soluble in each other in both liquid and solid. The diagram has a **liquidus** (above it all is liquid) and a **solidus** (below it all is solid), with a freezing range between. If cooling is too fast for diffusion, grain centres and edges have different compositions: **coring**. It can be removed by a homogenising anneal.


## 12.5 Eutectic systems

> [!sec]- Read 12.5
> In a **eutectic** reaction, one liquid freezes to two solids at a fixed temperature: L → α + β. The eutectic composition has the lowest melting point. In lead–tin it is 61.9 wt% Sn at 183 °C. A **hypoeutectic** alloy (less solute than the eutectic) forms primary α first; a **hypereutectic** one forms primary β. The remaining liquid then freezes as a fine layered eutectic mixture.


## 12.6 Other reactions

> [!sec]- Read 12.6
> | Name | On cooling |
> |---|---|
> | Eutectic | L → α + β |
> | Eutectoid | γ → α + β |
> | Peritectic | L + α → β |
> | Peritectoid | α + β → γ |


## 12.7 Iron and carbon

> [!sec]- Read 12.7
> The most important diagram is Fe–Fe₃C. **Ferrite** (α, BCC) holds at most 0.022 wt% C; **austenite** (γ, FCC) up to 2.14 wt% C; **cementite** Fe₃C has 6.70 wt% C. At 727 °C and 0.76 wt% C austenite transforms to **pearlite**, a layered mixture of ferrite and cementite. (Slightly different values, such as 0.77 or 0.8%, appear in some books.) Steels contain less than about 2% C; cast irons more. Cementite is metastable: given enough time it turns into iron and graphite.

## Key Terms

[[12 Definitions#Phase|phase]], [[12 Definitions#Component|component]], [[12 Definitions#Solubility limit|solubility limit]], [[12 Definitions#Tie line|tie line]], [[12 Definitions#Lever rule|lever rule]], [[12 Definitions#Liquidus|liquidus]], [[12 Definitions#Solidus|solidus]], [[12 Definitions#Eutectic reaction|eutectic reaction]], [[12 Definitions#Eutectoid reaction|eutectoid reaction]], [[12 Definitions#Pearlite|pearlite]], [[12 Definitions#Coring|coring]]

## Summary

A phase diagram shows which phases are stable at each temperature and composition, and the lever rule says how much of each.

---
Worked problems are in [[12 Practice Questions]] and the chapter paper is [[12 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 12})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
