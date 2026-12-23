---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "source"
tags: ["oc/ch11", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> **Source** [[11 Simple Notes|Simple]] [[11 Trainers|Trainers]] [[11 Derivations|Derivations]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Source Notes|◀ 10]] [[12 Source Notes|12 ▶]]

# 11 · Dislocations and strengthening

> [!lede]
> The full notes for chapter 11, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 11 · Source Notes
> Written for this site from a typical first-year materials course, checked against the MIT 3.11 module on dislocations, with worked examples and exam links.
>
> **Read alongside:** Roylance, *Dislocation Basis of Yield and Creep* (MIT 3.11)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 11})
```

## Contents
[[#11.1 Why metals are weaker than theory predicts|11.1]] · [[#11.2 Slip systems|11.2]] · [[#11.3 Schmid's law|11.3]] · [[#11.4 Four ways to strengthen|11.4]] · [[#11.5 Annealing|11.5]] · [[#11.6 Age hardening|11.6]]

## 11.1 Why metals are weaker than theory predicts

> [!sec]- Read 11.1
> To slide a whole plane of atoms at once would need a shear stress of about $G/2\pi$, several GPa. Real metals yield at stresses hundreds or thousands of times lower, because slip happens one row at a time: a **dislocation** glides through, like moving a carpet by pushing a ruck across it.


## 11.2 Slip systems

> [!sec]- Read 11.2
> Slip happens on the most closely packed planes in the most closely packed directions. A plane and a direction in it form a **slip system**. FCC has 12: {111}⟨110⟩. BCC slips along ⟨111⟩ on {110} and other planes. HCP has only 3 easy ones on the basal plane. A polycrystal needs **5 independent systems** to change shape freely (the von Mises condition), which is why many HCP metals are less ductile.


## 11.3 Schmid's law

> [!sec]- Read 11.3
> For a single crystal pulled with stress $\sigma$, the **resolved shear stress** on a slip system is $\tau = \sigma\cos\phi\cos\lambda$. The angles are from the load to the plane normal ($\phi$) and to the slip direction ($\lambda$). Slip starts when $\tau$ reaches the **critical resolved shear stress**. The largest possible **Schmid factor** $\cos\phi\cos\lambda$ is 0.5, at 45°.
>
> > [!example] Yield of a single crystal
> > $\phi = 40°$, $\lambda = 55°$ and $\tau_c = 1.0$ MPa. $\sigma_y = \frac{1.0}{\cos40°\cos55°} = \frac{1.0}{0.439} = 2.3$ MPa.


## 11.4 Four ways to strengthen

> [!sec]- Read 11.4
> **Grain refinement**: boundaries block dislocations. The **Hall–Petch** equation is $\sigma_y = \sigma_0 + k_yd^{-1/2}$. It is the only common method that also improves toughness. **Solid solution**: misfitting atoms strain the lattice; the effect grows roughly as $\sqrt c$. **Work hardening**: more dislocations tangle; $\tau = \tau_0 + \alpha Gb\sqrt\rho$ with $\alpha \approx 0.3$–0.6. **Precipitation hardening**: small particles spaced $L$ apart force dislocations to bow around them, needing $\tau \approx \frac{Gb}{L}$ (**Orowan** bowing).


## 11.5 Annealing

> [!sec]- Read 11.5
> Cold-worked metal stores energy. Heating it brings three stages. **Recovery**: dislocations rearrange and stresses relax, with little loss of strength. **Recrystallisation**: new strain-free grains form, strength falls and ductility returns; it typically happens at about 0.3–0.5 of the melting temperature in kelvin. **Grain growth**: grains coarsen. Working above the recrystallisation temperature is **hot working**; below it is **cold working**.


## 11.6 Age hardening

> [!sec]- Read 11.6
> An alloy such as Al–4% Cu is **solution treated** (heated until the copper dissolves), **quenched** to trap it, then **aged** at a modest temperature. Fine precipitates grow and the strength rises to a peak. If aged too long the particles coarsen and spread apart, and strength falls: **overageing**.

## Key Terms

[[11 Definitions#Slip|slip]], [[11 Definitions#Slip system|slip system]], [[11 Definitions#Schmid factor|schmid factor]], [[11 Definitions#Critical resolved shear stress|critical resolved shear stress]], [[11 Definitions#Hall–Petch relation|hall–petch relation]], [[11 Definitions#Solid-solution strengthening|solid-solution strengthening]], [[11 Definitions#Precipitation hardening|precipitation hardening]], [[11 Definitions#Recovery|recovery]], [[11 Definitions#Recrystallisation|recrystallisation]], [[11 Definitions#Overageing|overageing]], [[11 Definitions#Orowan bowing|orowan bowing]]

## Summary

Metals deform by moving dislocations, so every way of strengthening a metal is a way of getting in their way.

---
Worked problems are in [[11 Practice Questions]] and the chapter paper is [[11 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 11})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
