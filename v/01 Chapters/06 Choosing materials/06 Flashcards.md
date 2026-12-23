---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 6
page: "flashcards"
tags: ["oc/ch06", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Trainers|Trainers]] [[06 Derivations|Derivations]] **Flashcards** [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Flashcards|◀ 5]] [[07 Flashcards|7 ▶]]

# 6 · Flashcards

> [!lede]
> 51 flashcards for chapter 6. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch06/definitions
Define: Function::What a component must do, such as carry tension or conduct heat.
Define: Constraint::A limit that a material must meet to be considered at all.
Define: Performance index::The combination of material properties that should be maximised for a given job.
Define: Specific stiffness::Young modulus divided by density, $E/\rho$.
Define: Specific strength::Strength divided by density, $\sigma/\rho$.
Define: Factor of safety::The failure stress divided by the maximum working stress.
Define: Life-cycle assessment::An account of the environmental effects of a product from raw material to disposal.

## Name the term
#flashcards/oc/ch06/terms
Which term means: What a component must do, such as carry tension or conduct heat.::Function
Which term means: A limit that a material must meet to be considered at all.::Constraint
Which term means: The combination of material properties that should be maximised for a given job.::Performance index
Which term means: Young modulus divided by density, $E/\rho$.::Specific stiffness
Which term means: Strength divided by density, $\sigma/\rho$.::Specific strength
Which term means: The failure stress divided by the maximum working stress.::Factor of safety
Which term means: An account of the environmental effects of a product from raw material to disposal.::Life-cycle assessment

## Equations
#flashcards/oc/ch06/equations
Write the equation for: Specific stiffness::$M = \frac{E}{\rho}$
In $M = \frac{E}{\rho}$, what does each symbol mean?::$M$ = performance index, $E$ = Young modulus, $\rho$ = density.
When do you use: Specific stiffness?::Use it for a light, stiff tie.
Write the equation for: Index for a light, stiff beam::$M = \frac{E^{1/2}}{\rho}$
In $M = \frac{E^{1/2}}{\rho}$, what does each symbol mean?::$M$ = performance index.
When do you use: Index for a light, stiff beam?::Use it for bending when the section can grow in both directions.
Write the equation for: Index for a light, stiff panel::$M = \frac{E^{1/3}}{\rho}$
In $M = \frac{E^{1/3}}{\rho}$, what does each symbol mean?::$M$ = performance index.
When do you use: Index for a light, stiff panel?::Use it for bending when only the thickness can change.
Write the equation for: Factor of safety::$S = \frac{\sigma_f}{\sigma_w}$
In $S = \frac{\sigma_f}{\sigma_w}$, what does each symbol mean?::$S$ = factor of safety, $\sigma_f$ = failure stress, $\sigma_w$ = maximum working stress.
When do you use: Factor of safety?::Use it to set the allowed stress.

## Key facts
#flashcards/oc/ch06/facts
Index for a light, stiff tie?::$E/\rho$.
Index for a light, stiff beam?::$E^{1/2}/\rho$.
Index for a light, stiff panel?::$E^{1/3}/\rho$.
What is a factor of safety?::Failure stress ÷ working stress.
Energy saved by recycling aluminium?::About 95%.
What are the four questions of selection?::Function, constraints, objective, free variable.

## Explain why
#flashcards/oc/ch06/why
Why is aluminium better than steel for a light, stiff beam but not for a tie?::A beam's index is $E^{1/2}/\rho$, so the lower modulus counts for less and the low density wins. A tie's index is $E/\rho$, which is almost the same for both metals.
Why is a factor of safety needed?::Loads may be higher than expected and materials vary from batch to batch. There may be hidden flaws, wear or corrosion, so the working stress is kept well below the failure stress.
Why is the strongest material not always the best choice?::The job may be limited by stiffness, weight, toughness, cost or corrosion instead of strength. A strong material may also be brittle or hard to shape.

## True or false
#flashcards/oc/ch06/truefalse
True or false: For a tie of fixed stiffness and length, the lightest material has the highest $E/\rho$.::True. Mass is proportional to $\rho/E$.
True or false: The factor of safety is less than 1 in a safe design.::False. It must be greater than 1.
True or false: Recycling aluminium uses more energy than making it from ore.::False. It uses about 5% as much.
True or false: Wood has a competitive $E^{1/2}/\rho$.::True. Its low density makes up for its low modulus.

## Quick questions
#flashcards/oc/ch06/mcq
Which index should be maximised for a light, stiff panel?::$E^{1/3}/\rho$ (The free variable is the thickness, and stiffness varies as thickness cubed.)
A rod fails at 400 MPa and works at 100 MPa. The factor of safety is::4 ($400/100$.)
Steel and aluminium have nearly the same::specific stiffness (Both are close to 26 MJ kg⁻¹.)
A constraint in materials selection is::a limit that must be met (Materials that fail it are screened out.)

## Cause and effect
#flashcards/oc/ch06/cause
What does this lead to: A beam's section can grow in both directions?::The index becomes $E^{1/2}/\rho$
What does this lead to: Loads on a part are poorly known?::A larger factor of safety is used
What does this lead to: A car is made lighter?::It uses less energy while driving
What does this lead to: A material fails a constraint?::It is removed before ranking

## Common mistakes
#flashcards/oc/ch06/mistakes
What is wrong with: "Aluminium is stiffer than steel because aircraft use it."::Its modulus is one third of steel's; it wins on $E^{1/2}/\rho$.
What is wrong with: "A factor of safety of 2 means the part lasts twice as long."::It means the failure stress is twice the working stress.
What is wrong with: "The best material is the one with the best single property."::It depends on a combination set by the job.

## Sequences
#flashcards/oc/ch06/order
Put in order: Selecting a material::State the function of the part → List the constraints → Choose the objective, such as least mass → Screen out materials that fail a constraint → Rank the rest with a performance index → Check cost, making and past experience

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
