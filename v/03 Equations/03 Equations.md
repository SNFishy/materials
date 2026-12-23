---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 3
page: "eqns"
tags: ["oc/ch03", "oc/equations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Trainers|Trainers]] [[03 Derivations|Derivations]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] **Eqns** [[02 Equations|◀ 2]] [[04 Equations|4 ▶]]

# 3 · Equations

> [!hero] Chapter 3: Stress–strain curves and how materials fail

> [!lede]
> Chapter 3: Stress–strain curves and how materials fail

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Percentage elongation
$$ \%EL = \frac{L_f - L_0}{L_0}\times100 $$
where $L_f$ = length at fracture, $L_0$ = original gauge length.
Use it to compare ductility.

### True stress
$$ \sigma_t = \sigma(1+\varepsilon) $$
where $\sigma_t$ = true stress, $\sigma$ = engineering stress, $\varepsilon$ = engineering strain.
Use it only before necking starts.

### True strain
$$ \varepsilon_t = \ln(1+\varepsilon) $$
where $\varepsilon_t$ = true strain.
Use it only before necking starts.

### Power-law hardening
$$ \sigma_t = K\varepsilon_t^{\,n} $$
where $K$ = strength coefficient, $n$ = strain-hardening exponent.
Use it for the plastic region up to necking.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
