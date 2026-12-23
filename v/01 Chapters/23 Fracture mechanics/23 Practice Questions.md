---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 23
page: "questions"
tags: ["oc/ch23", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Trainers|Trainers]] [[23 Derivations|Derivations]] [[23 Flashcards|Flashcards]] **Questions** [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Practice Questions|◀ 22]] [[24 Practice Questions|24 ▶]]

# 23 · Practice Questions

> [!lede]
> 23 questions for chapter 23

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 23})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 23-1
> A steel has $K_{Ic} = 80$ MPa m^½ and $\sigma_y = 500$ MPa. Find the minimum thickness for a valid test. [2]
>
> > [!mine]- Mark scheme
> > - $B = 2.5(80/500)^2$ ✓
> > - $B = 64$ mm ✓
>
>
> ### Question 23-2
> Explain why the J-integral is used instead of $K$ for a tough pressure-vessel steel. [2]
>
> > [!mine]- Mark scheme
> > - The plastic zone is large compared with the specimen, so LEFM is not valid ✓
> > - $J$ measures the energy release rate even with large-scale plasticity ✓
>
>
> ### Question 23-3
> Why does fracture toughness fall as a plate is made thicker? [3]
>
> > [!mine]- Model answer
> > In a thick plate the material at the crack tip cannot contract sideways, giving plane strain and high triaxial stress. The plastic zone is smaller, so less energy is absorbed.
>
>
> ### Question 23-4
> Why must toughness specimens be fatigue pre-cracked? [3]
>
> > [!mine]- Model answer
> > A machined notch has a blunt tip and would give a falsely high toughness. Fatigue makes a naturally sharp crack like those in service.
>
>
> ### Question 23-5
> Why can cracks in a material with a rising R-curve grow stably? [3]
>
> > [!mine]- Model answer
> > Bridging or transformation behind the tip raises the resistance as the crack extends. The driving force must rise faster than the resistance before the crack runs away.
>
>
> ### Question 23-6
> True or false? Two mode I stress intensity factors from different loads can be added. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The fields are linear and have the same form.
>
>
> ### Question 23-7
> True or false? $K_{Ic}$ depends on specimen thickness. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The plane-strain value does not; that is why the thickness rule exists.
>
>
> ### Question 23-8
> True or false? The J-integral equals $G$ for a linear elastic material. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It extends the idea to non-linear behaviour.
>
>
> ### Question 23-9
> True or false? A high yield stress makes it easier to get a valid $K_{Ic}$ test. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The required thickness falls.
>
>
> ### Question 23-10
> Estimate the plastic zone size in mm in plane stress for $K = 100$ MPa m^½ and $\sigma_y = 1500$ MPa. [2]
>
> > [!mine]- Worked answer
> > $r_p = \dfrac{1}{2\pi}\left(\dfrac{K}{\sigma_y}\right)^2$ in plane stress
> > $r_p = 0.707$ mm
> > **Answer: $0.707\ \text{mm}$**
>
>
> ### Question 23-11
> Find the minimum thickness in mm for a valid $K_{Ic}$ test on a metal with $K_{Ic} = 65$ MPa m^½ and $\sigma_y = 800$ MPa. [2]
>
> > [!mine]- Worked answer
> > $B \ge 2.5(K_{Ic}/\sigma_y)^2$
> > $B = 2.5(65/800)^2$ m
> > $B = 16.5$ mm
> > **Answer: $16.5\ \text{mm}$**
>
>
> ### Question 23-12
> Find the elastic opening stress in MPa at 1 mm ahead of a crack with $K_I = 30$ MPa m^½. [2]
>
> > [!mine]- Worked answer
> > $\sigma_{yy} = \dfrac{K_I}{\sqrt{2\pi r}}$
> > $\sigma_{yy} = 378$ MPa
> > **Answer: $378\ \text{MPa}$**
>
>
> ### Question 23-13
> Find the energy release rate in kJ m⁻² for $K = 26$ MPa m^½ in plane strain ($E = 115$ GPa, $\nu = 0.3$). [3]
>
> > [!mine]- Worked answer
> > $G = \dfrac{K^2(1-\nu^2)}{E}$
> > $G = \dfrac{(26\times10^6)^2\times0.91}{115\times10^9}$ J m⁻²
> > $G = 5.35$ kJ m⁻²
> > **Answer: $5.35\ \text{kJ m}^{-2}$**
>
>
> ### Question 23-14
> Estimate the crack-tip opening displacement in μm for $K = 170$ MPa m^½, $E = 70$ GPa and $\sigma_y = 300$ MPa (plane stress). [2]
>
> > [!mine]- Worked answer
> > $\delta = \dfrac{K^2}{E\sigma_y}$
> > $\delta = 1380$ μm
> > **Answer: $1380\ \text{μm}$**
>
>
> ### Question 23-15
> Estimate the plastic zone size in mm in plane strain for $K = 15$ MPa m^½ and $\sigma_y = 700$ MPa. [2]
>
> > [!mine]- Worked answer
> > $r_p = \dfrac{1}{6\pi}\left(\dfrac{K}{\sigma_y}\right)^2$ in plane strain
> > $r_p = 0.0244$ mm
> > **Answer: $0.0244\ \text{mm}$**
>
>
> ### Question 23-16
> Find the minimum thickness in mm for a valid $K_{Ic}$ test on a metal with $K_{Ic} = 80$ MPa m^½ and $\sigma_y = 500$ MPa. [2]
>
> > [!mine]- Worked answer
> > $B \ge 2.5(K_{Ic}/\sigma_y)^2$
> > $B = 2.5(80/500)^2$ m
> > $B = 64$ mm
> > **Answer: $64\ \text{mm}$**
>
>
> ### Question 23-17
> Find the elastic opening stress in MPa at 1 mm ahead of a crack with $K_I = 5$ MPa m^½. [2]
>
> > [!mine]- Worked answer
> > $\sigma_{yy} = \dfrac{K_I}{\sqrt{2\pi r}}$
> > $\sigma_{yy} = 63.1$ MPa
> > **Answer: $63.1\ \text{MPa}$**
>
>
> ### Question 23-18
> Find the energy release rate in kJ m⁻² for $K = 107$ MPa m^½ in plane strain ($E = 380$ GPa, $\nu = 0.3$). [3]
>
> > [!mine]- Worked answer
> > $G = \dfrac{K^2(1-\nu^2)}{E}$
> > $G = \dfrac{(107\times10^6)^2\times0.91}{380\times10^9}$ J m⁻²
> > $G = 27.4$ kJ m⁻²
> > **Answer: $27.4\ \text{kJ m}^{-2}$**
>
>
> ### Question 23-19
> Estimate the crack-tip opening displacement in μm for $K = 140$ MPa m^½, $E = 210$ GPa and $\sigma_y = 650$ MPa (plane stress). [2]
>
> > [!mine]- Worked answer
> > $\delta = \dfrac{K^2}{E\sigma_y}$
> > $\delta = 144$ μm
> > **Answer: $144\ \text{μm}$**
>
>
> ### Question 23-20
> Estimate the plastic zone size in mm in plane strain for $K = 60$ MPa m^½ and $\sigma_y = 1100$ MPa. [2]
>
> > [!mine]- Worked answer
> > $r_p = \dfrac{1}{6\pi}\left(\dfrac{K}{\sigma_y}\right)^2$ in plane strain
> > $r_p = 0.158$ mm
> > **Answer: $0.158\ \text{mm}$**
>
>
> ### Question 23-21
> Find the minimum thickness in mm for a valid $K_{Ic}$ test on a metal with $K_{Ic} = 110$ MPa m^½ and $\sigma_y = 500$ MPa. [2]
>
> > [!mine]- Worked answer
> > $B \ge 2.5(K_{Ic}/\sigma_y)^2$
> > $B = 2.5(110/500)^2$ m
> > $B = 121$ mm
> > **Answer: $121\ \text{mm}$**
>
>
> ### Question 23-22
> Find the elastic opening stress in MPa at 1 mm ahead of a crack with $K_I = 10$ MPa m^½. [2]
>
> > [!mine]- Worked answer
> > $\sigma_{yy} = \dfrac{K_I}{\sqrt{2\pi r}}$
> > $\sigma_{yy} = 126$ MPa
> > **Answer: $126\ \text{MPa}$**
>
>
> ### Question 23-23
> Find the energy release rate in kJ m⁻² for $K = 26$ MPa m^½ in plane strain ($E = 210$ GPa, $\nu = 0.3$). [3]
>
> > [!mine]- Worked answer
> > $G = \dfrac{K^2(1-\nu^2)}{E}$
> > $G = \dfrac{(26\times10^6)^2\times0.91}{210\times10^9}$ J m⁻²
> > $G = 2.93$ kJ m⁻²
> > **Answer: $2.93\ \text{kJ m}^{-2}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
