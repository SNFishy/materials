---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "simple"
tags: ["oc/ch19", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] **Simple** [[19 Trainers|Trainers]] [[19 Derivations|Derivations]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Simple Notes|◀ 18]] [[20 Simple Notes|20 ▶]]

# 19 · Fracture (simple)

> [!lede]
> Chapter 19 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 19})
```

> [!oneline] In one sentence
> Things break where a crack squeezes the stress into a tiny space, so the size of the flaw matters as much as the size of the load.

Try to tear a plastic packet: impossible, until you find the little notch. The notch focuses your pull on a few atoms at its tip. Every solid has notches of its own, and toughness is how well it copes with them.

## How things break (19.1–19.2)
- Ductile: dimples, cup and cone. Brittle: flat, shiny, sudden.
- Round hole: stress ×3. Sharp crack: far more.

## Calculating (19.3–19.5)
- $K = Y\sigma\sqrt{\pi a}$; breaks when $K =$ [[19 Definitions#Fracture toughness|$K_{Ic}$]].
- Twice the crack length: strength falls by $\sqrt2$.
- [[19 Definitions#Leak before break|Leak before break]] is a safe design.

## Cold and brittle (19.6)
- BCC steel becomes brittle in the cold; FCC does not.
- Fine grains help.

## Common mistakes
- Using the full length $2a$ of a central crack in the formula.
- Mixing mm and m inside the square root.

## Links to related chapters
- [[20 Simple Notes|20 · Fatigue and creep]]: how cracks grow slowly first.
- [[23 Simple Notes|23 · Fracture mechanics]]: plastic zones and testing.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
