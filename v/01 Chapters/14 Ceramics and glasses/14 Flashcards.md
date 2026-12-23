---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 14
page: "flashcards"
tags: ["oc/ch14", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Trainers|Trainers]] [[14 Derivations|Derivations]] **Flashcards** [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Flashcards|◀ 13]] [[15 Flashcards|15 ▶]]

# 14 · Flashcards

> [!lede]
> 54 flashcards for chapter 14. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch14/definitions
Define: Glass::A solid with no long-range order, formed by cooling a liquid too fast for it to crystallise.
Define: Network modifier::An oxide such as Na₂O that breaks links in a silica network and lowers its viscosity.
Define: Sintering::The joining and densifying of powder particles by diffusion at high temperature.
Define: Flexural strength::The maximum tensile stress at fracture in a bend test.
Define: Weibull modulus::The exponent $m$ that measures how little the strength of a material varies.
Define: Characteristic strength::The stress $\sigma_0$ at which 37% of samples survive.
Define: Transformation toughening::Toughening by a stress-triggered phase change that squeezes a crack tip.
Define: Refractory::A material that keeps its strength and shape at very high temperature.

## Name the term
#flashcards/oc/ch14/terms
Which term means: A solid with no long-range order, formed by cooling a liquid too fast for it to crystallise.::Glass
Which term means: An oxide such as Na₂O that breaks links in a silica network and lowers its viscosity.::Network modifier
Which term means: The joining and densifying of powder particles by diffusion at high temperature.::Sintering
Which term means: The maximum tensile stress at fracture in a bend test.::Flexural strength
Which term means: The exponent $m$ that measures how little the strength of a material varies.::Weibull modulus
Which term means: The stress $\sigma_0$ at which 37% of samples survive.::Characteristic strength
Which term means: Toughening by a stress-triggered phase change that squeezes a crack tip.::Transformation toughening
Which term means: A material that keeps its strength and shape at very high temperature.::Refractory

## Equations
#flashcards/oc/ch14/equations
Write the equation for: Flexural strength, three-point bend::$\sigma = \frac{3FL}{2bd^2}$
In $\sigma = \frac{3FL}{2bd^2}$, what does each symbol mean?::$\sigma$ = flexural strength, $F$ = load at fracture, $L$ = distance between supports, $b$ = width of the bar, $d$ = depth of the bar.
When do you use: Flexural strength, three-point bend?::Use it for a rectangular bar loaded at the centre.
Write the equation for: Weibull survival probability::$P_s = \exp\left[-\left(\frac{\sigma}{\sigma_0}\right)^m\right]$
In $P_s = \exp\left[-\left(\frac{\sigma}{\sigma_0}\right)^m\right]$, what does each symbol mean?::$P_s$ = probability of survival, $\sigma$ = applied stress, $\sigma_0$ = characteristic strength, $m$ = Weibull modulus.
When do you use: Weibull survival probability?::Use it for samples of the same volume as the test pieces.
Write the equation for: Weibull size effect::$\frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m}$
In $\frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m}$, what does each symbol mean?::$\sigma_1$ = strength of a part of volume $V_1$, $\sigma_2$ = strength of a part of volume $V_2$.
When do you use: Weibull size effect?::Use it to scale from a small test bar to a large part at the same survival probability.
Write the equation for: Strength and porosity::$\sigma = \sigma_0e^{-nP}$
In $\sigma = \sigma_0e^{-nP}$, what does each symbol mean?::$P$ = volume fraction of pores, $n$ = an experimental constant of about 4 to 7.
When do you use: Strength and porosity?::Use it as an empirical guide.

## Key facts
#flashcards/oc/ch14/facts
What drives sintering?::Reduction of surface energy (area).
What does a high Weibull modulus mean?::Strength varies little: more reliable.
What fraction survives at $\sigma = \sigma_0$?::37% ($e^{-1}$).
Why add Na₂O to silica glass?::It breaks up the network and lowers the working temperature.
How does ion exchange strengthen glass?::Larger K⁺ ions replace Na⁺ and compress the surface.
Which phase change toughens zirconia?::Tetragonal to monoclinic.
Why test ceramics in bending?::They are hard to grip and align in tension.

## Explain why
#flashcards/oc/ch14/why
Why are ceramics brittle?::Dislocations move with great difficulty because slip would bring like charges together or break directional bonds. With no plastic flow to blunt them, cracks stay sharp and grow quickly.
Why is a large ceramic part usually weaker than a small one?::Strength is set by the largest flaw. A larger volume is more likely to contain a severe flaw.
Why does fine powder sinter faster than coarse powder?::Fine powder has more surface area, so the driving force is larger. The distances over which atoms must diffuse are also shorter.

## True or false
#flashcards/oc/ch14/truefalse
True or false: Glass has a sharp melting point.::False. Its viscosity falls gradually.
True or false: Pores lower the strength of a ceramic.::True. They reduce the area and act as flaws.
True or false: Ceramics are always electrical insulators.::False. Some conduct or superconduct, and silicon carbide is a semiconductor.
True or false: Tempered glass has a surface in compression.::True. The inside is in tension.

## Quick questions
#flashcards/oc/ch14/mcq
A material with $m = 50$ compared with one with $m = 5$ is::more consistent in strength ($m$ measures the spread, not the size, of the strength.)
At $\sigma = \sigma_0$ the probability of survival is::0.37 ($e^{-1} = 0.368$.)
The driving force for sintering is::the reduction of surface area (Surfaces have excess energy.)
Window glass has a lower working temperature than pure silica because of::sodium and calcium ions breaking the network (Modifiers cut Si–O–Si links.)

## Cause and effect
#flashcards/oc/ch14/cause
What does this lead to: Glass is quenched with air jets?::Its surface is left in compression
What does this lead to: The volume of a ceramic part is increased?::Its strength at a given survival probability falls
What does this lead to: Na₂O is added to silica?::The glass can be worked at a lower temperature
What does this lead to: Stress reaches tetragonal zirconia near a crack?::The grains transform and expand

## Common mistakes
#flashcards/oc/ch14/mistakes
What is wrong with: "$\sigma_0$ is the stress at which half the samples survive."::At $\sigma_0$ only 37% survive.
What is wrong with: "A high Weibull modulus means a strong ceramic."::It means a consistent one.
What is wrong with: "Sintering means melting the powder."::Particles join by diffusion below the melting point.

## Sequences
#flashcards/oc/ch14/order
Put in order: Making a dense alumina part::Mill the powder to a fine size → Mix with a binder → Press it to shape → Burn out the binder → Sinter at high temperature → Grind to final size

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
