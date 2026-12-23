---
cssclasses: ["oc-wide", "oc-site"]
tags: ["oc/derivations"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Derivation Index"]]})
```

> [!subnav]
> [[Chapters|All]] [[A-level Chapters|A-level]] [[Year 1 Chapters|Year 1]] [[Year 2 Chapters|Year 2]] [[Year 3 Chapters|Year 3]] [[All Definitions|Definitions]] [[All Equations|Formulae]] **Derivations**

# Derivation Index

> [!lede]
> All 48 derivations and derivations, chapter by chapter. Practise them in [[Build the Derivation]].

## Chapter 1 · Density, forces and springs
- [[01 Derivations#Energy stored in a stretched spring|Energy stored in a stretched spring]] → $E = \frac12 k(\Delta L)^2$
- [[01 Derivations#Stiffness of two springs in series|Stiffness of two springs in series]] → $\frac1k = \frac1{k_1} + \frac1{k_2}$

## Chapter 2 · Stress, strain and the Young modulus
- [[02 Derivations#Extension of a loaded wire|Extension of a loaded wire]] → $\Delta L = \frac{FL}{AE}$
- [[02 Derivations#Elastic energy per unit volume|Elastic energy per unit volume]] → $u = \frac12\sigma\varepsilon = \frac{\sigma^2}{2E}$

## Chapter 3 · Stress–strain curves and how materials fail
- [[03 Derivations#True stress from engineering stress|True stress from engineering stress]] → $\sigma_t = \sigma(1+\varepsilon)$
- [[03 Derivations#Necking condition (Considère)|Necking condition (Considère)]] → $\varepsilon_t = n$ at necking

## Chapter 4 · Bonding and the structure of solids
- [[04 Derivations#Young modulus from bond stiffness|Young modulus from bond stiffness]] → $E \approx S_0/r_0$

## Chapter 5 · Metals, polymers, ceramics and composites
- [[05 Derivations#Density of a composite|Density of a composite]] → $\rho_c = V_f\rho_f + (1-V_f)\rho_m$

## Chapter 6 · Choosing materials
- [[06 Derivations#Index for a light, stiff tie|Index for a light, stiff tie]] → Maximise $M = E/\rho$
- [[06 Derivations#Index for a light, stiff square beam|Index for a light, stiff square beam]] → Maximise $M = E^{1/2}/\rho$

## Chapter 7 · Crystal structures and unit cells
- [[07 Derivations#Packing factor of FCC|Packing factor of FCC]] → $APF = \frac{\pi}{3\sqrt2} = 0.74$
- [[07 Derivations#Packing factor of BCC|Packing factor of BCC]] → $APF = \frac{\sqrt3\,\pi}{8} = 0.68$

## Chapter 8 · Miller indices and X-ray diffraction
- [[08 Derivations#Bragg's law|Bragg's law]] → $n\lambda = 2d\sin\theta$
- [[08 Derivations#Peak ratios for a cubic crystal|Peak ratios for a cubic crystal]] → $\sin^2\theta = \frac{\lambda^2}{4a^2}(h^2+k^2+l^2)$

## Chapter 9 · Defects in crystals
- [[09 Derivations#Equilibrium number of vacancies|Equilibrium number of vacancies]] → $\frac{n_v}{N} = \exp(-Q_v/kT)$

## Chapter 10 · Diffusion
- [[10 Derivations#Fick's second law|Fick's second law]] → $\frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2}$
- [[10 Derivations#Activation energy from two measurements|Activation energy from two measurements]] → $Q = \frac{R\ln(D_2/D_1)}{1/T_1 - 1/T_2}$

## Chapter 11 · Dislocations and strengthening
- [[11 Derivations#Schmid's law|Schmid's law]] → $\tau = \sigma\cos\phi\cos\lambda$
- [[11 Derivations#Theoretical shear strength|Theoretical shear strength]] → $\tau_{max} \approx \frac{G}{2\pi}$

## Chapter 12 · Phase diagrams
- [[12 Derivations#The lever rule|The lever rule]] → $W_\alpha = \frac{C_0 - C_L}{C_\alpha - C_L}$

## Chapter 13 · Polymer structure and properties
- [[13 Derivations#Crystallinity from density|Crystallinity from density]] → $\%c = \frac{\rho_c(\rho_s-\rho_a)}{\rho_s(\rho_c-\rho_a)}\times100$
- [[13 Derivations#Size of a random coil|Size of a random coil]] → $r_{rms} = l\sqrt n$

## Chapter 14 · Ceramics and glasses
- [[14 Derivations#Weibull size effect|Weibull size effect]] → $\frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m}$
- [[14 Derivations#Straight-line Weibull plot|Straight-line Weibull plot]] → A straight line of gradient $m$

## Chapter 15 · Thermodynamics of phases
- [[15 Derivations#Driving force at small undercooling|Driving force at small undercooling]] → $\Delta G_v = -\frac{L\Delta T}{T_m}$
- [[15 Derivations#Critical temperature of a regular solution|Critical temperature of a regular solution]] → $T_c = \frac{\Omega}{2R}$

## Chapter 16 · Nucleation, growth and transformation kinetics
- [[16 Derivations#Critical radius and barrier|Critical radius and barrier]] → $\Delta G^* = \frac{16\pi\gamma^3}{3\Delta G_v^2}$
- [[16 Derivations#Finding the Avrami exponent from data|Finding the Avrami exponent from data]] → The gradient is $n$ and the intercept is $\ln k$

## Chapter 17 · Steels and heat treatment
- [[17 Derivations#Lamellar spacing and undercooling|Lamellar spacing and undercooling]] → $\lambda_{min} = \frac{2\gamma T_E}{\Delta H\,\Delta T}$, so spacing falls as undercooling rises

## Chapter 18 · Light alloys and superalloys
- [[18 Derivations#Peak-aged particle size|Peak-aged particle size]] → $r_{peak} = (B/A)^{2/3}$

## Chapter 19 · Fracture
- [[19 Derivations#Griffith's fracture stress|Griffith's fracture stress]] → $\sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$
- [[19 Derivations#Leak-before-break condition|Leak-before-break condition]] → $\left(\frac{K_{Ic}}{\sigma}\right)^2 > \pi t$

## Chapter 20 · Fatigue and creep
- [[20 Derivations#Cycles to failure from the Paris law|Cycles to failure from the Paris law]] → $N_f = \frac{a_f^{1-m/2} - a_0^{1-m/2}}{C(Y\Delta\sigma\sqrt\pi)^m(1-m/2)}$
- [[20 Derivations#Activation energy for creep|Activation energy for creep]] → $Q = \frac{R\ln(\dot\varepsilon_2/\dot\varepsilon_1)}{1/T_1 - 1/T_2}$

## Chapter 21 · Corrosion and degradation
- [[21 Derivations#Parabolic growth of an oxide|Parabolic growth of an oxide]] → $x^2 = k_pt$ with $k_p = 2k$
- [[21 Derivations#Penetration rate from current density|Penetration rate from current density]] → $r = \frac{iM}{nF\rho}$

## Chapter 22 · Crystal plasticity and texture
- [[22 Derivations#Stress to operate a Frank–Read source|Stress to operate a Frank–Read source]] → $\tau \approx \frac{Gb}{L}$
- [[22 Derivations#Von Mises yield in pure shear|Von Mises yield in pure shear]] → $k = \frac{\sigma_y}{\sqrt3} = 0.577\sigma_y$

## Chapter 23 · Fracture mechanics
- [[23 Derivations#Estimate of the plastic zone size|Estimate of the plastic zone size]] → $r_p = \frac1{2\pi}\left(\frac K{\sigma_y}\right)^2$
- [[23 Derivations#Energy release rate from compliance|Energy release rate from compliance]] → $G = \frac{F^2}{2B}\frac{dC}{da}$

## Chapter 24 · Viscoelasticity
- [[24 Derivations#Stress relaxation of a Maxwell element|Stress relaxation of a Maxwell element]] → $\sigma = \sigma_0e^{-t/\tau}$ with $\tau = \eta/E$
- [[24 Derivations#Creep of a Kelvin–Voigt element|Creep of a Kelvin–Voigt element]] → $\varepsilon = \frac{\sigma_0}{E}(1 - e^{-t/\tau})$

## Chapter 25 · Composite theory
- [[25 Derivations#Axial modulus|Axial modulus]] → $E_1 = V_fE_f + (1-V_f)E_m$
- [[25 Derivations#Transverse modulus|Transverse modulus]] → $\frac1{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m}$
- [[25 Derivations#Critical fibre length|Critical fibre length]] → $l_c = \frac{\sigma_fd}{2\tau}$

## Chapter 26 · Electronic, magnetic and functional materials
- [[26 Derivations#Conductivity from drift|Conductivity from drift]] → $\sigma = ne\mu$
- [[26 Derivations#Band gap from conductivity data|Band gap from conductivity data]] → $E_g = -2k\times\text{gradient}$

## Chapter 27 · Characterisation and failure analysis
- [[27 Derivations#Electron wavelength|Electron wavelength]] → $\lambda = \frac{h}{\sqrt{2m_eeV}}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
