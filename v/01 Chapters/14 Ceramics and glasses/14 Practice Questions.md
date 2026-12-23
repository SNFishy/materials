---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 14
page: "questions"
tags: ["oc/ch14", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Trainers|Trainers]] [[14 Derivations|Derivations]] [[14 Flashcards|Flashcards]] **Questions** [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Practice Questions|◀ 13]] [[15 Practice Questions|15 ▶]]

# 14 · Practice Questions

> [!lede]
> 23 questions for chapter 14

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 14})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 14-1
> An alumina bar 10 mm wide and 5.0 mm deep breaks at 1200 N in three-point bending with supports 50 mm apart. Find its flexural strength. [2]
>
> > [!mine]- Mark scheme
> > - $\sigma = \frac{3\times1200\times0.050}{2\times0.010\times(0.0050)^2}$ ✓
> > - $\sigma = 360$ MPa ✓
>
>
> ### Question 14-2
> A ceramic has $m = 12$ and $\sigma_0 = 300$ MPa. Find the probability that it survives 240 MPa. [2]
>
> > [!mine]- Mark scheme
> > - $P_s = \exp[-(240/300)^{12}]$ ✓
> > - $P_s = 0.93$ ✓
>
>
> ### Question 14-3
> Why are ceramics brittle? [3]
>
> > [!mine]- Model answer
> > Dislocations move with great difficulty because slip would bring like charges together or break directional bonds. With no plastic flow to blunt them, cracks stay sharp and grow quickly.
>
>
> ### Question 14-4
> Why is a large ceramic part usually weaker than a small one? [2]
>
> > [!mine]- Model answer
> > Strength is set by the largest flaw. A larger volume is more likely to contain a severe flaw.
>
>
> ### Question 14-5
> Why does fine powder sinter faster than coarse powder? [2]
>
> > [!mine]- Model answer
> > Fine powder has more surface area, so the driving force is larger. The distances over which atoms must diffuse are also shorter.
>
>
> ### Question 14-6
> True or false? Glass has a sharp melting point. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Its viscosity falls gradually.
>
>
> ### Question 14-7
> True or false? Pores lower the strength of a ceramic. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They reduce the area and act as flaws.
>
>
> ### Question 14-8
> True or false? Ceramics are always electrical insulators. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Some conduct or superconduct, and silicon carbide is a semiconductor.
>
>
> ### Question 14-9
> True or false? Tempered glass has a surface in compression. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The inside is in tension.
>
>
> ### Question 14-10
> A ceramic bar 8 mm wide and 5 mm deep breaks at 1350 N in three-point bending on supports 30 mm apart. Find its flexural strength in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma = \dfrac{3FL}{2bd^2}$
> > $\sigma = \dfrac{3\times1350\times30}{2\times8\times5^2}$ N mm⁻²
> > $\sigma = 304$ MPa
> > **Answer: $304\ \text{MPa}$**
>
>
> ### Question 14-11
> A ceramic has $\sigma_0 = 260$ MPa and $m = 8$. Find the probability that a standard sample survives 221 MPa. [2]
>
> > [!mine]- Worked answer
> > $P_s = \exp[-(\sigma/\sigma_0)^m]$
> > $(221/260)^{8} = 0.272$
> > $P_s = 0.761$
> > **Answer: $0.761$**
>
>
> ### Question 14-12
> A ceramic has $\sigma_0 = 420$ MPa and $m = 15$. Find the stress in MPa at which a fraction 0.99 of samples survive. [3]
>
> > [!mine]- Worked answer
> > $\sigma = \sigma_0(-\ln P_s)^{1/m}$
> > $-\ln0.99 = 0.0101$
> > $\sigma = 309$ MPa
> > **Answer: $309\ \text{MPa}$**
>
>
> ### Question 14-13
> Small test bars have a strength of 440 MPa ($m = 12$). Estimate the strength in MPa, at the same survival probability, of a part with 200 times the volume. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{\sigma_2}{\sigma_1} = \left(\dfrac{V_1}{V_2}\right)^{1/m}$
> > $\sigma_2 = 440\times200^{-1/12}$
> > $\sigma_2 = 283$ MPa
> > **Answer: $283\ \text{MPa}$**
>
>
> ### Question 14-14
> A fully dense ceramic has strength 280 MPa. Estimate the strength in MPa at 14% porosity using $\sigma = \sigma_0e^{-nP}$ with $n = 5$. [2]
>
> > [!mine]- Worked answer
> > $\sigma = 280\,e^{-5\times0.14}$
> > $\sigma = 139$ MPa
> > **Answer: $139\ \text{MPa}$**
>
>
> ### Question 14-15
> A ceramic bar 12 mm wide and 4 mm deep breaks at 1400 N in three-point bending on supports 30 mm apart. Find its flexural strength in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma = \dfrac{3FL}{2bd^2}$
> > $\sigma = \dfrac{3\times1400\times30}{2\times12\times4^2}$ N mm⁻²
> > $\sigma = 328$ MPa
> > **Answer: $328\ \text{MPa}$**
>
>
> ### Question 14-16
> A ceramic has $\sigma_0 = 600$ MPa and $m = 5$. Find the probability that a standard sample survives 630 MPa. [2]
>
> > [!mine]- Worked answer
> > $P_s = \exp[-(\sigma/\sigma_0)^m]$
> > $(630/600)^{5} = 1.28$
> > $P_s = 0.279$
> > **Answer: $0.279$**
>
>
> ### Question 14-17
> A ceramic has $\sigma_0 = 500$ MPa and $m = 20$. Find the stress in MPa at which a fraction 0.9 of samples survive. [3]
>
> > [!mine]- Worked answer
> > $\sigma = \sigma_0(-\ln P_s)^{1/m}$
> > $-\ln0.9 = 0.105$
> > $\sigma = 447$ MPa
> > **Answer: $447\ \text{MPa}$**
>
>
> ### Question 14-18
> Small test bars have a strength of 280 MPa ($m = 8$). Estimate the strength in MPa, at the same survival probability, of a part with 10 times the volume. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{\sigma_2}{\sigma_1} = \left(\dfrac{V_1}{V_2}\right)^{1/m}$
> > $\sigma_2 = 280\times10^{-1/8}$
> > $\sigma_2 = 210$ MPa
> > **Answer: $210\ \text{MPa}$**
>
>
> ### Question 14-19
> A fully dense ceramic has strength 360 MPa. Estimate the strength in MPa at 14% porosity using $\sigma = \sigma_0e^{-nP}$ with $n = 5$. [2]
>
> > [!mine]- Worked answer
> > $\sigma = 360\,e^{-5\times0.14}$
> > $\sigma = 179$ MPa
> > **Answer: $179\ \text{MPa}$**
>
>
> ### Question 14-20
> A ceramic bar 8 mm wide and 5 mm deep breaks at 950 N in three-point bending on supports 30 mm apart. Find its flexural strength in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma = \dfrac{3FL}{2bd^2}$
> > $\sigma = \dfrac{3\times950\times30}{2\times8\times5^2}$ N mm⁻²
> > $\sigma = 214$ MPa
> > **Answer: $214\ \text{MPa}$**
>
>
> ### Question 14-21
> A ceramic has $\sigma_0 = 200$ MPa and $m = 12$. Find the probability that a standard sample survives 180 MPa. [2]
>
> > [!mine]- Worked answer
> > $P_s = \exp[-(\sigma/\sigma_0)^m]$
> > $(180/200)^{12} = 0.282$
> > $P_s = 0.754$
> > **Answer: $0.754$**
>
>
> ### Question 14-22
> A ceramic has $\sigma_0 = 440$ MPa and $m = 5$. Find the stress in MPa at which a fraction 0.999 of samples survive. [3]
>
> > [!mine]- Worked answer
> > $\sigma = \sigma_0(-\ln P_s)^{1/m}$
> > $-\ln0.999 = 0.00100$
> > $\sigma = 111$ MPa
> > **Answer: $111\ \text{MPa}$**
>
>
> ### Question 14-23
> Small test bars have a strength of 280 MPa ($m = 15$). Estimate the strength in MPa, at the same survival probability, of a part with 5 times the volume. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{\sigma_2}{\sigma_1} = \left(\dfrac{V_1}{V_2}\right)^{1/m}$
> > $\sigma_2 = 280\times5^{-1/15}$
> > $\sigma_2 = 252$ MPa
> > **Answer: $252\ \text{MPa}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
