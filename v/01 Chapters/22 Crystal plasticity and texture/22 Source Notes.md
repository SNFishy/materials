---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "source"
tags: ["oc/ch22", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> **Source** [[22 Simple Notes|Simple]] [[22 Trainers|Trainers]] [[22 Derivations|Derivations]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Source Notes|◀ 21]] [[23 Source Notes|23 ▶]]

# 22 · Crystal plasticity and texture

> [!lede]
> The full notes for chapter 22, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 22 · Source Notes
> Written for this site from a typical third-year materials course, checked against Bower, *Applied Mechanics of Solids* (section 3.12), with worked examples and exam links.
>
> **Read alongside:** Bower, *Applied Mechanics of Solids* §3.12 (crystal plasticity) and §5.8 (dislocations)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 22})
```

## Contents
[[#22.1 Stages of single-crystal deformation|22.1]] · [[#22.2 Forces on dislocations|22.2]] · [[#22.3 Partial dislocations|22.3]] · [[#22.4 Making more dislocations|22.4]] · [[#22.5 From one crystal to many|22.5]] · [[#22.6 Texture|22.6]] · [[#22.7 Yield criteria|22.7]]

## 22.1 Stages of single-crystal deformation

> [!sec]- Read 22.1
> An FCC crystal oriented for one slip system hardens in three stages. **Stage I**, easy glide: one system acts and hardening is slight. **Stage II**: secondary systems start and dislocations tangle, giving steep linear hardening of about $G/200$. **Stage III**: screw dislocations avoid obstacles by **cross-slip** and hardening falls. A crystal pulled along ⟨100⟩ has 8 equally stressed systems, so it has no stage I.


## 22.2 Forces on dislocations

> [!sec]- Read 22.2
> The **Peach–Koehler** force per unit length is $F/L = \tau b$ for a shear stress $\tau$ on the slip plane. The energy per unit length of a dislocation is about $\frac12Gb^2$ to $Gb^2$. Because energy goes as $b^2$, dislocations prefer the shortest lattice vector: in FCC $\frac a2\langle110\rangle$, in BCC $\frac a2\langle111\rangle$. A split into two is favourable if $b_1^2 > b_2^2 + b_3^2$ (**Frank's rule**).


## 22.3 Partial dislocations

> [!sec]- Read 22.3
> In FCC a perfect dislocation can split into two **Shockley partials**: $\frac a2[\bar110] \to \frac a6[\bar211] + \frac a6[\bar12\bar1]$, separated by a **stacking fault**. A low stacking-fault energy (brass, austenitic steel) gives wide splitting, difficult cross-slip, strong work hardening and more twinning. A high one (aluminium) gives easy cross-slip.
>
> > [!example] Frank's rule for the split
> > $b_1^2 = \frac{a^2}{4}\times2 = \frac{a^2}{2}$. Each partial has $\frac{a^2}{36}\times6 = \frac{a^2}{6}$, so the pair has $\frac{a^2}{3} < \frac{a^2}{2}$: the split lowers the energy.


## 22.4 Making more dislocations

> [!sec]- Read 22.4
> A pinned segment of length $L$ bows out under stress and, at $\tau \approx \frac{Gb}{L}$, becomes unstable, wraps round and releases a loop: a **Frank–Read source**. It can do so again and again, which is why deformation multiplies dislocations.


## 22.5 From one crystal to many

> [!sec]- Read 22.5
> Grains must stay joined. **Taylor** assumed every grain has the same strain, using at least five systems, and found $\sigma_y = M\tau_c$ with $M \approx 3.06$ for random FCC. The **Sachs** model, in which each grain slips on one system, gives a lower bound of about 2.24. The reality lies between, closer to Taylor.


## 22.6 Texture

> [!sec]- Read 22.6
> Slip rotates the lattice, so rolling and drawing produce **preferred orientation**. It is displayed on **pole figures** or **orientation distribution functions**, measured with X-rays or EBSD. Texture makes sheet **anisotropic**: in deep drawing the $r$-value $\frac{\varepsilon_w}{\varepsilon_t}$ (width strain ÷ thickness strain) should be high to resist thinning, and variation in the plane causes **earing**. Texture can be useful: Goss-textured silicon steel makes efficient transformer cores.


## 22.7 Yield criteria

> [!sec]- Read 22.7
> For general stress states, **Tresca** says yield occurs when the largest shear stress reaches a limit: $\sigma_1 - \sigma_3 = \sigma_y$. **Von Mises** uses distortion energy: $\sigma_{vM} = \sqrt{\frac12[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2]} = \sigma_y$. Hydrostatic pressure alone does not cause yield in dense metals. Von Mises usually fits ductile metals better; Tresca is simpler and safer.

## Key Terms

[[22 Definitions#Cross-slip|cross-slip]], [[22 Definitions#Shockley partial|shockley partial]], [[22 Definitions#Stacking-fault energy|stacking-fault energy]], [[22 Definitions#Frank–Read source|frank–read source]], [[22 Definitions#Taylor factor|taylor factor]], [[22 Definitions#Texture|texture]], [[22 Definitions#Pole figure|pole figure]], [[22 Definitions#Von Mises stress|von mises stress]], [[22 Definitions#Tresca criterion|tresca criterion]], [[22 Definitions#Lankford r-value|lankford r-value]]

## Summary

The strength of a polycrystal follows from slip in its individual crystals, averaged over their orientations.

---
Worked problems are in [[22 Practice Questions]] and the chapter paper is [[22 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
