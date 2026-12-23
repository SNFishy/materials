---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 16
page: "flashcards"
tags: ["oc/ch16", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Trainers|Trainers]] [[16 Derivations|Derivations]] **Flashcards** [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Flashcards|◀ 15]] [[17 Flashcards|17 ▶]]

# 16 · Flashcards

> [!lede]
> 63 flashcards for chapter 16. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch16/definitions
Define: Nucleation::The formation of the first stable particles of a new phase.
Define: Critical radius::The size above which a nucleus lowers its free energy by growing.
Define: Homogeneous nucleation::Nucleation at random within a uniform parent phase.
Define: Heterogeneous nucleation::Nucleation on an existing surface or defect, which lowers the barrier.
Define: Inoculant::Particles added to a melt to give many nucleation sites and fine grains.
Define: Dendrite::A tree-shaped crystal that grows into undercooled liquid.
Define: Constitutional undercooling::Undercooling ahead of a freezing front caused by rejected solute.
Define: Avrami equation::The equation $y = 1 - \exp(-kt^n)$ for fraction transformed at constant temperature.
Define: TTT diagram::A plot of the times for a transformation to start and finish at each constant temperature.
Define: Martensitic transformation::A diffusionless change of crystal structure by coordinated shear.
Define: Ostwald ripening::The growth of large particles at the expense of small ones, driven by interface energy.

## Name the term
#flashcards/oc/ch16/terms
Which term means: The formation of the first stable particles of a new phase.::Nucleation
Which term means: The size above which a nucleus lowers its free energy by growing.::Critical radius
Which term means: Nucleation at random within a uniform parent phase.::Homogeneous nucleation
Which term means: Nucleation on an existing surface or defect, which lowers the barrier.::Heterogeneous nucleation
Which term means: Particles added to a melt to give many nucleation sites and fine grains.::Inoculant
Which term means: A tree-shaped crystal that grows into undercooled liquid.::Dendrite
Which term means: Undercooling ahead of a freezing front caused by rejected solute.::Constitutional undercooling
Which term means: The equation $y = 1 - \exp(-kt^n)$ for fraction transformed at constant temperature.::Avrami equation
Which term means: A plot of the times for a transformation to start and finish at each constant temperature.::TTT diagram
Which term means: A diffusionless change of crystal structure by coordinated shear.::Martensitic transformation
Which term means: The growth of large particles at the expense of small ones, driven by interface energy.::Ostwald ripening

## Equations
#flashcards/oc/ch16/equations
Write the equation for: Critical radius::$r^* = -\frac{2\gamma}{\Delta G_v} = \frac{2\gamma T_m}{L\,\Delta T}$
In $r^* = -\frac{2\gamma}{\Delta G_v} = \frac{2\gamma T_m}{L\,\Delta T}$, what does each symbol mean?::$r^*$ = critical radius, $\gamma$ = interface energy, $\Delta G_v$ = free energy change per unit volume, $L$ = latent heat per unit volume.
When do you use: Critical radius?::Use it for homogeneous or heterogeneous nucleation.
Write the equation for: Nucleation barrier::$\Delta G^* = \frac{16\pi\gamma^3}{3\,\Delta G_v^2}$
In $\Delta G^* = \frac{16\pi\gamma^3}{3\,\Delta G_v^2}$, what does each symbol mean?::$\Delta G^*$ = energy barrier for homogeneous nucleation, $\gamma$ = interface energy.
When do you use: Nucleation barrier?::Use it for a spherical nucleus.
Write the equation for: Avrami equation::$y = 1 - \exp(-kt^n)$
In $y = 1 - \exp(-kt^n)$, what does each symbol mean?::$y$ = fraction transformed, $k$ = rate constant, $t$ = time, $n$ = Avrami exponent.
When do you use: Avrami equation?::Use it at constant temperature.
Write the equation for: Coarsening::$\bar r^3 - \bar r_0^3 = Kt$
In $\bar r^3 - \bar r_0^3 = Kt$, what does each symbol mean?::$\bar r$ = mean particle radius, $\bar r_0$ = starting mean radius, $K$ = coarsening rate constant.
When do you use: Coarsening?::Use it when diffusion through the matrix controls growth.
Write the equation for: Nucleation rate::$I = I_0\exp\left(-\frac{\Delta G^* + Q}{kT}\right)$
In $I = I_0\exp\left(-\frac{\Delta G^* + Q}{kT}\right)$, what does each symbol mean?::$I$ = nucleation rate, $Q$ = activation energy for atomic movement, $k$ = Boltzmann constant.
When do you use: Nucleation rate?::Use it to explain why the rate peaks at an intermediate temperature.

