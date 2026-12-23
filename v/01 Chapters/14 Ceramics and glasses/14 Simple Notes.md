---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "simple"
tags: ["oc/ch14", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] **Simple** [[14 Trainers|Trainers]] [[14 Derivations|Derivations]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Simple Notes|◀ 13]] [[15 Simple Notes|15 ▶]]

# 14 · Ceramics and glasses (simple)

> [!lede]
> Chapter 14 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 14})
```

> [!oneline] In one sentence
> A ceramic is only as strong as its worst crack, so you design with probabilities.

A china plate can last a century or break the first time you knock it. It depends on a scratch too small to see. That is why engineers don't ask "how strong is this ceramic?" but "what fraction would survive this stress?"

## Structure (14.1–14.2)
- Slip is hard, so ceramics are brittle.
- [[14 Definitions#Glass|Glass]]: no crystal order. Soda lowers the working temperature.

## Making and testing (14.3–14.4)
- [[14 Definitions#Sintering|Sintering]]: powder particles join by diffusion.
- Three-point bend: $\sigma = 3FL/(2bd^2)$.

## Reliability and toughness (14.5–14.6)
- $P_s = \exp[-(\sigma/\sigma_0)^m]$; high [[14 Definitions#Weibull modulus|$m$]] = consistent.
- Bigger parts are weaker.
- Surface compression or zirconia grains stop cracks.

## Common mistakes
- Thinking $\sigma_0$ is the average strength: 37% survive at $\sigma_0$.
- Forgetting the size effect.

## Links to related chapters
- [[19 Simple Notes|19 · Fracture]]: cracks and stress.
- [[10 Simple Notes|10 · Diffusion]]: what drives sintering forward.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
