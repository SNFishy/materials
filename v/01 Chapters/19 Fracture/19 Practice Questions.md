---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 19
page: "questions"
tags: ["oc/ch19", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Trainers|Trainers]] [[19 Derivations|Derivations]] [[19 Flashcards|Flashcards]] **Questions** [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Practice Questions|◀ 18]] [[20 Practice Questions|20 ▶]]

# 19 · Practice Questions

> [!lede]
> 23 questions for chapter 19

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 19})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 19-1
> A steel plate ($K_{Ic} = 60$ MPa m^½) has a central crack 20 mm long. Find the fracture stress, taking $Y = 1$. [3]
>
> > [!mine]- Mark scheme
> > - $a = 10$ mm $= 0.010$ m ✓
> > - $\sigma = 60/\sqrt{\pi\times0.010}$ ✓
> > - $\sigma = 340$ MPa ✓
>
>
> ### Question 19-2
> Describe the appearance of a ductile fracture surface at low and high magnification. [2]
>
> > [!mine]- Mark scheme
> > - Low: necked, dull, cup-and-cone shape ✓
> > - High: dimples formed by void growth, often with inclusions in them ✓
>
>
> ### Question 19-3
> Why do real solids break at stresses far below their theoretical strength? [3]
>
> > [!mine]- Model answer
> > They contain cracks and flaws that concentrate the stress. At the crack tip the local stress reaches the bond strength although the average stress is low.
>
>
> ### Question 19-4
> Why are metals much tougher than ceramics? [3]
>
> > [!mine]- Model answer
> > At a crack tip a metal deforms plastically. This absorbs a lot of energy and blunts the crack, while in a ceramic the crack stays sharp.
>
>
> ### Question 19-5
> Why does steel become brittle in the cold but copper does not? [3]
>
> > [!mine]- Model answer
> > In BCC steel dislocation motion needs thermal help, so the yield stress rises sharply when cold until cleavage is easier. In FCC copper the yield stress depends little on temperature.
>
>
> ### Question 19-6
> True or false? A material with high strength always has high fracture toughness. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Within an alloy family, toughness usually falls as strength rises.
>
>
> ### Question 19-7
> True or false? In $K = Y\sigma\sqrt{\pi a}$, $a$ is half the length of an internal crack. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** For an edge crack it is the full depth.
>
>
> ### Question 19-8
> True or false? Glass is weak because its bonds are weak. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Its bonds are strong; surface cracks make it weak.
>
>
> ### Question 19-9
> True or false? Austenitic steel is used for liquid-gas tanks because it stays tough when cold. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It is FCC.
>
>
> ### Question 19-10
> An elliptical hole has half-length 16 mm and tip radius 0.1 mm. Find the maximum stress in MPa when the plate carries 30 MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_{max} = \sigma\left(1 + 2\sqrt{a/\rho}\right)$
> > Factor $= 1 + 2\sqrt{16/0.1} = 26.3$
> > $\sigma_{max} = 789$ MPa
> > **Answer: $789\ \text{MPa}$**
>
>
> ### Question 19-11
> A brittle solid has $E = 80$ GPa, $\gamma_s = 1.5$ J m⁻² and an internal crack of half-length 1 μm. Find its fracture stress in MPa (plane stress). [3]
>
> > [!mine]- Worked answer
> > $\sigma_f = \sqrt{\dfrac{2E\gamma_s}{\pi a}}$
> > $= \sqrt{\dfrac{2\times80\times10^9\times1.5}{\pi\times1\times10^{-6}}}$ Pa
> > $= 276$ MPa
> > **Answer: $276\ \text{MPa}$**
>
>
> ### Question 19-12
> A metal has $K_{Ic} = 75$ MPa m^½ and carries 475 MPa. With $Y = 1.12$ find the critical crack length $a_c$ in mm. [3]
>
> > [!mine]- Worked answer
> > $a_c = \dfrac1\pi\left(\dfrac{K_{Ic}}{Y\sigma}\right)^2$
> > $= \dfrac1\pi\left(\dfrac{75}{1.12\times475}\right)^2$ m
> > $= 6.33$ mm
> > **Answer: $6.33\ \text{mm}$**
>
>
> ### Question 19-13
> Find the stress in MPa at which a crack of length $a = 3$ mm runs in a metal with $K_{Ic} = 60$ MPa m^½ ($Y = 1.12$). [2]
>
> > [!mine]- Worked answer
> > $\sigma = \dfrac{K_{Ic}}{Y\sqrt{\pi a}}$ with $a = 3\times10^{-3}$ m
> > $\sigma = 552$ MPa
> > **Answer: $552\ \text{MPa}$**
>
>
> ### Question 19-14
> A vessel has radius 0.8 m, wall 15 mm, pressure 4 MPa and $K_{Ic} = 170$ MPa m^½. Find its critical crack length in mm, taking $Y = 1$. [3]
>
> > [!mine]- Worked answer
> > Hoop stress $\sigma = pr/t = 213$ MPa
> > $a_c = \dfrac1\pi\left(\dfrac{170}{213}\right)^2$ m
> > $a_c = 202$ mm; compare it with the 15 mm wall
> > **Answer: $202\ \text{mm}$**
>
>
> ### Question 19-15
> An elliptical hole has half-length 1 mm and tip radius 0.2 mm. Find the maximum stress in MPa when the plate carries 120 MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_{max} = \sigma\left(1 + 2\sqrt{a/\rho}\right)$
> > Factor $= 1 + 2\sqrt{1/0.2} = 5.47$
> > $\sigma_{max} = 657$ MPa
> > **Answer: $657\ \text{MPa}$**
>
>
> ### Question 19-16
> A brittle solid has $E = 300$ GPa, $\gamma_s = 0.3$ J m⁻² and an internal crack of half-length 50 μm. Find its fracture stress in MPa (plane stress). [3]
>
> > [!mine]- Worked answer
> > $\sigma_f = \sqrt{\dfrac{2E\gamma_s}{\pi a}}$
> > $= \sqrt{\dfrac{2\times300\times10^9\times0.3}{\pi\times50\times10^{-6}}}$ Pa
> > $= 33.9$ MPa
> > **Answer: $33.9\ \text{MPa}$**
>
>
> ### Question 19-17
> A metal has $K_{Ic} = 50$ MPa m^½ and carries 100 MPa. With $Y = 1$ find the critical crack length $a_c$ in mm. [3]
>
> > [!mine]- Worked answer
> > $a_c = \dfrac1\pi\left(\dfrac{K_{Ic}}{Y\sigma}\right)^2$
> > $= \dfrac1\pi\left(\dfrac{50}{1\times100}\right)^2$ m
> > $= 79.6$ mm
> > **Answer: $79.6\ \text{mm}$**
>
>
> ### Question 19-18
> Find the stress in MPa at which a crack of length $a = 2$ mm runs in a metal with $K_{Ic} = 25$ MPa m^½ ($Y = 1$). [2]
>
> > [!mine]- Worked answer
> > $\sigma = \dfrac{K_{Ic}}{Y\sqrt{\pi a}}$ with $a = 2\times10^{-3}$ m
> > $\sigma = 315$ MPa
> > **Answer: $315\ \text{MPa}$**
>
>
> ### Question 19-19
> A vessel has radius 0.8 m, wall 25 mm, pressure 8 MPa and $K_{Ic} = 120$ MPa m^½. Find its critical crack length in mm, taking $Y = 1$. [3]
>
> > [!mine]- Worked answer
> > Hoop stress $\sigma = pr/t = 256$ MPa
> > $a_c = \dfrac1\pi\left(\dfrac{120}{256}\right)^2$ m
> > $a_c = 69.9$ mm; compare it with the 25 mm wall
> > **Answer: $69.9\ \text{mm}$**
>
>
> ### Question 19-20
> An elliptical hole has half-length 17 mm and tip radius 0.5 mm. Find the maximum stress in MPa when the plate carries 180 MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_{max} = \sigma\left(1 + 2\sqrt{a/\rho}\right)$
> > Factor $= 1 + 2\sqrt{17/0.5} = 12.7$
> > $\sigma_{max} = 2280$ MPa
> > **Answer: $2280\ \text{MPa}$**
>
>
> ### Question 19-21
> A brittle solid has $E = 380$ GPa, $\gamma_s = 0.5$ J m⁻² and an internal crack of half-length 5 μm. Find its fracture stress in MPa (plane stress). [3]
>
> > [!mine]- Worked answer
> > $\sigma_f = \sqrt{\dfrac{2E\gamma_s}{\pi a}}$
> > $= \sqrt{\dfrac{2\times380\times10^9\times0.5}{\pi\times5\times10^{-6}}}$ Pa
> > $= 156$ MPa
> > **Answer: $156\ \text{MPa}$**
>
>
> ### Question 19-22
> A metal has $K_{Ic} = 50$ MPa m^½ and carries 200 MPa. With $Y = 1.12$ find the critical crack length $a_c$ in mm. [3]
>
> > [!mine]- Worked answer
> > $a_c = \dfrac1\pi\left(\dfrac{K_{Ic}}{Y\sigma}\right)^2$
> > $= \dfrac1\pi\left(\dfrac{50}{1.12\times200}\right)^2$ m
> > $= 15.9$ mm
> > **Answer: $15.9\ \text{mm}$**
>
>
> ### Question 19-23
> Find the stress in MPa at which a crack of length $a = 5$ mm runs in a metal with $K_{Ic} = 75$ MPa m^½ ($Y = 1$). [2]
>
> > [!mine]- Worked answer
> > $\sigma = \dfrac{K_{Ic}}{Y\sqrt{\pi a}}$ with $a = 5\times10^{-3}$ m
> > $\sigma = 598$ MPa
> > **Answer: $598\ \text{MPa}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
