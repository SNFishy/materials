---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 1
page: "flashcards"
tags: ["oc/ch01", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] [[01 Trainers|Trainers]] [[01 Derivations|Derivations]] **Flashcards** [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Flashcards|2 ▶]]

# 1 · Flashcards

> [!lede]
> 55 flashcards for chapter 1. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch01/definitions
Define: Density::Mass per unit volume of a material, $\rho = m/V$.
Define: Hooke's law::The extension is proportional to the force applied, up to the limit of proportionality.
Define: Stiffness::The force needed per unit extension, $k = F/\Delta L$.
Define: Limit of proportionality::The point beyond which force is no longer proportional to extension.
Define: Elastic limit::The largest load after which the object still returns to its original length.
Define: Elastic strain energy::The energy stored in a stretched or compressed object, recovered when it is unloaded.
Define: Alloy::A metal made of two or more elements, at least one of which is a metal.

## Name the term
#flashcards/oc/ch01/terms
Which term means: Mass per unit volume of a material, $\rho = m/V$.::Density
Which term means: The extension is proportional to the force applied, up to the limit of proportionality.::Hooke's law
Which term means: The force needed per unit extension, $k = F/\Delta L$.::Stiffness
Which term means: The point beyond which force is no longer proportional to extension.::Limit of proportionality
Which term means: The largest load after which the object still returns to its original length.::Elastic limit
Which term means: The energy stored in a stretched or compressed object, recovered when it is unloaded.::Elastic strain energy
Which term means: A metal made of two or more elements, at least one of which is a metal.::Alloy

## Equations
#flashcards/oc/ch01/equations
Write the equation for: Density::$\rho = \frac{m}{V}$
In $\rho = \frac{m}{V}$, what does each symbol mean?::$\rho$ = density, $m$ = mass, $V$ = volume.
When do you use: Density?::Use it to link the size of an object to its mass.
Write the equation for: Hooke's law::$F = k\,\Delta L$
In $F = k\,\Delta L$, what does each symbol mean?::$F$ = force, $k$ = stiffness of the spring, $\Delta L$ = extension.
When do you use: Hooke's law?::Use it below the limit of proportionality.
Write the equation for: Springs in parallel::$k = k_1 + k_2$
In $k = k_1 + k_2$, what does each symbol mean?::$k_1$ = stiffness of the first spring, $k_2$ = stiffness of the second spring.
When do you use: Springs in parallel?::Use it when both springs stretch by the same amount.
Write the equation for: Springs in series::$\frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2}$
In $\frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2}$, what does each symbol mean?::$k$ = combined stiffness.
When do you use: Springs in series?::Use it when both springs carry the same force.
Write the equation for: Elastic strain energy::$E = \tfrac12 F\Delta L = \tfrac12 k(\Delta L)^2$
In $E = \tfrac12 F\Delta L = \tfrac12 k(\Delta L)^2$, what does each symbol mean?::$E$ = energy stored, $F$ = final force.
When do you use: Elastic strain energy?::Use it only while Hooke's law holds; otherwise find the area under the graph.

## Key facts
#flashcards/oc/ch01/facts
Unit of density?::kg m⁻³.
Convert 7.85 g cm⁻³ to SI.::7850 kg m⁻³.
State Hooke's law.::Extension is proportional to force, up to the limit of proportionality.
Two identical springs in series: combined $k$?::Half of one spring's $k$.
Two identical springs in parallel: combined $k$?::Twice one spring's $k$.
What does the area under a force–extension graph give?::The work done stretching the object.
Difference between elastic limit and limit of proportionality?::Beyond the first, deformation is permanent; beyond the second, the graph is no longer straight.

## Explain why
#flashcards/oc/ch01/why
Why is the energy stored in a spring ½FΔL and not FΔL?::The force is not constant: it rises from zero to F as the spring stretches. The average force is half of F, so the work done is ½FΔL.
Why are springs in series less stiff than one spring alone?::Each spring carries the full load and each one stretches. The extensions add, so the same force gives a larger total extension.
Why is energy lost when a wire is stretched past its elastic limit?::Planes of atoms slide past each other during plastic deformation. That work is transferred to thermal energy and is not recovered on unloading.

## True or false
#flashcards/oc/ch01/truefalse
True or false: Density depends on the size of the object.::False. It is a property of the material.
True or false: The elastic limit is always exactly at the limit of proportionality.::False. It is usually slightly beyond it.
True or false: Springs in series carry the same force.::True. The extensions add, the force is shared by none of them.
True or false: The gradient of a force–extension graph is the stiffness.::True. $k = F/\Delta L$.

## Quick questions
#flashcards/oc/ch01/mcq
Which unit is correct for stiffness $k$?::N m⁻¹ ($k = F/\Delta L$, so newtons per metre.)
A spring stores 2 J when stretched by $x$. How much does it store when stretched by $2x$?::8 J ($E \propto x^2$, so doubling the extension gives four times the energy.)
Three identical springs of stiffness $k$ hang in parallel. The combined stiffness is::$3k$ (In parallel the stiffnesses add.)
An alloy is half copper and half zinc by volume. Its density is::the mean of the two densities (With equal volume fractions, $\rho = \frac12\rho_1 + \frac12\rho_2$.)

## Cause and effect
#flashcards/oc/ch01/cause
What does this lead to: Load a spring past its elastic limit?::It is permanently longer when unloaded
What does this lead to: Put a second identical spring in parallel?::The extension for the same load halves
What does this lead to: Put a second identical spring in series?::The extension for the same load doubles
What does this lead to: Double the extension of a Hookean spring?::The stored energy becomes four times larger

## Common mistakes
#flashcards/oc/ch01/mistakes
What is wrong with: "The energy stored in a spring is $F\Delta L$."::The force rises from zero, so it is $\frac12F\Delta L$.
What is wrong with: "A heavier object must have a higher density."::Density is mass per unit volume; a large object can be heavy with a low density.
What is wrong with: "Springs in series have $k = k_1 + k_2$."::That is parallel. In series the reciprocals add.

## Sequences
#flashcards/oc/ch01/order
Put in order: Measuring the stiffness of a spring::Hang the spring from a clamp beside a ruler → Record the unloaded length → Add masses one at a time and record each length → Calculate each extension and weight → Plot force against extension → Find the gradient of the straight part

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
