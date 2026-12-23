---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 23
page: "flashcards"
tags: ["oc/ch23", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Trainers|Trainers]] [[23 Derivations|Derivations]] **Flashcards** [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Flashcards|◀ 22]] [[24 Flashcards|24 ▶]]

# 23 · Flashcards

> [!lede]
> 61 flashcards for chapter 23. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch23/definitions
Define: Mode I::Opening of a crack by tension perpendicular to its plane.
Define: Plane strain::A state with no strain through the thickness, typical of thick sections.
Define: Plane stress::A state with no stress through the thickness, typical of thin sheet.
Define: Plastic zone::The region of yielded material around a crack tip.
Define: Compliance::The displacement per unit load of a specimen.
Define: J-integral::A path-independent integral giving the energy release rate for a non-linear elastic material.
Define: Crack-tip opening displacement::The distance between the crack faces at the original tip position.
Define: R-curve::A plot of crack-growth resistance against crack extension.
Define: Damage tolerance::Design that assumes flaws exist and ensures they are found before they become critical.
Define: Non-destructive testing::Inspection for flaws without harming the part.

## Name the term
#flashcards/oc/ch23/terms
Which term means: Opening of a crack by tension perpendicular to its plane.::Mode I
Which term means: A state with no strain through the thickness, typical of thick sections.::Plane strain
Which term means: A state with no stress through the thickness, typical of thin sheet.::Plane stress
Which term means: The region of yielded material around a crack tip.::Plastic zone
Which term means: The displacement per unit load of a specimen.::Compliance
Which term means: A path-independent integral giving the energy release rate for a non-linear elastic material.::J-integral
Which term means: The distance between the crack faces at the original tip position.::Crack-tip opening displacement
Which term means: A plot of crack-growth resistance against crack extension.::R-curve
Which term means: Design that assumes flaws exist and ensures they are found before they become critical.::Damage tolerance
Which term means: Inspection for flaws without harming the part.::Non-destructive testing

## Equations
#flashcards/oc/ch23/equations
Write the equation for: Crack-tip stress::$\sigma_{yy} = \frac{K_I}{\sqrt{2\pi r}}$
In $\sigma_{yy} = \frac{K_I}{\sqrt{2\pi r}}$, what does each symbol mean?::$\sigma_{yy}$ = opening stress ahead of the crack, $K_I$ = mode I stress intensity factor, $r$ = distance from the tip.
When do you use: Crack-tip stress?::Use it close to the tip but outside the plastic zone.
Write the equation for: Plastic zone in plane stress::$r_p = \frac{1}{2\pi}\left(\frac{K}{\sigma_y}\right)^2$
In $r_p = \frac{1}{2\pi}\left(\frac{K}{\sigma_y}\right)^2$, what does each symbol mean?::$r_p$ = plastic zone size, $\sigma_y$ = yield stress.
When do you use: Plastic zone in plane stress?::Use it for thin sheet; divide by 3 for plane strain.
Write the equation for: Thickness for a valid test::$B \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2$
In $B \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2$, what does each symbol mean?::$B$ = specimen thickness, $K_{Ic}$ = plane-strain fracture toughness.
When do you use: Thickness for a valid test?::Use it to check that a toughness value is plane strain.
Write the equation for: Energy release rate from compliance::$G = \frac{F^2}{2B}\frac{dC}{da}$
In $G = \frac{F^2}{2B}\frac{dC}{da}$, what does each symbol mean?::$G$ = energy release rate, $F$ = load, $C$ = compliance, $a$ = crack length.
When do you use: Energy release rate from compliance?::Use it to measure toughness without a stress analysis.
Write the equation for: Crack-tip opening displacement::$\delta = \frac{K^2}{E\sigma_y}$
In $\delta = \frac{K^2}{E\sigma_y}$, what does each symbol mean?::$\delta$ = crack-tip opening displacement, $E$ = Young modulus.
When do you use: Crack-tip opening displacement?::Use it as a plane-stress estimate.

## Key facts
#flashcards/oc/ch23/facts
How does stress vary with distance from a crack tip?::As $1/\sqrt r$.
Three modes of cracking?::I opening, II sliding, III tearing.
Which has the larger plastic zone: plane stress or plane strain?::Plane stress (about 3 times).
Thickness rule for valid $K_{Ic}$?::$B \ge 2.5(K_{Ic}/\sigma_y)^2$.
Link between $G$ and $K$ in plane stress?::$G = K^2/E$.
What does a rising R-curve mean?::Resistance increases as the crack grows.
Name three NDT methods.::Ultrasonic, dye penetrant, eddy current (also X-ray, magnetic particle).

## Explain why
#flashcards/oc/ch23/why
Why does fracture toughness fall as a plate is made thicker?::In a thick plate the material at the crack tip cannot contract sideways, giving plane strain and high triaxial stress. The plastic zone is smaller, so less energy is absorbed.
Why must toughness specimens be fatigue pre-cracked?::A machined notch has a blunt tip and would give a falsely high toughness. Fatigue makes a naturally sharp crack like those in service.
Why can cracks in a material with a rising R-curve grow stably?::Bridging or transformation behind the tip raises the resistance as the crack extends. The driving force must rise faster than the resistance before the crack runs away.

## True or false
#flashcards/oc/ch23/truefalse
True or false: Two mode I stress intensity factors from different loads can be added.::True. The fields are linear and have the same form.
True or false: $K_{Ic}$ depends on specimen thickness.::False. The plane-strain value does not; that is why the thickness rule exists.
True or false: The J-integral equals $G$ for a linear elastic material.::True. It extends the idea to non-linear behaviour.
True or false: A high yield stress makes it easier to get a valid $K_{Ic}$ test.::True. The required thickness falls.

## Quick questions
#flashcards/oc/ch23/mcq
If the yield stress is doubled at the same $K$, the plastic zone size::falls to a quarter ($r_p \propto \sigma_y^{-2}$.)
LEFM is valid when::the plastic zone is small compared with the crack and the part (Otherwise use $J$ or CTOD.)
Which method finds surface cracks in a non-magnetic, non-conducting ceramic?::dye penetrant (Magnetic and eddy-current methods need metals.)
In plane strain $G$ equals::$K^2(1-\nu^2)/E$ ($E' = E/(1-\nu^2)$.)

## Cause and effect
#flashcards/oc/ch23/cause
What does this lead to: A specimen is too thin?::The measured toughness is higher than $K_{Ic}$
What does this lead to: The yield stress is raised at the same $K$?::The plastic zone becomes smaller
What does this lead to: Fibres bridge the crack behind its tip?::The R-curve rises
What does this lead to: Inspection can find smaller cracks?::The interval between inspections can be longer

## Common mistakes
#flashcards/oc/ch23/mistakes
What is wrong with: "$K$ and $K_{Ic}$ are the same thing."::$K$ is set by the load and crack; $K_{Ic}$ is the material's limit.
What is wrong with: "The stress at a crack tip in steel is infinite."::Yielding limits it.
What is wrong with: "$K_I$ and $K_{II}$ can simply be added."::Only same-mode values add; combine modes through $G$.

## Sequences
#flashcards/oc/ch23/order
Put in order: Measuring $K_{Ic}$::Machine a notched specimen → Grow a sharp fatigue pre-crack → Load it while recording force and opening → Find the load at which the crack starts to grow → Measure the crack length on the broken faces → Calculate a trial toughness → Check the thickness rule

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
