---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 24
page: "questions"
tags: ["oc/ch24", "oc/questions"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Trainers|Trainers]] [[24 Derivations|Derivations]] [[24 Flashcards|Flashcards]] **Questions** [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Practice Questions|◀ 23]] [[25 Practice Questions|25 ▶]]

# 24 · Practice Questions

> [!lede]
> 23 questions for chapter 24

> [!about]- How this page works
> 9 written questions (short answers, derivations, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 24})
```

> [!list]- Show all 23 questions as one long list (for searching or printing)
> ### Question 24-1
> The stress in a stretched band falls from 2.0 MPa to 1.2 MPa in 50 h. Assuming Maxwell behaviour, find the relaxation time. [2]
>
> > [!mine]- Mark scheme
> > - $\tau = \frac{50}{\ln(2.0/1.2)}$ ✓
> > - $\tau = 98$ h ✓
>
>
> ### Question 24-2
> Use the WLF equation to find how many times faster relaxation is at $T_g + 20$ °C than at $T_g$. [3]
>
> > [!mine]- Mark scheme
> > - $\log a_T = \frac{-17.4\times20}{71.6} = -4.86$ ✓
> > - $a_T = 1.4\times10^{-5}$ ✓
> > - about 72 000 times faster ✓
>
>
> ### Question 24-3
> Why does a plastic behave more stiffly when it is hit quickly? [3]
>
> > [!mine]- Model answer
> > The chains have no time to uncoil and slide in a fast test, so only bond stretching and small movements occur. Given more time, chain segments rearrange and the strain is larger.
>
>
> ### Question 24-4
> Why does heating a polymer have the same effect as waiting longer? [3]
>
> > [!mine]- Model answer
> > Both let more chain movements take place. Raising the temperature speeds up the movements, which shortens every relaxation time by about the same factor.
>
>
> ### Question 24-5
> Why can't a Kelvin–Voigt model show stress relaxation? [3]
>
> > [!mine]- Model answer
> > The spring and dashpot share the same strain. If the strain is constant the dashpot carries no stress and the spring's stress is constant.
>
>
> ### Question 24-6
> True or false? A Maxwell element held at constant strain relaxes to zero stress. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The dashpot keeps flowing.
>
>
> ### Question 24-7
> True or false? Linear viscoelasticity means strain is proportional to time. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It means strain is proportional to stress at any given time.
>
>
> ### Question 24-8
> True or false? The WLF equation works well far below $T_g$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It applies from $T_g$ to about 100 °C above.
>
>
> ### Question 24-9
> True or false? Energy lost per cycle is proportional to the loss modulus. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It is $\pi\varepsilon_0^2E''$ per unit volume.
>
>
> ### Question 24-10
> A Maxwell element with relaxation time 50 h starts at 10.5 MPa under constant strain. Find the stress in MPa after 30 h. [2]
>
> > [!mine]- Worked answer
> > $\sigma = \sigma_0e^{-t/\tau}$
> > $\sigma = 10.5\,e^{-0.6}$
> > $\sigma = 5.76$ MPa
> > **Answer: $5.76\ \text{MPa}$**
>
>
> ### Question 24-11
> The stress in a strained polymer falls from 5.5 MPa to 4.4 MPa in 2 h. Find the Maxwell relaxation time in h. [2]
>
> > [!mine]- Worked answer
> > $\tau = \dfrac{t}{\ln(\sigma_0/\sigma)}$
> > $\tau = \dfrac{2}{\ln(5.5/4.4)}$
> > $\tau = 8.96$ h
> > **Answer: $8.96\ \text{h}$**
>
>
> ### Question 24-12
> A Kelvin–Voigt solid ($E = 2$ GPa, $\tau = 100$ min) is loaded with 12 MPa. Find the strain in per cent after 20 min. [3]
>
> > [!mine]- Worked answer
> > Final strain $\sigma_0/E = 0.6$ %
> > $\varepsilon = 0.6(1 - e^{-0.2})$
> > $\varepsilon = 0.109$ %
> > **Answer: $0.109\ \text{\%}$**
>
>
> ### Question 24-13
> Use the WLF equation (17.4, 51.6) to find $\log_{10}a_T$ at $T_g + 75$ °C. [2]
>
> > [!mine]- Worked answer
> > $\log_{10}a_T = \dfrac{-17.4\times75}{51.6 + 75}$
> > $= -10.3$
> > **Answer: $-10.3$**
>
>
> ### Question 24-14
> Find $\tan\delta$ for a Maxwell element with $\tau = 1$ s at angular frequency 1 rad s⁻¹. [2]
>
> > [!mine]- Worked answer
> > $\tan\delta = \dfrac{E''}{E'} = \dfrac{1}{\omega\tau}$
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 24-15
> A standard linear solid has $E_g = 3.5$ GPa, $E_r = 0.2$ GPa and $\tau = 20$ min. Find its relaxation modulus in GPa after 120 min. [2]
>
> > [!mine]- Worked answer
> > $E(t) = E_r + (E_g - E_r)e^{-t/\tau}$
> > $= 0.2 + 3.3e^{-6}$
> > $= 0.208$ GPa
> > **Answer: $0.208\ \text{GPa}$**
>
>
> ### Question 24-16
> A Maxwell element with relaxation time 100 h starts at 11 MPa under constant strain. Find the stress in MPa after 10 h. [2]
>
> > [!mine]- Worked answer
> > $\sigma = \sigma_0e^{-t/\tau}$
> > $\sigma = 11\,e^{-0.1}$
> > $\sigma = 9.95$ MPa
> > **Answer: $9.95\ \text{MPa}$**
>
>
> ### Question 24-17
> The stress in a strained polymer falls from 13.5 MPa to 9.45 MPa in 100 h. Find the Maxwell relaxation time in h. [2]
>
> > [!mine]- Worked answer
> > $\tau = \dfrac{t}{\ln(\sigma_0/\sigma)}$
> > $\tau = \dfrac{100}{\ln(13.5/9.45)}$
> > $\tau = 280$ h
> > **Answer: $280\ \text{h}$**
>
>
> ### Question 24-18
> A Kelvin–Voigt solid ($E = 1$ GPa, $\tau = 20$ min) is loaded with 9 MPa. Find the strain in per cent after 5 min. [3]
>
> > [!mine]- Worked answer
> > Final strain $\sigma_0/E = 0.9$ %
> > $\varepsilon = 0.9(1 - e^{-0.25})$
> > $\varepsilon = 0.199$ %
> > **Answer: $0.199\ \text{\%}$**
>
>
> ### Question 24-19
> Use the WLF equation (17.4, 51.6) to find $\log_{10}a_T$ at $T_g + 30$ °C. [2]
>
> > [!mine]- Worked answer
> > $\log_{10}a_T = \dfrac{-17.4\times30}{51.6 + 30}$
> > $= -6.40$
> > **Answer: $-6.40$**
>
>
> ### Question 24-20
> Find $\tan\delta$ for a Maxwell element with $\tau = 0.2$ s at angular frequency 20 rad s⁻¹. [2]
>
> > [!mine]- Worked answer
> > $\tan\delta = \dfrac{E''}{E'} = \dfrac{1}{\omega\tau}$
> > $= 0.25$
> > **Answer: $0.25$**
>
>
> ### Question 24-21
> A standard linear solid has $E_g = 2.5$ GPa, $E_r = 1$ GPa and $\tau = 60$ min. Find its relaxation modulus in GPa after 120 min. [2]
>
> > [!mine]- Worked answer
> > $E(t) = E_r + (E_g - E_r)e^{-t/\tau}$
> > $= 1 + 1.5e^{-2}$
> > $= 1.20$ GPa
> > **Answer: $1.20\ \text{GPa}$**
>
>
> ### Question 24-22
> A Maxwell element with relaxation time 50 h starts at 18.5 MPa under constant strain. Find the stress in MPa after 100 h. [2]
>
> > [!mine]- Worked answer
> > $\sigma = \sigma_0e^{-t/\tau}$
> > $\sigma = 18.5\,e^{-2}$
> > $\sigma = 2.50$ MPa
> > **Answer: $2.50\ \text{MPa}$**
>
>
> ### Question 24-23
> The stress in a strained polymer falls from 19.5 MPa to 7.8 MPa in 1 h. Find the Maxwell relaxation time in h. [2]
>
> > [!mine]- Worked answer
> > $\tau = \dfrac{t}{\ln(\sigma_0/\sigma)}$
> > $\tau = \dfrac{1}{\ln(19.5/7.8)}$
> > $\tau = 1.09$ h
> > **Answer: $1.09\ \text{h}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
