---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 26
page: "source"
tags: ["oc/ch26", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> **Source** [[26 Simple Notes|Simple]] [[26 Trainers|Trainers]] [[26 Derivations|Derivations]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Source Notes|◀ 25]] [[27 Source Notes|27 ▶]]

# 26 · Electronic, magnetic and functional materials

> [!lede]
> The full notes for chapter 26, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 26 · Source Notes
> Written for this site from a typical third-year materials course, checked against Averill and Eldredge (sections 12.6 and 12.7), with worked examples and exam links.
>
> **Read alongside:** Averill & Eldredge §12.6 (metals and semiconductors) and §12.7 (superconductors)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 26})
```

## Contents
[[#26.1 Conduction in metals|26.1]] · [[#26.2 Semiconductors|26.2]] · [[#26.3 Dielectrics and polar crystals|26.3]] · [[#26.4 Magnetism|26.4]] · [[#26.5 Superconductors|26.5]] · [[#26.6 Optical properties|26.6]] · [[#26.7 Smart materials|26.7]]

## 26.1 Conduction in metals

> [!sec]- Read 26.1
> Conductivity is $\sigma = ne\mu$, with $n$ the number of electrons per volume and $\mu$ the **mobility**. Electrons scatter from vibrations and defects. **Matthiessen's rule** adds these: $\rho = \rho_{thermal} + \rho_{defects}$. So the resistivity of a metal rises with temperature, alloying and cold work. (EngRev covers simple resistance and circuits.)


## 26.2 Semiconductors

> [!sec]- Read 26.2
> In a solid, allowed energies form **bands**. In a semiconductor a small **band gap** $E_g$ separates the filled valence band from the empty conduction band: 1.12 eV in Si and 1.42 eV in GaAs. In a pure (**intrinsic**) crystal $n_i = \sqrt{N_cN_v}\exp\left(-\frac{E_g}{2kT}\right)$. **Doping** with P (n-type) or B (p-type) controls the carriers, with $np = n_i^2$. Unlike metals, intrinsic semiconductors conduct better when hot.
>
> > [!example] Colour of an LED
> > $E_g = 2.26$ eV: $\lambda = \frac{hc}{E_g} = \frac{1240}{2.26} = 549$ nm, which is green.


## 26.3 Dielectrics and polar crystals

> [!sec]- Read 26.3
> A **dielectric** raises capacitance: $C = \frac{\varepsilon_0\varepsilon_rA}{d}$. **Piezoelectric** crystals produce a voltage when squeezed, and change shape in a field; they must lack a centre of symmetry (quartz, PZT). **Ferroelectric** crystals (BaTiO₃) have a permanent polarisation that a field can switch, giving a **hysteresis loop**, and lose it above the **Curie temperature**, about 120 °C for BaTiO₃.


## 26.4 Magnetism

> [!sec]- Read 26.4
> **Diamagnetic** materials weakly repel a field, **paramagnetic** ones weakly attract. In **ferromagnets** (Fe, Co, Ni) neighbouring moments line up. They divide into **domains** to reduce stray-field energy, and magnetising moves the **domain walls**. **Soft** magnets have low coercivity and narrow loops for transformers; **hard** magnets (Nd₂Fe₁₄B) have wide loops for motors. The area of the loop is the energy lost per cycle. In **ferrimagnets** (ferrites) opposite moments are unequal.


## 26.5 Superconductors

> [!sec]- Read 26.5
> Below a critical temperature $T_c$ resistance is zero and magnetic flux is expelled (the **Meissner effect**). They also have limits of field and current. Type II superconductors let flux in as vortices, which must be **pinned** by defects to carry high currents: a rare case where defects are essential. Nb–Ti ($T_c \approx 9$ K) is used in MRI magnets; YBa₂Cu₃O₇ ($T_c \approx 92$ K) works in liquid nitrogen.


## 26.6 Optical properties

> [!sec]- Read 26.6
> A material absorbs photons with energy above its band gap. Diamond (5.5 eV) is transparent; silicon is opaque to visible light but clear in the infrared. Metals reflect because their free electrons respond to the light. **Direct-gap** semiconductors such as GaAs emit light well; silicon, with an indirect gap, does not.


## 26.7 Smart materials

> [!sec]- Read 26.7
> **Shape-memory alloys** such as NiTi change between austenite and martensite: bent when cold, they recover their shape on heating, or stretch by up to about 8% **superelastically**. **Thermoelectrics** turn heat into electricity, with figure of merit $ZT = \frac{S^2\sigma T}{\kappa}$. Lithium-ion battery electrodes store lithium between their atomic layers.

## Key Terms

[[26 Definitions#Mobility|mobility]], [[26 Definitions#Band gap|band gap]], [[26 Definitions#Doping|doping]], [[26 Definitions#Piezoelectric|piezoelectric]], [[26 Definitions#Ferroelectric|ferroelectric]], [[26 Definitions#Domain|domain]], [[26 Definitions#Coercivity|coercivity]], [[26 Definitions#Curie temperature|curie temperature]], [[26 Definitions#Superconductor|superconductor]], [[26 Definitions#Shape-memory alloy|shape-memory alloy]]

## Summary

Band structure, magnetic domains and polar crystals let materials conduct, switch, store, sense and convert energy.

---
Worked problems are in [[26 Practice Questions]] and the chapter paper is [[26 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 26})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
