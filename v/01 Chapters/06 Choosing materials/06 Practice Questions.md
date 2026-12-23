---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 6
page: "questions"
tags: ["oc/ch06", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Trainers|Trainers]] [[06 Derivations|Derivations]] [[06 Flashcards|Flashcards]] **Questions** [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Practice Questions|◀ 5]] [[07 Practice Questions|7 ▶]]

# 6 · Practice Questions

> [!lede]
> 21 questions for chapter 6

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 6})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 6-1
> A tie rod must be as light as possible for a given stiffness. Show why $E/\rho$ should be maximised. [3]
>
> > [!mine]- Mark scheme
> > - Stiffness $k = EA/L$ so $A = kL/E$ ✓
> > - Mass $m = \rho AL = \rho kL^2/E$ ✓
> > - $k$ and $L$ are fixed, so minimum mass needs maximum $E/\rho$ ✓
>
>
> ### Question 6-2
> State two reasons why lifting equipment has a larger factor of safety than an aircraft wing. [2]
>
> > [!mine]- Mark scheme
> > - Loads on lifting gear are less well known (shock loads, misuse) ✓
> > - Extra weight matters much less than in an aircraft ✓
>
>
> ### Question 6-3
> Why is aluminium better than steel for a light, stiff beam but not for a tie? [3]
>
> > [!mine]- Model answer
> > A beam's index is $E^{1/2}/\rho$, so the lower modulus counts for less and the low density wins. A tie's index is $E/\rho$, which is almost the same for both metals.
>
>
> ### Question 6-4
> Why is a factor of safety needed? [2]
>
> > [!mine]- Model answer
> > Loads may be higher than expected and materials vary from batch to batch. There may be hidden flaws, wear or corrosion, so the working stress is kept well below the failure stress.
>
>
> ### Question 6-5
> Why is the strongest material not always the best choice? [2]
>
> > [!mine]- Model answer
> > The job may be limited by stiffness, weight, toughness, cost or corrosion instead of strength. A strong material may also be brittle or hard to shape.
>
>
> ### Question 6-6
> True or false? For a tie of fixed stiffness and length, the lightest material has the highest $E/\rho$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Mass is proportional to $\rho/E$.
>
>
> ### Question 6-7
> True or false? The factor of safety is less than 1 in a safe design. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It must be greater than 1.
>
>
> ### Question 6-8
> True or false? Recycling aluminium uses more energy than making it from ore. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It uses about 5% as much.
>
>
> ### Question 6-9
> True or false? Wood has a competitive $E^{1/2}/\rho$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Its low density makes up for its low modulus.
>
>
> ### Question 6-10
> A rod of area 80 mm² fails at 480 MPa. Find the largest load in kN for a factor of safety of 1.5. [3]
>
> > [!mine]- Worked answer
> > $\sigma_w = 480/1.5 = 320$ MPa
> > $F = \sigma_wA = 320\times80$ N
> > $F = 25.6$ kN
> > **Answer: $25.6\ \text{kN}$**
>
>
> ### Question 6-11
> Find the specific stiffness in MJ kg⁻¹ of a material with $E = 110$ GPa and density 3.8 Mg m⁻³. [2]
>
> > [!mine]- Worked answer
> > $E/\rho = \dfrac{110\times10^9}{3.8\times10^3}$ J kg⁻¹
> > $= 28.9$ MJ kg⁻¹
> > **Answer: $28.9\ \text{MJ kg}^{-1}$**
>
>
> ### Question 6-12
> Find the index $E^{1/2}/\rho$ for a light, stiff beam with $E = 20$ GPa and $\rho = 3.3$ Mg m⁻³ (use these units). [2]
>
> > [!mine]- Worked answer
> > $M = \sqrt{20}/3.3$
> > $M = 1.36$
> > **Answer: $1.36$**
>
>
> ### Question 6-13
> Two square beams have the same length and bending stiffness. One is steel ($E = 210$ GPa, $\rho = 7.85$ Mg m⁻³); the other has $E = 12$ GPa and $\rho = 1.6$ Mg m⁻³. Find the mass of the second as a fraction of the steel beam's mass. [3]
>
> > [!mine]- Worked answer
> > For fixed bending stiffness $m \propto \rho/E^{1/2}$
> > $\dfrac{m_2}{m_1} = \dfrac{1.6}{7.85}\sqrt{\dfrac{210}{12}}$
> > $= 0.853$
> > **Answer: $0.853$**
>
>
> ### Question 6-14
> A rod of area 180 mm² fails at 630 MPa. Find the largest load in kN for a factor of safety of 5. [3]
>
> > [!mine]- Worked answer
> > $\sigma_w = 630/5 = 126$ MPa
> > $F = \sigma_wA = 126\times180$ N
> > $F = 22.7$ kN
> > **Answer: $22.7\ \text{kN}$**
>
>
> ### Question 6-15
> Find the specific stiffness in MJ kg⁻¹ of a material with $E = 295$ GPa and density 3.5 Mg m⁻³. [2]
>
> > [!mine]- Worked answer
> > $E/\rho = \dfrac{295\times10^9}{3.5\times10^3}$ J kg⁻¹
> > $= 84.3$ MJ kg⁻¹
> > **Answer: $84.3\ \text{MJ kg}^{-1}$**
>
>
> ### Question 6-16
> Find the index $E^{1/2}/\rho$ for a light, stiff beam with $E = 335$ GPa and $\rho = 7.1$ Mg m⁻³ (use these units). [2]
>
> > [!mine]- Worked answer
> > $M = \sqrt{335}/7.1$
> > $M = 2.58$
> > **Answer: $2.58$**
>
>
> ### Question 6-17
> Two square beams have the same length and bending stiffness. One is steel ($E = 210$ GPa, $\rho = 7.85$ Mg m⁻³); the other has $E = 130$ GPa and $\rho = 4.5$ Mg m⁻³. Find the mass of the second as a fraction of the steel beam's mass. [3]
>
> > [!mine]- Worked answer
> > For fixed bending stiffness $m \propto \rho/E^{1/2}$
> > $\dfrac{m_2}{m_1} = \dfrac{4.5}{7.85}\sqrt{\dfrac{210}{130}}$
> > $= 0.729$
> > **Answer: $0.729$**
>
>
> ### Question 6-18
> A rod of area 290 mm² fails at 450 MPa. Find the largest load in kN for a factor of safety of 2.5. [3]
>
> > [!mine]- Worked answer
> > $\sigma_w = 450/2.5 = 180$ MPa
> > $F = \sigma_wA = 180\times290$ N
> > $F = 52.2$ kN
> > **Answer: $52.2\ \text{kN}$**
>
>
> ### Question 6-19
> Find the specific stiffness in MJ kg⁻¹ of a material with $E = 210$ GPa and density 4 Mg m⁻³. [2]
>
> > [!mine]- Worked answer
> > $E/\rho = \dfrac{210\times10^9}{4\times10^3}$ J kg⁻¹
> > $= 52.5$ MJ kg⁻¹
> > **Answer: $52.5\ \text{MJ kg}^{-1}$**
>
>
> ### Question 6-20
> Find the index $E^{1/2}/\rho$ for a light, stiff beam with $E = 315$ GPa and $\rho = 5.4$ Mg m⁻³ (use these units). [2]
>
> > [!mine]- Worked answer
> > $M = \sqrt{315}/5.4$
> > $M = 3.29$
> > **Answer: $3.29$**
>
>
> ### Question 6-21
> Two square beams have the same length and bending stiffness. One is steel ($E = 210$ GPa, $\rho = 7.85$ Mg m⁻³); the other has $E = 130$ GPa and $\rho = 1.74$ Mg m⁻³. Find the mass of the second as a fraction of the steel beam's mass. [3]
>
> > [!mine]- Worked answer
> > For fixed bending stiffness $m \propto \rho/E^{1/2}$
> > $\dfrac{m_2}{m_1} = \dfrac{1.74}{7.85}\sqrt{\dfrac{210}{130}}$
> > $= 0.282$
> > **Answer: $0.282$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
