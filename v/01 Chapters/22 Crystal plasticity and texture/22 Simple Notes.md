---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "simple"
tags: ["oc/ch22", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] **Simple** [[22 Trainers|Trainers]] [[22 Derivations|Derivations]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Simple Notes|◀ 21]] [[23 Simple Notes|23 ▶]]

# 22 · Crystal plasticity and texture (simple)

> [!lede]
> Chapter 22 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 22})
```

> [!oneline] In one sentence
> A lump of metal is a crowd of crystals, each able to slide in only certain directions, and the crowd's strength is the average of their struggles.

One crystal slides like a pack of cards. In a real metal, thousands of tiny packs point in different directions and are glued together, so each has to change shape to suit its neighbours. That takes about three times the stress needed to make one well-placed pack slide.

## One crystal (22.1–22.2)
- Stage I easy, stage II steep, stage III softer.
- Force per length $= \tau b$; energy $\propto Gb^2$.

## Partials and sources (22.3–22.4)
- [[22 Definitions#Shockley partial|Partials]] with a stacking fault between them.
- Low [[22 Definitions#Stacking-fault energy|fault energy]]: hard cross-slip, strong hardening.
- [[22 Definitions#Frank–Read source|Frank–Read source]]: makes loops.

## Many crystals (22.5–22.7)
- [[22 Definitions#Taylor factor|Taylor factor]] $M \approx 3.06$.
- [[22 Definitions#Texture|Texture]] makes sheet directional.
- Von Mises and Tresca for combined stresses.

## Common mistakes
- Using the Schmid factor (0.5) where the Taylor factor is needed.
- Thinking pressure alone makes a metal yield.

## Links to related chapters
- [[11 Simple Notes|11 · Strengthening]]: the basics.
- [[27 Simple Notes|27 · Characterisation]]: EBSD and TEM.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