## Key facts
#flashcards/oc/ch16/facts
What happens to a cluster smaller than $r^*$?::It shrinks (redissolves).
Effect of undercooling on $r^*$?::More undercooling, smaller $r^*$.
How does heterogeneous nucleation help?::It lowers the energy barrier.
What is an inoculant for?::Many nuclei and fine grains.
Shape of the Avrami curve?::S-shaped (sigmoidal).
Why is a TTT curve C-shaped?::Slow nucleation at high $T$, slow diffusion at low $T$.
What is Ostwald ripening?::Large particles grow while small ones dissolve.

## Explain why
#flashcards/oc/ch16/why
Why does a TTT curve have a C shape?::Near the equilibrium temperature the driving force is small, so nucleation is slow. At low temperatures diffusion is slow. The transformation is fastest in between.
Why do castings usually nucleate on the mould wall or on particles?::An existing surface replaces part of the new interface. This lowers the energy barrier, so nucleation needs far less undercooling.
Why do fine precipitates coarsen when an alloy is kept hot?::Small particles have more interface per unit volume and a higher solubility around them. Solute diffuses from small to large particles, which reduces the total interface energy.

## True or false
#flashcards/oc/ch16/truefalse
True or false: A larger undercooling always gives a faster transformation.::False. At low temperature slow diffusion takes over.
True or false: Heterogeneous nucleation has the same critical radius as homogeneous.::True. Only the volume, and so the barrier, is smaller.
True or false: Faster cooling gives finer dendrite arms.::True. There is less time for coarsening.
True or false: Pure water always freezes at 0 °C.::False. Clean droplets can be undercooled to nearly −40 °C.

## Quick questions
#flashcards/oc/ch16/mcq
If the undercooling is doubled, the critical radius::halves ($r^* \propto 1/\Delta T$.)
If the undercooling is doubled, the homogeneous barrier $\Delta G^*$::falls to a quarter ($\Delta G^* \propto 1/\Delta T^2$.)
Martensitic transformations are::diffusionless (Atoms move together by shear.)
TiB₂ is added to molten aluminium to::refine the grain size (It supplies nucleation sites.)

## Cause and effect
#flashcards/oc/ch16/cause
What does this lead to: Undercooling increases?::The critical radius becomes smaller
What does this lead to: Inoculants are added to a melt?::The casting has finer grains
What does this lead to: Cooling misses the nose of the C-curve?::Martensite can form
What does this lead to: An alloy is held hot for a long time?::Its precipitates coarsen

## Common mistakes
#flashcards/oc/ch16/mistakes
What is wrong with: "Every cluster of new phase grows."::Only those larger than $r^*$ do.
What is wrong with: "Transformations get faster and faster as temperature falls."::Below the nose, slow diffusion slows them.
What is wrong with: "Martensite forms slowly by diffusion of iron."::It forms almost instantly by shear.

## Sequences
#flashcards/oc/ch16/order
Put in order: Freezing of an alloy casting::Liquid cools below the liquidus → Nuclei form on the mould wall → Fine chill grains form → Columnar dendrites grow inwards → Equiaxed grains form in the centre → The last solute-rich liquid freezes

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
