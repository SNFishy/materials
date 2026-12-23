---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 26
page: "flashcards"
tags: ["oc/ch26", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Trainers|Trainers]] [[26 Derivations|Derivations]] **Flashcards** [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Flashcards|◀ 25]] [[27 Flashcards|27 ▶]]

# 26 · Flashcards

> [!lede]
> 62 flashcards for chapter 26. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch26/definitions
Define: Mobility::The drift speed of charge carriers per unit electric field.
Define: Band gap::The energy range between valence and conduction bands in which there are no allowed states.
Define: Doping::Adding small amounts of impurity to a semiconductor to control its carriers.
Define: Piezoelectric::Producing a voltage when stressed, and a strain when a voltage is applied.
Define: Ferroelectric::Having a permanent electric polarisation that can be reversed by a field.
Define: Domain::A region of a crystal in which all the magnetic (or electric) moments point the same way.
Define: Coercivity::The reverse field needed to bring the magnetisation to zero.
Define: Curie temperature::The temperature above which ferromagnetic or ferroelectric order disappears.
Define: Superconductor::A material with zero electrical resistance and flux expulsion below a critical temperature.
Define: Shape-memory alloy::An alloy that recovers its original shape on heating because of a reversible martensitic transformation.

## Name the term
#flashcards/oc/ch26/terms
Which term means: The drift speed of charge carriers per unit electric field.::Mobility
Which term means: The energy range between valence and conduction bands in which there are no allowed states.::Band gap
Which term means: Adding small amounts of impurity to a semiconductor to control its carriers.::Doping
Which term means: Producing a voltage when stressed, and a strain when a voltage is applied.::Piezoelectric
Which term means: Having a permanent electric polarisation that can be reversed by a field.::Ferroelectric
Which term means: A region of a crystal in which all the magnetic (or electric) moments point the same way.::Domain
Which term means: The reverse field needed to bring the magnetisation to zero.::Coercivity
Which term means: The temperature above which ferromagnetic or ferroelectric order disappears.::Curie temperature
Which term means: A material with zero electrical resistance and flux expulsion below a critical temperature.::Superconductor
Which term means: An alloy that recovers its original shape on heating because of a reversible martensitic transformation.::Shape-memory alloy

## Equations
#flashcards/oc/ch26/equations
Write the equation for: Electrical conductivity::$\sigma = ne\mu$
In $\sigma = ne\mu$, what does each symbol mean?::$\sigma$ = conductivity, $n$ = carriers per unit volume, $e$ = elementary charge, $\mu$ = mobility.
When do you use: Electrical conductivity?::Use it for one type of carrier; add the terms for electrons and holes.
Write the equation for: Intrinsic carrier concentration::$n_i = \sqrt{N_cN_v}\exp\left(-\frac{E_g}{2kT}\right)$
In $n_i = \sqrt{N_cN_v}\exp\left(-\frac{E_g}{2kT}\right)$, what does each symbol mean?::$n_i$ = intrinsic carrier concentration, $E_g$ = band gap, $N_c$ = effective density of states in the conduction band.
When do you use: Intrinsic carrier concentration?::Use it for a pure semiconductor.
Write the equation for: Law of mass action::$np = n_i^2$
In $np = n_i^2$, what does each symbol mean?::$n$ = electron concentration, $p$ = hole concentration.
When do you use: Law of mass action?::Use it at equilibrium, doped or not.
Write the equation for: Photon wavelength from the band gap::$\lambda = \frac{hc}{E_g}$
In $\lambda = \frac{hc}{E_g}$, what does each symbol mean?::$\lambda$ = wavelength of light, $h$ = Planck constant, $c$ = speed of light.
When do you use: Photon wavelength from the band gap?::Use it as $\lambda$ (nm) $= 1240/E_g$ (eV).
Write the equation for: Thermoelectric figure of merit::$ZT = \frac{S^2\sigma T}{\kappa}$
In $ZT = \frac{S^2\sigma T}{\kappa}$, what does each symbol mean?::$S$ = Seebeck coefficient, $\kappa$ = thermal conductivity, $T$ = absolute temperature.
When do you use: Thermoelectric figure of merit?::Use it to compare thermoelectric materials.

## Key facts
#flashcards/oc/ch26/facts
Band gap of silicon?::1.12 eV.
How does metal resistivity change with temperature?::It rises.
How does intrinsic silicon's resistivity change with temperature?::It falls.
Which symmetry must a piezoelectric crystal lack?::A centre of symmetry.
What is the area of a magnetic hysteresis loop?::Energy lost per unit volume per cycle.
Which ferromagnetic elements are magnetic at room temperature?::Iron, cobalt, nickel.
What is the Meissner effect?::Expulsion of magnetic flux by a superconductor.
Name a shape-memory alloy.::NiTi (Nitinol).

## Explain why
#flashcards/oc/ch26/why
Why does heating raise the conductivity of silicon but lower that of copper?::In silicon heating excites many more electrons across the band gap, which outweighs extra scattering. In copper the number of electrons is fixed, so more vibration only means more scattering.
Why do ferromagnets divide into domains?::A single domain would have a strong external field, which costs energy. Domains pointing different ways cancel this field, and they form until the cost of their walls balances the saving.
Why do useful type II superconductors need defects?::Magnetic flux enters as vortices, and a current pushes them sideways. Moving vortices waste energy, so defects are needed to pin them.

## True or false
#flashcards/oc/ch26/truefalse
True or false: Cold work raises the resistivity of copper.::True. Added defects scatter electrons.
True or false: A magnetically hard material must be mechanically hard.::False. The terms describe coercivity.
True or false: All ferroelectrics are piezoelectric.::True. They are polar, so they lack a centre of symmetry.
True or false: Silicon is a good material for LEDs.::False. Its indirect gap makes it a poor emitter.

## Quick questions
#flashcards/oc/ch26/mcq
A transformer core should have::low coercivity (This keeps the energy lost per cycle small.)
Adding phosphorus to silicon makes it::n-type (Phosphorus has five valence electrons.)
A material with $E_g = 3.4$ eV appears::transparent to visible light (Visible photons have at most about 3.1 eV.)
Above its Curie temperature iron is::paramagnetic (Thermal motion destroys the ordering at 770 °C.)

## Cause and effect
#flashcards/oc/ch26/cause
What does this lead to: A metal is alloyed?::Its electrical resistivity rises
What does this lead to: BaTiO₃ is heated above about 120 °C?::Its ferroelectricity disappears
What does this lead to: Cold NiTi is bent and then warmed?::It returns to its original shape
What does this lead to: A photon has less energy than the band gap?::The semiconductor is transparent to it

## Common mistakes
#flashcards/oc/ch26/mistakes
What is wrong with: "Holes are positive ions that move through silicon."::They are missing electrons in the valence band; the ions stay fixed.
What is wrong with: "A superconductor is just a very good conductor."::Its resistance is zero and it expels magnetic flux.
What is wrong with: "Doping silicon with boron gives extra electrons."::Boron has three valence electrons and gives holes.

## Sequences
#flashcards/oc/ch26/order
Put in order: Magnetising a soft iron bar::Domains point in many directions → A small field is applied → Walls of favourable domains move → Domains rotate towards the field → The magnetisation saturates

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
