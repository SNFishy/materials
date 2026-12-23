---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 25
page: "questions"
tags: ["oc/ch25", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Trainers|Trainers]] [[25 Derivations|Derivations]] [[25 Flashcards|Flashcards]] **Questions** [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Practice Questions|◀ 24]] [[26 Practice Questions|26 ▶]]

# 25 · Practice Questions

> [!lede]
> 23 questions for chapter 25

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 25})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 25-1
> A composite has 55% carbon fibre ($E = 230$ GPa) in epoxy ($E = 3.0$ GPa). Find $E_1$ and $E_2$ by the Voigt and Reuss models. [3]
>
> > [!mine]- Mark scheme
> > - $E_1 = 0.55\times230 + 0.45\times3.0 = 128$ GPa ✓
> > - $\frac1{E_2} = \frac{0.55}{230} + \frac{0.45}{3.0}$ ✓
> > - $E_2 = 6.6$ GPa ✓
>
>
> ### Question 25-2
> Glass fibres have strength 2.0 GPa, diameter 10 μm and interface shear strength 25 MPa. Find the critical length and state whether 1.0 mm fibres can be fully loaded. [3]
>
> > [!mine]- Mark scheme
> > - $l_c = \frac{2.0\times10^9\times10\times10^{-6}}{2\times25\times10^6}$ ✓
> > - $l_c = 0.40$ mm ✓
> > - Yes, because 1.0 mm is longer than $l_c$ ✓
>
>
> ### Question 25-3
> Why is a composite of two brittle materials tough? [3]
>
> > [!mine]- Model answer
> > Cracks are deflected along the weak interfaces instead of running straight through. Fibres then bridge the crack and pull out, which absorbs a lot of energy by friction.
>
>
> ### Question 25-4
> Why should the interface not be too strong? [3]
>
> > [!mine]- Model answer
> > With a very strong interface cracks run straight through fibre and matrix. There is no debonding or pull-out, so little energy is absorbed.
>
>
> ### Question 25-5
> Why are laminates made with plies in several directions? [2]
>
> > [!mine]- Model answer
> > One ply is stiff and strong only along its fibres. Plies at different angles carry loads in different directions.
>
>
> ### Question 25-6
> True or false? The matrix carries most of the axial load in a good composite. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The fibres carry most of it.
>
>
> ### Question 25-7
> True or false? Transverse strength is usually lower than axial strength. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It depends on the matrix and interface.
>
>
> ### Question 25-8
> True or false? Impact damage in CFRP is always visible on the surface. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Hidden delamination is common.
>
>
> ### Question 25-9
> True or false? The transverse modulus rises slowly with fibre content until the fraction is high. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The matrix dominates.
>
>
> ### Question 25-10
> Find $E_1$ in GPa for aligned fibres with $V_f = 0.45$, $E_f = 86$ GPa, $E_m = 3.5$ GPa. [2]
>
> > [!mine]- Worked answer
> > $E_1 = V_fE_f + (1-V_f)E_m$
> > $E_1 = 40.6$ GPa
> > **Answer: $40.6\ \text{GPa}$**
>
>
> ### Question 25-11
> Use the equal-stress model to find $E_2$ in GPa for $V_f = 0.55$, $E_f = 86$ GPa, $E_m = 2.5$ GPa. [3]
>
> > [!mine]- Worked answer
> > $\dfrac1{E_2} = \dfrac{0.55}{86} + \dfrac{0.45}{2.5}$
> > $= 0.186$ GPa⁻¹
> > $E_2 = 5.36$ GPa
> > **Answer: $5.36\ \text{GPa}$**
>
>
> ### Question 25-12
> What percentage of an axial load is carried by the fibres when $V_f = 0.25$, $E_f = 230$ GPa and $E_m = 3$ GPa? [3]
>
> > [!mine]- Worked answer
> > $E_1 = 59.8$ GPa
> > Share $= \dfrac{V_fE_f}{E_1} = \dfrac{0.25\times230}{59.8}$
> > $= 96.2$ %
> > **Answer: $96.2\ \text{\%}$**
>
>
> ### Question 25-13
> Fibres have strength 4 GPa, diameter 10 μm and interface shear strength 15 MPa. Find the critical length in mm. [2]
>
> > [!mine]- Worked answer
> > $l_c = \dfrac{\sigma_fd}{2\tau}$
> > $= \dfrac{4\times10^9\times10\times10^{-6}}{2\times15\times10^6}$ m
> > $= 1.33$ mm
> > **Answer: $1.33\ \text{mm}$**
>
>
> ### Question 25-14
> Find the axial strength in MPa of a composite with $V_f = 0.55$, fibre strength 1800 MPa and matrix stress 20 MPa at fibre failure. [2]
>
> > [!mine]- Worked answer
> > $\sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m'$
> > $= 0.55\times1800 + 0.45\times20$
> > $= 999$ MPa
> > **Answer: $999\ \text{MPa}$**
>
>
> ### Question 25-15
> Aligned fibres of strength 3500 MPa are 1 mm long; the critical length is 0.5 mm. Find the average fibre stress at failure in MPa. [2]
>
> > [!mine]- Worked answer
> > $\bar\sigma_f = \sigma_f\left(1 - \dfrac{l_c}{2l}\right)$
> > $= 3500\left(1 - \dfrac{0.5}{2\times1}\right)$
> > $= 2625$ MPa
> > **Answer: $2625\ \text{MPa}$**
>
>
> ### Question 25-16
> Find $E_1$ in GPa for aligned fibres with $V_f = 0.65$, $E_f = 390$ GPa, $E_m = 3.5$ GPa. [2]
>
> > [!mine]- Worked answer
> > $E_1 = V_fE_f + (1-V_f)E_m$
> > $E_1 = 255$ GPa
> > **Answer: $255\ \text{GPa}$**
>
>
> ### Question 25-17
> Use the equal-stress model to find $E_2$ in GPa for $V_f = 0.35$, $E_f = 72$ GPa, $E_m = 4$ GPa. [3]
>
> > [!mine]- Worked answer
> > $\dfrac1{E_2} = \dfrac{0.35}{72} + \dfrac{0.65}{4}$
> > $= 0.167$ GPa⁻¹
> > $E_2 = 5.98$ GPa
> > **Answer: $5.98\ \text{GPa}$**
>
>
> ### Question 25-18
> What percentage of an axial load is carried by the fibres when $V_f = 0.35$, $E_f = 390$ GPa and $E_m = 3$ GPa? [3]
>
> > [!mine]- Worked answer
> > $E_1 = 138$ GPa
> > Share $= \dfrac{V_fE_f}{E_1} = \dfrac{0.35\times390}{138}$
> > $= 98.6$ %
> > **Answer: $98.6\ \text{\%}$**
>
>
> ### Question 25-19
> Fibres have strength 3.5 GPa, diameter 7 μm and interface shear strength 30 MPa. Find the critical length in mm. [2]
>
> > [!mine]- Worked answer
> > $l_c = \dfrac{\sigma_fd}{2\tau}$
> > $= \dfrac{3.5\times10^9\times7\times10^{-6}}{2\times30\times10^6}$ m
> > $= 0.408$ mm
> > **Answer: $0.408\ \text{mm}$**
>
>
> ### Question 25-20
> Find the axial strength in MPa of a composite with $V_f = 0.65$, fibre strength 1800 MPa and matrix stress 30 MPa at fibre failure. [2]
>
> > [!mine]- Worked answer
> > $\sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m'$
> > $= 0.65\times1800 + 0.35\times30$
> > $= 1180$ MPa
> > **Answer: $1180\ \text{MPa}$**
>
>
> ### Question 25-21
> Aligned fibres of strength 2400 MPa are 2 mm long; the critical length is 0.8 mm. Find the average fibre stress at failure in MPa. [2]
>
> > [!mine]- Worked answer
> > $\bar\sigma_f = \sigma_f\left(1 - \dfrac{l_c}{2l}\right)$
> > $= 2400\left(1 - \dfrac{0.8}{2\times2}\right)$
> > $= 1920$ MPa
> > **Answer: $1920\ \text{MPa}$**
>
>
> ### Question 25-22
> Find $E_1$ in GPa for aligned fibres with $V_f = 0.4$, $E_f = 390$ GPa, $E_m = 4$ GPa. [2]
>
> > [!mine]- Worked answer
> > $E_1 = V_fE_f + (1-V_f)E_m$
> > $E_1 = 158$ GPa
> > **Answer: $158\ \text{GPa}$**
>
>
> ### Question 25-23
> Use the equal-stress model to find $E_2$ in GPa for $V_f = 0.4$, $E_f = 86$ GPa, $E_m = 2.5$ GPa. [3]
>
> > [!mine]- Worked answer
> > $\dfrac1{E_2} = \dfrac{0.4}{86} + \dfrac{0.6}{2.5}$
> > $= 0.245$ GPa⁻¹
> > $E_2 = 4.09$ GPa
> > **Answer: $4.09\ \text{GPa}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
