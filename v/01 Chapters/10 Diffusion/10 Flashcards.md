---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 10
page: "flashcards"
tags: ["oc/ch10", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Trainers|Trainers]] [[10 Derivations|Derivations]] **Flashcards** [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Flashcards|◀ 9]] [[11 Flashcards|11 ▶]]

# 10 · Flashcards

> [!lede]
> 56 flashcards for chapter 10. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch10/definitions
Define: Diffusion::The net movement of atoms down a concentration (strictly, chemical potential) gradient by random thermal jumps.
Define: Vacancy diffusion::Diffusion in which atoms jump into neighbouring vacant sites.
Define: Interstitial diffusion::Diffusion in which small atoms jump between interstitial sites.
Define: Flux::The amount of substance crossing unit area per unit time.
Define: Diffusion coefficient::The constant $D$ that links flux to concentration gradient.
Define: Activation energy::The energy barrier that must be overcome for a jump or reaction.
Define: Carburising::Diffusing carbon into the surface of steel to make it harder.
Define: Steady state::A condition in which the concentration at each point does not change with time.

## Name the term
#flashcards/oc/ch10/terms
Which term means: The net movement of atoms down a concentration (strictly, chemical potential) gradient by random thermal jumps.::Diffusion
Which term means: Diffusion in which atoms jump into neighbouring vacant sites.::Vacancy diffusion
Which term means: Diffusion in which small atoms jump between interstitial sites.::Interstitial diffusion
Which term means: The amount of substance crossing unit area per unit time.::Flux
Which term means: The constant $D$ that links flux to concentration gradient.::Diffusion coefficient
Which term means: The energy barrier that must be overcome for a jump or reaction.::Activation energy
Which term means: Diffusing carbon into the surface of steel to make it harder.::Carburising
Which term means: A condition in which the concentration at each point does not change with time.::Steady state

## Equations
#flashcards/oc/ch10/equations
Write the equation for: Fick's first law::$J = -D\frac{dc}{dx}$
In $J = -D\frac{dc}{dx}$, what does each symbol mean?::$J$ = flux, $D$ = diffusion coefficient, $c$ = concentration.
When do you use: Fick's first law?::Use it in the steady state.
Write the equation for: Fick's second law::$\frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2}$
In $\frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2}$, what does each symbol mean?::$c$ = concentration, $t$ = time.
When do you use: Fick's second law?::Use it when concentration changes with time and $D$ is constant.
Write the equation for: Arrhenius equation for diffusion::$D = D_0\exp\left(-\frac{Q}{RT}\right)$
In $D = D_0\exp\left(-\frac{Q}{RT}\right)$, what does each symbol mean?::$D_0$ = pre-exponential factor, $Q$ = activation energy, $R$ = gas constant, $T$ = absolute temperature.
When do you use: Arrhenius equation for diffusion?::Use it to find $D$ at any temperature.
Write the equation for: Constant surface concentration::$\frac{c - c_0}{c_s - c_0} = 1 - \text{erf}\left(\frac{x}{2\sqrt{Dt}}\right)$
In $\frac{c - c_0}{c_s - c_0} = 1 - \text{erf}\left(\frac{x}{2\sqrt{Dt}}\right)$, what does each symbol mean?::$c_0$ = starting concentration, $c_s$ = surface concentration, $x$ = depth.
When do you use: Constant surface concentration?::Use it for carburising a thick piece.
Write the equation for: Diffusion distance::$x \approx \sqrt{Dt}$
In $x \approx \sqrt{Dt}$, what does each symbol mean?::$x$ = characteristic distance.
When do you use: Diffusion distance?::Use it for quick estimates and scaling.

## Key facts
#flashcards/oc/ch10/facts
Units of $D$?::m² s⁻¹.
Gradient of $\ln D$ against $1/T$?::$-Q/R$.
Time to diffuse three times as far?::Nine times as long.
Which is faster in iron: C or Fe?::Carbon, because it is interstitial.
Which paths are fastest: lattice, grain boundary, surface?::Surface, then grain boundary, then lattice.
When can you use Fick's first law?::In the steady state.

## Explain why
#flashcards/oc/ch10/why
Why does carbon diffuse much faster than nickel in iron?::Carbon is small and moves between interstitial sites, most of which are empty. Nickel is substitutional and must wait for a vacancy next to it, and its activation energy is higher.
Why does diffusion speed up so strongly with temperature?::Each jump needs enough thermal energy to pass an activation barrier. The fraction of atoms with that energy rises exponentially with temperature.
Why is grain-boundary diffusion important at low temperatures?::It has a lower activation energy than lattice diffusion because the packing is more open. At low temperatures lattice diffusion becomes very slow, so the boundary path dominates.

## True or false
#flashcards/oc/ch10/truefalse
True or false: Diffusion needs a concentration gradient for atoms to jump.::False. Atoms jump at random anyway; the gradient gives a net flow.
True or false: Self-diffusion occurs in pure metals.::True. It can be followed with radioactive tracers.
True or false: Doubling $T$ doubles $D$.::False. The dependence is exponential.
True or false: A fine-grained metal has more fast diffusion paths.::True. It has more grain boundary.

## Quick questions
#flashcards/oc/ch10/mcq
A carburised layer 0.5 mm deep forms in 2 h. At the same temperature a 1.0 mm layer takes::8 h ($x \propto \sqrt t$, so time goes up fourfold.)
The minus sign in Fick's first law shows that::atoms flow from high to low concentration (Flow is down the gradient.)
On an Arrhenius plot, a steeper line means::a higher activation energy (Gradient $= -Q/R$.)
For the same carbon profile at a higher temperature, keep constant::$Dt$ (The solution depends on $x/\sqrt{Dt}$.)

## Cause and effect
#flashcards/oc/ch10/cause
What does this lead to: The temperature is raised?::$D$ increases exponentially
What does this lead to: The time is quadrupled?::The diffusion distance doubles
What does this lead to: The grain size is reduced?::Grain-boundary diffusion becomes more important
What does this lead to: A wall is made twice as thick in the steady state?::The flux halves

## Common mistakes
#flashcards/oc/ch10/mistakes
What is wrong with: "Twice the time gives twice the depth."::Depth goes as $\sqrt t$, so it gives 1.41 times the depth.
What is wrong with: "$D$ has units m s⁻¹."::They are m² s⁻¹.
What is wrong with: "Diffusion stops when the concentration is uniform."::Atoms keep jumping; only the net flow stops.

## Sequences
#flashcards/oc/ch10/order
Put in order: Case-hardening a gear by carburising::Machine the gear from low-carbon steel → Heat it into the austenite range → Hold it in a carbon-rich gas → Carbon diffuses into the surface → Quench to form hard martensite at the surface → Temper gently

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
