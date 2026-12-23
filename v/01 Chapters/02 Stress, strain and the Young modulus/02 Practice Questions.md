---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 2
page: "questions"
tags: ["oc/ch02", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Trainers|Trainers]] [[02 Derivations|Derivations]] [[02 Flashcards|Flashcards]] **Questions** [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Practice Questions|◀ 1]] [[03 Practice Questions|3 ▶]]

# 2 · Practice Questions

> [!lede]
> 23 questions for chapter 2

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 2})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 2-1
> A wire of length 1.5 m and cross-sectional area $2.0\times10^{-7}$ m² extends by 1.2 mm under a 20 N load. Calculate its Young modulus. [3]
>
> > [!mine]- Mark scheme
> > - Stress $= 20/(2.0\times10^{-7}) = 1.0\times10^{8}$ Pa ✓
> > - Strain $= 1.2\times10^{-3}/1.5 = 8.0\times10^{-4}$ ✓
> > - $E = 1.25\times10^{11}$ Pa ✓
>
>
> ### Question 2-2
> Explain why a micrometer reading should be taken at several points along the wire and in perpendicular directions. [2]
>
> > [!mine]- Mark scheme
> > - The wire may not be uniform along its length or perfectly circular ✓
> > - Averaging reduces the random uncertainty in the diameter ✓
>
>
> ### Question 2-3
> Why is the Young modulus a property of the material and not of the sample? [3]
>
> > [!mine]- Model answer
> > It is stress divided by strain. Stress takes out the effect of area and strain takes out the effect of length, so the shape of the sample cancels.
>
>
> ### Question 2-4
> Why does the diameter dominate the uncertainty in a Young modulus experiment? [2]
>
> > [!mine]- Model answer
> > The diameter is small, so its percentage uncertainty is large. It is squared when finding the area, which doubles that percentage uncertainty.
>
>
> ### Question 2-5
> Why does a bar get thinner when it is stretched? [2]
>
> > [!mine]- Model answer
> > Atoms pulled apart lengthways are drawn closer together sideways to keep their bonds near the equilibrium length. The sideways contraction is described by Poisson's ratio.
>
>
> ### Question 2-6
> True or false? Strain is measured in metres. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It has no unit.
>
>
> ### Question 2-7
> True or false? A stiffer material has a larger Young modulus. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It strains less for the same stress.
>
>
> ### Question 2-8
> True or false? A material with a high modulus must also be strong. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Glass is as stiff as aluminium but breaks easily in tension.
>
>
> ### Question 2-9
> True or false? $1$ MPa $= 1$ N mm⁻². Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $10^6$ N m⁻² $= 1$ N per $10^{-6}$ m².
>
>
> ### Question 2-10
> A wire of diameter 0.5 mm carries 220 N. Find the tensile stress in MPa. [3]
>
> > [!mine]- Worked answer
> > $A = \pi d^2/4 = 0.196$ mm²
> > $\sigma = F/A = 220/0.196$ N mm⁻²
> > $\sigma = 1120$ MPa
> > **Answer: $1120\ \text{MPa}$**
>
>
> ### Question 2-11
> A aluminium wire ($E = 70$ GPa) is 3 m long with cross-sectional area 0.8 mm². Find its extension in mm under a load of 130 N. [3]
>
> > [!mine]- Worked answer
> > $\sigma = 130/0.8 = 162$ MPa
> > $\varepsilon = \sigma/E = 0.00232$
> > $\Delta L = \varepsilon L = 6.96$ mm
> > **Answer: $6.96\ \text{mm}$**
>
>
> ### Question 2-12
> A wire 1.5 m long with cross-sectional area 0.2 mm² extends by 9 mm when loaded with 120 N. Find its Young modulus in GPa. [3]
>
> > [!mine]- Worked answer
> > $\sigma = 600$ MPa
> > $\varepsilon = \Delta L/L = 0.006$
> > $E = \sigma/\varepsilon = 100$ GPa
> > **Answer: $100\ \text{GPa}$**
>
>
> ### Question 2-13
> A metal with $E = 125$ GPa is loaded elastically to 340 MPa. Find the energy stored per unit volume in kJ m⁻³. [3]
>
> > [!mine]- Worked answer
> > $u = \dfrac{\sigma^2}{2E}$
> > $u = \dfrac{(340\times10^6)^2}{2\times125\times10^9}$ J m⁻³
> > $u = 462$ kJ m⁻³
> > **Answer: $462\ \text{kJ m}^{-3}$**
>
>
> ### Question 2-14
> An isotropic metal has $E = 80$ GPa and Poisson's ratio 0.35. Find its shear modulus in GPa. [2]
>
> > [!mine]- Worked answer
> > $G = \dfrac{E}{2(1+\nu)}$
> > $G = 29.6$ GPa
> > **Answer: $29.6\ \text{GPa}$**
>
>
> ### Question 2-15
> A wire of diameter 1.2 mm carries 730 N. Find the tensile stress in MPa. [3]
>
> > [!mine]- Worked answer
> > $A = \pi d^2/4 = 1.13$ mm²
> > $\sigma = F/A = 730/1.13$ N mm⁻²
> > $\sigma = 645$ MPa
> > **Answer: $645\ \text{MPa}$**
>
>
> ### Question 2-16
> A steel wire ($E = 210$ GPa) is 3 m long with cross-sectional area 1 mm². Find its extension in mm under a load of 40 N. [3]
>
> > [!mine]- Worked answer
> > $\sigma = 40/1 = 40$ MPa
> > $\varepsilon = \sigma/E = 1.90\times10^{-4}$
> > $\Delta L = \varepsilon L = 0.571$ mm
> > **Answer: $0.571\ \text{mm}$**
>
>
> ### Question 2-17
> A wire 3.75 m long with cross-sectional area 0.25 mm² extends by 23.33 mm when loaded with 140 N. Find its Young modulus in GPa. [3]
>
> > [!mine]- Worked answer
> > $\sigma = 560$ MPa
> > $\varepsilon = \Delta L/L = 0.00622$
> > $E = \sigma/\varepsilon = 90.0$ GPa
> > **Answer: $90.0\ \text{GPa}$**
>
>
> ### Question 2-18
> A metal with $E = 210$ GPa is loaded elastically to 480 MPa. Find the energy stored per unit volume in kJ m⁻³. [3]
>
> > [!mine]- Worked answer
> > $u = \dfrac{\sigma^2}{2E}$
> > $u = \dfrac{(480\times10^6)^2}{2\times210\times10^9}$ J m⁻³
> > $u = 549$ kJ m⁻³
> > **Answer: $549\ \text{kJ m}^{-3}$**
>
>
> ### Question 2-19
> An isotropic metal has $E = 215$ GPa and Poisson's ratio 0.35. Find its shear modulus in GPa. [2]
>
> > [!mine]- Worked answer
> > $G = \dfrac{E}{2(1+\nu)}$
> > $G = 79.6$ GPa
> > **Answer: $79.6\ \text{GPa}$**
>
>
> ### Question 2-20
> A wire of diameter 1.5 mm carries 80 N. Find the tensile stress in MPa. [3]
>
> > [!mine]- Worked answer
> > $A = \pi d^2/4 = 1.77$ mm²
> > $\sigma = F/A = 80/1.77$ N mm⁻²
> > $\sigma = 45.3$ MPa
> > **Answer: $45.3\ \text{MPa}$**
>
>
> ### Question 2-21
> A tungsten wire ($E = 400$ GPa) is 5 m long with cross-sectional area 1.5 mm². Find its extension in mm under a load of 30 N. [3]
>
> > [!mine]- Worked answer
> > $\sigma = 30/1.5 = 20$ MPa
> > $\varepsilon = \sigma/E = 5.00\times10^{-5}$
> > $\Delta L = \varepsilon L = 0.25$ mm
> > **Answer: $0.25\ \text{mm}$**
>
>
> ### Question 2-22
> A wire 3.25 m long with cross-sectional area 0.5 mm² extends by 6.16 mm when loaded with 180 N. Find its Young modulus in GPa. [3]
>
> > [!mine]- Worked answer
> > $\sigma = 360$ MPa
> > $\varepsilon = \Delta L/L = 0.00190$
> > $E = \sigma/\varepsilon = 190$ GPa
> > **Answer: $190\ \text{GPa}$**
>
>
> ### Question 2-23
> A metal with $E = 210$ GPa is loaded elastically to 310 MPa. Find the energy stored per unit volume in kJ m⁻³. [3]
>
> > [!mine]- Worked answer
> > $u = \dfrac{\sigma^2}{2E}$
> > $u = \dfrac{(310\times10^6)^2}{2\times210\times10^9}$ J m⁻³
> > $u = 229$ kJ m⁻³
> > **Answer: $229\ \text{kJ m}^{-3}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
