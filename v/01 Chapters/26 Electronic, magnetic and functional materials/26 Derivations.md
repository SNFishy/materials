---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 26
page: "derivations"
tags: ["oc/ch26", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Trainers|Trainers]] **Derivations** [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Derivations|◀ 25]] [[27 Derivations|27 ▶]]

# 26 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 26, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Conductivity from drift

> [!given] Start
> $n$ electrons per unit volume drift at speed $v$ in a field $\mathcal E$.

1. In time $t$ the charge crossing area $A$ is $q = neAvt$.
2. The current density is $J = \frac{q}{At} = nev$.
3. By definition $v = \mu\mathcal E$.
4. Compare with $J = \sigma\mathcal E$.

> [!result] Result
> $\sigma = ne\mu$

## Band gap from conductivity data

> [!given] Start
> For intrinsic material $\sigma \approx \sigma_0\exp\left(-\frac{E_g}{2kT}\right)$.

1. Take logarithms: $\ln\sigma = \ln\sigma_0 - \frac{E_g}{2k}\cdot\frac1T$.
2. Plot $\ln\sigma$ against $1/T$.
3. The gradient is $-\frac{E_g}{2k}$.

> [!result] Result
> $E_g = -2k\times\text{gradient}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
