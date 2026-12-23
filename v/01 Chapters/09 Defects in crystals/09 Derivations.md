---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 9
page: "derivations"
tags: ["oc/ch09", "oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Trainers|Trainers]] **Derivations** [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Derivations|◀ 8]] [[10 Derivations|10 ▶]]

# 9 · Derivations and Derivations

> [!lede]
> Every derivation and derivation in chapter 9, step by step. Practise putting the steps in order in [[Build the Derivation]].

## Equilibrium number of vacancies

> [!given] Start
> Free energy change on adding $n$ vacancies to $N$ sites ($n \ll N$): $\Delta G = nQ_v - T\Delta S$.

1. The number of arrangements is $W = \frac{(N+n)!}{N!\,n!}$, and $\Delta S = k\ln W$.
2. With Stirling's approximation, $\frac{d\Delta S}{dn} = k\ln\frac{N+n}{n} \approx k\ln\frac Nn$.
3. At equilibrium $\frac{d\Delta G}{dn} = 0$, so $Q_v = kT\ln\frac Nn$.
4. Rearrange for $n/N$.

> [!result] Result
> $\frac{n_v}{N} = \exp(-Q_v/kT)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
