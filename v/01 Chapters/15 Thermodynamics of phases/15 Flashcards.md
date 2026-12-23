---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 15
page: "flashcards"
tags: ["oc/ch15", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Trainers|Trainers]] [[15 Derivations|Derivations]] **Flashcards** [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Flashcards|◀ 14]] [[16 Flashcards|16 ▶]]

# 15 · Flashcards

> [!lede]
> 59 flashcards for chapter 15. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch15/definitions
Define: Gibbs free energy::The quantity $G = H - TS$ that is lowest at equilibrium at constant temperature and pressure.
Define: Undercooling::The amount by which a phase is cooled below its equilibrium transformation temperature.
Define: Latent heat::The enthalpy change of a phase transformation such as melting.
Define: Ideal solution::A solution in which the enthalpy of mixing is zero.
Define: Regular solution::A solution with $\Delta H_{mix} = \Omega x_Ax_B$ and ideal entropy of mixing.
Define: Miscibility gap::A range of temperature and composition in which a single solution splits into two.
Define: Common tangent::The straight line touching two free-energy curves, whose contact points give the equilibrium compositions.
Define: Chemical potential::The change in free energy per mole of a component added at constant temperature, pressure and other amounts.
Define: Spinodal decomposition::Unmixing without a nucleation barrier, where the free-energy curve is concave down.

## Name the term
#flashcards/oc/ch15/terms
Which term means: The quantity $G = H - TS$ that is lowest at equilibrium at constant temperature and pressure.::Gibbs free energy
Which term means: The amount by which a phase is cooled below its equilibrium transformation temperature.::Undercooling
Which term means: The enthalpy change of a phase transformation such as melting.::Latent heat
Which term means: A solution in which the enthalpy of mixing is zero.::Ideal solution
Which term means: A solution with $\Delta H_{mix} = \Omega x_Ax_B$ and ideal entropy of mixing.::Regular solution
Which term means: A range of temperature and composition in which a single solution splits into two.::Miscibility gap
Which term means: The straight line touching two free-energy curves, whose contact points give the equilibrium compositions.::Common tangent
Which term means: The change in free energy per mole of a component added at constant temperature, pressure and other amounts.::Chemical potential
Which term means: Unmixing without a nucleation barrier, where the free-energy curve is concave down.::Spinodal decomposition

## Equations
#flashcards/oc/ch15/equations
Write the equation for: Gibbs free energy::$\Delta G = \Delta H - T\Delta S$
In $\Delta G = \Delta H - T\Delta S$, what does each symbol mean?::$\Delta G$ = change in Gibbs free energy, $\Delta H$ = enthalpy change, $\Delta S$ = entropy change, $T$ = absolute temperature.
When do you use: Gibbs free energy?::Use it to decide whether a change is favourable.
Write the equation for: Driving force at small undercooling::$\Delta G_v = -\frac{L\,\Delta T}{T_m}$
In $\Delta G_v = -\frac{L\,\Delta T}{T_m}$, what does each symbol mean?::$\Delta G_v$ = free energy change per unit volume, $L$ = latent heat per unit volume, $\Delta T$ = undercooling, $T_m$ = melting temperature.
When do you use: Driving force at small undercooling?::Use it when $\Delta T$ is small compared with $T_m$.
Write the equation for: Ideal entropy of mixing::$\Delta S_{mix} = -R(x_A\ln x_A + x_B\ln x_B)$
In $\Delta S_{mix} = -R(x_A\ln x_A + x_B\ln x_B)$, what does each symbol mean?::$\Delta S_{mix}$ = molar entropy of mixing, $x_A$ = mole fraction of A.
When do you use: Ideal entropy of mixing?::Use it for ideal and regular solutions.
Write the equation for: Regular solution::$\Delta G_{mix} = \Omega x_Ax_B + RT(x_A\ln x_A + x_B\ln x_B)$
In $\Delta G_{mix} = \Omega x_Ax_B + RT(x_A\ln x_A + x_B\ln x_B)$, what does each symbol mean?::$\Omega$ = interaction parameter, $R$ = gas constant.
When do you use: Regular solution?::Use it to predict clustering or ordering.
Write the equation for: Critical temperature of a miscibility gap::$T_c = \frac{\Omega}{2R}$
In $T_c = \frac{\Omega}{2R}$, what does each symbol mean?::$T_c$ = temperature above which the solution is single phase.
When do you use: Critical temperature of a miscibility gap?::Use it for a symmetrical regular solution with $\Omega > 0$.

