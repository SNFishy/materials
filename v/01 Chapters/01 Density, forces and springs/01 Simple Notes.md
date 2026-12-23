---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "simple"
tags: ["oc/ch01", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] **Simple** [[01 Trainers|Trainers]] [[01 Derivations|Derivations]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Simple Notes|2 ▶]]

# 1 · Density, forces and springs (simple)

> [!lede]
> Chapter 1 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 1})
```

> [!oneline] In one sentence
> Density tells you how much mass is packed into a volume; stiffness tells you how hard something is to stretch.

Pull a spring gently and it stretches evenly: double the pull, double the stretch. Pull too hard and it stays longer for good. Everything in this chapter is about those two ideas, plus how heavy a material is for its size.

## Density (1.1–1.2)
- [[01 Definitions#Density|Density]] $\rho = m/V$, in kg m⁻³.
- 1 g cm⁻³ = 1000 kg m⁻³.
- Mixture: total mass ÷ total volume.

## Hooke's law (1.3–1.4)
- $F = k\Delta L$ up to the [[01 Definitions#Limit of proportionality|limit of proportionality]].
- Parallel springs: add $k$. Series springs: add $1/k$.

## Stored energy (1.5)
- Area under the force–extension graph.
- $E = \frac12 F\Delta L = \frac12 k(\Delta L)^2$ while Hooke's law holds.

## Common mistakes
- Averaging two densities by mass fraction instead of volume fraction.
- Using $E = F\Delta L$ and losing the ½.

## Links to related chapters
- [[02 Simple Notes|2 · Stress, strain and the Young modulus]]: the same ideas without the shape of the object.
- [[25 Simple Notes|25 · Composite theory]]: parallel and series, with fibres.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
