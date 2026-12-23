---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "simple"
tags: ["oc/ch20", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] **Simple** [[20 Trainers|Trainers]] [[20 Derivations|Derivations]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Simple Notes|◀ 19]] [[21 Simple Notes|21 ▶]]

# 20 · Fatigue and creep (simple)

> [!lede]
> Chapter 20 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 20})
```

> [!oneline] In one sentence
> Fatigue is damage by repetition; creep is damage by heat and time.

Bend a paper clip once and nothing happens; bend it twenty times and it snaps. That is fatigue. A lead pipe on an old church slowly sags over a century. That is creep. In both, a load that looks harmless wins in the end.

## Fatigue (20.1–20.4)
- Start, grow, snap: [[20 Definitions#Beach marks|beach marks]] show the growth.
- Many steels have a [[20 Definitions#Fatigue limit|fatigue limit]]; aluminium does not.
- [[20 Definitions#Miner's rule|Miner]]: add up $n/N$ until it reaches 1.

## Crack growth (20.5–20.6)
- [[20 Definitions#Paris law|Paris law]]: $da/dN = C\Delta K^m$.
- Smooth, compressed surfaces last longest.

## Creep (20.7–20.8)
- Matters above about 0.3–0.4 $T_m$.
- $\dot\varepsilon = A\sigma^ne^{-Q/RT}$.
- Larson–Miller links temperature and time.

## Common mistakes
- Using the stress amplitude where the range $\Delta\sigma$ is needed.
- Saying small grains are always good: for creep, large ones are better.

## Links to related chapters
- [[19 Simple Notes|19 · Fracture]]: the final fast break.
- [[18 Simple Notes|18 · Superalloys]]: metals built to resist creep.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 20})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
