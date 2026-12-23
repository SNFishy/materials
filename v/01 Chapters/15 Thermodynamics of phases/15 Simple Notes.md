---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "simple"
tags: ["oc/ch15", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] **Simple** [[15 Trainers|Trainers]] [[15 Derivations|Derivations]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Simple Notes|◀ 14]] [[16 Simple Notes|16 ▶]]

# 15 · Thermodynamics of phases (simple)

> [!lede]
> Chapter 15 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 15})
```

> [!oneline] In one sentence
> Nature balances strong bonds against disorder, and temperature decides which one wins.

Think of a tidy bedroom and a messy one. Tidy takes effort but has everything in its best place (low energy); messy has far more ways to be (high entropy). Heat favours the mess. Materials choose solid or liquid, mixed or separate, by the same trade-off.

## Free energy (15.1–15.2)
- $G = H - TS$; the lowest $G$ is stable.
- [[15 Definitions#Undercooling|Undercooling]] gives a driving force $L\Delta T/T_m$.

## Mixing (15.3–15.4)
- Ideal: entropy only, always mixes.
- $\Omega > 0$: like atoms cluster, a [[15 Definitions#Miscibility gap|miscibility gap]] below $T_c = \Omega/2R$.

## Building diagrams (15.5–15.6)
- [[15 Definitions#Common tangent|Common tangent]] = compositions in equilibrium.
- [[15 Definitions#Spinodal decomposition|Spinodal]]: unmixing with no barrier.

## Common mistakes
- Thinking the lowest point of each curve gives the equilibrium compositions: the tangent points do.
- Forgetting that $\ln x$ is negative, so $\Delta S_{mix}$ is positive.

## Links to related chapters
- [[12 Simple Notes|12 · Phase diagrams]]: the maps these curves draw.
- [[16 Simple Notes|16 · Nucleation and growth]]: how fast the change happens.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
