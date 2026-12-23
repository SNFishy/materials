---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 24
page: "flashcards"
tags: ["oc/ch24", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Trainers|Trainers]] [[24 Derivations|Derivations]] **Flashcards** [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Flashcards|◀ 23]] [[25 Flashcards|25 ▶]]

# 24 · Flashcards

> [!lede]
> 64 flashcards for chapter 24. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch24/definitions
Define: Viscoelastic::Showing both elastic and viscous behaviour, so that response depends on time.
Define: Stress relaxation::The fall of stress with time in a material held at constant strain.
Define: Creep compliance::The time-dependent strain divided by the constant stress applied.
Define: Relaxation time::The time $\tau = \eta/E$ for the stress in a Maxwell element to fall to $1/e$ of its starting value.
Define: Maxwell model::A spring and dashpot in series.
Define: Kelvin–Voigt model::A spring and dashpot in parallel.
Define: Standard linear solid::A spring in parallel with a Maxwell element.
Define: Storage modulus::The part of the dynamic modulus in phase with strain, showing energy stored.
Define: Loss modulus::The part of the dynamic modulus out of phase with strain, showing energy lost.
Define: Shift factor::The factor by which time is scaled when temperature changes.
Define: WLF equation::An equation for the shift factor of an amorphous polymer above its glass transition.

## Name the term
#flashcards/oc/ch24/terms
Which term means: Showing both elastic and viscous behaviour, so that response depends on time.::Viscoelastic
Which term means: The fall of stress with time in a material held at constant strain.::Stress relaxation
Which term means: The time-dependent strain divided by the constant stress applied.::Creep compliance
Which term means: The time $\tau = \eta/E$ for the stress in a Maxwell element to fall to $1/e$ of its starting value.::Relaxation time
Which term means: A spring and dashpot in series.::Maxwell model
Which term means: A spring and dashpot in parallel.::Kelvin–Voigt model
Which term means: A spring in parallel with a Maxwell element.::Standard linear solid
Which term means: The part of the dynamic modulus in phase with strain, showing energy stored.::Storage modulus
Which term means: The part of the dynamic modulus out of phase with strain, showing energy lost.::Loss modulus
Which term means: The factor by which time is scaled when temperature changes.::Shift factor
Which term means: An equation for the shift factor of an amorphous polymer above its glass transition.::WLF equation

