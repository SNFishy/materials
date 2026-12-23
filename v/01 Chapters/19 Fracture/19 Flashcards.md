---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 19
page: "flashcards"
tags: ["oc/ch19", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Trainers|Trainers]] [[19 Derivations|Derivations]] **Flashcards** [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Flashcards|◀ 18]] [[20 Flashcards|20 ▶]]

# 19 · Flashcards

> [!lede]
> 62 flashcards for chapter 19. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch19/definitions
Define: Stress concentration factor::The ratio of the maximum local stress to the applied stress.
Define: Fracture toughness::The critical stress intensity factor $K_{Ic}$ at which a crack runs in plane strain.
Define: Stress intensity factor::The quantity $K = Y\sigma\sqrt{\pi a}$ that sets the stress near a crack tip.
Define: Energy release rate::The elastic energy released per unit area of crack growth.
Define: Cleavage::Brittle fracture along particular crystal planes.
Define: Intergranular fracture::Fracture that follows grain boundaries.
Define: Dimple::A cup-shaped hollow on a ductile fracture surface left by a void.
Define: Charpy test::An impact test that measures the energy to break a notched bar.
Define: Ductile–brittle transition temperature::The temperature below which a material fractures in a brittle way.
Define: Leak before break::A design in which a crack passes through the wall and leaks before fast fracture.

## Name the term
#flashcards/oc/ch19/terms
Which term means: The ratio of the maximum local stress to the applied stress.::Stress concentration factor
Which term means: The critical stress intensity factor $K_{Ic}$ at which a crack runs in plane strain.::Fracture toughness
Which term means: The quantity $K = Y\sigma\sqrt{\pi a}$ that sets the stress near a crack tip.::Stress intensity factor
Which term means: The elastic energy released per unit area of crack growth.::Energy release rate
Which term means: Brittle fracture along particular crystal planes.::Cleavage
Which term means: Fracture that follows grain boundaries.::Intergranular fracture
Which term means: A cup-shaped hollow on a ductile fracture surface left by a void.::Dimple
Which term means: An impact test that measures the energy to break a notched bar.::Charpy test
Which term means: The temperature below which a material fractures in a brittle way.::Ductile–brittle transition temperature
Which term means: A design in which a crack passes through the wall and leaks before fast fracture.::Leak before break

## Equations
#flashcards/oc/ch19/equations
Write the equation for: Stress at an elliptical hole::$\sigma_{max} = \sigma\left(1 + 2\sqrt{\frac a\rho}\right)$
In $\sigma_{max} = \sigma\left(1 + 2\sqrt{\frac a\rho}\right)$, what does each symbol mean?::$\sigma_{max}$ = largest stress at the hole, $\sigma$ = applied stress, $a$ = half-length of the hole, $\rho$ = radius of the tip.
When do you use: Stress at an elliptical hole?::Use it for a hole in a wide plate.
Write the equation for: Griffith equation::$\sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$
In $\sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$, what does each symbol mean?::$\sigma_f$ = fracture stress, $\gamma_s$ = surface energy, $a$ = half-length of an internal crack.
When do you use: Griffith equation?::Use it for ideally brittle solids in plane stress.
Write the equation for: Stress intensity factor::$K = Y\sigma\sqrt{\pi a}$
In $K = Y\sigma\sqrt{\pi a}$, what does each symbol mean?::$K$ = stress intensity factor, $Y$ = geometry factor, $\sigma$ = applied stress, $a$ = crack length (half-length if internal).
When do you use: Stress intensity factor?::Use it to predict fast fracture when $K = K_{Ic}$.
Write the equation for: Critical crack length::$a_c = \frac1\pi\left(\frac{K_{Ic}}{Y\sigma}\right)^2$
In $a_c = \frac1\pi\left(\frac{K_{Ic}}{Y\sigma}\right)^2$, what does each symbol mean?::$a_c$ = critical crack length, $K_{Ic}$ = fracture toughness.
When do you use: Critical crack length?::Use it to set inspection limits.
Write the equation for: Toughness and energy::$K_{Ic}^2 = \frac{EG_c}{1 - \nu^2}$
In $K_{Ic}^2 = \frac{EG_c}{1 - \nu^2}$, what does each symbol mean?::$G_c$ = critical energy release rate, $\nu$ = Poisson's ratio.
When do you use: Toughness and energy?::Use it in plane strain; drop the $1-\nu^2$ for plane stress.

## Key facts
#flashcards/oc/ch19/facts
Stress concentration at a circular hole?::3.
Units of $K_{Ic}$?::MPa m^½.
$K_{Ic}$ of window glass?::About 0.7 MPa m^½.
Geometry factor for an edge crack?::1.12.
Sign of ductile fracture under a microscope?::Dimples.
Which metals show a ductile–brittle transition?::BCC metals.
What does the Charpy test measure?::Impact energy of a notched bar.
Leak before break needs what?::Critical crack length greater than the wall thickness.

## Explain why
#flashcards/oc/ch19/why
Why do real solids break at stresses far below their theoretical strength?::They contain cracks and flaws that concentrate the stress. At the crack tip the local stress reaches the bond strength although the average stress is low.
Why are metals much tougher than ceramics?::At a crack tip a metal deforms plastically. This absorbs a lot of energy and blunts the crack, while in a ceramic the crack stays sharp.
Why does steel become brittle in the cold but copper does not?::In BCC steel dislocation motion needs thermal help, so the yield stress rises sharply when cold until cleavage is easier. In FCC copper the yield stress depends little on temperature.

## True or false
#flashcards/oc/ch19/truefalse
True or false: A material with high strength always has high fracture toughness.::False. Within an alloy family, toughness usually falls as strength rises.
True or false: In $K = Y\sigma\sqrt{\pi a}$, $a$ is half the length of an internal crack.::True. For an edge crack it is the full depth.
True or false: Glass is weak because its bonds are weak.::False. Its bonds are strong; surface cracks make it weak.
True or false: Austenitic steel is used for liquid-gas tanks because it stays tough when cold.::True. It is FCC.

## Quick questions
#flashcards/oc/ch19/mcq
If the crack length is made four times larger, the fracture stress::halves ($\sigma_f \propto a^{-1/2}$.)
Shiny flat facets with river lines on a fracture surface show::cleavage (Brittle transgranular fracture.)
Which change lowers the ductile–brittle transition temperature of steel?::finer grains (Grain refinement improves both strength and toughness.)
Rounding the corner of a window in a pressurised aircraft::reduces the stress concentration (The Comet disasters showed why this matters.)

## Cause and effect
#flashcards/oc/ch19/cause
What does this lead to: The radius of a notch tip is made smaller?::The stress concentration rises
What does this lead to: A BCC steel is cooled well below its transition temperature?::It can cleave
What does this lead to: The crack length doubles?::The fracture stress falls by a factor of $\sqrt2$
What does this lead to: The wall of a vessel is thinner than the critical crack length?::It leaks before it breaks

## Common mistakes
#flashcards/oc/ch19/mistakes
What is wrong with: "$K_{Ic}$ is a stress."::It has units of stress times the square root of length.
What is wrong with: "A bigger, thicker part is always safer."::Thick sections are more likely to be in plane strain and less tough.
What is wrong with: "Any crack means the part must be scrapped at once."::If it is well below the critical length the part can be safe, with inspection.

## Sequences
#flashcards/oc/ch19/order
Put in order: Ductile fracture in a tensile test::A neck forms → Small voids open at inclusions → Voids grow under the stress → Voids join to make a central crack → The rim shears at about 45° to give a cup and cone

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
