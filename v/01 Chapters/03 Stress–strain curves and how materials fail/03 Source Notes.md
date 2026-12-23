---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "source"
tags: ["oc/ch03", "oc/source"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> **Source** [[03 Simple Notes|Simple]] [[03 Trainers|Trainers]] [[03 Derivations|Derivations]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Source Notes|◀ 2]] [[04 Source Notes|4 ▶]]

# 3 · Stress–strain curves and how materials fail

> [!lede]
> The full notes for chapter 3, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 3 · Source Notes
> Written for this site from the A-level Physics topics shared by the main UK exam boards, plus the MIT 3.11 module on stress–strain curves, with worked examples and exam links.
>
> **Read alongside:** Roylance, *Stress–Strain Curves* (MIT 3.11); try the Tensile Tester lab

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 3})
```

## Contents
[[#3.1 Reading the curve|3.1]] · [[#3.2 Yield and proof stress|3.2]] · [[#3.3 Ductile, brittle and polymeric|3.3]] · [[#3.4 Strength, toughness and hardness|3.4]] · [[#3.5 Necking and true stress|3.5]] · [[#3.6 Loading and unloading|3.6]]

## 3.1 Reading the curve

> [!sec]- Read 3.1
> Start at the origin. The straight line has gradient $E$ and ends at the **limit of proportionality**. Just beyond is the **elastic limit**, after which some strain is permanent. At the **yield point** the material deforms a lot for little extra stress. The highest point is the **ultimate tensile strength** (UTS). The curve ends at **fracture**.


## 3.2 Yield and proof stress

> [!sec]- Read 3.2
> Mild steel has a clear yield point: an upper yield, then a drop to a lower one. Most other metals, such as aluminium and copper, yield gradually. For them engineers use the **0.2% proof stress**: draw a line parallel to the elastic part starting from a strain of 0.002, and read the stress where it meets the curve.


## 3.3 Ductile, brittle and polymeric

> [!sec]- Read 3.3
> A **ductile** material (copper, mild steel) has a long plastic region, so it can be drawn into wire and gives warning before it breaks. A **brittle** material (glass, cast iron) breaks with little or no plastic deformation. **Polymers** vary: polythene deforms plastically and stays stretched, while rubber stretches to several times its length and returns. Rubber's loading and unloading curves form a loop called **hysteresis**; the area of the loop is energy lost as heat in each cycle.


## 3.4 Strength, toughness and hardness

> [!sec]- Read 3.4
> **Strength** is the stress a material can bear. **Toughness** is the energy it absorbs before breaking, shown by the total area under the curve. **Hardness** is its resistance to being scratched or indented. These are different: glass is strong in theory and hard, but not tough. Ductility can be given as the percentage elongation at fracture, $\frac{L_f - L_0}{L_0}\times100\%$.


## 3.5 Necking and true stress

> [!sec]- Read 3.5
> At the UTS a ductile bar starts to form a **neck**. The load then falls because the neck is thinner, so the **engineering stress** $F/A_0$ goes down. The **true stress** $F/A$, which uses the real area, keeps rising. Before necking the volume is constant, so $\sigma_t = \sigma(1+\varepsilon)$ and $\varepsilon_t = \ln(1+\varepsilon)$. If the plastic part follows $\sigma_t = K\varepsilon_t^{\,n}$, necking begins when $\varepsilon_t = n$.
>
> > [!example] True stress
> > At an engineering stress of 400 MPa and strain 0.15, $\sigma_t = 400\times1.15 = 460$ MPa and $\varepsilon_t = \ln1.15 = 0.140$.


## 3.6 Loading and unloading

> [!sec]- Read 3.6
> If a metal is stretched past yield and unloaded, it goes back along a line **parallel** to the original elastic line. The strain left is the plastic (permanent) strain. If it is loaded again it now yields at the higher stress it had reached. This is **work hardening**, explained by dislocations in chapter 11.

## Key Terms

[[03 Definitions#Yield point|yield point]], [[03 Definitions#Proof stress|proof stress]], [[03 Definitions#Ductile|ductile]], [[03 Definitions#Brittle|brittle]], [[03 Definitions#Toughness|toughness]], [[03 Definitions#Hardness|hardness]], [[03 Definitions#Hysteresis|hysteresis]], [[03 Definitions#Necking|necking]], [[03 Definitions#True stress|true stress]], [[03 Definitions#Work hardening|work hardening]]

## Summary

The shape of a stress–strain curve shows whether a material is stiff, strong, ductile, brittle or tough.

---
Worked problems are in [[03 Practice Questions]] and the chapter paper is [[03 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 3})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
