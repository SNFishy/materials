---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "simple"
tags: ["oc/ch23", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] **Simple** [[23 Trainers|Trainers]] [[23 Derivations|Derivations]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Simple Notes|◀ 22]] [[24 Simple Notes|24 ▶]]

# 23 · Fracture mechanics (simple)

> [!lede]
> Chapter 23 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 23})
```

> [!oneline] In one sentence
> One number, $K$, tells you how hard the tip of any crack is being worked, whatever the shape of the part.

Weather forecasters boil the sky down to a pressure map. Fracture engineers boil a cracked part down to $K$. If $K$ is below the material's limit, the crack waits. If it reaches the limit, the crack runs.

## At the tip (23.1–23.2)
- $\sigma \propto 1/\sqrt r$.
- [[23 Definitions#Plastic zone|Plastic zone]] $\approx \frac1{2\pi}(K/\sigma_y)^2$ in thin sheet.

## Testing (23.3–23.4)
- Thick enough: $B \ge 2.5(K_{Ic}/\sigma_y)^2$.
- $G = K^2/E'$.

## Tough materials (23.5–23.6)
- [[23 Definitions#J-integral|J]] and [[23 Definitions#Crack-tip opening displacement|CTOD]] when plasticity is large.
- Rising [[23 Definitions#R-curve|R-curve]]: the crack gets harder to grow.

## Using it (23.7)
- Assume a flaw, predict growth, inspect in time.

## Common mistakes
- Quoting a thin-sheet toughness as $K_{Ic}$.
- Adding $K$ values from different modes directly.

## Links to related chapters
- [[19 Simple Notes|19 · Fracture]]: the starting point.
- [[25 Simple Notes|25 · Composites]]: fibre pull-out as a toughening method.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 23})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
