---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 17
page: "questions"
tags: ["oc/ch17", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Trainers|Trainers]] [[17 Derivations|Derivations]] [[17 Flashcards|Flashcards]] **Questions** [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Practice Questions|◀ 16]] [[18 Practice Questions|18 ▶]]

# 17 · Practice Questions

> [!lede]
> 21 questions for chapter 17

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 17})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 17-1
> A steel has $M_s = 320$ °C and is quenched to 20 °C. Use the Koistinen–Marburger equation to find the fraction of martensite. [2]
>
> > [!mine]- Mark scheme
> > - $f = 1 - \exp(-0.011\times300)$ ✓
> > - $f = 0.96$ ✓
>
>
> ### Question 17-2
> Calculate the carbon equivalent of a steel with 0.18% C, 1.20% Mn, 0.10% Cr and 0.15% Ni, and comment on its weldability. [3]
>
> > [!mine]- Mark scheme
> > - $CE = 0.18 + 1.20/6 + 0.10/5 + 0.15/15$ ✓
> > - $CE = 0.41$ ✓
> > - It is about 0.4, so it can be welded, but preheating may be needed for thick sections ✓
>
>
> ### Question 17-3
> Why is martensite so hard? [3]
>
> > [!mine]- Model answer
> > Carbon is trapped in the lattice and distorts it strongly, which blocks dislocations. The structure is also very fine and has a high dislocation density.
>
>
> ### Question 17-4
> Why does adding molybdenum allow thicker parts to be hardened? [3]
>
> > [!mine]- Model answer
> > Molybdenum slows the diffusion needed to form pearlite and bainite, moving the C-curves to longer times. The slower cooling in the centre of a thick part can then still give martensite.
>
>
> ### Question 17-5
> Why does high-carbon steel often contain retained austenite after quenching? [3]
>
> > [!mine]- Model answer
> > Carbon lowers the martensite start and finish temperatures. If the finish temperature is below room temperature, some austenite does not transform.
>
>
> ### Question 17-6
> True or false? Martensite forms by diffusion of carbon. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It forms by shear with no diffusion.
>
>
> ### Question 17-7
> True or false? Quenching a 0.05% C steel makes it as hard as a 0.6% C steel. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Hardness of martensite depends on carbon.
>
>
> ### Question 17-8
> True or false? Tempering increases hardness in plain carbon steels. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It lowers hardness and raises toughness.
>
>
> ### Question 17-9
> True or false? Austenitic stainless steels stay tough at very low temperature. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** FCC metals have no ductile–brittle transition.
>
>
> ### Question 17-10
> A steel with $M_s = 280$ °C is quenched to 20 °C. Use Koistinen–Marburger to find the fraction of martensite. [2]
>
> > [!mine]- Worked answer
> > $M_s - T = 260$
> > $f = 1 - e^{-0.011\times260}$
> > $f = 0.943$
> > **Answer: $0.943$**
>
>
> ### Question 17-11
> Estimate $M_s$ in °C for a steel with 0.55% C, 0.6% Mn, 3% Ni and 0.5% Cr, using $M_s = 539 - 423C - 30.4Mn - 17.7Ni - 12.1Cr$. [2]
>
> > [!mine]- Worked answer
> > $M_s = 539 - 423\times0.55 - 30.4\times0.6 - 17.7\times3 - 12.1\times0.5$
> > $M_s = 229$ °C
> > **Answer: $229\ \text{°C}$**
>
>
> ### Question 17-12
> Find the carbon equivalent (wt%) of a steel with 0.08% C, 1% Mn, 0.5% Cr and 0.15% Ni. [2]
>
> > [!mine]- Worked answer
> > $CE = C + \frac{Mn}{6} + \frac{Cr+Mo+V}{5} + \frac{Ni+Cu}{15}$
> > $CE = 0.08 + \frac{1}{6} + \frac{0.5}{5} + \frac{0.15}{15}$
> > $CE = 0.357$
> > **Answer: $0.357$**
>
>
> ### Question 17-13
> A slowly cooled steel is 10% pearlite by weight; the rest is ferrite. Find its carbon content in wt%. (Ferrite 0.022, pearlite 0.76 wt% C) [2]
>
> > [!mine]- Worked answer
> > Add the carbon in each part
> > $C_0 = 0.1\times0.76 + 0.9\times0.022$
> > $C_0 = 0.0958$ wt%
> > **Answer: $0.0958\ \text{wt\%}$**
>
>
> ### Question 17-14
> A steel with $M_s = 180$ °C is quenched to 25 °C. Use Koistinen–Marburger to find the fraction of martensite. [2]
>
> > [!mine]- Worked answer
> > $M_s - T = 155$
> > $f = 1 - e^{-0.011\times155}$
> > $f = 0.818$
> > **Answer: $0.818$**
>
>
> ### Question 17-15
> Estimate $M_s$ in °C for a steel with 0.1% C, 0.4% Mn, 0% Ni and 0.8% Cr, using $M_s = 539 - 423C - 30.4Mn - 17.7Ni - 12.1Cr$. [2]
>
> > [!mine]- Worked answer
> > $M_s = 539 - 423\times0.1 - 30.4\times0.4 - 17.7\times0 - 12.1\times0.8$
> > $M_s = 475$ °C
> > **Answer: $475\ \text{°C}$**
>
>
> ### Question 17-16
> Find the carbon equivalent (wt%) of a steel with 0.22% C, 0.9% Mn, 0.5% Cr and 0.15% Ni. [2]
>
> > [!mine]- Worked answer
> > $CE = C + \frac{Mn}{6} + \frac{Cr+Mo+V}{5} + \frac{Ni+Cu}{15}$
> > $CE = 0.22 + \frac{0.9}{6} + \frac{0.5}{5} + \frac{0.15}{15}$
> > $CE = 0.48$
> > **Answer: $0.48$**
>
>
> ### Question 17-17
> A slowly cooled steel is 25% pearlite by weight; the rest is ferrite. Find its carbon content in wt%. (Ferrite 0.022, pearlite 0.76 wt% C) [2]
>
> > [!mine]- Worked answer
> > Add the carbon in each part
> > $C_0 = 0.25\times0.76 + 0.75\times0.022$
> > $C_0 = 0.207$ wt%
> > **Answer: $0.207\ \text{wt\%}$**
>
>
> ### Question 17-18
> A steel with $M_s = 150$ °C is quenched to 100 °C. Use Koistinen–Marburger to find the fraction of martensite. [2]
>
> > [!mine]- Worked answer
> > $M_s - T = 50$
> > $f = 1 - e^{-0.011\times50}$
> > $f = 0.423$
> > **Answer: $0.423$**
>
>
> ### Question 17-19
> Estimate $M_s$ in °C for a steel with 0.2% C, 1.1% Mn, 0% Ni and 1% Cr, using $M_s = 539 - 423C - 30.4Mn - 17.7Ni - 12.1Cr$. [2]
>
> > [!mine]- Worked answer
> > $M_s = 539 - 423\times0.2 - 30.4\times1.1 - 17.7\times0 - 12.1\times1$
> > $M_s = 409$ °C
> > **Answer: $409\ \text{°C}$**
>
>
> ### Question 17-20
> Find the carbon equivalent (wt%) of a steel with 0.28% C, 0.6% Mn, 1% Cr and 0% Ni. [2]
>
> > [!mine]- Worked answer
> > $CE = C + \frac{Mn}{6} + \frac{Cr+Mo+V}{5} + \frac{Ni+Cu}{15}$
> > $CE = 0.28 + \frac{0.6}{6} + \frac{1}{5} + \frac{0}{15}$
> > $CE = 0.58$
> > **Answer: $0.58$**
>
>
> ### Question 17-21
> A slowly cooled steel is 30% pearlite by weight; the rest is ferrite. Find its carbon content in wt%. (Ferrite 0.022, pearlite 0.76 wt% C) [2]
>
> > [!mine]- Worked answer
> > Add the carbon in each part
> > $C_0 = 0.3\times0.76 + 0.7\times0.022$
> > $C_0 = 0.243$ wt%
> > **Answer: $0.243\ \text{wt\%}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