## Equations
#flashcards/oc/ch24/equations
Write the equation for: Maxwell stress relaxation::$\sigma(t) = \sigma_0e^{-t/\tau},\quad \tau = \frac\eta E$
In $\sigma(t) = \sigma_0e^{-t/\tau},\quad \tau = \frac\eta E$, what does each symbol mean?::$\sigma_0$ = starting stress, $\tau$ = relaxation time, $\eta$ = viscosity of the dashpot, $E$ = modulus of the spring.
When do you use: Maxwell stress relaxation?::Use it for a simple estimate of relaxation.
Write the equation for: Kelvin–Voigt creep::$\varepsilon(t) = \frac{\sigma_0}{E}\left(1 - e^{-t/\tau}\right)$
In $\varepsilon(t) = \frac{\sigma_0}{E}\left(1 - e^{-t/\tau}\right)$, what does each symbol mean?::$\varepsilon$ = strain, $\sigma_0$ = constant stress, $\tau$ = retardation time.
When do you use: Kelvin–Voigt creep?::Use it for recoverable (delayed elastic) creep.
Write the equation for: Standard linear solid::$E(t) = E_r + (E_g - E_r)e^{-t/\tau}$
In $E(t) = E_r + (E_g - E_r)e^{-t/\tau}$, what does each symbol mean?::$E_r$ = relaxed (long-time) modulus, $E_g$ = glassy (short-time) modulus.
When do you use: Standard linear solid?::Use it when the stress relaxes to a value above zero.
Write the equation for: Loss tangent::$\tan\delta = \frac{E''}{E'}$
In $\tan\delta = \frac{E''}{E'}$, what does each symbol mean?::$\delta$ = phase angle, $E''$ = loss modulus, $E'$ = storage modulus.
When do you use: Loss tangent?::Use it to measure damping.
Write the equation for: WLF equation::$\log_{10}a_T = \frac{-17.4(T - T_g)}{51.6 + (T - T_g)}$
In $\log_{10}a_T = \frac{-17.4(T - T_g)}{51.6 + (T - T_g)}$, what does each symbol mean?::$a_T$ = shift factor, $T$ = temperature, $T_g$ = glass transition temperature.
When do you use: WLF equation?::Use it from $T_g$ to about $T_g + 100$ °C.

## Key facts
#flashcards/oc/ch24/facts
Maxwell model: series or parallel?::Series.
Kelvin–Voigt model: series or parallel?::Parallel.
Relaxation time formula?::$\tau = \eta/E$.
What fraction of stress is left after one relaxation time?::$1/e = 37\%$.
When is Maxwell loss greatest?::When $\omega\tau = 1$.
What does a high $\tan\delta$ mean?::Strong damping.
What does DMA measure?::Storage modulus, loss modulus and $\tan\delta$.
WLF constants at $T_g$?::17.4 and 51.6.

## Explain why
#flashcards/oc/ch24/why
Why does a plastic behave more stiffly when it is hit quickly?::The chains have no time to uncoil and slide in a fast test, so only bond stretching and small movements occur. Given more time, chain segments rearrange and the strain is larger.
Why does heating a polymer have the same effect as waiting longer?::Both let more chain movements take place. Raising the temperature speeds up the movements, which shortens every relaxation time by about the same factor.
Why can't a Kelvin–Voigt model show stress relaxation?::The spring and dashpot share the same strain. If the strain is constant the dashpot carries no stress and the spring's stress is constant.

## True or false
#flashcards/oc/ch24/truefalse
True or false: A Maxwell element held at constant strain relaxes to zero stress.::True. The dashpot keeps flowing.
True or false: Linear viscoelasticity means strain is proportional to time.::False. It means strain is proportional to stress at any given time.
True or false: The WLF equation works well far below $T_g$.::False. It applies from $T_g$ to about 100 °C above.
True or false: Energy lost per cycle is proportional to the loss modulus.::True. It is $\pi\varepsilon_0^2E''$ per unit volume.

## Quick questions
#flashcards/oc/ch24/mcq
A Maxwell element has $E = 1$ GPa and $\eta = 10^{11}$ Pa s. Its relaxation time is::100 s ($10^{11}/10^9$.)
Which model can show both creep to a limit and partial relaxation?::the standard linear solid (It has a long-time modulus $E_r$.)
The peak in $\tan\delta$ in a DMA scan is often used to find::the glass transition (Chain segments move in step with the test.)
A long test at low temperature is equivalent to::a short test at a higher temperature (Time–temperature superposition.)

## Cause and effect
#flashcards/oc/ch24/cause
What does this lead to: The load is applied very quickly?::The polymer looks stiffer
What does this lead to: The temperature rises towards $T_g$?::Relaxation times fall sharply
What does this lead to: A bolt clamps a plastic flange for a year?::The clamping force falls
What does this lead to: The dashpot viscosity doubles?::The relaxation time doubles

## Common mistakes
#flashcards/oc/ch24/mistakes
What is wrong with: "A Kelvin–Voigt element extends at once when loaded."::The dashpot prevents any instant strain.
What is wrong with: "The datasheet modulus of a plastic can be used for a 10-year design."::Use the creep modulus for that time and temperature.
What is wrong with: "Glass-like behaviour only appears at low temperature."::It also appears at high loading rates.

## Sequences
#flashcards/oc/ch24/order
Put in order: Making a master curve::Measure relaxation at several temperatures → Plot modulus against log time → Choose a reference temperature → Slide the other curves along the time axis until they overlap → Record each shift factor → Check the shifts against WLF

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