## Key facts
#flashcards/oc/ch15/facts
Condition for equilibrium at constant $T$ and $P$?::$G$ is a minimum.
Entropy of fusion?::$\Delta S_f = L/T_m$.
Maximum ideal entropy of mixing?::$R\ln2 = 5.76$ J mol⁻¹ K⁻¹.
What does $\Omega > 0$ mean?::Like atoms prefer each other: clustering.
What do common tangent points give?::The compositions of the phases in equilibrium.
What defines the spinodal?::$\partial^2G/\partial x^2 = 0$.
Critical temperature of a regular solution?::$T_c = \Omega/2R$.

## Explain why
#flashcards/oc/ch15/why
Why do solids melt when heated?::The liquid has higher enthalpy but also higher entropy. As temperature rises the $-TS$ term grows until the liquid has the lower free energy.
Why is a single tangent used to find equilibrium compositions rather than the minima of the curves?::At equilibrium each component must have the same chemical potential in both phases. Chemical potentials are the intercepts of the tangent, so both phases must lie on the same tangent line.
Why does spinodal decomposition need no nucleation?::Where the free-energy curve is concave down, any small change in composition lowers the total free energy. There is no barrier, so fluctuations grow by themselves.

## True or false
#flashcards/oc/ch15/truefalse
True or false: A reaction with $\Delta G < 0$ must happen quickly.::False. Thermodynamics gives direction, not speed.
True or false: The ideal entropy of mixing is always positive.::True. The logarithms of fractions are negative.
True or false: Diamond is unstable relative to graphite at room temperature and pressure.::True. It is metastable because the change is extremely slow.
True or false: Above $T_c$ a regular solution with $\Omega > 0$ is single phase.::True. Entropy wins.

## Quick questions
#flashcards/oc/ch15/mcq
At the melting point::solid and liquid have equal free energy ($\Delta G = 0$, so $\Delta H = T_m\Delta S$.)
In a regular solution with $\Omega < 0$::unlike neighbours are favoured (This leads to ordering.)
Doubling the undercooling::doubles the driving force ($\Delta G_v \propto \Delta T$.)
A common tangent touching three free-energy curves corresponds to::a eutectic (three-phase) temperature (Three phases are in equilibrium.)

## Cause and effect
#flashcards/oc/ch15/cause
What does this lead to: The temperature rises?::The entropy term becomes more important
What does this lead to: A liquid is cooled just below its melting point?::There is a small driving force to freeze
What does this lead to: $\Omega$ is large and positive?::The alloy separates into two phases at low temperature
What does this lead to: A composition fluctuation occurs inside the spinodal?::It grows by itself

## Common mistakes
#flashcards/oc/ch15/mistakes
What is wrong with: "A negative $\Delta G$ means the change will be fast."::It means it is favourable; the rate depends on kinetics.
What is wrong with: "The equilibrium phases sit at the minimum of each $G$ curve."::They sit at the common-tangent points.
What is wrong with: "Ideal solutions release heat on mixing."::$\Delta H_{mix} = 0$ for an ideal solution.

## Sequences
#flashcards/oc/ch15/order
Put in order: Building a phase diagram from free energy::Choose a temperature → Draw the free-energy curve of each phase → Find the common tangents → Read off the tangent-point compositions → Repeat at other temperatures → Join the points to make the phase boundaries

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
