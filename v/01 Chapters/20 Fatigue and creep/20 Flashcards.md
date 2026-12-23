---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 20
page: "flashcards"
tags: ["oc/ch20", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Trainers|Trainers]] [[20 Derivations|Derivations]] **Flashcards** [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Flashcards|◀ 19]] [[21 Flashcards|21 ▶]]

# 20 · Flashcards

> [!lede]
> 67 flashcards for chapter 20. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch20/definitions
Define: Fatigue::Failure under repeated or varying stress, often below the yield stress.
Define: Fatigue limit::A stress amplitude below which failure does not normally occur, however many cycles are applied.
Define: Stress ratio::The minimum stress divided by the maximum stress in a cycle.
Define: Beach marks::Curved lines visible by eye on a fatigue fracture that show where the crack front paused.
Define: Striation::A microscopic ridge on a fatigue surface, often made by one cycle.
Define: Miner's rule::The rule that failure occurs when the fractions of life used add to one.
Define: Paris law::The relation $da/dN = C(\Delta K)^m$ for steady fatigue crack growth.
Define: Creep::Slow, time-dependent plastic strain under constant load at high temperature.
Define: Steady-state creep::The stage of creep with a constant strain rate.
Define: Larson–Miller parameter::A combination of temperature and rupture time used to extrapolate creep life.
Define: Shot peening::Bombarding a surface with small balls to leave it in compression.

## Name the term
#flashcards/oc/ch20/terms
Which term means: Failure under repeated or varying stress, often below the yield stress.::Fatigue
Which term means: A stress amplitude below which failure does not normally occur, however many cycles are applied.::Fatigue limit
Which term means: The minimum stress divided by the maximum stress in a cycle.::Stress ratio
Which term means: Curved lines visible by eye on a fatigue fracture that show where the crack front paused.::Beach marks
Which term means: A microscopic ridge on a fatigue surface, often made by one cycle.::Striation
Which term means: The rule that failure occurs when the fractions of life used add to one.::Miner's rule
Which term means: The relation $da/dN = C(\Delta K)^m$ for steady fatigue crack growth.::Paris law
Which term means: Slow, time-dependent plastic strain under constant load at high temperature.::Creep
Which term means: The stage of creep with a constant strain rate.::Steady-state creep
Which term means: A combination of temperature and rupture time used to extrapolate creep life.::Larson–Miller parameter
Which term means: Bombarding a surface with small balls to leave it in compression.::Shot peening

## Equations
#flashcards/oc/ch20/equations
Write the equation for: Stress amplitude and mean::$\sigma_a = \frac{\sigma_{max} - \sigma_{min}}{2},\quad \sigma_m = \frac{\sigma_{max} + \sigma_{min}}{2}$
In $\sigma_a = \frac{\sigma_{max} - \sigma_{min}}{2},\quad \sigma_m = \frac{\sigma_{max} + \sigma_{min}}{2}$, what does each symbol mean?::$\sigma_a$ = stress amplitude, $\sigma_m$ = mean stress, $\sigma_{max}$ = largest stress in the cycle.
When do you use: Stress amplitude and mean?::Use it to describe any constant-amplitude cycle.
Write the equation for: Goodman relation::$\sigma_a = \sigma_{fl}\left(1 - \frac{\sigma_m}{\sigma_{UTS}}\right)$
In $\sigma_a = \sigma_{fl}\left(1 - \frac{\sigma_m}{\sigma_{UTS}}\right)$, what does each symbol mean?::$\sigma_{fl}$ = fatigue limit for zero mean stress, $\sigma_{UTS}$ = ultimate tensile strength.
When do you use: Goodman relation?::Use it to allow for a tensile mean stress.
Write the equation for: Miner's rule::$\sum_i\frac{n_i}{N_i} = 1$
In $\sum_i\frac{n_i}{N_i} = 1$, what does each symbol mean?::$n_i$ = cycles applied at level $i$, $N_i$ = cycles to failure at level $i$.
When do you use: Miner's rule?::Use it as an estimate for mixed loading.
Write the equation for: Paris law::$\frac{da}{dN} = C(\Delta K)^m$
In $\frac{da}{dN} = C(\Delta K)^m$, what does each symbol mean?::$a$ = crack length, $N$ = number of cycles, $\Delta K$ = range of stress intensity factor, $m$ = Paris exponent, $C$ = Paris constant.
When do you use: Paris law?::Use it between the threshold and fast fracture.
Write the equation for: Steady-state creep rate::$\dot\varepsilon = A\sigma^n\exp\left(-\frac{Q}{RT}\right)$
In $\dot\varepsilon = A\sigma^n\exp\left(-\frac{Q}{RT}\right)$, what does each symbol mean?::$\dot\varepsilon$ = creep strain rate, $n$ = stress exponent, $Q$ = activation energy for creep.
When do you use: Steady-state creep rate?::Use it to compare temperatures and stresses.
Write the equation for: Larson–Miller parameter::$P = T(C + \log_{10}t_r)$
In $P = T(C + \log_{10}t_r)$, what does each symbol mean?::$P$ = Larson–Miller parameter, $t_r$ = rupture time in hours, $C$ = a constant of about 20.
When do you use: Larson–Miller parameter?::Use it with $T$ in kelvin, at a fixed stress.

