---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 22
page: "questions"
tags: ["oc/ch22", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Trainers|Trainers]] [[22 Derivations|Derivations]] [[22 Flashcards|Flashcards]] **Questions** [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Practice Questions|◀ 21]] [[23 Practice Questions|23 ▶]]

# 22 · Practice Questions

> [!lede]
> 23 questions for chapter 22

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 22})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 22-1
> Copper has $\tau_c = 25$ MPa after some cold work. Estimate the yield stress of a random polycrystal. [2]
>
> > [!mine]- Mark scheme
> > - $\sigma_y = 3.06\times25$ ✓
> > - $\sigma_y = 77$ MPa ✓
>
>
> ### Question 22-2
> A thin-walled tube has principal stresses 200, 100 and 0 MPa. Find the von Mises and Tresca stresses. [3]
>
> > [!mine]- Mark scheme
> > - $\sigma_{vM} = \sqrt{\frac12(100^2 + 100^2 + 200^2)}$ ✓
> > - $\sigma_{vM} = 173$ MPa ✓
> > - $\sigma_T = 200$ MPa ✓
>
>
> ### Question 22-3
> Why does a metal with low stacking-fault energy work-harden strongly? [3]
>
> > [!mine]- Model answer
> > Its dislocations are split into widely spaced partials. These must come together before the dislocation can cross-slip, so obstacles are hard to avoid and dislocations pile up.
>
>
> ### Question 22-4
> Why is the polycrystal yield stress larger than twice the critical resolved shear stress? [3]
>
> > [!mine]- Model answer
> > Most grains are not in the best orientation for slip. Each must also use several slip systems to stay joined to its neighbours, so a higher stress is needed.
>
>
> ### Question 22-5
> Why does hydrostatic pressure not cause plastic flow? [2]
>
> > [!mine]- Model answer
> > It has no shear component on any plane. Dislocations move only under shear stress.
>
>
> ### Question 22-6
> True or false? A dislocation with a large Burgers vector has more energy. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Energy goes as $b^2$.
>
>
> ### Question 22-7
> True or false? The Taylor factor can be less than 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is at least 2 for cubic metals.
>
>
> ### Question 22-8
> True or false? In pure shear the Tresca criterion predicts yield at a lower stress than von Mises. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $0.5\sigma_y$ against $0.577\sigma_y$.
>
>
> ### Question 22-9
> True or false? Rolling usually leaves grain orientations random. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It produces a texture.
>
>
> ### Question 22-10
> A random FCC polycrystal has a critical resolved shear stress of 10 MPa. Estimate its yield stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_y = M\tau_c$ with $M = 3.06$
> > $\sigma_y = 30.6$ MPa
> > **Answer: $30.6\ \text{MPa}$**
>
>
> ### Question 22-11
> The principal stresses are 180, -40 and -50 MPa. Find the von Mises stress in MPa. [3]
>
> > [!mine]- Worked answer
> > $\sigma_{vM} = \sqrt{\frac12[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2]}$
> > Sum of squares $= 1.01\times10^{5}$ MPa²
> > $\sigma_{vM} = 225$ MPa
> > **Answer: $225\ \text{MPa}$**
>
>
> ### Question 22-12
> The principal stresses are 340, 50 and 0 MPa. Find the Tresca equivalent stress in MPa. [2]
>
> > [!mine]- Worked answer
> > Largest 340 MPa, smallest 0 MPa
> > $\sigma_T = \sigma_{max} - \sigma_{min} = 340$ MPa
> > **Answer: $340\ \text{MPa}$**
>
>
> ### Question 22-13
> Find the force per unit length in mN m⁻¹ on a dislocation with $b = 0.256$ nm under a resolved shear stress of 85 MPa. [2]
>
> > [!mine]- Worked answer
> > $F/L = \tau b = 85\times10^6\times0.256\times10^{-9}$ N m⁻¹
> > $= 21.8$ mN m⁻¹
> > **Answer: $21.8\ \text{mN m}^{-1}$**
>
>
> ### Question 22-14
> Find the shear stress in MPa needed to operate a Frank–Read source 0.3 μm long ($G = 26$ GPa, $b = 0.25$ nm). [2]
>
> > [!mine]- Worked answer
> > $\tau \approx Gb/L$
> > $= \dfrac{26\times10^9\times0.25\times10^{-9}}{0.3\times10^{-6}}$ Pa
> > $= 21.7$ MPa
> > **Answer: $21.7\ \text{MPa}$**
>
>
> ### Question 22-15
> Taking $U = \frac12Gb^2$ per unit length, find the stored energy in kJ m⁻³ for a dislocation density of $5.0\times10^{15}$ m⁻² ($G = 80$ GPa, $b = 0.256$ nm). [3]
>
> > [!mine]- Worked answer
> > $U = \frac12Gb^2 = 2.62\times10^{-9}$ J m⁻¹
> > Energy per volume $= U\rho = 2.62\times10^{-9}\times5.0\times10^{15}$ J m⁻³
> > $= 13100$ kJ m⁻³
> > **Answer: $13100\ \text{kJ m}^{-3}$**
>
>
> ### Question 22-16
> A random FCC polycrystal has a critical resolved shear stress of 45 MPa. Estimate its yield stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_y = M\tau_c$ with $M = 3.06$
> > $\sigma_y = 138$ MPa
> > **Answer: $138\ \text{MPa}$**
>
>
> ### Question 22-17
> The principal stresses are 320, 0 and -50 MPa. Find the von Mises stress in MPa. [3]
>
> > [!mine]- Worked answer
> > $\sigma_{vM} = \sqrt{\frac12[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2]}$
> > Sum of squares $= 2.42\times10^{5}$ MPa²
> > $\sigma_{vM} = 348$ MPa
> > **Answer: $348\ \text{MPa}$**
>
>
> ### Question 22-18
> The principal stresses are 400, 30 and 0 MPa. Find the Tresca equivalent stress in MPa. [2]
>
> > [!mine]- Worked answer
> > Largest 400 MPa, smallest 0 MPa
> > $\sigma_T = \sigma_{max} - \sigma_{min} = 400$ MPa
> > **Answer: $400\ \text{MPa}$**
>
>
> ### Question 22-19
> Find the force per unit length in mN m⁻¹ on a dislocation with $b = 0.25$ nm under a resolved shear stress of 50 MPa. [2]
>
> > [!mine]- Worked answer
> > $F/L = \tau b = 50\times10^6\times0.25\times10^{-9}$ N m⁻¹
> > $= 12.5$ mN m⁻¹
> > **Answer: $12.5\ \text{mN m}^{-1}$**
>
>
> ### Question 22-20
> Find the shear stress in MPa needed to operate a Frank–Read source 0.1 μm long ($G = 80$ GPa, $b = 0.256$ nm). [2]
>
> > [!mine]- Worked answer
> > $\tau \approx Gb/L$
> > $= \dfrac{80\times10^9\times0.256\times10^{-9}}{0.1\times10^{-6}}$ Pa
> > $= 205$ MPa
> > **Answer: $205\ \text{MPa}$**
>
>
> ### Question 22-21
> Taking $U = \frac12Gb^2$ per unit length, find the stored energy in kJ m⁻³ for a dislocation density of $1.0\times10^{14}$ m⁻² ($G = 80$ GPa, $b = 0.256$ nm). [3]
>
> > [!mine]- Worked answer
> > $U = \frac12Gb^2 = 2.62\times10^{-9}$ J m⁻¹
> > Energy per volume $= U\rho = 2.62\times10^{-9}\times1.0\times10^{14}$ J m⁻³
> > $= 262$ kJ m⁻³
> > **Answer: $262\ \text{kJ m}^{-3}$**
>
>
> ### Question 22-22
> A random FCC polycrystal has a critical resolved shear stress of 105 MPa. Estimate its yield stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_y = M\tau_c$ with $M = 3.06$
> > $\sigma_y = 321$ MPa
> > **Answer: $321\ \text{MPa}$**
>
>
> ### Question 22-23
> The principal stresses are 360, 140 and 0 MPa. Find the von Mises stress in MPa. [3]
>
> > [!mine]- Worked answer
> > $\sigma_{vM} = \sqrt{\frac12[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2]}$
> > Sum of squares $= 1.98\times10^{5}$ MPa²
> > $\sigma_{vM} = 314$ MPa
> > **Answer: $314\ \text{MPa}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
