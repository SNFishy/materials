---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 22
page: "flashcards"
tags: ["oc/ch22", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Trainers|Trainers]] [[22 Derivations|Derivations]] **Flashcards** [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Flashcards|◀ 21]] [[23 Flashcards|23 ▶]]

# 22 · Flashcards

> [!lede]
> 62 flashcards for chapter 22. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch22/definitions
Define: Cross-slip::The movement of a screw dislocation from one slip plane to another.
Define: Shockley partial::One of two dislocations into which a perfect FCC dislocation splits.
Define: Stacking-fault energy::The energy per unit area of a fault in the stacking of close-packed planes.
Define: Frank–Read source::A pinned dislocation segment that repeatedly bows out and releases loops.
Define: Taylor factor::The ratio of polycrystal yield stress to critical resolved shear stress, about 3.06 for random FCC.
Define: Texture::A preferred orientation of the grains in a polycrystal.
Define: Pole figure::A stereographic plot of how a chosen set of crystal planes is oriented in a sample.
Define: Von Mises stress::An equivalent stress based on distortion energy, compared with the tensile yield stress.
Define: Tresca criterion::The rule that yield occurs when the maximum shear stress reaches a critical value.
Define: Lankford r-value::The ratio of width strain to thickness strain in a sheet tensile test.

## Name the term
#flashcards/oc/ch22/terms
Which term means: The movement of a screw dislocation from one slip plane to another.::Cross-slip
Which term means: One of two dislocations into which a perfect FCC dislocation splits.::Shockley partial
Which term means: The energy per unit area of a fault in the stacking of close-packed planes.::Stacking-fault energy
Which term means: A pinned dislocation segment that repeatedly bows out and releases loops.::Frank–Read source
Which term means: The ratio of polycrystal yield stress to critical resolved shear stress, about 3.06 for random FCC.::Taylor factor
Which term means: A preferred orientation of the grains in a polycrystal.::Texture
Which term means: A stereographic plot of how a chosen set of crystal planes is oriented in a sample.::Pole figure
Which term means: An equivalent stress based on distortion energy, compared with the tensile yield stress.::Von Mises stress
Which term means: The rule that yield occurs when the maximum shear stress reaches a critical value.::Tresca criterion
Which term means: The ratio of width strain to thickness strain in a sheet tensile test.::Lankford r-value

## Equations
#flashcards/oc/ch22/equations
Write the equation for: Peach–Koehler force::$\frac FL = \tau b$
In $\frac FL = \tau b$, what does each symbol mean?::$F$ = force on the dislocation, $L$ = length of the line, $\tau$ = resolved shear stress, $b$ = Burgers vector length.
When do you use: Peach–Koehler force?::Use it for glide on the slip plane.
Write the equation for: Dislocation line energy::$U \approx \tfrac12Gb^2$
In $U \approx \tfrac12Gb^2$, what does each symbol mean?::$U$ = energy per unit length, $G$ = shear modulus.
When do you use: Dislocation line energy?::Use it as an estimate; a factor between ½ and 1 is common.
Write the equation for: Taylor relation for polycrystals::$\sigma_y = M\tau_c$
In $\sigma_y = M\tau_c$, what does each symbol mean?::$\sigma_y$ = yield stress of the polycrystal, $M$ = Taylor factor, $\tau_c$ = critical resolved shear stress.
When do you use: Taylor relation for polycrystals?::Use it with $M = 3.06$ for FCC without texture.
Write the equation for: Von Mises stress::$\sigma_{vM} = \sqrt{\tfrac12\left[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2\right]}$
In $\sigma_{vM} = \sqrt{\tfrac12\left[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2\right]}$, what does each symbol mean?::$\sigma_{vM}$ = von Mises stress, $\sigma_1$ = first principal stress.
When do you use: Von Mises stress?::Use it to predict yield of ductile metals.
Write the equation for: Tresca stress::$\sigma_T = \sigma_{max} - \sigma_{min}$
In $\sigma_T = \sigma_{max} - \sigma_{min}$, what does each symbol mean?::$\sigma_T$ = Tresca equivalent stress, $\sigma_{max}$ = largest principal stress, $\sigma_{min}$ = smallest principal stress.
When do you use: Tresca stress?::Use it for a slightly safer estimate of yield.

## Key facts
#flashcards/oc/ch22/facts
Taylor factor for random FCC?::About 3.06.
Burgers vector of a perfect FCC dislocation?::$\frac a2\langle110\rangle$.
Burgers vector of a perfect BCC dislocation?::$\frac a2\langle111\rangle$.
Burgers vector of a Shockley partial?::$\frac a6\langle112\rangle$.
What is Frank's rule?::A split is favourable if $b_1^2 > b_2^2 + b_3^2$.
Does aluminium have high or low stacking-fault energy?::High, so it cross-slips easily.
What does a high $r$-value mean?::The sheet resists thinning in deep drawing.
Does hydrostatic stress cause yield in metals?::No (for dense metals).

## Explain why
#flashcards/oc/ch22/why
Why does a metal with low stacking-fault energy work-harden strongly?::Its dislocations are split into widely spaced partials. These must come together before the dislocation can cross-slip, so obstacles are hard to avoid and dislocations pile up.
Why is the polycrystal yield stress larger than twice the critical resolved shear stress?::Most grains are not in the best orientation for slip. Each must also use several slip systems to stay joined to its neighbours, so a higher stress is needed.
Why does hydrostatic pressure not cause plastic flow?::It has no shear component on any plane. Dislocations move only under shear stress.

## True or false
#flashcards/oc/ch22/truefalse
True or false: A dislocation with a large Burgers vector has more energy.::True. Energy goes as $b^2$.
True or false: The Taylor factor can be less than 1.::False. It is at least 2 for cubic metals.
True or false: In pure shear the Tresca criterion predicts yield at a lower stress than von Mises.::True. $0.5\sigma_y$ against $0.577\sigma_y$.
True or false: Rolling usually leaves grain orientations random.::False. It produces a texture.

## Quick questions
#flashcards/oc/ch22/mcq
In pure uniaxial tension, von Mises and Tresca::give the same yield stress (Both are calibrated to the tensile test.)
A crystal is pulled exactly along [100]. The number of equally stressed FCC slip systems is::8 (Four systems have zero Schmid factor.)
Earing in deep-drawn cups is caused by::anisotropy in the plane of the sheet (It comes from texture.)
Halving the length of a Frank–Read source::doubles the stress to operate it ($\tau \approx Gb/L$.)

## Cause and effect
#flashcards/oc/ch22/cause
What does this lead to: Stacking-fault energy is lowered by alloying?::Partials separate more and cross-slip is harder
What does this lead to: A crystal has one favoured slip system?::It shows easy glide
What does this lead to: A sheet has strong planar anisotropy?::Deep-drawn cups have ears
What does this lead to: A Frank–Read source is shorter?::A higher stress is needed to operate it

## Common mistakes
#flashcards/oc/ch22/mistakes
What is wrong with: "A polycrystal yields at $2\tau_c$ because the best Schmid factor is 0.5."::Grains are constrained; the Taylor factor is about 3.06.
What is wrong with: "Von Mises stress can be negative."::It is a positive square root.
What is wrong with: "All dislocations cross-slip."::Only screw parts can.

## Sequences
#flashcards/oc/ch22/order
Put in order: Hardening of an FCC single crystal::Elastic loading → Slip starts on the primary system → Easy glide with little hardening → Secondary systems start and hardening is steep → Cross-slip becomes common and hardening falls

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
