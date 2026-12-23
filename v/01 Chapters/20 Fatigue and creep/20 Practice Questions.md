---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 20
page: "questions"
tags: ["oc/ch20", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Trainers|Trainers]] [[20 Derivations|Derivations]] [[20 Flashcards|Flashcards]] **Questions** [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Practice Questions|◀ 19]] [[21 Practice Questions|21 ▶]]

# 20 · Practice Questions

> [!lede]
> 23 questions for chapter 20

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 20})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 20-1
> A steel has a fatigue limit of 250 MPa and UTS of 600 MPa. Use Goodman to find the safe amplitude at a mean stress of 180 MPa. [2]
>
> > [!mine]- Mark scheme
> > - $\sigma_a = 250(1 - 180/600)$ ✓
> > - $\sigma_a = 175$ MPa ✓
>
>
> ### Question 20-2
> At a fixed stress an alloy ruptures after 100 h at 900 K. Estimate its life at 800 K with $C = 20$. [3]
>
> > [!mine]- Mark scheme
> > - $P = 900(20 + 2) = 19\,800$ ✓
> > - $\log t = 19\,800/800 - 20 = 4.75$ ✓
> > - $t = 5.6\times10^4$ h ✓
>
>
> ### Question 20-3
> Why do fatigue cracks usually start at the surface? [3]
>
> > [!mine]- Model answer
> > Stresses in bending and torsion are highest at the surface, and scratches and corners concentrate them there. Repeated slip also makes the surface rough, creating tiny notches.
>
>
> ### Question 20-4
> Why does shot peening improve fatigue life? [3]
>
> > [!mine]- Model answer
> > It leaves the surface in residual compression. The applied tension must first cancel this, so cracks start and grow much more slowly.
>
>
> ### Question 20-5
> Why are large grains better for creep but small grains better for strength at room temperature? [3]
>
> > [!mine]- Model answer
> > At high temperature atoms diffuse along boundaries and grains slide, so fewer boundaries mean slower creep. At room temperature boundaries block dislocations, so more of them mean higher strength.
>
>
> ### Question 20-6
> True or false? Fatigue failure only happens above the yield stress. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It can happen well below it.
>
>
> ### Question 20-7
> True or false? Beach marks and striations are the same thing. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Beach marks are visible by eye; each may cover thousands of cycles.
>
>
> ### Question 20-8
> True or false? Creep can be ignored for lead at room temperature. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Room temperature is about half of lead's melting temperature in kelvin.
>
>
> ### Question 20-9
> True or false? A compressive mean stress lengthens fatigue life. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It holds cracks closed.
>
>
> ### Question 20-10
> A metal has a fatigue limit of 410 MPa and UTS of 950 MPa. Use Goodman to find the safe stress amplitude in MPa at a mean stress of 20 MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_a = \sigma_{fl}(1 - \sigma_m/\sigma_{UTS})$
> > $= 410\times0.979$
> > $= 401$ MPa
> > **Answer: $401\ \text{MPa}$**
>
>
> ### Question 20-11
> A part survives 25000 cycles at a stress where its life is $1.0\times10^{5}$ cycles. How many more cycles does Miner's rule allow at a second stress where its life is 30000 cycles? [2]
>
> > [!mine]- Worked answer
> > Life used $= 25000/1.0\times10^{5} = 0.25$
> > Remaining cycles $= 0.75\times30000$
> > $= 22500$
> > **Answer: $22500\ \text{cycles}$**
>
>
> ### Question 20-12
> A crack of length $a = 9$ mm sees a stress range of 190 MPa ($Y = 1$). With $C = 5.0\times10^{-12}$ and $m = 3$ (m per cycle, MPa m^½), find the growth rate in nm per cycle. [3]
>
> > [!mine]- Worked answer
> > $\Delta K = \Delta\sigma\sqrt{\pi a} = 31.9$ MPa m^½
> > $da/dN = 5.0\times10^{-12}\times31.9^{3}$ m
> > $= 163$ nm per cycle
> > **Answer: $163\ \text{nm}$**
>
>
> ### Question 20-13
> With $m = 4$, $Y = 1$ and $C = 1.0\times10^{-11}$ (m per cycle, MPa m^½), find the number of cycles for a crack to grow from 1 mm to 30 mm at a stress range of 150 MPa. [4]
>
> > [!mine]- Worked answer
> > $N = \dfrac{1/a_0 - 1/a_f}{C\pi^2\Delta\sigma^4}$ for $m = 4$
> > $1/a_0 - 1/a_f = 967$ m⁻¹ and $\pi^2\Delta\sigma^4 = 5.00\times10^{9}$
> > $N = 19300$
> > **Answer: $19300\ \text{cycles}$**
>
>
> ### Question 20-14
> Creep has $Q = 390$ kJ mol⁻¹. By what factor does the steady creep rate rise when the temperature goes from 900 K to 920 K at the same stress? [3]
>
> > [!mine]- Worked answer
> > $\dfrac{\dot\varepsilon_2}{\dot\varepsilon_1} = \exp\left[\dfrac QR\left(\dfrac1{T_1} - \dfrac1{T_2}\right)\right]$
> > $= e^{1.13}$
> > $= 3.11$
> > **Answer: $3.11$**
>
>
> ### Question 20-15
> An alloy ruptures after 50 h at 950 K. Use Larson–Miller with $C = 20$ to estimate its life in hours at 925 K under the same stress. [3]
>
> > [!mine]- Worked answer
> > $P = T(20 + \log t) = 20600$
> > $\log t_2 = 20600/925 - 20 = 2.29$
> > $t_2 = 193$ h
> > **Answer: $193\ \text{h}$**
>
>
> ### Question 20-16
> A metal has a fatigue limit of 140 MPa and UTS of 350 MPa. Use Goodman to find the safe stress amplitude in MPa at a mean stress of 120 MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_a = \sigma_{fl}(1 - \sigma_m/\sigma_{UTS})$
> > $= 140\times0.657$
> > $= 92$ MPa
> > **Answer: $92\ \text{MPa}$**
>
>
> ### Question 20-17
> A part survives 40000 cycles at a stress where its life is $1.25\times10^{5}$ cycles. How many more cycles does Miner's rule allow at a second stress where its life is 60000 cycles? [2]
>
> > [!mine]- Worked answer
> > Life used $= 40000/1.25\times10^{5} = 0.32$
> > Remaining cycles $= 0.68\times60000$
> > $= 40800$
> > **Answer: $40800\ \text{cycles}$**
>
>
> ### Question 20-18
> A crack of length $a = 8$ mm sees a stress range of 180 MPa ($Y = 1$). With $C = 5.0\times10^{-12}$ and $m = 3$ (m per cycle, MPa m^½), find the growth rate in nm per cycle. [3]
>
> > [!mine]- Worked answer
> > $\Delta K = \Delta\sigma\sqrt{\pi a} = 28.5$ MPa m^½
> > $da/dN = 5.0\times10^{-12}\times28.5^{3}$ m
> > $= 116$ nm per cycle
> > **Answer: $116\ \text{nm}$**
>
>
> ### Question 20-19
> With $m = 4$, $Y = 1$ and $C = 5.0\times10^{-12}$ (m per cycle, MPa m^½), find the number of cycles for a crack to grow from 3 mm to 15 mm at a stress range of 130 MPa. [4]
>
> > [!mine]- Worked answer
> > $N = \dfrac{1/a_0 - 1/a_f}{C\pi^2\Delta\sigma^4}$ for $m = 4$
> > $1/a_0 - 1/a_f = 267$ m⁻¹ and $\pi^2\Delta\sigma^4 = 2.82\times10^{9}$
> > $N = 18900$
> > **Answer: $18900\ \text{cycles}$**
>
>
> ### Question 20-20
> Creep has $Q = 380$ kJ mol⁻¹. By what factor does the steady creep rate rise when the temperature goes from 900 K to 920 K at the same stress? [3]
>
> > [!mine]- Worked answer
> > $\dfrac{\dot\varepsilon_2}{\dot\varepsilon_1} = \exp\left[\dfrac QR\left(\dfrac1{T_1} - \dfrac1{T_2}\right)\right]$
> > $= e^{1.10}$
> > $= 3.02$
> > **Answer: $3.02$**
>
>
> ### Question 20-21
> An alloy ruptures after 1000 h at 900 K. Use Larson–Miller with $C = 20$ to estimate its life in hours at 870 K under the same stress. [3]
>
> > [!mine]- Worked answer
> > $P = T(20 + \log t) = 20700$
> > $\log t_2 = 20700/870 - 20 = 3.79$
> > $t_2 = 6210$ h
> > **Answer: $6210\ \text{h}$**
>
>
> ### Question 20-22
> A metal has a fatigue limit of 440 MPa and UTS of 1000 MPa. Use Goodman to find the safe stress amplitude in MPa at a mean stress of 240 MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_a = \sigma_{fl}(1 - \sigma_m/\sigma_{UTS})$
> > $= 440\times0.76$
> > $= 334$ MPa
> > **Answer: $334\ \text{MPa}$**
>
>
> ### Question 20-23
> A part survives 10000 cycles at a stress where its life is $1.25\times10^{5}$ cycles. How many more cycles does Miner's rule allow at a second stress where its life is 50000 cycles? [2]
>
> > [!mine]- Worked answer
> > Life used $= 10000/1.25\times10^{5} = 0.08$
> > Remaining cycles $= 0.92\times50000$
> > $= 46000$
> > **Answer: $46000\ \text{cycles}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