## Key facts
#flashcards/oc/ch20/facts
Three stages of fatigue?::Initiation, growth, fast fracture.
$R$ for fully reversed loading?::−1.
Which common metal has no fatigue limit?::Aluminium.
What does shot peening do?::Leaves the surface in compression.
Typical Paris exponent for metals?::About 2–4.
Above what fraction of $T_m$ does creep matter?::About 0.3–0.4 (in kelvin).
Stress exponent for diffusion creep?::1.
Nabarro–Herring creep depends on grain size as?::$d^{-2}$.

## Explain why
#flashcards/oc/ch20/why
Why do fatigue cracks usually start at the surface?::Stresses in bending and torsion are highest at the surface, and scratches and corners concentrate them there. Repeated slip also makes the surface rough, creating tiny notches.
Why does shot peening improve fatigue life?::It leaves the surface in residual compression. The applied tension must first cancel this, so cracks start and grow much more slowly.
Why are large grains better for creep but small grains better for strength at room temperature?::At high temperature atoms diffuse along boundaries and grains slide, so fewer boundaries mean slower creep. At room temperature boundaries block dislocations, so more of them mean higher strength.

## True or false
#flashcards/oc/ch20/truefalse
True or false: Fatigue failure only happens above the yield stress.::False. It can happen well below it.
True or false: Beach marks and striations are the same thing.::False. Beach marks are visible by eye; each may cover thousands of cycles.
True or false: Creep can be ignored for lead at room temperature.::False. Room temperature is about half of lead's melting temperature in kelvin.
True or false: A compressive mean stress lengthens fatigue life.::True. It holds cracks closed.

## Quick questions
#flashcards/oc/ch20/mcq
A part has used 40% of its life at one stress. At a second stress its life would be 10 000 cycles. Miner's rule predicts it will survive::6000 more cycles (The remaining 60% of 10 000.)
With $m = 4$, doubling the stress range multiplies the crack growth rate by::16 ($2^4$.)
Coble creep is controlled by diffusion::along grain boundaries (It varies as $d^{-3}$.)
Striations are best seen with::a scanning electron microscope (They are usually microns or less apart.)

## Cause and effect
#flashcards/oc/ch20/cause
What does this lead to: The stress range doubles with $m = 3$?::The crack grows eight times faster per cycle
What does this lead to: The surface is polished?::Fatigue cracks take longer to start
What does this lead to: The temperature of a creeping part rises?::The strain rate rises exponentially
What does this lead to: The mean stress becomes more tensile?::The fatigue life falls

## Common mistakes
#flashcards/oc/ch20/mistakes
What is wrong with: "Below the yield stress a part lasts for ever."::Repeated loading can still cause fatigue.
What is wrong with: "Use $T$ in °C in the Larson–Miller equation."::It must be in kelvin.
What is wrong with: "Small grains always improve a metal."::They speed up creep at high temperature.

## Sequences
#flashcards/oc/ch20/order
Put in order: Life of a fatigue crack::Repeated slip roughens the surface → A tiny crack starts → The crack grows a little each cycle → Beach marks form as the loading changes → The crack reaches its critical length → The rest breaks in one go

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
