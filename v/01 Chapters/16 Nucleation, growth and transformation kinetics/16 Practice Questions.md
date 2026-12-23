---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 16
page: "questions"
tags: ["oc/ch16", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Trainers|Trainers]] [[16 Derivations|Derivations]] [[16 Flashcards|Flashcards]] **Questions** [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Practice Questions|◀ 15]] [[17 Practice Questions|17 ▶]]

# 16 · Practice Questions

> [!lede]
> 23 questions for chapter 16

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 16})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 16-1
> For a metal $\gamma = 0.20$ J m⁻², $L = 1.0\times10^9$ J m⁻³ and $T_m = 1000$ K. Find $r^*$ at an undercooling of 50 K. [3]
>
> > [!mine]- Mark scheme
> > - $|\Delta G_v| = \frac{1.0\times10^9\times50}{1000} = 5.0\times10^7$ J m⁻³ ✓
> > - $r^* = \frac{2\times0.20}{5.0\times10^7}$ ✓
> > - $r^* = 8.0$ nm ✓
>
>
> ### Question 16-2
> Explain the purpose of adding grain refiners to a casting alloy. [2]
>
> > [!mine]- Mark scheme
> > - They provide many sites for heterogeneous nucleation ✓
> > - giving fine equiaxed grains, which improves strength and toughness ✓
>
>
> ### Question 16-3
> Why does a TTT curve have a C shape? [3]
>
> > [!mine]- Model answer
> > Near the equilibrium temperature the driving force is small, so nucleation is slow. At low temperatures diffusion is slow. The transformation is fastest in between.
>
>
> ### Question 16-4
> Why do castings usually nucleate on the mould wall or on particles? [3]
>
> > [!mine]- Model answer
> > An existing surface replaces part of the new interface. This lowers the energy barrier, so nucleation needs far less undercooling.
>
>
> ### Question 16-5
> Why do fine precipitates coarsen when an alloy is kept hot? [3]
>
> > [!mine]- Model answer
> > Small particles have more interface per unit volume and a higher solubility around them. Solute diffuses from small to large particles, which reduces the total interface energy.
>
>
> ### Question 16-6
> True or false? A larger undercooling always gives a faster transformation. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** At low temperature slow diffusion takes over.
>
>
> ### Question 16-7
> True or false? Heterogeneous nucleation has the same critical radius as homogeneous. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Only the volume, and so the barrier, is smaller.
>
>
> ### Question 16-8
> True or false? Faster cooling gives finer dendrite arms. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** There is less time for coarsening.
>
>
> ### Question 16-9
> True or false? Pure water always freezes at 0 °C. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Clean droplets can be undercooled to nearly −40 °C.
>
>
> ### Question 16-10
> Find the critical radius in nm for homogeneous nucleation of solid copper at an undercooling of 150 K. ($\gamma = 0.13$ J m⁻², $L = 1.85\times10^9$ J m⁻³, $T_m = 1358$ K) [3]
>
> > [!mine]- Worked answer
> > $|\Delta G_v| = L\Delta T/T_m = 2.04\times10^{8}$ J m⁻³
> > $r^* = \dfrac{2\gamma}{|\Delta G_v|}$
> > $r^* = 1.27$ nm
> > **Answer: $1.27\ \text{nm}$**
>
>
> ### Question 16-11
> Find the barrier to homogeneous nucleation in units of $10^{-19}$ J for $\gamma = 0.1$ J m⁻² and $|\Delta G_v| = 2.5\times10^{8}$ J m⁻³. [3]
>
> > [!mine]- Worked answer
> > $\Delta G^* = \dfrac{16\pi\gamma^3}{3\Delta G_v^2}$
> > $= \dfrac{16\pi\times0.1^3}{3\times(2.5\times10^{8})^2}$ J
> > $= 2.68\times10^{-19}$ J
> > **Answer: $2.68\times10^{-19}\ \text{J}$**
>
>
> ### Question 16-12
> A transformation follows $y = 1 - e^{-kt^n}$ with $k = 2.0\times10^{-6}$ s⁻³ and $n = 3$. Find the fraction transformed after 120 s. [2]
>
> > [!mine]- Worked answer
> > $kt^n = 3.46$
> > $y = 1 - e^{-3.46}$
> > $y = 0.968$
> > **Answer: $0.968$**
>
>
> ### Question 16-13
> A transformation is half complete after 80 s, with Avrami exponent 2. Find the time in s for a fraction 0.99 to transform. [3]
>
> > [!mine]- Worked answer
> > $\left(\dfrac{t}{t_{1/2}}\right)^n = \dfrac{\ln(1-y)}{\ln0.5} = 6.64$
> > $t = 80\times6.64^{1/2}$
> > $t = 206$ s
> > **Answer: $206\ \text{s}$**
>
>
> ### Question 16-14
> Precipitates grow from a mean radius of 30 nm to 75 nm in 5 h. Predict the mean radius in nm after 1000 h in total. [3]
>
> > [!mine]- Worked answer
> > $K = \dfrac{75^3 - 30^3}{5} = 78975$ nm³ h⁻¹
> > $r^3 = 30^3 + 78975\times1000$
> > $r = 429$ nm
> > **Answer: $429\ \text{nm}$**
>
>
> ### Question 16-15
> Find the critical radius in nm for homogeneous nucleation of solid aluminium at an undercooling of 80 K. ($\gamma = 0.2$ J m⁻², $L = 1.07\times10^9$ J m⁻³, $T_m = 933$ K) [3]
>
> > [!mine]- Worked answer
> > $|\Delta G_v| = L\Delta T/T_m = 9.17\times10^{7}$ J m⁻³
> > $r^* = \dfrac{2\gamma}{|\Delta G_v|}$
> > $r^* = 4.36$ nm
> > **Answer: $4.36\ \text{nm}$**
>
>
> ### Question 16-16
> Find the barrier to homogeneous nucleation in units of $10^{-19}$ J for $\gamma = 0.25$ J m⁻² and $|\Delta G_v| = 3.0\times10^{8}$ J m⁻³. [3]
>
> > [!mine]- Worked answer
> > $\Delta G^* = \dfrac{16\pi\gamma^3}{3\Delta G_v^2}$
> > $= \dfrac{16\pi\times0.25^3}{3\times(3.0\times10^{8})^2}$ J
> > $= 29.1\times10^{-19}$ J
> > **Answer: $29.1\times10^{-19}\ \text{J}$**
>
>
> ### Question 16-17
> A transformation follows $y = 1 - e^{-kt^n}$ with $k = 5.0\times10^{-6}$ s⁻³ and $n = 3$. Find the fraction transformed after 90 s. [2]
>
> > [!mine]- Worked answer
> > $kt^n = 3.65$
> > $y = 1 - e^{-3.65}$
> > $y = 0.974$
> > **Answer: $0.974$**
>
>
> ### Question 16-18
> A transformation is half complete after 280 s, with Avrami exponent 4. Find the time in s for a fraction 0.1 to transform. [3]
>
> > [!mine]- Worked answer
> > $\left(\dfrac{t}{t_{1/2}}\right)^n = \dfrac{\ln(1-y)}{\ln0.5} = 0.152$
> > $t = 280\times0.152^{1/4}$
> > $t = 175$ s
> > **Answer: $175\ \text{s}$**
>
>
> ### Question 16-19
> Precipitates grow from a mean radius of 5 nm to 65 nm in 50 h. Predict the mean radius in nm after 500 h in total. [3]
>
> > [!mine]- Worked answer
> > $K = \dfrac{65^3 - 5^3}{50} = 5490$ nm³ h⁻¹
> > $r^3 = 5^3 + 5490\times500$
> > $r = 140$ nm
> > **Answer: $140\ \text{nm}$**
>
>
> ### Question 16-20
> Find the critical radius in nm for homogeneous nucleation of solid silver at an undercooling of 220 K. ($\gamma = 0.3$ J m⁻², $L = 1.1\times10^9$ J m⁻³, $T_m = 1235$ K) [3]
>
> > [!mine]- Worked answer
> > $|\Delta G_v| = L\Delta T/T_m = 1.96\times10^{8}$ J m⁻³
> > $r^* = \dfrac{2\gamma}{|\Delta G_v|}$
> > $r^* = 3.06$ nm
> > **Answer: $3.06\ \text{nm}$**
>
>
> ### Question 16-21
> Find the barrier to homogeneous nucleation in units of $10^{-19}$ J for $\gamma = 0.1$ J m⁻² and $|\Delta G_v| = 3.0\times10^{8}$ J m⁻³. [3]
>
> > [!mine]- Worked answer
> > $\Delta G^* = \dfrac{16\pi\gamma^3}{3\Delta G_v^2}$
> > $= \dfrac{16\pi\times0.1^3}{3\times(3.0\times10^{8})^2}$ J
> > $= 1.86\times10^{-19}$ J
> > **Answer: $1.86\times10^{-19}\ \text{J}$**
>
>
> ### Question 16-22
> A transformation follows $y = 1 - e^{-kt^n}$ with $k = 1.0\times10^{-6}$ s⁻³ and $n = 3$. Find the fraction transformed after 60 s. [2]
>
> > [!mine]- Worked answer
> > $kt^n = 0.216$
> > $y = 1 - e^{-0.216}$
> > $y = 0.194$
> > **Answer: $0.194$**
>
>
> ### Question 16-23
> A transformation is half complete after 80 s, with Avrami exponent 2. Find the time in s for a fraction 0.95 to transform. [3]
>
> > [!mine]- Worked answer
> > $\left(\dfrac{t}{t_{1/2}}\right)^n = \dfrac{\ln(1-y)}{\ln0.5} = 4.32$
> > $t = 80\times4.32^{1/2}$
> > $t = 166$ s
> > **Answer: $166\ \text{s}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
