---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 17
page: "eqns"
tags: ["oc/ch17", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Trainers|Trainers]] [[17 Derivations|Derivations]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] **Eqns** [[16 Equations|◀ 16]] [[18 Equations|18 ▶]]

# 17 · Equations

> [!hero] Chapter 17: Steels and heat treatment

> [!lede]
> Chapter 17: Steels and heat treatment

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Koistinen–Marburger equation
$$ f = 1 - \exp[-0.011(M_s - T)] $$
where $f$ = fraction of martensite, $M_s$ = martensite start temperature, $T$ = lowest temperature reached.
Use it for plain carbon and low-alloy steels.

### Martensite start temperature (Andrews)
$$ M_s = 539 - 423C - 30.4Mn - 17.7Ni - 12.1Cr - 7.5Mo $$
where $M_s$ = martensite start temperature in °C, $C$ = carbon content in wt%.
Use it as an estimate for low-alloy steels, with every element in wt%.

### Carbon equivalent
$$ CE = C + \frac{Mn}{6} + \frac{Cr + Mo + V}{5} + \frac{Ni + Cu}{15} $$
where $CE$ = carbon equivalent.
Use it to judge weldability of structural steels.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
