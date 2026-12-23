---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 2
page: "flashcards"
tags: ["oc/ch02", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Trainers|Trainers]] [[02 Derivations|Derivations]] **Flashcards** [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Flashcards|◀ 1]] [[03 Flashcards|3 ▶]]

# 2 · Flashcards

> [!lede]
> 55 flashcards for chapter 2. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch02/definitions
Define: Tensile stress::Force per unit cross-sectional area, $\sigma = F/A$.
Define: Tensile strain::Extension per unit original length, $\varepsilon = \Delta L/L$.
Define: Young modulus::The ratio of tensile stress to tensile strain below the limit of proportionality.
Define: Shear modulus::The ratio of shear stress to shear strain, $G = \tau/\gamma$.
Define: Poisson's ratio::Minus the sideways strain divided by the lengthways strain in a tensile test.
Define: Ultimate tensile strength::The maximum engineering stress a material can withstand.
Define: Strain energy density::Energy stored per unit volume, the area under the stress–strain graph.

## Name the term
#flashcards/oc/ch02/terms
Which term means: Force per unit cross-sectional area, $\sigma = F/A$.::Tensile stress
Which term means: Extension per unit original length, $\varepsilon = \Delta L/L$.::Tensile strain
Which term means: The ratio of tensile stress to tensile strain below the limit of proportionality.::Young modulus
Which term means: The ratio of shear stress to shear strain, $G = \tau/\gamma$.::Shear modulus
Which term means: Minus the sideways strain divided by the lengthways strain in a tensile test.::Poisson's ratio
Which term means: The maximum engineering stress a material can withstand.::Ultimate tensile strength
Which term means: Energy stored per unit volume, the area under the stress–strain graph.::Strain energy density

## Equations
#flashcards/oc/ch02/equations
Write the equation for: Tensile stress::$\sigma = \frac{F}{A}$
In $\sigma = \frac{F}{A}$, what does each symbol mean?::$\sigma$ = tensile stress, $F$ = force, $A$ = cross-sectional area.
When do you use: Tensile stress?::Use it to compare loads on samples of different size.
Write the equation for: Tensile strain::$\varepsilon = \frac{\Delta L}{L}$
In $\varepsilon = \frac{\Delta L}{L}$, what does each symbol mean?::$\varepsilon$ = tensile strain, $\Delta L$ = extension, $L$ = original length.
When do you use: Tensile strain?::Use it to compare extensions of samples of different length.
Write the equation for: Young modulus::$E = \frac{\sigma}{\varepsilon} = \frac{FL}{A\,\Delta L}$
In $E = \frac{\sigma}{\varepsilon} = \frac{FL}{A\,\Delta L}$, what does each symbol mean?::$E$ = Young modulus, $L$ = original length.
When do you use: Young modulus?::Use it in the straight part of the graph.
Write the equation for: Elastic energy per unit volume::$u = \tfrac12\sigma\varepsilon = \frac{\sigma^2}{2E}$
In $u = \tfrac12\sigma\varepsilon = \frac{\sigma^2}{2E}$, what does each symbol mean?::$u$ = energy stored per unit volume.
When do you use: Elastic energy per unit volume?::Use it in the linear region only.
Write the equation for: Isotropic elastic constants::$G = \frac{E}{2(1+\nu)}$
In $G = \frac{E}{2(1+\nu)}$, what does each symbol mean?::$G$ = shear modulus, $\nu$ = Poisson's ratio.
When do you use: Isotropic elastic constants?::Use it for a material with the same properties in all directions.

## Key facts
#flashcards/oc/ch02/facts
Unit of stress?::Pa (N m⁻²).
Unit of strain?::None: it is a ratio.
Young modulus of steel?::About 210 GPa.
Young modulus of aluminium?::About 70 GPa.
1 N mm⁻² in Pa?::$10^6$ Pa = 1 MPa.
Why use a long, thin wire to measure $E$?::It gives a larger, more measurable extension for a safe load.
Poisson's ratio of most metals?::About 0.3.

## Explain why
#flashcards/oc/ch02/why
Why is the Young modulus a property of the material and not of the sample?::It is stress divided by strain. Stress takes out the effect of area and strain takes out the effect of length, so the shape of the sample cancels.
Why does the diameter dominate the uncertainty in a Young modulus experiment?::The diameter is small, so its percentage uncertainty is large. It is squared when finding the area, which doubles that percentage uncertainty.
Why does a bar get thinner when it is stretched?::Atoms pulled apart lengthways are drawn closer together sideways to keep their bonds near the equilibrium length. The sideways contraction is described by Poisson's ratio.

## True or false
#flashcards/oc/ch02/truefalse
True or false: Strain is measured in metres.::False. It has no unit.
True or false: A stiffer material has a larger Young modulus.::True. It strains less for the same stress.
True or false: A material with a high modulus must also be strong.::False. Glass is as stiff as aluminium but breaks easily in tension.
True or false: $1$ MPa $= 1$ N mm⁻².::True. $10^6$ N m⁻² $= 1$ N per $10^{-6}$ m².

## Quick questions
#flashcards/oc/ch02/mcq
Two wires of the same steel have the same length; one has twice the diameter. Under the same load the thicker wire extends by::one quarter as much ($\Delta L \propto 1/A$ and $A \propto d^2$.)
The area under a linear stress–strain graph represents::energy per unit volume ($\frac12\sigma\varepsilon$ has units J m⁻³.)
Which material has the highest Young modulus?::diamond (About 1000 GPa, because of its strong, directional covalent bonds.)
A strain of 0.002 is the same as::0.2% (Multiply by 100.)

## Cause and effect
#flashcards/oc/ch02/cause
What does this lead to: Double the length of a loaded wire?::The extension doubles but the strain stays the same
What does this lead to: Double the cross-sectional area?::The stress halves
What does this lead to: Replace steel with aluminium of the same size?::The extension becomes about three times larger
What does this lead to: Halve the diameter at the same load?::The stress becomes four times larger

## Common mistakes
#flashcards/oc/ch02/mistakes
What is wrong with: "A longer wire of the same metal has a larger Young modulus."::The modulus is a material property; only the extension changes.
What is wrong with: "Strain is extension divided by the new length."::Engineering strain uses the original length.
What is wrong with: "The area of a wire is $\pi d^2$."::It is $\pi r^2 = \pi d^2/4$.

## Sequences
#flashcards/oc/ch02/order
Put in order: Measuring the Young modulus of a wire::Clamp a long thin wire and hang a small load to straighten it → Measure the diameter in several places with a micrometer → Measure the original length to the marker → Add loads and record the extension each time → Calculate the stress and strain for each load → Plot stress against strain → Take the gradient of the straight part

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
