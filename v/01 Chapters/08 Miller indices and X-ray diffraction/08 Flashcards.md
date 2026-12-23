---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 8
page: "flashcards"
tags: ["oc/ch08", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Trainers|Trainers]] [[08 Derivations|Derivations]] **Flashcards** [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Flashcards|◀ 7]] [[09 Flashcards|9 ▶]]

# 8 · Flashcards

> [!lede]
> 53 flashcards for chapter 8. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch08/definitions
Define: Miller indices::Three integers $(hkl)$ found from the reciprocals of a plane's intercepts on the crystal axes.
Define: Direction indices::The smallest whole-number components $[uvw]$ of a vector along a crystal direction.
Define: Family of planes::All the planes equivalent by symmetry, written $\{hkl\}$.
Define: Interplanar spacing::The perpendicular distance between neighbouring parallel planes of the same indices.
Define: Bragg's law::The condition $n\lambda = 2d\sin\theta$ for constructive interference from crystal planes.
Define: Systematic absence::A reflection with zero intensity because waves from atoms in the cell cancel.
Define: Texture::A non-random distribution of grain orientations.

## Name the term
#flashcards/oc/ch08/terms
Which term means: Three integers $(hkl)$ found from the reciprocals of a plane's intercepts on the crystal axes.::Miller indices
Which term means: The smallest whole-number components $[uvw]$ of a vector along a crystal direction.::Direction indices
Which term means: All the planes equivalent by symmetry, written $\{hkl\}$.::Family of planes
Which term means: The perpendicular distance between neighbouring parallel planes of the same indices.::Interplanar spacing
Which term means: The condition $n\lambda = 2d\sin\theta$ for constructive interference from crystal planes.::Bragg's law
Which term means: A reflection with zero intensity because waves from atoms in the cell cancel.::Systematic absence
Which term means: A non-random distribution of grain orientations.::Texture

## Equations
#flashcards/oc/ch08/equations
Write the equation for: Interplanar spacing, cubic::$d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}$
In $d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}$, what does each symbol mean?::$d_{hkl}$ = spacing of the planes, $a$ = lattice parameter.
When do you use: Interplanar spacing, cubic?::Use it for cubic crystals only.
Write the equation for: Bragg's law::$n\lambda = 2d\sin\theta$
In $n\lambda = 2d\sin\theta$, what does each symbol mean?::$\lambda$ = X-ray wavelength, $d$ = plane spacing, $\theta$ = angle between beam and plane, $n$ = order of the reflection.
When do you use: Bragg's law?::Use it to turn a peak angle into a spacing.
Write the equation for: Lattice parameter from a peak::$a = \frac{\lambda\sqrt{h^2+k^2+l^2}}{2\sin\theta}$
In $a = \frac{\lambda\sqrt{h^2+k^2+l^2}}{2\sin\theta}$, what does each symbol mean?::$a$ = lattice parameter.
When do you use: Lattice parameter from a peak?::Use it for a first-order peak of a cubic crystal.
Write the equation for: Scherrer equation::$t = \frac{K\lambda}{\beta\cos\theta}$
In $t = \frac{K\lambda}{\beta\cos\theta}$, what does each symbol mean?::$t$ = crystallite size, $\beta$ = extra peak width in radians, $K$ = shape factor of about 0.9.
When do you use: Scherrer equation?::Use it for crystallites smaller than about 100 nm.

## Key facts
#flashcards/oc/ch08/facts
What do round brackets $(hkl)$ mean?::One specific plane.
What do angle brackets $\langle uvw\rangle$ mean?::A family of equivalent directions.
Index of a plane parallel to the $z$ axis?::$l = 0$.
Reflection rule for BCC?::$h+k+l$ even.
Reflection rule for FCC?::$h$, $k$, $l$ all odd or all even.
First FCC peak?::111.
First BCC peak?::110.
Wavelength of Cu Kα?::0.1542 nm.

## Explain why
#flashcards/oc/ch08/why
Why are X-rays used to study crystals and not visible light?::Diffraction needs a wavelength close to the spacing of the planes, which is about 0.1 to 0.3 nm. Visible light has a wavelength over a thousand times longer.
Why does BCC show no 100 reflection?::Waves from the plane of body-centre atoms, halfway between the corner planes, are exactly half a wavelength out of step. They cancel the waves from the corner atoms.
Why do very small crystals give broad peaks?::There are too few planes to cancel completely the waves at angles slightly away from the Bragg angle. Some intensity is left on each side, so the peak is wide.

## True or false
#flashcards/oc/ch08/truefalse
True or false: In a cubic crystal [111] is perpendicular to (111).::True. This is true for cubic crystals only.
True or false: A plane with intercept at infinity has index 0.::True. $1/\infty = 0$.
True or false: A larger lattice parameter moves peaks to higher angles.::False. Larger $d$ means smaller $\sin\theta$.
True or false: An amorphous solid gives sharp peaks.::False. It gives broad humps.

## Quick questions
#flashcards/oc/ch08/mcq
A plane cuts the axes at $a$, $b$ and $c/2$. Its Miller indices are::(112) (Reciprocals of 1, 1, ½ are 1, 1, 2.)
Which reflection is absent for an FCC metal?::110 (1, 1, 0 are mixed odd and even.)
In Bragg's law $\theta$ is the angle between the beam and::the crystal plane (The detector sits at $2\theta$ to the incoming beam.)
Which cubic planes have the largest spacing?::{100} ($d$ falls as $h^2+k^2+l^2$ rises.)

## Cause and effect
#flashcards/oc/ch08/cause
What does this lead to: The sample is heated and expands?::Peaks move to lower angles
What does this lead to: Crystallites shrink to a few nanometres?::Peaks become broader
What does this lead to: The sample is a rolled sheet with texture?::The relative peak intensities change
What does this lead to: A second phase forms?::An extra set of peaks appears

## Common mistakes
#flashcards/oc/ch08/mistakes
What is wrong with: "The peak is at $2\theta = 40°$, so $\sin40°$ goes in Bragg's law."::Use $\theta = 20°$.
What is wrong with: "The plane with intercepts 1, 2, 3 is (123)."::Take reciprocals: $1, \frac12, \frac13$ gives (632).
What is wrong with: "$[hkl]$ is always normal to $(hkl)$."::Only in cubic crystals.

## Sequences
#flashcards/oc/ch08/order
Put in order: Indexing a cubic diffraction pattern::Read $2\theta$ for each peak → Halve each angle to get $\theta$ → Calculate $\sin^2\theta$ → Find the ratios to the first peak → Match the ratios to SC, BCC or FCC → Assign $hkl$ to each peak → Calculate the lattice parameter

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
