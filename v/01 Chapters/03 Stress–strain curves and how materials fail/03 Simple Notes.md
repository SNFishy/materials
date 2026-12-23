---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "simple"
tags: ["oc/ch03", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] **Simple** [[03 Trainers|Trainers]] [[03 Derivations|Derivations]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Simple Notes|◀ 2]] [[04 Simple Notes|4 ▶]]

# 3 · Stress–strain curves and how materials fail (simple)

> [!lede]
> Chapter 3 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 3})
```

> [!oneline] In one sentence
> The slope tells you stiffness, the height tells you strength, the length tells you ductility and the area tells you toughness.

Imagine pulling a paper clip, a glass rod and an elastic band. The clip bends and stays bent, the rod snaps, the band springs back. Their stress–strain curves are pictures of those three stories.

## Parts of the curve (3.1–3.2)
- Straight part, then [[03 Definitions#Yield point|yield]], then the peak ([[03 Definitions#Ultimate tensile strength|UTS]]), then fracture.
- No clear yield? Use the [[03 Definitions#Proof stress|0.2% proof stress]].

## Types of material (3.3–3.4)
- Ductile: long plastic region.
- Brittle: snaps with almost no plastic strain.
- Rubber: huge elastic strain, with [[03 Definitions#Hysteresis|hysteresis]].
- Area under the curve = [[03 Definitions#Toughness|toughness]].

## Necking and unloading (3.5–3.6)
- After the UTS a neck forms; true stress keeps rising.
- Unloading is parallel to the elastic line.

## Common mistakes
- Saying "strong" when you mean "stiff" or "tough".
- Thinking the metal gets weaker after the UTS: it is just getting thinner.

## Links to related chapters
- [[11 Simple Notes|11 · Dislocations and strengthening]]: why metals work-harden.
- [[19 Simple Notes|19 · Fracture]]: why brittle materials snap.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 3})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
