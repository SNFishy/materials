---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 10
page: "simple"
tags: ["oc/ch10", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] **Simple** [[10 Trainers|Trainers]] [[10 Derivations|Derivations]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Simple Notes|◀ 9]] [[11 Simple Notes|11 ▶]]

# 10 · Diffusion (simple)

> [!lede]
> Chapter 10 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 10})
```

> [!oneline] In one sentence
> Atoms jiggle and hop at random, and the result is a slow spread from crowded to empty that heat makes much faster.

Put a drop of ink in still water and it spreads. The same happens inside solids, only far more slowly. Heat the solid and the atoms hop much more often, so a job that would take centuries at room temperature takes hours in a furnace.

## Mechanisms (10.1)
- [[10 Definitions#Vacancy diffusion|Vacancy]] (slow) and [[10 Definitions#Interstitial diffusion|interstitial]] (fast).

## Fick's laws (10.2, 10.4)
- Steady: $J = -D\,dc/dx$.
- Changing: use the error function solution.

## Rules of thumb (10.3, 10.5–10.6)
- $D = D_0e^{-Q/RT}$.
- Distance $\approx \sqrt{Dt}$: twice as far takes four times as long.
- Grain boundaries and surfaces are fast paths.

## Common mistakes
- Doubling the time to double the depth: it needs four times.
- Using °C in the Arrhenius equation.

## Links to related chapters
- [[16 Simple Notes|16 · Nucleation and growth]]: diffusion sets the pace.
- [[20 Simple Notes|20 · Fatigue and creep]]: diffusion lets hot metals flow.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 10})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
