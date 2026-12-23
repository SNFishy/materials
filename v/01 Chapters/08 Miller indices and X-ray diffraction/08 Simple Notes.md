---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 8
page: "simple"
tags: ["oc/ch08", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] **Simple** [[08 Trainers|Trainers]] [[08 Derivations|Derivations]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Simple Notes|◀ 7]] [[09 Simple Notes|9 ▶]]

# 8 · Miller indices and X-ray diffraction (simple)

> [!lede]
> Chapter 8 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 8})
```

> [!oneline] In one sentence
> Miller indices are addresses for planes, and Bragg's law measures how far apart those planes are.

Shine X-rays at a crystal and you get bright reflections only at special angles, like the colours from the grooves of a CD. Each angle belongs to one set of planes. Measure the angles and you can name the structure and size the unit cell without ever seeing an atom.

## Naming (8.1–8.2)
- [[08 Definitions#Direction indices|Direction]] $[uvw]$; plane $(hkl)$; families $\langle\rangle$ and $\{\}$.
- Intercepts → reciprocals → whole numbers.

## Measuring (8.3–8.4)
- Cubic spacing $d = a/\sqrt{h^2+k^2+l^2}$.
- [[08 Definitions#Bragg's law|Bragg's law]] $n\lambda = 2d\sin\theta$.

## Patterns (8.5–8.6)
- BCC: $h+k+l$ even. FCC: all odd or all even.
- Wide peaks mean tiny crystals; a hump means amorphous.

## Common mistakes
- Using $2\theta$ from the graph in Bragg's law without halving it.
- Forgetting to take reciprocals of the intercepts.

## Links to related chapters
- [[07 Simple Notes|7 · Crystal structures]]: the cells being measured.
- [[27 Simple Notes|27 · Characterisation]]: XRD next to microscopes and spectroscopy.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 8})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
