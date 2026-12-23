---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 10
page: "questions"
tags: ["oc/ch10", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Trainers|Trainers]] [[10 Derivations|Derivations]] [[10 Flashcards|Flashcards]] **Questions** [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Practice Questions|◀ 9]] [[11 Practice Questions|11 ▶]]

# 10 · Practice Questions

> [!lede]
> 23 questions for chapter 10

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 10})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 10-1
> For carbon in γ-iron $D_0 = 2.3\times10^{-5}$ m² s⁻¹ and $Q = 148$ kJ mol⁻¹. Calculate $D$ at 1200 K. [3]
>
> > [!mine]- Mark scheme
> > - $Q/RT = 148\,000/(8.314\times1200) = 14.83$ ✓
> > - $D = 2.3\times10^{-5}\times e^{-14.83}$ ✓
> > - $D = 8.3\times10^{-12}$ m² s⁻¹ ✓
>
>
> ### Question 10-2
> Explain why steel is carburised at about 900–950 °C and not at 600 °C. [3]
>
> > [!mine]- Mark scheme
> > - $D$ rises exponentially with temperature so carburising is much faster ✓
> > - Above about 912 °C (lower in steel) the iron is FCC austenite ✓
> > - which dissolves much more carbon than ferrite ✓
>
>
> ### Question 10-3
> Why does carbon diffuse much faster than nickel in iron? [3]
>
> > [!mine]- Model answer
> > Carbon is small and moves between interstitial sites, most of which are empty. Nickel is substitutional and must wait for a vacancy next to it, and its activation energy is higher.
>
>
> ### Question 10-4
> Why does diffusion speed up so strongly with temperature? [2]
>
> > [!mine]- Model answer
> > Each jump needs enough thermal energy to pass an activation barrier. The fraction of atoms with that energy rises exponentially with temperature.
>
>
> ### Question 10-5
> Why is grain-boundary diffusion important at low temperatures? [3]
>
> > [!mine]- Model answer
> > It has a lower activation energy than lattice diffusion because the packing is more open. At low temperatures lattice diffusion becomes very slow, so the boundary path dominates.
>
>
> ### Question 10-6
> True or false? Diffusion needs a concentration gradient for atoms to jump. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Atoms jump at random anyway; the gradient gives a net flow.
>
>
> ### Question 10-7
> True or false? Self-diffusion occurs in pure metals. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It can be followed with radioactive tracers.
>
>
> ### Question 10-8
> True or false? Doubling $T$ doubles $D$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The dependence is exponential.
>
>
> ### Question 10-9
> True or false? A fine-grained metal has more fast diffusion paths. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It has more grain boundary.
>
>
> ### Question 10-10
> In the steady state the concentration falls by 4.5 kg m⁻³ across a wall 2 mm thick. With $D = 1.0\times10^{-10}$ m² s⁻¹, find the flux in kg m⁻² s⁻¹. [2]
>
> > [!mine]- Worked answer
> > $J = -D\dfrac{dc}{dx}$
> > $J = 1.0\times10^{-10}\times\dfrac{4.5}{2\times10^{-3}}$
> > $J = 2.25\times10^{-7}$ kg m⁻² s⁻¹
> > **Answer: $2.25\times10^{-7}\ \text{kg m}^{-2}\text{ s}^{-1}$**
>
>
> ### Question 10-11
> $D_0 = 7.80\times10^{-5}$ m² s⁻¹ and $Q = 160$ kJ mol⁻¹. Find $D$ in m² s⁻¹ at 700 K. [3]
>
> > [!mine]- Worked answer
> > $Q/RT = 160000/(8.314\times700) = 27.5$
> > $D = 7.80\times10^{-5}\times e^{-27.5}$
> > $D = 8.96\times10^{-17}$ m² s⁻¹
> > **Answer: $8.96\times10^{-17}\ \text{m}^{2}\text{ s}^{-1}$**
>
>
> ### Question 10-12
> A diffusion coefficient is 3 times larger at 1000 K than at 900 K. Find the activation energy in kJ mol⁻¹. [3]
>
> > [!mine]- Worked answer
> > $Q = \dfrac{R\ln(D_2/D_1)}{1/T_1 - 1/T_2}$
> > $1/T_1 - 1/T_2 = 1.11\times10^{-4}$ K⁻¹
> > $Q = \dfrac{8.314\ln3}{1.11\times10^{-4}}$ J mol⁻¹ $= 82.2$ kJ mol⁻¹
> > **Answer: $82.2\ \text{kJ mol}^{-1}$**
>
>
> ### Question 10-13
> Estimate the diffusion distance $\sqrt{Dt}$ in μm after 24 h with $D = 5.0\times10^{-14}$ m² s⁻¹. [2]
>
> > [!mine]- Worked answer
> > $t = 86400$ s
> > $x = \sqrt{5.0\times10^{-14}\times86400}$ m
> > $x = 65.7$ μm
> > **Answer: $65.7\ \text{μm}$**
>
>
> ### Question 10-14
> A 0.3 mm carburised layer takes 6 h. How many hours does a 1 mm layer take at the same temperature? [2]
>
> > [!mine]- Worked answer
> > $x \propto \sqrt t$, so $t \propto x^2$
> > $t_2 = 6\times(1/0.3)^2$
> > $t_2 = 66.7$ h
> > **Answer: $66.7\ \text{h}$**
>
>
> ### Question 10-15
> In the steady state the concentration falls by 1 kg m⁻³ across a wall 5 mm thick. With $D = 1.0\times10^{-9}$ m² s⁻¹, find the flux in kg m⁻² s⁻¹. [2]
>
> > [!mine]- Worked answer
> > $J = -D\dfrac{dc}{dx}$
> > $J = 1.0\times10^{-9}\times\dfrac{1}{5\times10^{-3}}$
> > $J = 2.00\times10^{-7}$ kg m⁻² s⁻¹
> > **Answer: $2.00\times10^{-7}\ \text{kg m}^{-2}\text{ s}^{-1}$**
>
>
> ### Question 10-16
> $D_0 = 5.0\times10^{-5}$ m² s⁻¹ and $Q = 280$ kJ mol⁻¹. Find $D$ in m² s⁻¹ at 1400 K. [3]
>
> > [!mine]- Worked answer
> > $Q/RT = 280000/(8.314\times1400) = 24.1$
> > $D = 5.0\times10^{-5}\times e^{-24.1}$
> > $D = 1.79\times10^{-15}$ m² s⁻¹
> > **Answer: $1.79\times10^{-15}\ \text{m}^{2}\text{ s}^{-1}$**
>
>
> ### Question 10-17
> A diffusion coefficient is 8 times larger at 1200 K than at 1000 K. Find the activation energy in kJ mol⁻¹. [3]
>
> > [!mine]- Worked answer
> > $Q = \dfrac{R\ln(D_2/D_1)}{1/T_1 - 1/T_2}$
> > $1/T_1 - 1/T_2 = 1.67\times10^{-4}$ K⁻¹
> > $Q = \dfrac{8.314\ln8}{1.67\times10^{-4}}$ J mol⁻¹ $= 104$ kJ mol⁻¹
> > **Answer: $104\ \text{kJ mol}^{-1}$**
>
>
> ### Question 10-18
> Estimate the diffusion distance $\sqrt{Dt}$ in μm after 1 h with $D = 3.0\times10^{-11}$ m² s⁻¹. [2]
>
> > [!mine]- Worked answer
> > $t = 3600$ s
> > $x = \sqrt{3.0\times10^{-11}\times3600}$ m
> > $x = 329$ μm
> > **Answer: $329\ \text{μm}$**
>
>
> ### Question 10-19
> A 0.2 mm carburised layer takes 11 h. How many hours does a 1.2 mm layer take at the same temperature? [2]
>
> > [!mine]- Worked answer
> > $x \propto \sqrt t$, so $t \propto x^2$
> > $t_2 = 11\times(1.2/0.2)^2$
> > $t_2 = 396$ h
> > **Answer: $396\ \text{h}$**
>
>
> ### Question 10-20
> In the steady state the concentration falls by 1.5 kg m⁻³ across a wall 5 mm thick. With $D = 5.0\times10^{-11}$ m² s⁻¹, find the flux in kg m⁻² s⁻¹. [2]
>
> > [!mine]- Worked answer
> > $J = -D\dfrac{dc}{dx}$
> > $J = 5.0\times10^{-11}\times\dfrac{1.5}{5\times10^{-3}}$
> > $J = 1.50\times10^{-8}$ kg m⁻² s⁻¹
> > **Answer: $1.50\times10^{-8}\ \text{kg m}^{-2}\text{ s}^{-1}$**
>
>
> ### Question 10-21
> $D_0 = 1.0\times10^{-5}$ m² s⁻¹ and $Q = 120$ kJ mol⁻¹. Find $D$ in m² s⁻¹ at 900 K. [3]
>
> > [!mine]- Worked answer
> > $Q/RT = 120000/(8.314\times900) = 16.0$
> > $D = 1.0\times10^{-5}\times e^{-16.0}$
> > $D = 1.08\times10^{-12}$ m² s⁻¹
> > **Answer: $1.08\times10^{-12}\ \text{m}^{2}\text{ s}^{-1}$**
>
>
> ### Question 10-22
> A diffusion coefficient is 40 times larger at 1350 K than at 1200 K. Find the activation energy in kJ mol⁻¹. [3]
>
> > [!mine]- Worked answer
> > $Q = \dfrac{R\ln(D_2/D_1)}{1/T_1 - 1/T_2}$
> > $1/T_1 - 1/T_2 = 9.26\times10^{-5}$ K⁻¹
> > $Q = \dfrac{8.314\ln40}{9.26\times10^{-5}}$ J mol⁻¹ $= 331$ kJ mol⁻¹
> > **Answer: $331\ \text{kJ mol}^{-1}$**
>
>
> ### Question 10-23
> Estimate the diffusion distance $\sqrt{Dt}$ in μm after 48 h with $D = 5.0\times10^{-14}$ m² s⁻¹. [2]
>
> > [!mine]- Worked answer
> > $t = 1.73\times10^{5}$ s
> > $x = \sqrt{5.0\times10^{-14}\times1.73\times10^{5}}$ m
> > $x = 93.0$ μm
> > **Answer: $93.0\ \text{μm}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
