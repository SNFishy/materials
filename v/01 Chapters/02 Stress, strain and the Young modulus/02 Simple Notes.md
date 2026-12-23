---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "simple"
tags: ["oc/ch02", "oc/simple"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] **Simple** [[02 Trainers|Trainers]] [[02 Derivations|Derivations]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Simple Notes|◀ 1]] [[03 Simple Notes|3 ▶]]

# 2 · Stress, strain and the Young modulus (simple)

> [!lede]
> Chapter 2 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 2})
```

> [!oneline] In one sentence
> Stress is force ÷ area, strain is stretch ÷ length, and the Young modulus is stress ÷ strain.

A thick rope is harder to stretch than a thin one made of the same stuff. Dividing force by area and stretch by length takes the size away, so you can compare the materials fairly. The Young modulus is the answer to "how stiff is this material?"

## Stress and strain (2.1–2.2)
- [[02 Definitions#Tensile stress|Stress]] $\sigma = F/A$ in Pa.
- [[02 Definitions#Tensile strain|Strain]] $\varepsilon = \Delta L/L$, no units.

## Young modulus (2.3–2.4)
- $E = \sigma/\varepsilon = FL/(A\Delta L)$.
- Steel 210 GPa, aluminium 70 GPa, polymers a few GPa.
- Long thin wire, micrometer for the diameter.

## Energy and shear (2.5–2.6)
- Energy per unit volume $= \frac12\sigma\varepsilon$.
- [[02 Definitions#Poisson's ratio|Poisson's ratio]]: how much it thins as it stretches.

## Common mistakes
- Using the diameter instead of the radius in $A = \pi r^2$.
- Forgetting to convert mm² to m² ($\times10^{-6}$).

## Links to related chapters
- [[03 Simple Notes|3 · Stress–strain curves]]: what happens after the straight part.
- [[04 Simple Notes|4 · Bonding and structure]]: why diamond is stiff and rubber is not.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 2})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
