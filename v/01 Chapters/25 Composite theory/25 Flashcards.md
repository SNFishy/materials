---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 25
page: "flashcards"
tags: ["oc/ch25", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Trainers|Trainers]] [[25 Derivations|Derivations]] **Flashcards** [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Flashcards|◀ 24]] [[26 Flashcards|26 ▶]]

# 25 · Flashcards

> [!lede]
> 59 flashcards for chapter 25. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch25/definitions
Define: Voigt model::The assumption of equal strain in fibre and matrix, which gives an upper bound on stiffness.
Define: Reuss model::The assumption of equal stress in fibre and matrix, which gives a lower bound on stiffness.
Define: Volume fraction::The volume of one component divided by the total volume.
Define: Critical fibre length::The shortest fibre that can be loaded to its breaking stress by shear at its surface.
Define: Laminate::A stack of bonded plies with chosen fibre directions.
Define: Symmetric laminate::A laminate whose stacking sequence is a mirror image about its mid-plane.
Define: Pull-out::The sliding of broken fibres from the matrix, which absorbs energy.
Define: Delamination::Separation of the plies of a laminate.
Define: Prepreg::Fibres already soaked in partly cured resin, ready to lay up.

## Name the term
#flashcards/oc/ch25/terms
Which term means: The assumption of equal strain in fibre and matrix, which gives an upper bound on stiffness.::Voigt model
Which term means: The assumption of equal stress in fibre and matrix, which gives a lower bound on stiffness.::Reuss model
Which term means: The volume of one component divided by the total volume.::Volume fraction
Which term means: The shortest fibre that can be loaded to its breaking stress by shear at its surface.::Critical fibre length
Which term means: A stack of bonded plies with chosen fibre directions.::Laminate
Which term means: A laminate whose stacking sequence is a mirror image about its mid-plane.::Symmetric laminate
Which term means: The sliding of broken fibres from the matrix, which absorbs energy.::Pull-out
Which term means: Separation of the plies of a laminate.::Delamination
Which term means: Fibres already soaked in partly cured resin, ready to lay up.::Prepreg

## Equations
#flashcards/oc/ch25/equations
Write the equation for: Axial modulus (Voigt)::$E_1 = V_fE_f + (1-V_f)E_m$
In $E_1 = V_fE_f + (1-V_f)E_m$, what does each symbol mean?::$E_1$ = modulus along the fibres, $V_f$ = fibre volume fraction, $E_f$ = fibre modulus, $E_m$ = matrix modulus.
When do you use: Axial modulus (Voigt)?::Use it for aligned continuous fibres loaded along their length.
Write the equation for: Transverse modulus (Reuss)::$\frac{1}{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m}$
In $\frac{1}{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m}$, what does each symbol mean?::$E_2$ = modulus across the fibres.
When do you use: Transverse modulus (Reuss)?::Use it as a lower bound.
Write the equation for: Axial strength::$\sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m'$
In $\sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m'$, what does each symbol mean?::$\sigma_1$ = strength along the fibres, $\sigma_f$ = fibre strength, $\sigma_m'$ = matrix stress when the fibres fail.
When do you use: Axial strength?::Use it above the critical volume fraction.
Write the equation for: Critical fibre length::$l_c = \frac{\sigma_fd}{2\tau}$
In $l_c = \frac{\sigma_fd}{2\tau}$, what does each symbol mean?::$l_c$ = critical fibre length, $d$ = fibre diameter, $\tau$ = interface shear strength.
When do you use: Critical fibre length?::Use it to decide whether short fibres will be fully loaded.
Write the equation for: Load carried by fibres::$\frac{F_f}{F} = \frac{V_fE_f}{E_1}$
In $\frac{F_f}{F} = \frac{V_fE_f}{E_1}$, what does each symbol mean?::$F_f$ = load in the fibres, $F$ = total load.
When do you use: Load carried by fibres?::Use it for equal-strain loading.

## Key facts
#flashcards/oc/ch25/facts
Which model is the upper bound on stiffness?::Voigt (equal strain).
Which model is the lower bound?::Reuss (equal stress).
Critical fibre length formula?::$l_c = \sigma_fd/(2\tau)$.
When is pull-out energy greatest?::When fibre length is about $l_c$.
Why make laminates symmetric?::To avoid warping when they cool.
Why is compression a problem for CFRP?::Fibres microbuckle.
What is a prepreg?::Fibres pre-soaked in partly cured resin.

## Explain why
#flashcards/oc/ch25/why
Why is a composite of two brittle materials tough?::Cracks are deflected along the weak interfaces instead of running straight through. Fibres then bridge the crack and pull out, which absorbs a lot of energy by friction.
Why should the interface not be too strong?::With a very strong interface cracks run straight through fibre and matrix. There is no debonding or pull-out, so little energy is absorbed.
Why are laminates made with plies in several directions?::One ply is stiff and strong only along its fibres. Plies at different angles carry loads in different directions.

## True or false
#flashcards/oc/ch25/truefalse
True or false: The matrix carries most of the axial load in a good composite.::False. The fibres carry most of it.
True or false: Transverse strength is usually lower than axial strength.::True. It depends on the matrix and interface.
True or false: Impact damage in CFRP is always visible on the surface.::False. Hidden delamination is common.
True or false: The transverse modulus rises slowly with fibre content until the fraction is high.::True. The matrix dominates.

## Quick questions
#flashcards/oc/ch25/mcq
Along the fibres, fibre and matrix have the same::strain (They are bonded and stretch together.)
A fibre of length $l_c/2$ will::pull out before it breaks (It is too short to be fully loaded.)
Doubling the interface shear strength::halves the critical length ($l_c \propto 1/\tau$.)
Which stack is symmetric?::[0/90/90/0] (It is a mirror image about its centre.)

## Cause and effect
#flashcards/oc/ch25/cause
What does this lead to: The load is applied across the fibres?::The matrix controls the strength
What does this lead to: A laminate is not symmetric?::It warps as it cools after curing
What does this lead to: Fibres are shorter than the critical length?::They pull out instead of breaking
What does this lead to: A tool is dropped on a CFRP panel?::It may delaminate inside with no visible mark

## Common mistakes
#flashcards/oc/ch25/mistakes
What is wrong with: "Fibre fraction in the rule of mixtures is by weight."::It is by volume.
What is wrong with: "A stronger interface always gives a tougher composite."::Too strong an interface prevents pull-out.
What is wrong with: "CFRP is stronger in compression than in tension."::It is usually weaker, because fibres microbuckle.

## Sequences
#flashcards/oc/ch25/order
Put in order: Making a carbon-fibre part from prepreg::Cut the prepreg plies → Lay them up at the chosen angles → Seal in a vacuum bag → Cure in an autoclave with heat and pressure → Cool slowly → Trim and inspect with ultrasound

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
