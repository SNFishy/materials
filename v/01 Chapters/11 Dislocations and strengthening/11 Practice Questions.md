---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 11
page: "questions"
tags: ["oc/ch11", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Trainers|Trainers]] [[11 Derivations|Derivations]] [[11 Flashcards|Flashcards]] **Questions** [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Practice Questions|◀ 10]] [[12 Practice Questions|12 ▶]]

# 11 · Practice Questions

> [!lede]
> 23 questions for chapter 11

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 11})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 11-1
> A steel has $\sigma_0 = 70$ MPa and $k_y = 0.74$ MPa m^½. Calculate its yield stress for a grain size of 25 μm. [2]
>
> > [!mine]- Mark scheme
> > - $\sigma_y = 70 + 0.74/\sqrt{25\times10^{-6}}$ ✓
> > - $\sigma_y = 218$ MPa ✓
>
>
> ### Question 11-2
> Describe the three heat-treatment steps used to age-harden an aluminium–copper alloy and the purpose of each. [3]
>
> > [!mine]- Mark scheme
> > - Solution treatment: heat to dissolve the copper into one phase ✓
> > - Quench: trap the copper in supersaturated solid solution ✓
> > - Age: hold at moderate temperature so fine precipitates form ✓
>
>
> ### Question 11-3
> Why does reducing the grain size make a metal stronger? [3]
>
> > [!mine]- Model answer
> > Neighbouring grains have different orientations, so dislocations cannot pass straight through a boundary and pile up there. Smaller grains have more boundary and shorter pile-ups, so a higher stress is needed.
>
>
> ### Question 11-4
> Why does cold working make a metal harder but less ductile? [3]
>
> > [!mine]- Model answer
> > Deformation multiplies dislocations, which tangle and block one another. Slip becomes harder, so the yield stress rises, but there is less capacity left for further slip before fracture.
>
>
> ### Question 11-5
> Why does strength pass through a peak during ageing? [3]
>
> > [!mine]- Model answer
> > At first more and larger precipitates form and block dislocations. With longer ageing they coarsen and the spacing between them grows, so dislocations bow between them more easily.
>
>
> ### Question 11-6
> True or false? Work hardening strengthens the atomic bonds. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It adds dislocations; the bonds are unchanged.
>
>
> ### Question 11-7
> True or false? Smaller grains improve both strength and toughness. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The only common mechanism that does.
>
>
> ### Question 11-8
> True or false? The Young modulus rises a lot with cold work. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It depends on bonding and hardly changes.
>
>
> ### Question 11-9
> True or false? Slip occurs most easily on close-packed planes. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They are the most widely spaced and smoothest.
>
>
> ### Question 11-10
> A crystal is pulled with 20 MPa. The slip-plane normal is at 60° to the load and the slip direction at 45°. Find the resolved shear stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\tau = \sigma\cos\phi\cos\lambda$
> > Schmid factor $= \cos60^\circ\cos45^\circ = 0.354$
> > $\tau = 7.07$ MPa
> > **Answer: $7.07\ \text{MPa}$**
>
>
> ### Question 11-11
> A crystal has a critical resolved shear stress of 28 MPa. Its only active system has $\phi = 60$° and $\lambda = 40$°. Find the tensile yield stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\cos\phi\cos\lambda = 0.383$
> > $\sigma_y = \dfrac{\tau_c}{\cos\phi\cos\lambda}$
> > $\sigma_y = 73.1$ MPa
> > **Answer: $73.1\ \text{MPa}$**
>
>
> ### Question 11-12
> A metal has $\sigma_0 = 140$ MPa and $k_y = 0.31$ MPa m^½. Find its yield stress in MPa for a grain size of 2 μm. [3]
>
> > [!mine]- Worked answer
> > $\sigma_y = \sigma_0 + k_yd^{-1/2}$
> > $k_yd^{-1/2} = 0.31/\sqrt{2\times10^{-6}} = 219$ MPa
> > $\sigma_y = 359$ MPa
> > **Answer: $359\ \text{MPa}$**
>
>
> ### Question 11-13
> Find the increase in shear yield stress in MPa from a dislocation density of $1.0\times10^{14}$ m⁻² with $\alpha = 0.3$, $G = 26$ GPa and $b = 0.286$ nm. [3]
>
> > [!mine]- Worked answer
> > $\Delta\tau = \alpha Gb\sqrt\rho$
> > $= 0.3\times26\times10^9\times0.286\times10^{-9}\times\sqrt{1.0\times10^{14}}$ Pa
> > $= 22.3$ MPa
> > **Answer: $22.3\ \text{MPa}$**
>
>
> ### Question 11-14
> Hard particles are 120 nm apart in a metal with $G = 76$ GPa and $b = 0.256$ nm. Estimate the Orowan shear stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\tau = Gb/L$
> > $\tau = 76\times10^9\times0.256/120$ Pa
> > $\tau = 162$ MPa
> > **Answer: $162\ \text{MPa}$**
>
>
> ### Question 11-15
> A rod is drawn from 16 mm to 11 mm diameter. Find the percentage cold work. [2]
>
> > [!mine]- Worked answer
> > $\%CW = \left(1 - \dfrac{d^2}{d_0^2}\right)\times100$
> > $= 52.7$ %
> > **Answer: $52.7\ \text{\%}$**
>
>
> ### Question 11-16
> A crystal is pulled with 50 MPa. The slip-plane normal is at 65° to the load and the slip direction at 70°. Find the resolved shear stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\tau = \sigma\cos\phi\cos\lambda$
> > Schmid factor $= \cos65^\circ\cos70^\circ = 0.145$
> > $\tau = 7.23$ MPa
> > **Answer: $7.23\ \text{MPa}$**
>
>
> ### Question 11-17
> A crystal has a critical resolved shear stress of 5.7 MPa. Its only active system has $\phi = 65$° and $\lambda = 55$°. Find the tensile yield stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\cos\phi\cos\lambda = 0.242$
> > $\sigma_y = \dfrac{\tau_c}{\cos\phi\cos\lambda}$
> > $\sigma_y = 23.5$ MPa
> > **Answer: $23.5\ \text{MPa}$**
>
>
> ### Question 11-18
> A metal has $\sigma_0 = 85$ MPa and $k_y = 0.11$ MPa m^½. Find its yield stress in MPa for a grain size of 20 μm. [3]
>
> > [!mine]- Worked answer
> > $\sigma_y = \sigma_0 + k_yd^{-1/2}$
> > $k_yd^{-1/2} = 0.11/\sqrt{20\times10^{-6}} = 24.6$ MPa
> > $\sigma_y = 110$ MPa
> > **Answer: $110\ \text{MPa}$**
>
>
> ### Question 11-19
> Find the increase in shear yield stress in MPa from a dislocation density of $1.0\times10^{15}$ m⁻² with $\alpha = 0.3$, $G = 45$ GPa and $b = 0.286$ nm. [3]
>
> > [!mine]- Worked answer
> > $\Delta\tau = \alpha Gb\sqrt\rho$
> > $= 0.3\times45\times10^9\times0.286\times10^{-9}\times\sqrt{1.0\times10^{15}}$ Pa
> > $= 122$ MPa
> > **Answer: $122\ \text{MPa}$**
>
>
> ### Question 11-20
> Hard particles are 300 nm apart in a metal with $G = 45$ GPa and $b = 0.256$ nm. Estimate the Orowan shear stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\tau = Gb/L$
> > $\tau = 45\times10^9\times0.256/300$ Pa
> > $\tau = 38.4$ MPa
> > **Answer: $38.4\ \text{MPa}$**
>
>
> ### Question 11-21
> A rod is drawn from 20 mm to 18 mm diameter. Find the percentage cold work. [2]
>
> > [!mine]- Worked answer
> > $\%CW = \left(1 - \dfrac{d^2}{d_0^2}\right)\times100$
> > $= 19$ %
> > **Answer: $19\ \text{\%}$**
>
>
> ### Question 11-22
> A crystal is pulled with 60 MPa. The slip-plane normal is at 45° to the load and the slip direction at 60°. Find the resolved shear stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\tau = \sigma\cos\phi\cos\lambda$
> > Schmid factor $= \cos45^\circ\cos60^\circ = 0.354$
> > $\tau = 21.2$ MPa
> > **Answer: $21.2\ \text{MPa}$**
>
>
> ### Question 11-23
> A crystal has a critical resolved shear stress of 20 MPa. Its only active system has $\phi = 40$° and $\lambda = 50$°. Find the tensile yield stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\cos\phi\cos\lambda = 0.492$
> > $\sigma_y = \dfrac{\tau_c}{\cos\phi\cos\lambda}$
> > $\sigma_y = 40.6$ MPa
> > **Answer: $40.6\ \text{MPa}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
