---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 3
page: "flashcards"
tags: ["oc/ch03", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Trainers|Trainers]] [[03 Derivations|Derivations]] **Flashcards** [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Flashcards|◀ 2]] [[04 Flashcards|4 ▶]]

# 3 · Flashcards

> [!lede]
> 58 flashcards for chapter 3. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch03/definitions
Define: Yield point::The stress at which a material starts to deform plastically with little increase in load.
Define: Proof stress::The stress that leaves a stated permanent strain, usually 0.2%.
Define: Ductile::Able to undergo large plastic deformation before fracture.
Define: Brittle::Fracturing with little or no plastic deformation.
Define: Toughness::The energy a material absorbs per unit volume before fracture.
Define: Hardness::Resistance to indentation or scratching.
Define: Hysteresis::The difference between loading and unloading curves; the loop area is energy lost per cycle.
Define: Necking::The local thinning of a ductile sample that starts at the ultimate tensile strength.
Define: True stress::The force divided by the actual cross-sectional area at that moment.
Define: Work hardening::The increase in yield stress caused by plastic deformation.

## Name the term
#flashcards/oc/ch03/terms
Which term means: The stress at which a material starts to deform plastically with little increase in load.::Yield point
Which term means: The stress that leaves a stated permanent strain, usually 0.2%.::Proof stress
Which term means: Able to undergo large plastic deformation before fracture.::Ductile
Which term means: Fracturing with little or no plastic deformation.::Brittle
Which term means: The energy a material absorbs per unit volume before fracture.::Toughness
Which term means: Resistance to indentation or scratching.::Hardness
Which term means: The difference between loading and unloading curves; the loop area is energy lost per cycle.::Hysteresis
Which term means: The local thinning of a ductile sample that starts at the ultimate tensile strength.::Necking
Which term means: The force divided by the actual cross-sectional area at that moment.::True stress
Which term means: The increase in yield stress caused by plastic deformation.::Work hardening

## Equations
#flashcards/oc/ch03/equations
Write the equation for: Percentage elongation::$\%EL = \frac{L_f - L_0}{L_0}\times100$
In $\%EL = \frac{L_f - L_0}{L_0}\times100$, what does each symbol mean?::$L_f$ = length at fracture, $L_0$ = original gauge length.
When do you use: Percentage elongation?::Use it to compare ductility.
Write the equation for: True stress::$\sigma_t = \sigma(1+\varepsilon)$
In $\sigma_t = \sigma(1+\varepsilon)$, what does each symbol mean?::$\sigma_t$ = true stress, $\sigma$ = engineering stress, $\varepsilon$ = engineering strain.
When do you use: True stress?::Use it only before necking starts.
Write the equation for: True strain::$\varepsilon_t = \ln(1+\varepsilon)$
In $\varepsilon_t = \ln(1+\varepsilon)$, what does each symbol mean?::$\varepsilon_t$ = true strain.
When do you use: True strain?::Use it only before necking starts.
Write the equation for: Power-law hardening::$\sigma_t = K\varepsilon_t^{\,n}$
In $\sigma_t = K\varepsilon_t^{\,n}$, what does each symbol mean?::$K$ = strength coefficient, $n$ = strain-hardening exponent.
When do you use: Power-law hardening?::Use it for the plastic region up to necking.

## Key facts
#flashcards/oc/ch03/facts
What does the gradient of the straight part give?::The Young modulus.
What does the area under the whole curve give?::Energy absorbed per unit volume (toughness).
What is the 0.2% proof stress?::The stress that leaves a permanent strain of 0.002.
At what true strain does a power-law metal neck?::When $\varepsilon_t = n$.
What is the area of a rubber hysteresis loop?::Energy per unit volume lost as heat in each cycle.
Which way does a metal unload after yielding?::Along a line parallel to the elastic line.
Name a brittle and a ductile material.::Glass is brittle; copper is ductile.

## Explain why
#flashcards/oc/ch03/why
Why does the engineering stress fall after the ultimate tensile strength?::A neck forms, so the real area gets smaller and the load needed falls. Engineering stress still divides by the original area, so it goes down even though the true stress rises.
Why do engineers prefer ductile materials for structures?::They deform plastically before breaking. This gives a visible warning, absorbs energy and lets high local stresses spread out.
Why does glass break at a low stress in tension?::It has tiny surface cracks that concentrate the stress. It cannot deform plastically to blunt them, so a crack runs straight through.

## True or false
#flashcards/oc/ch03/truefalse
True or false: A strong material is always tough.::False. It may absorb little energy if it is brittle.
True or false: Rubber obeys Hooke's law up to breaking.::False. Its curve is S-shaped.
True or false: True stress is larger than engineering stress in tension.::True. The real area is smaller than the original one.
True or false: Cast iron is more brittle than mild steel.::True. It breaks with little plastic strain.

## Quick questions
#flashcards/oc/ch03/mcq
A material has a steep straight line that ends suddenly in fracture. It is::stiff and brittle (Steep means stiff; no plastic region means brittle.)
Which quantity is the area of the loop for rubber?::energy per unit volume lost each cycle (Loading work minus the work recovered.)
A metal is loaded past yield, unloaded and loaded again. Compared with the first loading its yield stress is::higher (It has work-hardened.)
At the start of necking in a tensile test::the load is at its maximum (The UTS is the maximum load divided by the original area.)

## Cause and effect
#flashcards/oc/ch03/cause
What does this lead to: A curve has a large area beneath it?::The material is tough
What does this lead to: A curve has a steep initial gradient?::The material is stiff
What does this lead to: A neck forms?::The engineering stress falls while the true stress rises
What does this lead to: Rubber is stretched and released many times?::It warms up

## Common mistakes
#flashcards/oc/ch03/mistakes
What is wrong with: "After the UTS the metal itself becomes weaker."::The neck is thinner; the true stress is still rising.
What is wrong with: "Toughness is the maximum stress."::That is strength. Toughness is the energy absorbed, the area under the curve.
What is wrong with: "Hard materials are always tough."::Glass and alumina are hard but brittle.

## Sequences
#flashcards/oc/ch03/order
Put in order: Life of a ductile metal in a tensile test::Elastic stretching in proportion to the load → Limit of proportionality is passed → Yield begins → Uniform plastic deformation with work hardening → Maximum load is reached → A neck forms → Fracture

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
