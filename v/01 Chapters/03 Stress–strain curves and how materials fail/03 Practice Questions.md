---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 3
page: "questions"
tags: ["oc/ch03", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Trainers|Trainers]] [[03 Derivations|Derivations]] [[03 Flashcards|Flashcards]] **Questions** [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Practice Questions|◀ 2]] [[04 Practice Questions|4 ▶]]

# 3 · Practice Questions

> [!lede]
> 23 questions for chapter 3

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 3})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 3-1
> Describe how the 0.2% proof stress is found from a stress–strain graph. [2]
>
> > [!mine]- Mark scheme
> > - Draw a line from a strain of 0.002 parallel to the elastic (straight) part ✓
> > - Read the stress where this line crosses the curve ✓
>
>
> ### Question 3-2
> A metal sample reaches an engineering stress of 350 MPa at a strain of 0.20 without necking. Find the true stress and the true strain. [3]
>
> > [!mine]- Mark scheme
> > - $\sigma_t = \sigma(1+\varepsilon)$ used ✓
> > - $\sigma_t = 420$ MPa ✓
> > - $\varepsilon_t = \ln1.20 = 0.182$ ✓
>
>
> ### Question 3-3
> Why does the engineering stress fall after the ultimate tensile strength? [3]
>
> > [!mine]- Model answer
> > A neck forms, so the real area gets smaller and the load needed falls. Engineering stress still divides by the original area, so it goes down even though the true stress rises.
>
>
> ### Question 3-4
> Why do engineers prefer ductile materials for structures? [3]
>
> > [!mine]- Model answer
> > They deform plastically before breaking. This gives a visible warning, absorbs energy and lets high local stresses spread out.
>
>
> ### Question 3-5
> Why does glass break at a low stress in tension? [3]
>
> > [!mine]- Model answer
> > It has tiny surface cracks that concentrate the stress. It cannot deform plastically to blunt them, so a crack runs straight through.
>
>
> ### Question 3-6
> True or false? A strong material is always tough. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It may absorb little energy if it is brittle.
>
>
> ### Question 3-7
> True or false? Rubber obeys Hooke's law up to breaking. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Its curve is S-shaped.
>
>
> ### Question 3-8
> True or false? True stress is larger than engineering stress in tension. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The real area is smaller than the original one.
>
>
> ### Question 3-9
> True or false? Cast iron is more brittle than mild steel. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It breaks with little plastic strain.
>
>
> ### Question 3-10
> Before necking, a bar is at an engineering stress of 580 MPa and engineering strain 0.08. Find the true stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_t = \sigma(1+\varepsilon)$
> > $\sigma_t = 626$ MPa
> > **Answer: $626\ \text{MPa}$**
>
>
> ### Question 3-11
> A gauge length grows uniformly from 65 mm to 88 mm. Find the true strain. [2]
>
> > [!mine]- Worked answer
> > $\varepsilon_t = \ln(L/L_0) = \ln(88/65)$
> > $\varepsilon_t = 0.303$
> > **Answer: $0.303$**
>
>
> ### Question 3-12
> A metal ($E = 210$ GPa) is loaded to 310 MPa, where the total strain is 0.027, then unloaded. Find the permanent strain. [3]
>
> > [!mine]- Worked answer
> > It unloads along a line of gradient $E$
> > Elastic strain recovered $= 310/(210\times10^3) = 0.00148$
> > Permanent strain $= 0.027 - 0.00148 = 0.0255$
> > **Answer: $0.0255$**
>
>
> ### Question 3-13
> A test piece of gauge length 80 mm measures 96 mm after fracture. Find the percentage elongation. [2]
>
> > [!mine]- Worked answer
> > $\%EL = \dfrac{96 - 80}{80}\times100$
> > $= 20$ %
> > **Answer: $20\ \text{\%}$**
>
>
> ### Question 3-14
> A metal follows $\sigma_t = K\varepsilon_t^{\,n}$ with $K = 850$ MPa and $n = 0.25$. Find the true stress in MPa at a true strain of 0.15. [2]
>
> > [!mine]- Worked answer
> > $\sigma_t = 850\times0.15^{0.25}$
> > $\sigma_t = 529$ MPa
> > **Answer: $529\ \text{MPa}$**
>
>
> ### Question 3-15
> Before necking, a bar is at an engineering stress of 270 MPa and engineering strain 0.02. Find the true stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_t = \sigma(1+\varepsilon)$
> > $\sigma_t = 275$ MPa
> > **Answer: $275\ \text{MPa}$**
>
>
> ### Question 3-16
> A gauge length grows uniformly from 65 mm to 86 mm. Find the true strain. [2]
>
> > [!mine]- Worked answer
> > $\varepsilon_t = \ln(L/L_0) = \ln(86/65)$
> > $\varepsilon_t = 0.280$
> > **Answer: $0.280$**
>
>
> ### Question 3-17
> A metal ($E = 125$ GPa) is loaded to 590 MPa, where the total strain is 0.037, then unloaded. Find the permanent strain. [3]
>
> > [!mine]- Worked answer
> > It unloads along a line of gradient $E$
> > Elastic strain recovered $= 590/(125\times10^3) = 0.00472$
> > Permanent strain $= 0.037 - 0.00472 = 0.0323$
> > **Answer: $0.0323$**
>
>
> ### Question 3-18
> A test piece of gauge length 100 mm measures 125 mm after fracture. Find the percentage elongation. [2]
>
> > [!mine]- Worked answer
> > $\%EL = \dfrac{125 - 100}{100}\times100$
> > $= 25$ %
> > **Answer: $25\ \text{\%}$**
>
>
> ### Question 3-19
> A metal follows $\sigma_t = K\varepsilon_t^{\,n}$ with $K = 1150$ MPa and $n = 0.2$. Find the true stress in MPa at a true strain of 0.1. [2]
>
> > [!mine]- Worked answer
> > $\sigma_t = 1150\times0.1^{0.2}$
> > $\sigma_t = 726$ MPa
> > **Answer: $726\ \text{MPa}$**
>
>
> ### Question 3-20
> Before necking, a bar is at an engineering stress of 390 MPa and engineering strain 0.19. Find the true stress in MPa. [2]
>
> > [!mine]- Worked answer
> > $\sigma_t = \sigma(1+\varepsilon)$
> > $\sigma_t = 464$ MPa
> > **Answer: $464\ \text{MPa}$**
>
>
> ### Question 3-21
> A gauge length grows uniformly from 55 mm to 75 mm. Find the true strain. [2]
>
> > [!mine]- Worked answer
> > $\varepsilon_t = \ln(L/L_0) = \ln(75/55)$
> > $\varepsilon_t = 0.310$
> > **Answer: $0.310$**
>
>
> ### Question 3-22
> A metal ($E = 125$ GPa) is loaded to 170 MPa, where the total strain is 0.01, then unloaded. Find the permanent strain. [3]
>
> > [!mine]- Worked answer
> > It unloads along a line of gradient $E$
> > Elastic strain recovered $= 170/(125\times10^3) = 0.00136$
> > Permanent strain $= 0.01 - 0.00136 = 0.00864$
> > **Answer: $0.00864$**
>
>
> ### Question 3-23
> A test piece of gauge length 80 mm measures 122 mm after fracture. Find the percentage elongation. [2]
>
> > [!mine]- Worked answer
> > $\%EL = \dfrac{122 - 80}{80}\times100$
> > $= 52.5$ %
> > **Answer: $52.5\ \text{\%}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
