---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "derivations"
tags: ["oc/ch11", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Trainers|Trainers]] **Derivations** [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Derivations|◀ 10]] [[12 Derivations|12 ▶]]

# 11 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 11, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Schmid's law

> [!given] Start
> A bar of area $A$ carries a force $F$. The slip-plane normal is at $\phi$ to the load.

1. The area of the slip plane is $A/\cos\phi$.
2. The component of force along the slip direction is $F\cos\lambda$.
3. The resolved shear stress is $\tau = \frac{F\cos\lambda}{A/\cos\phi}$.
4. Use $\sigma = F/A$.

> [!result] Result
> $\tau = \sigma\cos\phi\cos\lambda$

## Theoretical shear strength

> [!given] Start
> Planes a distance $h$ apart slide over atoms spaced $b$ apart.

1. Assume the stress varies as $\tau = \tau_{max}\sin\frac{2\pi x}{b}$.
2. For small $x$ this is $\tau \approx \tau_{max}\frac{2\pi x}{b}$.
3. Hooke's law for small shear gives $\tau = G\frac xh$.
4. Equate the two: $\tau_{max} = \frac{Gb}{2\pi h}$, and take $h \approx b$.

> [!result] Result
> $\tau_{max} \approx \frac{G}{2\pi}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
