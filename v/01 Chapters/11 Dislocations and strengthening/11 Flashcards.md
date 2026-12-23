---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 11
page: "flashcards"
tags: ["oc/ch11", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Trainers|Trainers]] [[11 Derivations|Derivations]] **Flashcards** [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Flashcards|◀ 10]] [[12 Flashcards|12 ▶]]

# 11 · Flashcards

> [!lede]
> 64 flashcards for chapter 11. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch11/definitions
Define: Slip::Plastic deformation by the movement of dislocations on crystal planes.
Define: Slip system::A slip plane together with a slip direction lying in it.
Define: Schmid factor::The product $\cos\phi\cos\lambda$ that converts applied stress to resolved shear stress.
Define: Critical resolved shear stress::The shear stress on a slip system at which slip begins.
Define: Hall–Petch relation::The rise of yield stress with the inverse square root of grain size.
Define: Solid-solution strengthening::Strengthening by solute atoms that strain the lattice and hinder dislocations.
Define: Precipitation hardening::Strengthening by a fine dispersion of particles formed by heat treatment.
Define: Recovery::The first stage of annealing, in which dislocations rearrange and internal stress falls.
Define: Recrystallisation::The formation of new strain-free grains in a deformed metal on heating.
Define: Overageing::Loss of strength when precipitates coarsen during prolonged ageing.
Define: Orowan bowing::The bending of dislocations between particles, leaving loops around them.

## Name the term
#flashcards/oc/ch11/terms
Which term means: Plastic deformation by the movement of dislocations on crystal planes.::Slip
Which term means: A slip plane together with a slip direction lying in it.::Slip system
Which term means: The product $\cos\phi\cos\lambda$ that converts applied stress to resolved shear stress.::Schmid factor
Which term means: The shear stress on a slip system at which slip begins.::Critical resolved shear stress
Which term means: The rise of yield stress with the inverse square root of grain size.::Hall–Petch relation
Which term means: Strengthening by solute atoms that strain the lattice and hinder dislocations.::Solid-solution strengthening
Which term means: Strengthening by a fine dispersion of particles formed by heat treatment.::Precipitation hardening
Which term means: The first stage of annealing, in which dislocations rearrange and internal stress falls.::Recovery
Which term means: The formation of new strain-free grains in a deformed metal on heating.::Recrystallisation
Which term means: Loss of strength when precipitates coarsen during prolonged ageing.::Overageing
Which term means: The bending of dislocations between particles, leaving loops around them.::Orowan bowing

## Equations
#flashcards/oc/ch11/equations
Write the equation for: Schmid's law::$\tau = \sigma\cos\phi\cos\lambda$
In $\tau = \sigma\cos\phi\cos\lambda$, what does each symbol mean?::$\tau$ = resolved shear stress, $\sigma$ = applied tensile stress, $\phi$ = angle between load and plane normal, $\lambda$ = angle between load and slip direction.
When do you use: Schmid's law?::Use it for single crystals.
Write the equation for: Hall–Petch equation::$\sigma_y = \sigma_0 + \frac{k_y}{\sqrt d}$
In $\sigma_y = \sigma_0 + \frac{k_y}{\sqrt d}$, what does each symbol mean?::$\sigma_y$ = yield stress, $\sigma_0$ = friction stress, $k_y$ = strengthening coefficient, $d$ = grain diameter.
When do you use: Hall–Petch equation?::Use it for grain sizes down to roughly 20 nm.
Write the equation for: Dislocation (Taylor) hardening::$\tau = \tau_0 + \alpha Gb\sqrt\rho$
In $\tau = \tau_0 + \alpha Gb\sqrt\rho$, what does each symbol mean?::$\alpha$ = constant of about 0.3, $G$ = shear modulus, $b$ = Burgers vector length, $\rho$ = dislocation density.
When do you use: Dislocation (Taylor) hardening?::Use it for work-hardened metals.
Write the equation for: Orowan stress::$\tau = \frac{Gb}{L}$
In $\tau = \frac{Gb}{L}$, what does each symbol mean?::$L$ = spacing between obstacles.
When do you use: Orowan stress?::Use it as an estimate for hard particles that dislocations cannot cut.
Write the equation for: Percentage cold work::$\%CW = \frac{A_0 - A}{A_0}\times100$
In $\%CW = \frac{A_0 - A}{A_0}\times100$, what does each symbol mean?::$A_0$ = original cross-sectional area, $A$ = final cross-sectional area.
When do you use: Percentage cold work?::Use it to describe how much a metal has been deformed.

## Key facts
#flashcards/oc/ch11/facts
Slip system of FCC metals?::{111}⟨110⟩.
How many slip systems does FCC have?::12.
Largest possible Schmid factor?::0.5.
Four strengthening mechanisms?::Grain refinement, solid solution, work hardening, precipitation.
Which one also improves toughness?::Grain refinement.
Three stages of annealing?::Recovery, recrystallisation, grain growth.
Three steps of age hardening?::Solution treat, quench, age.
What is overageing?::Precipitates coarsen and strength falls.

## Explain why
#flashcards/oc/ch11/why
Why does reducing the grain size make a metal stronger?::Neighbouring grains have different orientations, so dislocations cannot pass straight through a boundary and pile up there. Smaller grains have more boundary and shorter pile-ups, so a higher stress is needed.
Why does cold working make a metal harder but less ductile?::Deformation multiplies dislocations, which tangle and block one another. Slip becomes harder, so the yield stress rises, but there is less capacity left for further slip before fracture.
Why does strength pass through a peak during ageing?::At first more and larger precipitates form and block dislocations. With longer ageing they coarsen and the spacing between them grows, so dislocations bow between them more easily.

## True or false
#flashcards/oc/ch11/truefalse
True or false: Work hardening strengthens the atomic bonds.::False. It adds dislocations; the bonds are unchanged.
True or false: Smaller grains improve both strength and toughness.::True. The only common mechanism that does.
True or false: The Young modulus rises a lot with cold work.::False. It depends on bonding and hardly changes.
True or false: Slip occurs most easily on close-packed planes.::True. They are the most widely spaced and smoothest.

## Quick questions
#flashcards/oc/ch11/mcq
A crystal has $\phi = \lambda = 45°$. Its Schmid factor is::0.5 ($\cos^245° = 0.5$.)
The yield stress rises when the grain size is reduced because::grain boundaries block dislocations (Hall–Petch strengthening.)
During recrystallisation::new strain-free grains form (Strength falls and ductility returns.)
Zinc single crystals are less ductile in most orientations than copper because HCP has::fewer slip systems (Only three easy basal systems.)

## Cause and effect
#flashcards/oc/ch11/cause
What does this lead to: The grain size is divided by four?::The Hall–Petch term doubles
What does this lead to: An alloy is aged too long?::Its precipitates coarsen and it softens
What does this lead to: A cold-worked metal is heated above its recrystallisation temperature?::It becomes soft and ductile
What does this lead to: The dislocation density rises?::The metal becomes stronger

## Common mistakes
#flashcards/oc/ch11/mistakes
What is wrong with: "The Schmid factor can be as high as 1."::The maximum is 0.5.
What is wrong with: "The Hall–Petch term is proportional to $d$."::It is proportional to $d^{-1/2}$.
What is wrong with: "Precipitates harden most when they are as large as possible."::Fine, closely spaced particles harden most.

## Sequences
#flashcards/oc/ch11/order
Put in order: Annealing a cold-worked metal::Metal is cold-worked and full of dislocations → Recovery relaxes internal stress → New strain-free grains nucleate → New grains replace the deformed ones → Grains grow larger if heating goes on

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
