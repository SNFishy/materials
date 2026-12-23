---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 7
page: "simple"
tags: ["oc/ch07", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] **Simple** [[07 Trainers|Trainers]] [[07 Derivations|Derivations]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Simple Notes|◀ 6]] [[08 Simple Notes|8 ▶]]

# 7 · Crystal structures and unit cells (simple)

> [!lede]
> Chapter 7 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 7})
```

> [!oneline] In one sentence
> A crystal is one small box of atoms repeated millions of times, and the box tells you almost everything.

Stack oranges in a crate and you naturally make the densest packing there is. Many metals do exactly that. Count the atoms in one repeating box, allow for sharing with the boxes next door, and you can work out the density of the whole metal.

## Building blocks (7.1)
- Crystal = [[07 Definitions#Lattice|lattice]] + [[07 Definitions#Motif|motif]].
- Corner atoms count ⅛, edge ¼, face ½, centre 1.

## FCC, BCC, HCP (7.2–7.3)
- FCC: 4 atoms, touches along the face diagonal, 0.74.
- BCC: 2 atoms, touches along the body diagonal, 0.68.
- HCP: same density as FCC, stacked ABAB.

## Using the cell (7.4–7.7)
- $\rho = nM/(V_cN_A)$.
- FCC has bigger holes than BCC, so it dissolves more carbon.
- Iron changes BCC → FCC at 912 °C.

## Common mistakes
- Forgetting to convert nm to m before cubing.
- Using the cube edge as twice the radius in FCC or BCC.

## Links to related chapters
- [[08 Simple Notes|8 · Miller indices]]: naming planes and directions.
- [[11 Simple Notes|11 · Dislocations]]: why FCC metals are ductile.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 7})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
