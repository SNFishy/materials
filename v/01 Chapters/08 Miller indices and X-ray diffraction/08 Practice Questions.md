---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 8
page: "questions"
tags: ["oc/ch08", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Trainers|Trainers]] [[08 Derivations|Derivations]] [[08 Flashcards|Flashcards]] **Questions** [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Practice Questions|◀ 7]] [[09 Practice Questions|9 ▶]]

# 8 · Practice Questions

> [!lede]
> 23 questions for chapter 8

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 8})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 8-1
> Copper ($a = 0.3615$ nm) is studied with X-rays of wavelength 0.1542 nm. Find $2\theta$ for the 111 peak. [3]
>
> > [!mine]- Mark scheme
> > - $d_{111} = 0.3615/\sqrt3 = 0.2087$ nm ✓
> > - $\sin\theta = 0.1542/(2\times0.2087) = 0.369$ ✓
> > - $\theta = 21.7°$, so $2\theta = 43.4°$ ✓
>
>
> ### Question 8-2
> Explain how XRD could show whether an unknown cubic metal is BCC or FCC. [3]
>
> > [!mine]- Mark scheme
> > - Measure $\theta$ for several peaks and find $\sin^2\theta$ ✓
> > - Ratios 2:4:6:8 show BCC ✓
> > - Ratios 3:4:8:11 show FCC ✓
>
>
> ### Question 8-3
> Why are X-rays used to study crystals and not visible light? [3]
>
> > [!mine]- Model answer
> > Diffraction needs a wavelength close to the spacing of the planes, which is about 0.1 to 0.3 nm. Visible light has a wavelength over a thousand times longer.
>
>
> ### Question 8-4
> Why does BCC show no 100 reflection? [3]
>
> > [!mine]- Model answer
> > Waves from the plane of body-centre atoms, halfway between the corner planes, are exactly half a wavelength out of step. They cancel the waves from the corner atoms.
>
>
> ### Question 8-5
> Why do very small crystals give broad peaks? [3]
>
> > [!mine]- Model answer
> > There are too few planes to cancel completely the waves at angles slightly away from the Bragg angle. Some intensity is left on each side, so the peak is wide.
>
>
> ### Question 8-6
> True or false? In a cubic crystal [111] is perpendicular to (111). Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is true for cubic crystals only.
>
>
> ### Question 8-7
> True or false? A plane with intercept at infinity has index 0. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $1/\infty = 0$.
>
>
> ### Question 8-8
> True or false? A larger lattice parameter moves peaks to higher angles. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Larger $d$ means smaller $\sin\theta$.
>
>
> ### Question 8-9
> True or false? An amorphous solid gives sharp peaks. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It gives broad humps.
>
>
> ### Question 8-10
> Find the spacing in nm of the (311) planes in a cubic crystal with $a = 0.34$ nm. [2]
>
> > [!mine]- Worked answer
> > $d = \dfrac{a}{\sqrt{h^2+k^2+l^2}} = \dfrac{0.34}{\sqrt{11}}$
> > $d = 0.103$ nm
> > **Answer: $0.103\ \text{nm}$**
>
>
> ### Question 8-11
> X-rays of wavelength 0.1542 nm fall on a cubic crystal with $a = 0.32$ nm. Find the angle $2\theta$ in degrees for the first-order 222 reflection (assume it is allowed). [3]
>
> > [!mine]- Worked answer
> > $d = 0.32/\sqrt{12} = 0.0924$ nm
> > $\sin\theta = \dfrac{\lambda}{2d} = 0.835$
> > $2\theta = 113$°
> > **Answer: $113\ \text{°}$**
>
>
> ### Question 8-12
> A cubic metal gives its 220 peak at $2\theta = 94$° with $\lambda = 0.1542$ nm. Find the lattice parameter in nm. [3]
>
> > [!mine]- Worked answer
> > $\theta = 47$°
> > $a = \dfrac{\lambda\sqrt{8}}{2\sin\theta}$
> > $a = 0.298$ nm
> > **Answer: $0.298\ \text{nm}$**
>
>
> ### Question 8-13
> Find the angle in degrees between [111] and [011] in a cubic crystal. [2]
>
> > [!mine]- Worked answer
> > $\cos\theta = \dfrac{\mathbf u\cdot\mathbf v}{|\mathbf u||\mathbf v|} = \dfrac{2}{\sqrt{3}\sqrt{2}}$
> > $\theta = 35.3$°
> > **Answer: $35.3\ \text{°}$**
>
>
> ### Question 8-14
> A peak at $2\theta = 30$° is broadened by 0.25°. Use the Scherrer equation with $K = 0.9$ and $\lambda = 0.1542$ nm to find the crystallite size in nm. [3]
>
> > [!mine]- Worked answer
> > $\beta = 0.25\times\pi/180 = 0.00436$ rad and $\theta = 15$°
> > $t = \dfrac{0.9\times0.1542}{0.00436\cos15^\circ}$
> > $t = 32.9$ nm
> > **Answer: $32.9\ \text{nm}$**
>
>
> ### Question 8-15
> Find the spacing in nm of the (111) planes in a cubic crystal with $a = 0.3$ nm. [2]
>
> > [!mine]- Worked answer
> > $d = \dfrac{a}{\sqrt{h^2+k^2+l^2}} = \dfrac{0.3}{\sqrt{3}}$
> > $d = 0.173$ nm
> > **Answer: $0.173\ \text{nm}$**
>
>
> ### Question 8-16
> X-rays of wavelength 0.1542 nm fall on a cubic crystal with $a = 0.29$ nm. Find the angle $2\theta$ in degrees for the first-order 111 reflection (assume it is allowed). [3]
>
> > [!mine]- Worked answer
> > $d = 0.29/\sqrt{3} = 0.167$ nm
> > $\sin\theta = \dfrac{\lambda}{2d} = 0.460$
> > $2\theta = 54.8$°
> > **Answer: $54.8\ \text{°}$**
>
>
> ### Question 8-17
> A cubic metal gives its 200 peak at $2\theta = 39$° with $\lambda = 0.1542$ nm. Find the lattice parameter in nm. [3]
>
> > [!mine]- Worked answer
> > $\theta = 19.5$°
> > $a = \dfrac{\lambda\sqrt{4}}{2\sin\theta}$
> > $a = 0.462$ nm
> > **Answer: $0.462\ \text{nm}$**
>
>
> ### Question 8-18
> Find the angle in degrees between [211] and [001] in a cubic crystal. [2]
>
> > [!mine]- Worked answer
> > $\cos\theta = \dfrac{\mathbf u\cdot\mathbf v}{|\mathbf u||\mathbf v|} = \dfrac{1}{\sqrt{6}\sqrt{1}}$
> > $\theta = 65.9$°
> > **Answer: $65.9\ \text{°}$**
>
>
> ### Question 8-19
> A peak at $2\theta = 52$° is broadened by 1°. Use the Scherrer equation with $K = 0.9$ and $\lambda = 0.1542$ nm to find the crystallite size in nm. [3]
>
> > [!mine]- Worked answer
> > $\beta = 1\times\pi/180 = 0.0175$ rad and $\theta = 26$°
> > $t = \dfrac{0.9\times0.1542}{0.0175\cos26^\circ}$
> > $t = 8.85$ nm
> > **Answer: $8.85\ \text{nm}$**
>
>
> ### Question 8-20
> Find the spacing in nm of the (220) planes in a cubic crystal with $a = 0.43$ nm. [2]
>
> > [!mine]- Worked answer
> > $d = \dfrac{a}{\sqrt{h^2+k^2+l^2}} = \dfrac{0.43}{\sqrt{8}}$
> > $d = 0.152$ nm
> > **Answer: $0.152\ \text{nm}$**
>
>
> ### Question 8-21
> X-rays of wavelength 0.1542 nm fall on a cubic crystal with $a = 0.36$ nm. Find the angle $2\theta$ in degrees for the first-order 310 reflection (assume it is allowed). [3]
>
> > [!mine]- Worked answer
> > $d = 0.36/\sqrt{10} = 0.114$ nm
> > $\sin\theta = \dfrac{\lambda}{2d} = 0.677$
> > $2\theta = 85.3$°
> > **Answer: $85.3\ \text{°}$**
>
>
> ### Question 8-22
> A cubic metal gives its 200 peak at $2\theta = 69$° with $\lambda = 0.1542$ nm. Find the lattice parameter in nm. [3]
>
> > [!mine]- Worked answer
> > $\theta = 34.5$°
> > $a = \dfrac{\lambda\sqrt{4}}{2\sin\theta}$
> > $a = 0.272$ nm
> > **Answer: $0.272\ \text{nm}$**
>
>
> ### Question 8-23
> Find the angle in degrees between [211] and [001] in a cubic crystal. [2]
>
> > [!mine]- Worked answer
> > $\cos\theta = \dfrac{\mathbf u\cdot\mathbf v}{|\mathbf u||\mathbf v|} = \dfrac{1}{\sqrt{6}\sqrt{1}}$
> > $\theta = 65.9$°
> > **Answer: $65.9\ \text{°}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
