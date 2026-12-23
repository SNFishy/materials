---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 27
page: "flashcards"
tags: ["oc/ch27", "oc/flashcards"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] [[27 Simple Notes|Simple]] [[27 Trainers|Trainers]] [[27 Derivations|Derivations]] **Flashcards** [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Flashcards|◀ 26]]

# 27 · Flashcards

> [!lede]
> 62 flashcards for chapter 27. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch27/definitions
Define: Resolution::The smallest distance between two points that can be told apart.
Define: Scanning electron microscope::A microscope that forms an image by scanning a focused electron beam across a surface.
Define: Transmission electron microscope::A microscope that forms an image from electrons passing through a very thin sample.
Define: Backscattered electron::A beam electron that bounces back out; heavier elements return more of them.
Define: Energy-dispersive X-ray spectroscopy::Identification of elements from the energies of X-rays emitted under an electron beam.
Define: Electron backscatter diffraction::Mapping of crystal orientation in the SEM from diffraction patterns.
Define: Differential scanning calorimetry::Measurement of heat flow into a sample as it is heated or cooled.
Define: X-ray photoelectron spectroscopy::A surface technique that gives composition and chemical state from the energies of emitted electrons.
Define: Fractography::The study of fracture surfaces to find the cause of failure.
Define: Root cause::The underlying reason for a failure, whose removal prevents it from happening again.

## Name the term
#flashcards/oc/ch27/terms
Which term means: The smallest distance between two points that can be told apart.::Resolution
Which term means: A microscope that forms an image by scanning a focused electron beam across a surface.::Scanning electron microscope
Which term means: A microscope that forms an image from electrons passing through a very thin sample.::Transmission electron microscope
Which term means: A beam electron that bounces back out; heavier elements return more of them.::Backscattered electron
Which term means: Identification of elements from the energies of X-rays emitted under an electron beam.::Energy-dispersive X-ray spectroscopy
Which term means: Mapping of crystal orientation in the SEM from diffraction patterns.::Electron backscatter diffraction
Which term means: Measurement of heat flow into a sample as it is heated or cooled.::Differential scanning calorimetry
Which term means: A surface technique that gives composition and chemical state from the energies of emitted electrons.::X-ray photoelectron spectroscopy
Which term means: The study of fracture surfaces to find the cause of failure.::Fractography
Which term means: The underlying reason for a failure, whose removal prevents it from happening again.::Root cause

## Equations
#flashcards/oc/ch27/equations
Write the equation for: Optical resolution::$d = \frac{0.61\lambda}{NA}$
In $d = \frac{0.61\lambda}{NA}$, what does each symbol mean?::$d$ = smallest resolvable distance, $\lambda$ = wavelength of light, $NA$ = numerical aperture of the lens.
When do you use: Optical resolution?::Use it for a diffraction-limited microscope.
Write the equation for: Electron wavelength::$\lambda = \frac{h}{\sqrt{2m_eeV}}$
In $\lambda = \frac{h}{\sqrt{2m_eeV}}$, what does each symbol mean?::$h$ = Planck constant, $m_e$ = electron mass, $V$ = accelerating voltage.
When do you use: Electron wavelength?::Use it below about 50 kV; correct for relativity above that.
Write the equation for: Vickers hardness::$HV = \frac{1.854F}{d^2}$
In $HV = \frac{1.854F}{d^2}$, what does each symbol mean?::$HV$ = Vickers hardness number, $F$ = load in kgf, $d$ = mean diagonal of the indent in mm.
When do you use: Vickers hardness?::Use it for any solid that indents without cracking.
Write the equation for: Mean linear intercept::$\bar l = \frac{L_T}{N}$
In $\bar l = \frac{L_T}{N}$, what does each symbol mean?::$\bar l$ = mean intercept length, $L_T$ = total length of test lines at true scale, $N$ = number of boundaries crossed.
When do you use: Mean linear intercept?::Use it to measure grain size.
Write the equation for: Crystallinity from DSC::$X_c = \frac{\Delta H_m}{\Delta H_m^{100\%}}$
In $X_c = \frac{\Delta H_m}{\Delta H_m^{100\%}}$, what does each symbol mean?::$X_c$ = crystalline fraction, $\Delta H_m$ = measured enthalpy of melting.
When do you use: Crystallinity from DSC?::Use it for semi-crystalline polymers, after subtracting any crystallisation on heating.

## Key facts
#flashcards/oc/ch27/facts
Resolution limit of a light microscope?::About 0.2 μm.
Which electrons show atomic-number contrast?::Backscattered electrons.
Which technique maps grain orientation in the SEM?::EBSD.
How thin must a TEM sample be?::About 100 nm or less.
Which technique finds $T_g$?::DSC (or DMA).
Which technique analyses the top few nanometres?::XPS.
First rule with a broken part?::Photograph it, and do not fit the faces together.
What do branching cracks suggest?::Stress-corrosion cracking.

## Explain why
#flashcards/oc/ch27/why
Why can an electron microscope see finer detail than a light microscope?::Resolution is limited by wavelength. Fast electrons have a wavelength thousands of times shorter than visible light, although lens errors stop them reaching the full limit.
Why should broken surfaces never be pushed back together?::Contact crushes and rubs fine features such as striations and dimples. These features are the evidence that shows how the crack grew.
Why is a metal etched before it is viewed in an optical microscope?::Polishing leaves a flat surface that reflects evenly. The etchant attacks boundaries and phases at different rates, which creates contrast.

## True or false
#flashcards/oc/ch27/truefalse
True or false: EDX can measure hydrogen.::False. Hydrogen emits no characteristic X-ray.
True or false: AFM works on insulating samples.::True. It senses force, not current.
True or false: The first step in failure analysis is to cut a section.::False. Record and examine first.
True or false: TEM samples must be thin enough for electrons to pass through.::True. About 100 nm or less.

## Quick questions
#flashcards/oc/ch27/mcq
To see dislocations directly you would use::a TEM (They show as dark lines through strain contrast.)
To identify an unknown plastic quickly and without damage, use::FTIR (Its spectrum is a fingerprint of the bonds.)
An SEM image in which a tungsten particle looks bright in an aluminium matrix probably used::backscattered electrons (Heavy atoms backscatter more strongly.)
A bolt shows beach marks starting from a corrosion pit. The most likely mechanism is::corrosion-assisted fatigue (The pit concentrated stress and started a fatigue crack.)

## Cause and effect
#flashcards/oc/ch27/cause
What does this lead to: A shorter wavelength is used in a microscope?::Finer detail can be resolved
What does this lead to: The surface is etched?::Grain boundaries become visible
What does this lead to: Fracture faces are rubbed together?::Evidence of the mechanism is destroyed
What does this lead to: A polymer has a melting peak in DSC?::It is at least partly crystalline

## Common mistakes
#flashcards/oc/ch27/mistakes
What is wrong with: "A higher magnification always shows more detail."::Not beyond the resolution limit.
What is wrong with: "EDX gives the chemical state of an element."::XPS does; EDX gives only which elements.
What is wrong with: "The fracture origin is always the weakest point of the design."::It may be a one-off flaw, damage or misuse.

## Sequences
#flashcards/oc/ch27/order
Put in order: Failure investigation::Gather service history → Photograph the parts as found → Examine the fracture by eye → Examine the origin with SEM and EDX → Section for microstructure and hardness → Compare with stress calculations → Report the root cause and prevention

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
