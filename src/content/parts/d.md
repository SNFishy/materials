%%%% 22
=== meta
title: Crystal plasticity and texture
short: Crystal plasticity
oneline: The strength of a polycrystal follows from slip in its individual crystals, averaged over their orientations.
sources: a typical third-year materials course, checked against Bower, *Applied Mechanics of Solids* (section 3.12)
reading: Bower, *Applied Mechanics of Solids* §3.12 (crystal plasticity) and §5.8 (dislocations)
needs: 8, 11

=== source
## 22.1 Stages of single-crystal deformation
An FCC crystal oriented for one slip system hardens in three stages. **Stage I**, easy glide: one system acts and hardening is slight. **Stage II**: secondary systems start and dislocations tangle, giving steep linear hardening of about $G/200$. **Stage III**: screw dislocations avoid obstacles by **cross-slip** and hardening falls. A crystal pulled along ⟨100⟩ has 8 equally stressed systems, so it has no stage I.

## 22.2 Forces on dislocations
The **Peach–Koehler** force per unit length is $F/L = \tau b$ for a shear stress $\tau$ on the slip plane. The energy per unit length of a dislocation is about $\frac12Gb^2$ to $Gb^2$. Because energy goes as $b^2$, dislocations prefer the shortest lattice vector: in FCC $\frac a2\langle110\rangle$, in BCC $\frac a2\langle111\rangle$. A split into two is favourable if $b_1^2 > b_2^2 + b_3^2$ (**Frank's rule**).

## 22.3 Partial dislocations
In FCC a perfect dislocation can split into two **Shockley partials**: $\frac a2[\bar110] \to \frac a6[\bar211] + \frac a6[\bar12\bar1]$, separated by a **stacking fault**. A low stacking-fault energy (brass, austenitic steel) gives wide splitting, difficult cross-slip, strong work hardening and more twinning. A high one (aluminium) gives easy cross-slip.

> [!example] Frank's rule for the split
> $b_1^2 = \frac{a^2}{4}\times2 = \frac{a^2}{2}$. Each partial has $\frac{a^2}{36}\times6 = \frac{a^2}{6}$, so the pair has $\frac{a^2}{3} < \frac{a^2}{2}$: the split lowers the energy.

## 22.4 Making more dislocations
A pinned segment of length $L$ bows out under stress and, at $\tau \approx \frac{Gb}{L}$, becomes unstable, wraps round and releases a loop: a **Frank–Read source**. It can do so again and again, which is why deformation multiplies dislocations.

## 22.5 From one crystal to many
Grains must stay joined. **Taylor** assumed every grain has the same strain, using at least five systems, and found $\sigma_y = M\tau_c$ with $M \approx 3.06$ for random FCC. The **Sachs** model, in which each grain slips on one system, gives a lower bound of about 2.24. The reality lies between, closer to Taylor.

## 22.6 Texture
Slip rotates the lattice, so rolling and drawing produce **preferred orientation**. It is displayed on **pole figures** or **orientation distribution functions**, measured with X-rays or EBSD. Texture makes sheet **anisotropic**: in deep drawing the $r$-value $\frac{\varepsilon_w}{\varepsilon_t}$ (width strain ÷ thickness strain) should be high to resist thinning, and variation in the plane causes **earing**. Texture can be useful: Goss-textured silicon steel makes efficient transformer cores.

## 22.7 Yield criteria
For general stress states, **Tresca** says yield occurs when the largest shear stress reaches a limit: $\sigma_1 - \sigma_3 = \sigma_y$. **Von Mises** uses distortion energy: $\sigma_{vM} = \sqrt{\frac12[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2]} = \sigma_y$. Hydrostatic pressure alone does not cause yield in dense metals. Von Mises usually fits ductile metals better; Tresca is simpler and safer.

=== simple
> [!oneline] In one sentence
> A lump of metal is a crowd of crystals, each able to slide in only certain directions, and the crowd's strength is the average of their struggles.

One crystal slides like a pack of cards. In a real metal, thousands of tiny packs point in different directions and are glued together, so each has to change shape to suit its neighbours. That takes about three times the stress needed to make one well-placed pack slide.

## One crystal (22.1–22.2)
- Stage I easy, stage II steep, stage III softer.
- Force per length $= \tau b$; energy $\propto Gb^2$.

## Partials and sources (22.3–22.4)
- [[22 Definitions#Shockley partial|Partials]] with a stacking fault between them.
- Low [[22 Definitions#Stacking-fault energy|fault energy]]: hard cross-slip, strong hardening.
- [[22 Definitions#Frank–Read source|Frank–Read source]]: makes loops.

## Many crystals (22.5–22.7)
- [[22 Definitions#Taylor factor|Taylor factor]] $M \approx 3.06$.
- [[22 Definitions#Texture|Texture]] makes sheet directional.
- Von Mises and Tresca for combined stresses.

## Common mistakes
- Using the Schmid factor (0.5) where the Taylor factor is needed.
- Thinking pressure alone makes a metal yield.

## Links to related chapters
- [[11 Simple Notes|11 · Strengthening]]: the basics.
- [[27 Simple Notes|27 · Characterisation]]: EBSD and TEM.

=== defs
Cross-slip :: The movement of a screw dislocation from one slip plane to another.
Shockley partial :: One of two dislocations into which a perfect FCC dislocation splits.
Stacking-fault energy :: The energy per unit area of a fault in the stacking of close-packed planes.
Frank–Read source :: A pinned dislocation segment that repeatedly bows out and releases loops.
Taylor factor :: The ratio of polycrystal yield stress to critical resolved shear stress, about 3.06 for random FCC.
Texture :: A preferred orientation of the grains in a polycrystal.
Pole figure :: A stereographic plot of how a chosen set of crystal planes is oriented in a sample.
Von Mises stress :: An equivalent stress based on distortion energy, compared with the tensile yield stress.
Tresca criterion :: The rule that yield occurs when the maximum shear stress reaches a critical value.
Lankford r-value :: The ratio of width strain to thickness strain in a sheet tensile test.

=== eqns
### Peach–Koehler force
$$ \frac FL = \tau b $$
where $F$ = force on the dislocation, $L$ = length of the line, $\tau$ = resolved shear stress, $b$ = Burgers vector length.
Use it for glide on the slip plane.

### Dislocation line energy
$$ U \approx \tfrac12Gb^2 $$
where $U$ = energy per unit length, $G$ = shear modulus.
Use it as an estimate; a factor between ½ and 1 is common.

### Taylor relation for polycrystals
$$ \sigma_y = M\tau_c $$
where $\sigma_y$ = yield stress of the polycrystal, $M$ = Taylor factor, $\tau_c$ = critical resolved shear stress.
Use it with $M = 3.06$ for FCC without texture.

### Von Mises stress
$$ \sigma_{vM} = \sqrt{\tfrac12\left[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2\right]} $$
where $\sigma_{vM}$ = von Mises stress, $\sigma_1$ = first principal stress.
Use it to predict yield of ductile metals.

### Tresca stress
$$ \sigma_T = \sigma_{max} - \sigma_{min} $$
where $\sigma_T$ = Tresca equivalent stress, $\sigma_{max}$ = largest principal stress, $\sigma_{min}$ = smallest principal stress.
Use it for a slightly safer estimate of yield.

=== cards
Taylor factor for random FCC? :: About 3.06.
Burgers vector of a perfect FCC dislocation? :: $\frac a2\langle110\rangle$.
Burgers vector of a perfect BCC dislocation? :: $\frac a2\langle111\rangle$.
Burgers vector of a Shockley partial? :: $\frac a6\langle112\rangle$.
What is Frank's rule? :: A split is favourable if $b_1^2 > b_2^2 + b_3^2$.
Does aluminium have high or low stacking-fault energy? :: High, so it cross-slips easily.
What does a high $r$-value mean? :: The sheet resists thinning in deep drawing.
Does hydrostatic stress cause yield in metals? :: No (for dense metals).

=== why
Why does a metal with low stacking-fault energy work-harden strongly? :: Its dislocations are split into widely spaced partials. These must come together before the dislocation can cross-slip, so obstacles are hard to avoid and dislocations pile up. :: partial; cross-slip; pile | obstacle
Why is the polycrystal yield stress larger than twice the critical resolved shear stress? :: Most grains are not in the best orientation for slip. Each must also use several slip systems to stay joined to its neighbours, so a higher stress is needed. :: orientation; several | five; neighbour
Why does hydrostatic pressure not cause plastic flow? :: It has no shear component on any plane. Dislocations move only under shear stress. :: shear; dislocation

=== mcq
In pure uniaxial tension, von Mises and Tresca
* give the same yield stress
- differ by 15%
- differ by a factor of 2
- cannot be used
? Both are calibrated to the tensile test.

A crystal is pulled exactly along [100]. The number of equally stressed FCC slip systems is
* 8
- 1
- 4
- 12
? Four systems have zero Schmid factor.

Earing in deep-drawn cups is caused by
* anisotropy in the plane of the sheet
- too much lubricant
- a low yield stress
- grain-boundary sliding
? It comes from texture.

Halving the length of a Frank–Read source
* doubles the stress to operate it
- halves the stress
- has no effect
- quadruples the stress
? $\tau \approx Gb/L$.

=== tf
A dislocation with a large Burgers vector has more energy. :: T :: Energy goes as $b^2$.
The Taylor factor can be less than 1. :: F :: It is at least 2 for cubic metals.
In pure shear the Tresca criterion predicts yield at a lower stress than von Mises. :: T :: $0.5\sigma_y$ against $0.577\sigma_y$.
Rolling usually leaves grain orientations random. :: F :: It produces a texture.

=== short
Copper has $\tau_c = 25$ MPa after some cold work. Estimate the yield stress of a random polycrystal. [2]
ms: $\sigma_y = 3.06\times25$ ✓ | $\sigma_y = 77$ MPa ✓
kw: 3.06; 76.5 | 77

A thin-walled tube has principal stresses 200, 100 and 0 MPa. Find the von Mises and Tresca stresses. [3]
ms: $\sigma_{vM} = \sqrt{\frac12(100^2 + 100^2 + 200^2)}$ ✓ | $\sigma_{vM} = 173$ MPa ✓ | $\sigma_T = 200$ MPa ✓
kw: 173; 200

=== derivs
### Stress to operate a Frank–Read source
start: A segment of length $L$ is pinned at both ends, with line tension $T \approx \frac12Gb^2$.
1. Under shear stress $\tau$ it bows to radius $R$; the force per length is $\tau b$.
2. Balance with line tension: $\tau b = \frac TR$, so $\tau = \frac{Gb}{2R}$.
3. The stress is greatest when $R$ is least: a semicircle with $R = L/2$.
4. Substitute $R = L/2$.
goal: $\tau \approx \frac{Gb}{L}$

### Von Mises yield in pure shear
start: Pure shear $k$ has principal stresses $k$, 0 and $-k$.
1. Substitute into von Mises: $\sigma_{vM} = \sqrt{\frac12[k^2 + k^2 + 4k^2]}$.
2. Simplify: $\sigma_{vM} = \sqrt3\,k$.
3. Set equal to $\sigma_y$.
goal: $k = \frac{\sigma_y}{\sqrt3} = 0.577\sigma_y$

=== order
### Hardening of an FCC single crystal
- Elastic loading
- Slip starts on the primary system
- Easy glide with little hardening
- Secondary systems start and hardening is steep
- Cross-slip becomes common and hardening falls

=== oddone
$\frac a2\langle110\rangle$; $\frac a2\langle111\rangle$; $\frac a6\langle112\rangle$; ⟨100⟩ pole figure :: ⟨100⟩ pole figure :: It is a way to show texture; the others are Burgers vectors.
Tresca; von Mises; Taylor; Arrhenius :: Arrhenius :: It describes thermal activation; the others concern yield.

=== classify
### High or low stacking-fault energy? :: high; low
aluminium :: high
austenitic stainless steel :: low
easy cross-slip :: high
wide partials :: low
70/30 brass :: low
many annealing twins :: low

=== cause
Stacking-fault energy is lowered by alloying :: Partials separate more and cross-slip is harder
A crystal has one favoured slip system :: It shows easy glide
A sheet has strong planar anisotropy :: Deep-drawn cups have ears
A Frank–Read source is shorter :: A higher stress is needed to operate it

=== mistakes
A polycrystal yields at $2\tau_c$ because the best Schmid factor is 0.5. :: Grains are constrained; the Taylor factor is about 3.06.
Von Mises stress can be negative. :: It is a positive square root.
All dislocations cross-slip. :: Only screw parts can.

=== spec
### Crystal plasticity
- Describe the stages of single-crystal hardening.
- Use the Peach–Koehler force and Frank's rule.
- Explain partials, stacking faults and cross-slip.
- Explain the Frank–Read source.
- Use the Taylor factor and compare with Sachs.
- Describe texture and its effects; use yield criteria.

=== teach
Explain to a friend why a polycrystal is stronger than a single crystal, and how rolling a sheet makes its properties directional.

=== walk
### Safety of a pressurised pipe
q: A closed thin-walled pipe has hoop stress 150 MPa and axial stress 75 MPa; the radial stress is negligible. The steel yields at 250 MPa. Find the factor of safety by von Mises.
1. List the principal stresses. :: 150, 75 and 0 MPa.
2. Find the differences squared. :: $75^2 = 5625$, $75^2 = 5625$, $150^2 = 22\,500$.
3. Find the von Mises stress. :: $\sqrt{\frac12\times33\,750} = 130$ MPa.
4. Divide. :: $250/130 = 1.92$.
ans: 1.9

=== explain
Transformer cores use silicon steel in which most grains have ⟨100⟩ along the rolling direction. Explain how such a texture is useful, and why the same texture might be unwelcome in a sheet for pressing car panels. [4]
ms: ⟨100⟩ is the direction of easy magnetisation in iron ✓ | so aligning it with the flux reduces hysteresis loss ✓ | A strong texture makes mechanical properties depend on direction ✓ | which causes uneven thinning and earing when the sheet is pressed ✓

%%%% 23
=== meta
title: Fracture mechanics
short: Fracture mechanics
oneline: Stress fields, plastic zones and energy release turn crack behaviour into numbers that can be measured and designed with.
sources: a typical third-year materials course, checked against Bower, *Applied Mechanics of Solids* (chapter 9) and the MIT 3.11 module
reading: Bower, *Applied Mechanics of Solids* §9.3–9.5; Roylance, *Introduction to Fracture Mechanics* (MIT 3.11)
needs: 19, 20

=== source
## 23.1 Crack-tip stress field
Close to the tip of a crack in an elastic solid, the stress always has the same form: ahead of the crack in mode I, $\sigma_{yy} = \frac{K_I}{\sqrt{2\pi r}}$. Only $K$ depends on the load and shape. There are three **modes**: I opening, II sliding, III tearing. Stress intensity factors for the same mode simply add.

## 23.2 The plastic zone
The elastic stress would be infinite at $r = 0$, so metals yield there. The size of the plastic zone is about $r_p = \frac{1}{2\pi}\left(\frac K{\sigma_y}\right)^2$ in **plane stress** (thin sheet) and about one third of that in **plane strain** (thick section). Linear elastic fracture mechanics (**LEFM**) works only if this zone is small compared with the crack and the part.

> [!example] Size of a plastic zone
> $K = 30$ MPa m^½ and $\sigma_y = 400$ MPa. $r_p = \frac1{2\pi}\left(\frac{30}{400}\right)^2 = 0.90$ mm in plane stress.

## 23.3 Measuring $K_{Ic}$
Toughness falls as thickness increases, then levels off at the plane-strain value $K_{Ic}$. For a valid test the thickness, crack length and remaining ligament must all be at least $2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2$. Specimens (compact tension or bend) are fatigue pre-cracked so that the tip is sharp.

## 23.4 Energy release rate
$G$ is the energy released per unit area of crack advance. From the **compliance** $C = u/F$ of a specimen of thickness $B$, $G = \frac{F^2}{2B}\frac{dC}{da}$. It is linked to $K$ by $G = \frac{K^2}{E'}$, with $E' = E$ in plane stress and $\frac E{1-\nu^2}$ in plane strain.

## 23.5 When plasticity is large
For tough materials LEFM fails. Two other measures are used. The **J-integral** is a path-independent energy measure that equals $G$ when the material is elastic. The **crack-tip opening displacement** (CTOD) is $\delta \approx \frac{K^2}{E\sigma_y}$ in plane stress.

## 23.6 R-curves and toughening
In some materials resistance rises as the crack grows: an **R-curve**. Then a crack is unstable only when $G \ge R$ and $\frac{dG}{da} \ge \frac{dR}{da}$. The rise can come from crack bridging, fibre pull-out, transformation or microcracking behind or around the tip.

## 23.7 Damage-tolerant design
Assume the part contains a crack just too small for inspection to find. Calculate its growth with the Paris law to the critical length, and inspect at least twice in that time. Methods of **non-destructive testing** include dye penetrant, magnetic particle, eddy current, ultrasonic and X-ray inspection. Reliability is described by a **probability of detection** curve.

=== simple
> [!oneline] In one sentence
> One number, $K$, tells you how hard the tip of any crack is being worked, whatever the shape of the part.

Weather forecasters boil the sky down to a pressure map. Fracture engineers boil a cracked part down to $K$. If $K$ is below the material's limit, the crack waits. If it reaches the limit, the crack runs.

## At the tip (23.1–23.2)
- $\sigma \propto 1/\sqrt r$.
- [[23 Definitions#Plastic zone|Plastic zone]] $\approx \frac1{2\pi}(K/\sigma_y)^2$ in thin sheet.

## Testing (23.3–23.4)
- Thick enough: $B \ge 2.5(K_{Ic}/\sigma_y)^2$.
- $G = K^2/E'$.

## Tough materials (23.5–23.6)
- [[23 Definitions#J-integral|J]] and [[23 Definitions#Crack-tip opening displacement|CTOD]] when plasticity is large.
- Rising [[23 Definitions#R-curve|R-curve]]: the crack gets harder to grow.

## Using it (23.7)
- Assume a flaw, predict growth, inspect in time.

## Common mistakes
- Quoting a thin-sheet toughness as $K_{Ic}$.
- Adding $K$ values from different modes directly.

## Links to related chapters
- [[19 Simple Notes|19 · Fracture]]: the starting point.
- [[25 Simple Notes|25 · Composites]]: fibre pull-out as a toughening method.

=== defs
Mode I :: Opening of a crack by tension perpendicular to its plane.
Plane strain :: A state with no strain through the thickness, typical of thick sections.
Plane stress :: A state with no stress through the thickness, typical of thin sheet.
Plastic zone :: The region of yielded material around a crack tip.
Compliance :: The displacement per unit load of a specimen.
J-integral :: A path-independent integral giving the energy release rate for a non-linear elastic material.
Crack-tip opening displacement :: The distance between the crack faces at the original tip position.
R-curve :: A plot of crack-growth resistance against crack extension.
Damage tolerance :: Design that assumes flaws exist and ensures they are found before they become critical.
Non-destructive testing :: Inspection for flaws without harming the part.

=== eqns
### Crack-tip stress
$$ \sigma_{yy} = \frac{K_I}{\sqrt{2\pi r}} $$
where $\sigma_{yy}$ = opening stress ahead of the crack, $K_I$ = mode I stress intensity factor, $r$ = distance from the tip.
Use it close to the tip but outside the plastic zone.

### Plastic zone in plane stress
$$ r_p = \frac{1}{2\pi}\left(\frac{K}{\sigma_y}\right)^2 $$
where $r_p$ = plastic zone size, $\sigma_y$ = yield stress.
Use it for thin sheet; divide by 3 for plane strain.

### Thickness for a valid test
$$ B \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 $$
where $B$ = specimen thickness, $K_{Ic}$ = plane-strain fracture toughness.
Use it to check that a toughness value is plane strain.

### Energy release rate from compliance
$$ G = \frac{F^2}{2B}\frac{dC}{da} $$
where $G$ = energy release rate, $F$ = load, $C$ = compliance, $a$ = crack length.
Use it to measure toughness without a stress analysis.

### Crack-tip opening displacement
$$ \delta = \frac{K^2}{E\sigma_y} $$
where $\delta$ = crack-tip opening displacement, $E$ = Young modulus.
Use it as a plane-stress estimate.

=== cards
How does stress vary with distance from a crack tip? :: As $1/\sqrt r$.
Three modes of cracking? :: I opening, II sliding, III tearing.
Which has the larger plastic zone: plane stress or plane strain? :: Plane stress (about 3 times).
Thickness rule for valid $K_{Ic}$? :: $B \ge 2.5(K_{Ic}/\sigma_y)^2$.
Link between $G$ and $K$ in plane stress? :: $G = K^2/E$.
What does a rising R-curve mean? :: Resistance increases as the crack grows.
Name three NDT methods. :: Ultrasonic, dye penetrant, eddy current (also X-ray, magnetic particle).

=== why
Why does fracture toughness fall as a plate is made thicker? :: In a thick plate the material at the crack tip cannot contract sideways, giving plane strain and high triaxial stress. The plastic zone is smaller, so less energy is absorbed. :: contract | constrain; plane strain | triaxial; smaller | less energy
Why must toughness specimens be fatigue pre-cracked? :: A machined notch has a blunt tip and would give a falsely high toughness. Fatigue makes a naturally sharp crack like those in service. :: blunt; sharp; high
Why can cracks in a material with a rising R-curve grow stably? :: Bridging or transformation behind the tip raises the resistance as the crack extends. The driving force must rise faster than the resistance before the crack runs away. :: bridg | transform; resistance; faster

=== mcq
If the yield stress is doubled at the same $K$, the plastic zone size
* falls to a quarter
- halves
- doubles
- is unchanged
? $r_p \propto \sigma_y^{-2}$.

LEFM is valid when
* the plastic zone is small compared with the crack and the part
- the metal is very ductile
- the crack is blunt
- the load is constant
? Otherwise use $J$ or CTOD.

Which method finds surface cracks in a non-magnetic, non-conducting ceramic?
* dye penetrant
- magnetic particle
- eddy current
- Charpy test
? Magnetic and eddy-current methods need metals.

In plane strain $G$ equals
* $K^2(1-\nu^2)/E$
- $K^2/E$
- $KE$
- $K/E$
? $E' = E/(1-\nu^2)$.

=== tf
Two mode I stress intensity factors from different loads can be added. :: T :: The fields are linear and have the same form.
$K_{Ic}$ depends on specimen thickness. :: F :: The plane-strain value does not; that is why the thickness rule exists.
The J-integral equals $G$ for a linear elastic material. :: T :: It extends the idea to non-linear behaviour.
A high yield stress makes it easier to get a valid $K_{Ic}$ test. :: T :: The required thickness falls.

=== short
A steel has $K_{Ic} = 80$ MPa m^½ and $\sigma_y = 500$ MPa. Find the minimum thickness for a valid test. [2]
ms: $B = 2.5(80/500)^2$ ✓ | $B = 64$ mm ✓
kw: 2.5; 0.064 | 64

Explain why the J-integral is used instead of $K$ for a tough pressure-vessel steel. [2]
ms: The plastic zone is large compared with the specimen, so LEFM is not valid ✓ | $J$ measures the energy release rate even with large-scale plasticity ✓
kw: plastic; energy

=== derivs
### Estimate of the plastic zone size
start: Ahead of the crack $\sigma_{yy} = \frac{K}{\sqrt{2\pi r}}$.
1. The material yields where $\sigma_{yy} = \sigma_y$ in plane stress.
2. Set $r = r_p$: $\sigma_y = \frac{K}{\sqrt{2\pi r_p}}$.
3. Square and rearrange.
goal: $r_p = \frac1{2\pi}\left(\frac K{\sigma_y}\right)^2$

### Energy release rate from compliance
start: A specimen of compliance $C$ and thickness $B$ is held at fixed displacement $u = CF$.
1. The stored energy is $U = \frac{u^2}{2C}$.
2. As the crack grows, $dU = -\frac{u^2}{2C^2}dC$.
3. Replace $u = CF$: $dU = -\frac{F^2}{2}dC$.
4. The new area is $B\,da$, and $G = -\frac{1}{B}\frac{dU}{da}$.
goal: $G = \frac{F^2}{2B}\frac{dC}{da}$

=== order
### Measuring $K_{Ic}$
- Machine a notched specimen
- Grow a sharp fatigue pre-crack
- Load it while recording force and opening
- Find the load at which the crack starts to grow
- Measure the crack length on the broken faces
- Calculate a trial toughness
- Check the thickness rule

=== oddone
ultrasonic; X-ray; dye penetrant; tensile test :: tensile test :: It destroys the sample; the others are non-destructive.
fibre pull-out; transformation; crack bridging; sharp notch :: sharp notch :: It helps fracture; the others toughen.

=== classify
### Plane stress or plane strain? :: plane stress; plane strain
thin sheet :: plane stress
thick plate centre :: plane strain
larger plastic zone :: plane stress
lowest measured toughness :: plane strain
45° shear lips :: plane stress
flat fracture surface :: plane strain

=== cause
A specimen is too thin :: The measured toughness is higher than $K_{Ic}$
The yield stress is raised at the same $K$ :: The plastic zone becomes smaller
Fibres bridge the crack behind its tip :: The R-curve rises
Inspection can find smaller cracks :: The interval between inspections can be longer

=== mistakes
$K$ and $K_{Ic}$ are the same thing. :: $K$ is set by the load and crack; $K_{Ic}$ is the material's limit.
The stress at a crack tip in steel is infinite. :: Yielding limits it.
$K_I$ and $K_{II}$ can simply be added. :: Only same-mode values add; combine modes through $G$.

=== spec
### Fracture mechanics
- Use the crack-tip field and modes of loading.
- Estimate plastic zones in plane stress and plane strain.
- Check validity of $K_{Ic}$ tests.
- Relate $G$, $K$ and compliance.
- Explain $J$, CTOD and R-curves.
- Apply damage-tolerant design and NDT.

=== teach
Explain to a friend why a thick steel plate can be less tough than a thin one, and how engineers check that a toughness test is valid.

=== walk
### Is this test valid?
q: An aluminium specimen 20 mm thick with $\sigma_y = 350$ MPa gives a trial toughness of 32 MPa m^½. Can it be reported as $K_{Ic}$?
1. State the rule. :: $B \ge 2.5(K/\sigma_y)^2$.
2. Find the ratio. :: $32/350 = 0.0914$ m^½.
3. Find the thickness needed. :: $2.5\times0.0914^2 = 0.0209$ m $= 20.9$ mm.
4. Compare. :: $20 < 20.9$ mm.
ans: No: it is just too thin, so a thicker specimen is needed

=== explain
An airline may either inspect a wing part every 2000 flights with a method that finds 5 mm cracks, or every 5000 flights with one that finds 1 mm cracks. Explain how fracture mechanics is used to compare these plans. [4]
ms: Find the critical crack length from $K_{Ic}$ and the largest stress ✓ | Use the Paris law to find the flights for a crack to grow from the detectable size to the critical size ✓ | Growth is slow while the crack is short, so starting from 1 mm gives a much longer time ✓ | Each interval should allow at least two chances to find the crack before it is critical ✓

%%%% 24
=== meta
title: Viscoelasticity
short: Viscoelasticity
oneline: Polymers respond partly like springs and partly like thick liquids, so their stiffness depends on time and temperature.
sources: a typical third-year materials course, checked against the MIT 3.11 module on linear viscoelasticity
reading: Roylance, *Engineering Viscoelasticity* (MIT 3.11); Bower §3.6
needs: 13

=== source
## 24.1 Creep and stress relaxation
Hold a polymer at constant stress and its strain grows: **creep**, described by the **creep compliance** $J(t) = \varepsilon(t)/\sigma_0$. Hold it at constant strain and the stress falls: **stress relaxation**, described by the **relaxation modulus** $E(t) = \sigma(t)/\varepsilon_0$. In general $J(t)$ is not exactly $1/E(t)$.

## 24.2 Spring and dashpot models
A **spring** has $\sigma = E\varepsilon$; a **dashpot** has $\sigma = \eta\dot\varepsilon$. In series they make the **Maxwell** model, whose stress relaxes as $\sigma = \sigma_0e^{-t/\tau}$ with **relaxation time** $\tau = \eta/E$. In parallel they make the **Kelvin–Voigt** model, which creeps as $\varepsilon = \frac{\sigma_0}{E}(1 - e^{-t/\tau})$. Maxwell gives poor creep, Kelvin–Voigt cannot relax. The **standard linear solid**, a spring in parallel with a Maxwell arm, does both: $E(t) = E_r + (E_g - E_r)e^{-t/\tau}$.

> [!example] Relaxing gasket
> $\tau = 200$ h (Maxwell) and starting stress 5.0 MPa. After 100 h: $\sigma = 5.0e^{-0.5} = 3.0$ MPa.

## 24.3 Many relaxation times
A real polymer has a wide spread of relaxation times, so the **generalised Maxwell** (Wiechert) model uses many arms: $E(t) = E_r + \sum E_ie^{-t/\tau_i}$.

## 24.4 Dynamic loading
Under a sinusoidal strain the stress leads by a phase angle $\delta$. The **storage modulus** $E'$ measures energy stored and the **loss modulus** $E''$ energy lost, with $\tan\delta = E''/E'$. For a Maxwell element $E' = \frac{E\omega^2\tau^2}{1+\omega^2\tau^2}$ and $E'' = \frac{E\omega\tau}{1+\omega^2\tau^2}$. The loss is greatest when $\omega\tau = 1$. Energy lost per cycle per volume is $\pi\varepsilon_0^2E''$. **DMA** (dynamic mechanical analysis) finds $T_g$ from the peak in $\tan\delta$.

## 24.5 Time–temperature superposition
Heating a polymer has the same effect as waiting longer. Curves measured at different temperatures can be slid along the log-time axis by a **shift factor** $a_T$ to make one **master curve**. Near and above $T_g$ the **WLF** equation gives $\log_{10}a_T = \frac{-17.4(T - T_g)}{51.6 + (T - T_g)}$, using average constants. Below $T_g$ an Arrhenius form is often used.

## 24.6 Boltzmann superposition
In **linear** viscoelasticity the effects of separate loads add: $\varepsilon(t) = \int_{-\infty}^tJ(t-t')\frac{d\sigma}{dt'}dt'$. This holds only for small strains, usually below about 1%.

## 24.7 Design
Use the modulus for the *lifetime* and temperature of the part, not the short-term value. A clip that fits today may be loose next year. Damping can be good: high $\tan\delta$ rubbers absorb vibration, while a low $\tan\delta$ tyre wastes less fuel.

=== simple
> [!oneline] In one sentence
> A polymer is a spring in treacle: quick pulls meet the spring, slow pulls meet the treacle.

Silly putty bounces if you throw it but spreads into a puddle overnight. Same stuff, different speed. All plastics do this a little, which is why shelves sag and elastic waistbands give up.

## Slow changes (24.1–24.3)
- Constant stress: [[24 Definitions#Creep compliance|creep]]. Constant strain: [[24 Definitions#Stress relaxation|relaxation]].
- [[24 Definitions#Maxwell model|Maxwell]] (series) relaxes; [[24 Definitions#Kelvin–Voigt model|Kelvin–Voigt]] (parallel) creeps.
- $\tau = \eta/E$.

## Vibrations (24.4)
- $\tan\delta = E''/E'$: how lossy it is.
- Peak in $\tan\delta$ marks $T_g$.

## Time and temperature (24.5–24.7)
- Hot and fast looks like cool and slow.
- [[24 Definitions#WLF equation|WLF]] shift near $T_g$.

## Common mistakes
- Using a short-term modulus for a long-life part.
- Taking $J(t) = 1/E(t)$ exactly.

## Links to related chapters
- [[13 Simple Notes|13 · Polymers]]: chains and $T_g$.
- [[20 Simple Notes|20 · Creep]]: the metal version.

=== defs
Viscoelastic :: Showing both elastic and viscous behaviour, so that response depends on time.
Stress relaxation :: The fall of stress with time in a material held at constant strain.
Creep compliance :: The time-dependent strain divided by the constant stress applied.
Relaxation time :: The time $\tau = \eta/E$ for the stress in a Maxwell element to fall to $1/e$ of its starting value.
Maxwell model :: A spring and dashpot in series.
Kelvin–Voigt model :: A spring and dashpot in parallel.
Standard linear solid :: A spring in parallel with a Maxwell element.
Storage modulus :: The part of the dynamic modulus in phase with strain, showing energy stored.
Loss modulus :: The part of the dynamic modulus out of phase with strain, showing energy lost.
Shift factor :: The factor by which time is scaled when temperature changes.
WLF equation :: An equation for the shift factor of an amorphous polymer above its glass transition.

=== eqns
### Maxwell stress relaxation
$$ \sigma(t) = \sigma_0e^{-t/\tau},\quad \tau = \frac\eta E $$
where $\sigma_0$ = starting stress, $\tau$ = relaxation time, $\eta$ = viscosity of the dashpot, $E$ = modulus of the spring.
Use it for a simple estimate of relaxation.

### Kelvin–Voigt creep
$$ \varepsilon(t) = \frac{\sigma_0}{E}\left(1 - e^{-t/\tau}\right) $$
where $\varepsilon$ = strain, $\sigma_0$ = constant stress, $\tau$ = retardation time.
Use it for recoverable (delayed elastic) creep.

### Standard linear solid
$$ E(t) = E_r + (E_g - E_r)e^{-t/\tau} $$
where $E_r$ = relaxed (long-time) modulus, $E_g$ = glassy (short-time) modulus.
Use it when the stress relaxes to a value above zero.

### Loss tangent
$$ \tan\delta = \frac{E''}{E'} $$
where $\delta$ = phase angle, $E''$ = loss modulus, $E'$ = storage modulus.
Use it to measure damping.

### WLF equation
$$ \log_{10}a_T = \frac{-17.4(T - T_g)}{51.6 + (T - T_g)} $$
where $a_T$ = shift factor, $T$ = temperature, $T_g$ = glass transition temperature.
Use it from $T_g$ to about $T_g + 100$ °C.

=== cards
Maxwell model: series or parallel? :: Series.
Kelvin–Voigt model: series or parallel? :: Parallel.
Relaxation time formula? :: $\tau = \eta/E$.
What fraction of stress is left after one relaxation time? :: $1/e = 37\%$.
When is Maxwell loss greatest? :: When $\omega\tau = 1$.
What does a high $\tan\delta$ mean? :: Strong damping.
What does DMA measure? :: Storage modulus, loss modulus and $\tan\delta$.
WLF constants at $T_g$? :: 17.4 and 51.6.

=== why
Why does a plastic behave more stiffly when it is hit quickly? :: The chains have no time to uncoil and slide in a fast test, so only bond stretching and small movements occur. Given more time, chain segments rearrange and the strain is larger. :: time; uncoil | slide | rearrange; chain
Why does heating a polymer have the same effect as waiting longer? :: Both let more chain movements take place. Raising the temperature speeds up the movements, which shortens every relaxation time by about the same factor. :: relaxation time; faster | speeds; factor
Why can't a Kelvin–Voigt model show stress relaxation? :: The spring and dashpot share the same strain. If the strain is constant the dashpot carries no stress and the spring's stress is constant. :: same strain; dashpot; constant

=== mcq
A Maxwell element has $E = 1$ GPa and $\eta = 10^{11}$ Pa s. Its relaxation time is
* 100 s
- 10 s
- $10^{20}$ s
- 0.01 s
? $10^{11}/10^9$.

Which model can show both creep to a limit and partial relaxation?
* the standard linear solid
- a spring
- a dashpot
- a Maxwell element
? It has a long-time modulus $E_r$.

The peak in $\tan\delta$ in a DMA scan is often used to find
* the glass transition
- the molar mass
- the density
- the crystallinity
? Chain segments move in step with the test.

A long test at low temperature is equivalent to
* a short test at a higher temperature
- a short test at a lower temperature
- no test at all
- a test at $T = 0$
? Time–temperature superposition.

=== tf
A Maxwell element held at constant strain relaxes to zero stress. :: T :: The dashpot keeps flowing.
Linear viscoelasticity means strain is proportional to time. :: F :: It means strain is proportional to stress at any given time.
The WLF equation works well far below $T_g$. :: F :: It applies from $T_g$ to about 100 °C above.
Energy lost per cycle is proportional to the loss modulus. :: T :: It is $\pi\varepsilon_0^2E''$ per unit volume.

=== short
The stress in a stretched band falls from 2.0 MPa to 1.2 MPa in 50 h. Assuming Maxwell behaviour, find the relaxation time. [2]
ms: $\tau = \frac{50}{\ln(2.0/1.2)}$ ✓ | $\tau = 98$ h ✓
kw: ln; 98 | 97.9

Use the WLF equation to find how many times faster relaxation is at $T_g + 20$ °C than at $T_g$. [3]
ms: $\log a_T = \frac{-17.4\times20}{71.6} = -4.86$ ✓ | $a_T = 1.4\times10^{-5}$ ✓ | about 72 000 times faster ✓
kw: −4.86 | 4.86; 1.4 × 10⁻⁵; 72 000 | 7.2 × 10⁴

=== derivs
### Stress relaxation of a Maxwell element
start: Spring and dashpot in series: strains add.
1. Differentiate: $\dot\varepsilon = \frac{\dot\sigma}{E} + \frac\sigma\eta$.
2. At constant strain $\dot\varepsilon = 0$, so $\frac{\dot\sigma}{E} = -\frac\sigma\eta$.
3. Separate: $\frac{d\sigma}{\sigma} = -\frac{E}{\eta}dt$.
4. Integrate from $\sigma_0$ at $t = 0$.
goal: $\sigma = \sigma_0e^{-t/\tau}$ with $\tau = \eta/E$

### Creep of a Kelvin–Voigt element
start: Spring and dashpot in parallel: stresses add.
1. $\sigma_0 = E\varepsilon + \eta\dot\varepsilon$.
2. Rearrange: $\dot\varepsilon = \frac{\sigma_0 - E\varepsilon}{\eta}$.
3. Separate and integrate from $\varepsilon = 0$: $-\frac1E\ln\left(1 - \frac{E\varepsilon}{\sigma_0}\right) = \frac t\eta$.
4. Rearrange for $\varepsilon$.
goal: $\varepsilon = \frac{\sigma_0}{E}(1 - e^{-t/\tau})$

=== order
### Making a master curve
- Measure relaxation at several temperatures
- Plot modulus against log time
- Choose a reference temperature
- Slide the other curves along the time axis until they overlap
- Record each shift factor
- Check the shifts against WLF

=== oddone
Maxwell; Kelvin–Voigt; standard linear solid; Weibull :: Weibull :: It is a strength distribution; the others are viscoelastic models.
$E'$; $E''$; $\tan\delta$; $K_{Ic}$ :: $K_{Ic}$ :: It is a fracture toughness; the others come from dynamic tests.

=== classify
### Want high or low damping (tan δ)? :: high; low
engine mounting :: high
fuel-saving tyre tread :: low
shoe-sole shock absorber :: high
catapult rubber :: low
earthquake bearing :: high
clock spring :: low

=== cause
The load is applied very quickly :: The polymer looks stiffer
The temperature rises towards $T_g$ :: Relaxation times fall sharply
A bolt clamps a plastic flange for a year :: The clamping force falls
The dashpot viscosity doubles :: The relaxation time doubles

=== mistakes
A Kelvin–Voigt element extends at once when loaded. :: The dashpot prevents any instant strain.
The datasheet modulus of a plastic can be used for a 10-year design. :: Use the creep modulus for that time and temperature.
Glass-like behaviour only appears at low temperature. :: It also appears at high loading rates.

=== spec
### Viscoelasticity
- Define creep compliance and relaxation modulus.
- Derive Maxwell and Kelvin–Voigt behaviour.
- Use the standard linear solid.
- Explain storage and loss moduli and $\tan\delta$.
- Apply time–temperature superposition and WLF.
- Use Boltzmann superposition; design with long-term data.

=== teach
Explain to a friend why silly putty bounces but also flows, using a spring and a dashpot.

=== walk
### Standard linear solid
q: A polymer has $E_g = 3.0$ GPa, $E_r = 0.5$ GPa and $\tau = 40$ min. A strain of 0.5% is held. Find the stress at once and after 1 hour.
1. Find the starting stress. :: $\sigma(0) = 3.0\times10^9\times0.005 = 15$ MPa.
2. Find the modulus after 60 min. :: $E = 0.5 + 2.5e^{-60/40} = 0.5 + 0.558 = 1.058$ GPa.
3. Find the stress. :: $1.058\times10^9\times0.005 = 5.3$ MPa.
ans: 15 MPa, then 5.3 MPa

=== explain
A designer chooses a plastic snap-fit clip from its short-term modulus. In a hot car the clip becomes loose after a few months. Explain why and suggest a better way to design it. [4]
ms: The clip is held at constant strain, so its stress relaxes with time ✓ | High temperature shortens relaxation times, so it happens faster ✓ | The clamping force falls because the relaxation modulus falls ✓ | Design with the long-term modulus at the highest service temperature, or choose a polymer with a higher $T_g$ or glass fibres ✓

%%%% 25
=== meta
title: Composite theory
short: Composite theory
oneline: Simple models of load sharing between fibre and matrix predict a composite's stiffness, strength and how to make it tough.
sources: a typical third-year materials course, checked against the MIT 3.11 modules on composites and laminates
reading: Roylance, *Introduction to Composites* and *Laminated Composite Plates* (MIT 3.11)
needs: 5, 19

=== source
## 25.1 Stiffness bounds
Along the fibres, fibre and matrix have **equal strain** (the **Voigt** model): $E_1 = V_fE_f + (1-V_f)E_m$. Across the fibres they carry roughly **equal stress** (the **Reuss** model): $\frac1{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m}$. These are upper and lower bounds. Real transverse stiffness is a little above Reuss; the empirical **Halpin–Tsai** equations fit it better.

> [!example] Glass–epoxy with 60% fibre
> $E_f = 72$, $E_m = 3.5$ GPa. $E_1 = 0.6\times72 + 0.4\times3.5 = 44.6$ GPa. $\frac1{E_2} = \frac{0.6}{72} + \frac{0.4}{3.5}$, so $E_2 = 8.2$ GPa.

## 25.2 Load sharing
The fibres carry a fraction $\frac{V_fE_f}{E_1}$ of an axial load. In the example that is 97%.

## 25.3 Axial strength
If the fibres fail first, $\sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m'$, where $\sigma_m'$ is the matrix stress at the fibre failure strain. With too few fibres the matrix alone is stronger, so there is a **minimum** and a **critical** volume fraction below which fibres do not help.

## 25.4 Short fibres
Load enters a fibre through shear at its surface. The **critical length** is $l_c = \frac{\sigma_fd}{2\tau}$, with $\tau$ the interface (or matrix) shear strength. Fibres shorter than $l_c$ pull out before they break. For aligned fibres longer than $l_c$ the average fibre stress at failure is $\sigma_f\left(1 - \frac{l_c}{2l}\right)$. Random fibres in a plane give roughly 3/8 of the aligned efficiency.

## 25.5 Off-axis loading and laminates
Stiffness and strength fall quickly with angle. A single ply has three failure modes: fibre fracture, shear along the fibres, and transverse cracking. The **maximum stress** criterion takes whichever gives the lowest stress: $\frac{\sigma_{1u}}{\cos^2\theta}$, $\frac{\tau_{12u}}{\sin\theta\cos\theta}$ or $\frac{\sigma_{2u}}{\sin^2\theta}$. Real parts stack plies at several angles, e.g. [0/±45/90]ₛ. A **symmetric** stack avoids warping on cooling.

## 25.6 Toughness
Both glass and epoxy are brittle, but the composite is tough because cracks are deflected along interfaces and fibres **pull out**. The pull-out energy is greatest when fibres are about $l_c$ long. So the interface should be strong enough to pass load but weak enough to deflect cracks.

## 25.7 Failure in service
Watch for **delamination** between plies, often from impact that leaves no visible mark, fibre **microbuckling** in compression (compressive strength is usually lower than tensile), and water uptake that lowers the matrix $T_g$.

=== simple
> [!oneline] In one sentence
> Fibres carry the load, the matrix passes it round and protects them, and the join between the two decides whether it is tough.

Bundle dry spaghetti and it is stiff lengthways but falls apart sideways. Set it in jelly and the jelly shares the load between strands and stops one break from ruining the lot. A carbon-fibre wing is the same idea with better ingredients.

## Stiffness (25.1–25.2)
- Along: $E_1 = V_fE_f + V_mE_m$ ([[25 Definitions#Voigt model|equal strain]]).
- Across: $1/E_2 = V_f/E_f + V_m/E_m$ ([[25 Definitions#Reuss model|equal stress]]).

## Strength (25.3–25.5)
- [[25 Definitions#Critical fibre length|Critical length]] $l_c = \sigma_fd/(2\tau)$.
- Stack [[25 Definitions#Laminate|plies]] at different angles; keep it symmetric.

## Toughness and trouble (25.6–25.7)
- Fibre [[25 Definitions#Pull-out|pull-out]] absorbs energy.
- [[25 Definitions#Delamination|Delamination]] can hide under a clean surface.

## Common mistakes
- Using weight fraction in place of volume fraction.
- Making the interface as strong as possible: that makes it brittle.

## Links to related chapters
- [[01 Simple Notes|1 · Density and springs]]: parallel and series.
- [[23 Simple Notes|23 · Fracture mechanics]]: bridging and R-curves.

=== defs
Voigt model :: The assumption of equal strain in fibre and matrix, which gives an upper bound on stiffness.
Reuss model :: The assumption of equal stress in fibre and matrix, which gives a lower bound on stiffness.
Volume fraction :: The volume of one component divided by the total volume.
Critical fibre length :: The shortest fibre that can be loaded to its breaking stress by shear at its surface.
Laminate :: A stack of bonded plies with chosen fibre directions.
Symmetric laminate :: A laminate whose stacking sequence is a mirror image about its mid-plane.
Pull-out :: The sliding of broken fibres from the matrix, which absorbs energy.
Delamination :: Separation of the plies of a laminate.
Prepreg :: Fibres already soaked in partly cured resin, ready to lay up.

=== eqns
### Axial modulus (Voigt)
$$ E_1 = V_fE_f + (1-V_f)E_m $$
where $E_1$ = modulus along the fibres, $V_f$ = fibre volume fraction, $E_f$ = fibre modulus, $E_m$ = matrix modulus.
Use it for aligned continuous fibres loaded along their length.

### Transverse modulus (Reuss)
$$ \frac{1}{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m} $$
where $E_2$ = modulus across the fibres.
Use it as a lower bound.

### Axial strength
$$ \sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m' $$
where $\sigma_1$ = strength along the fibres, $\sigma_f$ = fibre strength, $\sigma_m'$ = matrix stress when the fibres fail.
Use it above the critical volume fraction.

### Critical fibre length
$$ l_c = \frac{\sigma_fd}{2\tau} $$
where $l_c$ = critical fibre length, $d$ = fibre diameter, $\tau$ = interface shear strength.
Use it to decide whether short fibres will be fully loaded.

### Load carried by fibres
$$ \frac{F_f}{F} = \frac{V_fE_f}{E_1} $$
where $F_f$ = load in the fibres, $F$ = total load.
Use it for equal-strain loading.

=== cards
Which model is the upper bound on stiffness? :: Voigt (equal strain).
Which model is the lower bound? :: Reuss (equal stress).
Critical fibre length formula? :: $l_c = \sigma_fd/(2\tau)$.
When is pull-out energy greatest? :: When fibre length is about $l_c$.
Why make laminates symmetric? :: To avoid warping when they cool.
Why is compression a problem for CFRP? :: Fibres microbuckle.
What is a prepreg? :: Fibres pre-soaked in partly cured resin.

=== why
Why is a composite of two brittle materials tough? :: Cracks are deflected along the weak interfaces instead of running straight through. Fibres then bridge the crack and pull out, which absorbs a lot of energy by friction. :: deflect; interface; pull
Why should the interface not be too strong? :: With a very strong interface cracks run straight through fibre and matrix. There is no debonding or pull-out, so little energy is absorbed. :: straight; pull-out | debond; energy
Why are laminates made with plies in several directions? :: One ply is stiff and strong only along its fibres. Plies at different angles carry loads in different directions. :: along; angles | directions

=== mcq
Along the fibres, fibre and matrix have the same
* strain
- stress
- modulus
- strength
? They are bonded and stretch together.

A fibre of length $l_c/2$ will
* pull out before it breaks
- break in the middle
- carry its full strength
- melt
? It is too short to be fully loaded.

Doubling the interface shear strength
* halves the critical length
- doubles the critical length
- does not change it
- doubles the modulus
? $l_c \propto 1/\tau$.

Which stack is symmetric?
* [0/90/90/0]
- [0/90/0/90]
- [0/45/90]
- [0/0/90/90]
? It is a mirror image about its centre.

=== tf
The matrix carries most of the axial load in a good composite. :: F :: The fibres carry most of it.
Transverse strength is usually lower than axial strength. :: T :: It depends on the matrix and interface.
Impact damage in CFRP is always visible on the surface. :: F :: Hidden delamination is common.
The transverse modulus rises slowly with fibre content until the fraction is high. :: T :: The matrix dominates.

=== short
A composite has 55% carbon fibre ($E = 230$ GPa) in epoxy ($E = 3.0$ GPa). Find $E_1$ and $E_2$ by the Voigt and Reuss models. [3]
ms: $E_1 = 0.55\times230 + 0.45\times3.0 = 128$ GPa ✓ | $\frac1{E_2} = \frac{0.55}{230} + \frac{0.45}{3.0}$ ✓ | $E_2 = 6.6$ GPa ✓
kw: 128; 6.56 | 6.6

Glass fibres have strength 2.0 GPa, diameter 10 μm and interface shear strength 25 MPa. Find the critical length and state whether 1.0 mm fibres can be fully loaded. [3]
ms: $l_c = \frac{2.0\times10^9\times10\times10^{-6}}{2\times25\times10^6}$ ✓ | $l_c = 0.40$ mm ✓ | Yes, because 1.0 mm is longer than $l_c$ ✓
kw: 0.40 | 0.4; longer | yes

=== derivs
### Axial modulus
start: Fibres and matrix have the same strain $\varepsilon$.
1. Loads add: $\sigma_1A = \sigma_fA_f + \sigma_mA_m$.
2. Divide by $A$: $\sigma_1 = V_f\sigma_f + (1-V_f)\sigma_m$.
3. Use $\sigma = E\varepsilon$ for each part.
4. Cancel the common strain.
goal: $E_1 = V_fE_f + (1-V_f)E_m$

### Transverse modulus
start: Fibres and matrix carry the same stress $\sigma$.
1. Extensions add: $\varepsilon_2 = V_f\varepsilon_f + (1-V_f)\varepsilon_m$.
2. Use $\varepsilon = \sigma/E$ for each part.
3. Cancel the common stress.
goal: $\frac1{E_2} = \frac{V_f}{E_f} + \frac{1-V_f}{E_m}$

### Critical fibre length
start: A fibre of diameter $d$ is loaded by shear stress $\tau$ on its surface.
1. Over a length $l/2$ from one end, the shear force is $\tau\pi d\frac l2$.
2. This balances the tension at the middle: $\sigma\frac{\pi d^2}{4}$.
3. Set $\sigma = \sigma_f$ when $l = l_c$.
4. Rearrange for $l_c$.
goal: $l_c = \frac{\sigma_fd}{2\tau}$

=== order
### Making a carbon-fibre part from prepreg
- Cut the prepreg plies
- Lay them up at the chosen angles
- Seal in a vacuum bag
- Cure in an autoclave with heat and pressure
- Cool slowly
- Trim and inspect with ultrasound

=== oddone
delamination; pull-out; microbuckling; recrystallisation :: recrystallisation :: It happens in deformed metals; the others are composite failure processes.
Voigt; Reuss; Halpin–Tsai; Bragg :: Bragg :: It is about diffraction; the others predict composite stiffness.

=== classify
### Controlled by fibre or matrix? :: fibre; matrix
axial tensile strength :: fibre
transverse strength :: matrix
axial modulus :: fibre
shear strength along the fibres :: matrix
maximum service temperature of CFRP :: matrix
interlaminar strength :: matrix

=== cause
The load is applied across the fibres :: The matrix controls the strength
A laminate is not symmetric :: It warps as it cools after curing
Fibres are shorter than the critical length :: They pull out instead of breaking
A tool is dropped on a CFRP panel :: It may delaminate inside with no visible mark

=== mistakes
Fibre fraction in the rule of mixtures is by weight. :: It is by volume.
A stronger interface always gives a tougher composite. :: Too strong an interface prevents pull-out.
CFRP is stronger in compression than in tension. :: It is usually weaker, because fibres microbuckle.

=== spec
### Composite theory
- Derive and use the Voigt and Reuss models.
- Calculate load sharing and axial strength.
- Derive and use the critical fibre length.
- Describe off-axis failure and laminate design.
- Explain sources of toughness and the role of the interface.
- Describe damage in service and how it is found.

=== teach
Explain to a friend why a carbon-fibre tube is stiff along its length but can be crushed sideways, and how the maker fixes that.

=== walk
### How much load do the fibres take?
q: A glass–polyester rod has $V_f = 0.30$, $E_f = 72$ GPa and $E_m = 3.0$ GPa. It carries 10 kN along the fibres and has area 100 mm². Find the fibre stress.
1. Find the composite modulus. :: $E_1 = 0.30\times72 + 0.70\times3.0 = 23.7$ GPa.
2. Find the composite stress. :: $\sigma_1 = 10\,000/100 = 100$ MPa.
3. Find the common strain. :: $\varepsilon = 100/23\,700 = 0.00422$.
4. Find the fibre stress. :: $\sigma_f = 72\,000\times0.00422 = 304$ MPa.
ans: About 300 MPa

=== explain
An aircraft maintenance team finds no mark on a CFRP wing skin after a tool was dropped on it, but still orders an ultrasonic scan. Explain why. [3]
ms: Impact can cause delamination between plies below the surface ✓ | The surface may look undamaged because carbon fibre does not dent like metal ✓ | Delamination greatly reduces compressive strength because thin separated plies buckle easily ✓

%%%% 26
=== meta
title: Electronic, magnetic and functional materials
short: Functional materials
oneline: Band structure, magnetic domains and polar crystals let materials conduct, switch, store, sense and convert energy.
sources: a typical third-year materials course, checked against Averill and Eldredge (sections 12.6 and 12.7)
reading: Averill & Eldredge §12.6 (metals and semiconductors) and §12.7 (superconductors)
needs: 4, 9

=== source
## 26.1 Conduction in metals
Conductivity is $\sigma = ne\mu$, with $n$ the number of electrons per volume and $\mu$ the **mobility**. Electrons scatter from vibrations and defects. **Matthiessen's rule** adds these: $\rho = \rho_{thermal} + \rho_{defects}$. So the resistivity of a metal rises with temperature, alloying and cold work. (EngRev covers simple resistance and circuits.)

## 26.2 Semiconductors
In a solid, allowed energies form **bands**. In a semiconductor a small **band gap** $E_g$ separates the filled valence band from the empty conduction band: 1.12 eV in Si and 1.42 eV in GaAs. In a pure (**intrinsic**) crystal $n_i = \sqrt{N_cN_v}\exp\left(-\frac{E_g}{2kT}\right)$. **Doping** with P (n-type) or B (p-type) controls the carriers, with $np = n_i^2$. Unlike metals, intrinsic semiconductors conduct better when hot.

> [!example] Colour of an LED
> $E_g = 2.26$ eV: $\lambda = \frac{hc}{E_g} = \frac{1240}{2.26} = 549$ nm, which is green.

## 26.3 Dielectrics and polar crystals
A **dielectric** raises capacitance: $C = \frac{\varepsilon_0\varepsilon_rA}{d}$. **Piezoelectric** crystals produce a voltage when squeezed, and change shape in a field; they must lack a centre of symmetry (quartz, PZT). **Ferroelectric** crystals (BaTiO₃) have a permanent polarisation that a field can switch, giving a **hysteresis loop**, and lose it above the **Curie temperature**, about 120 °C for BaTiO₃.

## 26.4 Magnetism
**Diamagnetic** materials weakly repel a field, **paramagnetic** ones weakly attract. In **ferromagnets** (Fe, Co, Ni) neighbouring moments line up. They divide into **domains** to reduce stray-field energy, and magnetising moves the **domain walls**. **Soft** magnets have low coercivity and narrow loops for transformers; **hard** magnets (Nd₂Fe₁₄B) have wide loops for motors. The area of the loop is the energy lost per cycle. In **ferrimagnets** (ferrites) opposite moments are unequal.

## 26.5 Superconductors
Below a critical temperature $T_c$ resistance is zero and magnetic flux is expelled (the **Meissner effect**). They also have limits of field and current. Type II superconductors let flux in as vortices, which must be **pinned** by defects to carry high currents: a rare case where defects are essential. Nb–Ti ($T_c \approx 9$ K) is used in MRI magnets; YBa₂Cu₃O₇ ($T_c \approx 92$ K) works in liquid nitrogen.

## 26.6 Optical properties
A material absorbs photons with energy above its band gap. Diamond (5.5 eV) is transparent; silicon is opaque to visible light but clear in the infrared. Metals reflect because their free electrons respond to the light. **Direct-gap** semiconductors such as GaAs emit light well; silicon, with an indirect gap, does not.

## 26.7 Smart materials
**Shape-memory alloys** such as NiTi change between austenite and martensite: bent when cold, they recover their shape on heating, or stretch by up to about 8% **superelastically**. **Thermoelectrics** turn heat into electricity, with figure of merit $ZT = \frac{S^2\sigma T}{\kappa}$. Lithium-ion battery electrodes store lithium between their atomic layers.

=== simple
> [!oneline] In one sentence
> Whether electrons can move, moments can line up or crystals can polarise decides what a material can do.

Your phone holds a silicon chip, a lithium battery, tiny strong magnets, a ceramic that buzzes and a screen of light-emitting films. None of these was chosen for strength. They were chosen for what their electrons do.

## Conducting (26.1–26.2)
- $\sigma = ne\mu$. Hot metal: worse. Hot semiconductor: better.
- [[26 Definitions#Doping|Doping]] sets the number of carriers.

## Polar and magnetic (26.3–26.4)
- [[26 Definitions#Piezoelectric|Piezoelectric]]: squeeze ↔ voltage.
- [[26 Definitions#Domain|Domains]] line up when a magnet is magnetised.
- Soft magnets: thin loop. Hard: fat loop.

## Zero resistance, light and memory (26.5–26.7)
- [[26 Definitions#Superconductor|Superconductors]] need pinned vortices.
- $\lambda\text{ (nm)} = 1240/E_g\text{ (eV)}$.
- NiTi remembers its shape.

## Common mistakes
- Forgetting the 2 in $E_g/2kT$.
- Saying soft magnets are mechanically soft.

## Links to related chapters
- [[04 Simple Notes|4 · Bonding]]: where the electrons come from.
- [[16 Simple Notes|16 · Transformations]]: martensite in shape-memory alloys.

=== defs
Mobility :: The drift speed of charge carriers per unit electric field.
Band gap :: The energy range between valence and conduction bands in which there are no allowed states.
Doping :: Adding small amounts of impurity to a semiconductor to control its carriers.
Piezoelectric :: Producing a voltage when stressed, and a strain when a voltage is applied.
Ferroelectric :: Having a permanent electric polarisation that can be reversed by a field.
Domain :: A region of a crystal in which all the magnetic (or electric) moments point the same way.
Coercivity :: The reverse field needed to bring the magnetisation to zero.
Curie temperature :: The temperature above which ferromagnetic or ferroelectric order disappears.
Superconductor :: A material with zero electrical resistance and flux expulsion below a critical temperature.
Shape-memory alloy :: An alloy that recovers its original shape on heating because of a reversible martensitic transformation.

=== eqns
### Electrical conductivity
$$ \sigma = ne\mu $$
where $\sigma$ = conductivity, $n$ = carriers per unit volume, $e$ = elementary charge, $\mu$ = mobility.
Use it for one type of carrier; add the terms for electrons and holes.

### Intrinsic carrier concentration
$$ n_i = \sqrt{N_cN_v}\exp\left(-\frac{E_g}{2kT}\right) $$
where $n_i$ = intrinsic carrier concentration, $E_g$ = band gap, $N_c$ = effective density of states in the conduction band.
Use it for a pure semiconductor.

### Law of mass action
$$ np = n_i^2 $$
where $n$ = electron concentration, $p$ = hole concentration.
Use it at equilibrium, doped or not.

### Photon wavelength from the band gap
$$ \lambda = \frac{hc}{E_g} $$
where $\lambda$ = wavelength of light, $h$ = Planck constant, $c$ = speed of light.
Use it as $\lambda$ (nm) $= 1240/E_g$ (eV).

### Thermoelectric figure of merit
$$ ZT = \frac{S^2\sigma T}{\kappa} $$
where $S$ = Seebeck coefficient, $\kappa$ = thermal conductivity, $T$ = absolute temperature.
Use it to compare thermoelectric materials.

=== cards
Band gap of silicon? :: 1.12 eV.
How does metal resistivity change with temperature? :: It rises.
How does intrinsic silicon's resistivity change with temperature? :: It falls.
Which symmetry must a piezoelectric crystal lack? :: A centre of symmetry.
What is the area of a magnetic hysteresis loop? :: Energy lost per unit volume per cycle.
Which ferromagnetic elements are magnetic at room temperature? :: Iron, cobalt, nickel.
What is the Meissner effect? :: Expulsion of magnetic flux by a superconductor.
Name a shape-memory alloy. :: NiTi (Nitinol).

=== why
Why does heating raise the conductivity of silicon but lower that of copper? :: In silicon heating excites many more electrons across the band gap, which outweighs extra scattering. In copper the number of electrons is fixed, so more vibration only means more scattering. :: band gap | carriers; scattering; fixed
Why do ferromagnets divide into domains? :: A single domain would have a strong external field, which costs energy. Domains pointing different ways cancel this field, and they form until the cost of their walls balances the saving. :: field; energy; wall
Why do useful type II superconductors need defects? :: Magnetic flux enters as vortices, and a current pushes them sideways. Moving vortices waste energy, so defects are needed to pin them. :: vortices | flux; mov; pin

=== mcq
A transformer core should have
* low coercivity
- high coercivity
- a wide hysteresis loop
- a low permeability
? This keeps the energy lost per cycle small.

Adding phosphorus to silicon makes it
* n-type
- p-type
- an insulator
- magnetic
? Phosphorus has five valence electrons.

A material with $E_g = 3.4$ eV appears
* transparent to visible light
- black
- metallic
- red
? Visible photons have at most about 3.1 eV.

Above its Curie temperature iron is
* paramagnetic
- ferromagnetic
- superconducting
- diamagnetic only
? Thermal motion destroys the ordering at 770 °C.

=== tf
Cold work raises the resistivity of copper. :: T :: Added defects scatter electrons.
A magnetically hard material must be mechanically hard. :: F :: The terms describe coercivity.
All ferroelectrics are piezoelectric. :: T :: They are polar, so they lack a centre of symmetry.
Silicon is a good material for LEDs. :: F :: Its indirect gap makes it a poor emitter.

=== short
Silicon is doped with $2.0\times10^{22}$ m⁻³ phosphorus. Find its conductivity if $\mu_e = 0.135$ m² V⁻¹ s⁻¹. [2]
ms: $\sigma = 2.0\times10^{22}\times1.60\times10^{-19}\times0.135$ ✓ | $\sigma = 430$ S m⁻¹ ✓
kw: 1.60 × 10⁻¹⁹ | neμ; 432 | 430

Explain the difference between soft and hard magnetic materials and give one use of each. [4]
ms: Soft: low coercivity, easily magnetised and demagnetised ✓ | used in transformer cores ✓ | Hard: high coercivity, keeps its magnetisation ✓ | used in motors or loudspeakers ✓
kw: low coercivity; transformer; high coercivity | keeps; motor | loudspeaker

=== derivs
### Conductivity from drift
start: $n$ electrons per unit volume drift at speed $v$ in a field $\mathcal E$.
1. In time $t$ the charge crossing area $A$ is $q = neAvt$.
2. The current density is $J = \frac{q}{At} = nev$.
3. By definition $v = \mu\mathcal E$.
4. Compare with $J = \sigma\mathcal E$.
goal: $\sigma = ne\mu$

### Band gap from conductivity data
start: For intrinsic material $\sigma \approx \sigma_0\exp\left(-\frac{E_g}{2kT}\right)$.
1. Take logarithms: $\ln\sigma = \ln\sigma_0 - \frac{E_g}{2k}\cdot\frac1T$.
2. Plot $\ln\sigma$ against $1/T$.
3. The gradient is $-\frac{E_g}{2k}$.
goal: $E_g = -2k\times\text{gradient}$

=== order
### Magnetising a soft iron bar
- Domains point in many directions
- A small field is applied
- Walls of favourable domains move
- Domains rotate towards the field
- The magnetisation saturates

=== oddone
Fe; Co; Ni; Cu :: Cu :: Copper is diamagnetic; the others are ferromagnetic.
quartz; PZT; BaTiO₃; copper :: copper :: It is not piezoelectric.

=== classify
### Which kind of material? :: semiconductor; ferroelectric; hard magnet; superconductor
GaAs :: semiconductor
BaTiO₃ :: ferroelectric
Nd₂Fe₁₄B :: hard magnet
Nb–Ti at 4 K :: superconductor
silicon :: semiconductor
PZT :: ferroelectric
SmCo₅ :: hard magnet
YBa₂Cu₃O₇ at 77 K :: superconductor

=== cause
A metal is alloyed :: Its electrical resistivity rises
BaTiO₃ is heated above about 120 °C :: Its ferroelectricity disappears
Cold NiTi is bent and then warmed :: It returns to its original shape
A photon has less energy than the band gap :: The semiconductor is transparent to it

=== mistakes
Holes are positive ions that move through silicon. :: They are missing electrons in the valence band; the ions stay fixed.
A superconductor is just a very good conductor. :: Its resistance is zero and it expels magnetic flux.
Doping silicon with boron gives extra electrons. :: Boron has three valence electrons and gives holes.

=== spec
### Functional materials
- Use $\sigma = ne\mu$ and Matthiessen's rule.
- Explain bands, doping and intrinsic conduction.
- Describe dielectric, piezoelectric and ferroelectric behaviour.
- Explain domains, hysteresis and soft and hard magnets.
- Describe superconductors and flux pinning.
- Relate band gap to optical properties; describe smart materials.

=== teach
Explain to a friend why heating makes copper conduct worse and silicon conduct better.

=== walk
### Band gap from two measurements
q: The conductivity of a pure semiconductor is 5.0 S m⁻¹ at 300 K and 60 S m⁻¹ at 350 K. Estimate its band gap.
1. Write the ratio. :: $\ln\frac{\sigma_2}{\sigma_1} = \frac{E_g}{2k}\left(\frac1{T_1} - \frac1{T_2}\right)$.
2. Find the left side. :: $\ln(60/5.0) = 2.485$.
3. Find the bracket. :: $\frac1{300} - \frac1{350} = 4.76\times10^{-4}$ K⁻¹.
4. Solve. :: $E_g = \frac{2\times8.617\times10^{-5}\times2.485}{4.76\times10^{-4}} = 0.90$ eV.
ans: About 0.90 eV

=== explain
A stent made of nickel–titanium is squeezed into a thin tube, pushed into an artery and released, where it opens by itself. Explain how the material makes this possible. [4]
ms: At body temperature the alloy is in its austenite phase ✓ | Squeezing it causes a stress-induced change to martensite ✓ | This allows large recoverable strains of several per cent (superelasticity) ✓ | On release the stress is removed, so it changes back to austenite and recovers its shape ✓

%%%% 27
=== meta
title: Characterisation and failure analysis
short: Characterisation
oneline: Microscopes, diffraction and spectroscopy reveal structure and composition, and a careful sequence of them explains why something broke.
sources: a typical third-year materials course, with failure-investigation practice drawn from the DOE and damage-tolerance handbooks
reading: DoITPoMS packages on microscopy; the Damage Tolerant Design Handbook (inspection)
needs: 8, 19, 20, 21

=== source
## 27.1 Choosing a technique
Ask three things: what do I want to know (shape, structure, composition), at what scale, and can I damage the sample? A good plan starts with the least destructive method.

## 27.2 Optical microscopy
Polished and etched metal shows grains because grain boundaries and different phases etch at different rates. Resolution is limited by diffraction to about $d = \frac{0.61\lambda}{NA}$, roughly 0.2–0.3 μm. Grain size is found by the **linear intercept** method: total line length ÷ number of boundaries crossed.

## 27.3 Electron microscopy
Electrons at 200 kV have a wavelength of 2.5 pm, far shorter than light. The **SEM** scans a beam over a surface: **secondary electrons** show shape, with great depth of field, and **backscattered electrons** show atomic-number contrast. **EDX** identifies elements by their characteristic X-rays. **EBSD** maps crystal orientation. The **TEM** passes electrons through a foil about 100 nm thick and shows dislocations, precipitates and even columns of atoms.

> [!example] Wavelength of an electron
> For $V = 100$ kV without relativity $\lambda = \frac{h}{\sqrt{2m_eeV}} = 3.88$ pm. With the relativistic correction it is 3.70 pm.

## 27.4 Diffraction and scanning probes
XRD (chapter 8) identifies phases, measures lattice parameters, residual stress and texture. **AFM** drags or taps a fine tip over the surface to map height at the nanometre scale, even on insulators.

## 27.5 Spectroscopy and thermal analysis
**XPS** gives the composition and chemical state of the top few nanometres. **FTIR** and **Raman** spectroscopy identify bonds, and so polymers. **DSC** measures heat flow and shows $T_g$, melting and crystallisation. **TGA** follows mass on heating. DSC crystallinity is $\frac{\Delta H_m}{\Delta H_m^{100\%}}$.

## 27.6 Mechanical tests
Tensile, hardness, Charpy, fatigue and creep tests appear in earlier chapters. **Vickers** hardness is $HV = \frac{1.854F}{d^2}$ ($F$ in kgf, $d$ in mm). For many metals the yield stress in MPa is very roughly $3.3HV$ or less, depending on work hardening. **Nanoindentation** does the same on thin films.

## 27.7 Investigating a failure
1. Collect history: loads, environment, age, maintenance. 2. Photograph everything before touching it. **Never push the broken faces together.** 3. Examine by eye for beach marks, chevrons, corrosion and the origin. 4. Use SEM and EDX at the origin. 5. Cut sections for microstructure and hardness. 6. Check the composition against the specification. 7. Compare calculated stresses with the evidence. 8. Decide the root cause and how to prevent a repeat.

## 27.8 Reading the evidence
| You see | It suggests |
|---|---|
| Beach marks, striations | fatigue |
| Dimples, necking | ductile overload |
| Flat facets, chevrons | brittle fracture |
| Branching cracks, little deformation | stress-corrosion cracking |
| Cracks along boundaries, voids, hot service | creep |
| Smooth grain faces in high-strength steel | hydrogen or temper embrittlement |

=== simple
> [!oneline] In one sentence
> Choose the right eye for the job, look before you cut, and let the broken surface tell you its story.

A detective does not start by washing the floor. In the same way, a materials investigator photographs first, looks with the naked eye, then zooms in, and only at the end cuts the sample up.

## Looking (27.1–27.3)
- Optical: down to about 0.2 μm.
- [[27 Definitions#Scanning electron microscope|SEM]]: surfaces. [[27 Definitions#Transmission electron microscope|TEM]]: inside thin foils.
- [[27 Definitions#Energy-dispersive X-ray spectroscopy|EDX]]: which elements.

## Measuring (27.4–27.6)
- XRD: phases. [[27 Definitions#Differential scanning calorimetry|DSC]]: $T_g$ and melting.
- FTIR and Raman: which polymer.

## Failure (27.7–27.8)
- History → photos → eye → SEM → section → cause.
- Beach marks mean fatigue; dimples mean overload.

## Common mistakes
- Fitting the broken halves together, which destroys evidence.
- Using EDX to look for carbon or hydrogen in steel.

## Links to related chapters
- [[08 Simple Notes|8 · XRD]]: phases and texture.
- [[20 Simple Notes|20 · Fatigue and creep]]: features on the fracture face.

=== defs
Resolution :: The smallest distance between two points that can be told apart.
Scanning electron microscope :: A microscope that forms an image by scanning a focused electron beam across a surface.
Transmission electron microscope :: A microscope that forms an image from electrons passing through a very thin sample.
Backscattered electron :: A beam electron that bounces back out; heavier elements return more of them.
Energy-dispersive X-ray spectroscopy :: Identification of elements from the energies of X-rays emitted under an electron beam.
Electron backscatter diffraction :: Mapping of crystal orientation in the SEM from diffraction patterns.
Differential scanning calorimetry :: Measurement of heat flow into a sample as it is heated or cooled.
X-ray photoelectron spectroscopy :: A surface technique that gives composition and chemical state from the energies of emitted electrons.
Fractography :: The study of fracture surfaces to find the cause of failure.
Root cause :: The underlying reason for a failure, whose removal prevents it from happening again.

=== eqns
### Optical resolution
$$ d = \frac{0.61\lambda}{NA} $$
where $d$ = smallest resolvable distance, $\lambda$ = wavelength of light, $NA$ = numerical aperture of the lens.
Use it for a diffraction-limited microscope.

### Electron wavelength
$$ \lambda = \frac{h}{\sqrt{2m_eeV}} $$
where $h$ = Planck constant, $m_e$ = electron mass, $V$ = accelerating voltage.
Use it below about 50 kV; correct for relativity above that.

### Vickers hardness
$$ HV = \frac{1.854F}{d^2} $$
where $HV$ = Vickers hardness number, $F$ = load in kgf, $d$ = mean diagonal of the indent in mm.
Use it for any solid that indents without cracking.

### Mean linear intercept
$$ \bar l = \frac{L_T}{N} $$
where $\bar l$ = mean intercept length, $L_T$ = total length of test lines at true scale, $N$ = number of boundaries crossed.
Use it to measure grain size.

### Crystallinity from DSC
$$ X_c = \frac{\Delta H_m}{\Delta H_m^{100\%}} $$
where $X_c$ = crystalline fraction, $\Delta H_m$ = measured enthalpy of melting.
Use it for semi-crystalline polymers, after subtracting any crystallisation on heating.

=== cards
Resolution limit of a light microscope? :: About 0.2 μm.
Which electrons show atomic-number contrast? :: Backscattered electrons.
Which technique maps grain orientation in the SEM? :: EBSD.
How thin must a TEM sample be? :: About 100 nm or less.
Which technique finds $T_g$? :: DSC (or DMA).
Which technique analyses the top few nanometres? :: XPS.
First rule with a broken part? :: Photograph it, and do not fit the faces together.
What do branching cracks suggest? :: Stress-corrosion cracking.

=== why
Why can an electron microscope see finer detail than a light microscope? :: Resolution is limited by wavelength. Fast electrons have a wavelength thousands of times shorter than visible light, although lens errors stop them reaching the full limit. :: wavelength; shorter
Why should broken surfaces never be pushed back together? :: Contact crushes and rubs fine features such as striations and dimples. These features are the evidence that shows how the crack grew. :: rub | crush | damage; striation | feature; evidence
Why is a metal etched before it is viewed in an optical microscope? :: Polishing leaves a flat surface that reflects evenly. The etchant attacks boundaries and phases at different rates, which creates contrast. :: boundar; different rates; contrast

=== mcq
To see dislocations directly you would use
* a TEM
- an optical microscope
- DSC
- XPS
? They show as dark lines through strain contrast.

To identify an unknown plastic quickly and without damage, use
* FTIR
- a tensile test
- TEM
- EBSD
? Its spectrum is a fingerprint of the bonds.

An SEM image in which a tungsten particle looks bright in an aluminium matrix probably used
* backscattered electrons
- secondary electrons only
- visible light
- transmitted electrons
? Heavy atoms backscatter more strongly.

A bolt shows beach marks starting from a corrosion pit. The most likely mechanism is
* corrosion-assisted fatigue
- ductile overload
- creep
- hydrogen attack only
? The pit concentrated stress and started a fatigue crack.

=== tf
EDX can measure hydrogen. :: F :: Hydrogen emits no characteristic X-ray.
AFM works on insulating samples. :: T :: It senses force, not current.
The first step in failure analysis is to cut a section. :: F :: Record and examine first.
TEM samples must be thin enough for electrons to pass through. :: T :: About 100 nm or less.

=== short
A Vickers test with a 10 kgf load leaves an indent of mean diagonal 0.305 mm. Find the hardness. [2]
ms: $HV = \frac{1.854\times10}{0.305^2}$ ✓ | $HV = 199$ ✓
kw: 1.854; 199

Lines of total true length 2.4 mm cross 96 grain boundaries. Find the mean linear intercept in μm. [2]
ms: $\bar l = 2.4/96 = 0.025$ mm ✓ | $25$ μm ✓
kw: 0.025; 25

=== derivs
### Electron wavelength
start: An electron accelerated through voltage $V$ gains kinetic energy $eV$.
1. $\frac{p^2}{2m_e} = eV$.
2. So $p = \sqrt{2m_eeV}$.
3. De Broglie: $\lambda = \frac hp$.
4. Substitute.
goal: $\lambda = \frac{h}{\sqrt{2m_eeV}}$

=== order
### Failure investigation
- Gather service history
- Photograph the parts as found
- Examine the fracture by eye
- Examine the origin with SEM and EDX
- Section for microstructure and hardness
- Compare with stress calculations
- Report the root cause and prevention

=== oddone
SEM; TEM; optical microscope; DSC :: DSC :: It measures heat flow; the others form images.
striations; beach marks; dimples; ratchet marks :: dimples :: They show ductile overload; the others show fatigue.

=== classify
### What does it mainly tell you? :: image; composition; crystal structure; thermal
SEM secondary electrons :: image
EDX :: composition
XRD :: crystal structure
DSC :: thermal
XPS :: composition
EBSD :: crystal structure
TGA :: thermal
AFM :: image

=== cause
A shorter wavelength is used in a microscope :: Finer detail can be resolved
The surface is etched :: Grain boundaries become visible
Fracture faces are rubbed together :: Evidence of the mechanism is destroyed
A polymer has a melting peak in DSC :: It is at least partly crystalline

=== mistakes
A higher magnification always shows more detail. :: Not beyond the resolution limit.
EDX gives the chemical state of an element. :: XPS does; EDX gives only which elements.
The fracture origin is always the weakest point of the design. :: It may be a one-off flaw, damage or misuse.

=== spec
### Characterisation and failure
- Choose techniques by information, scale and damage.
- Calculate optical resolution and electron wavelength.
- Describe SEM, TEM, EDX, EBSD, AFM and XPS.
- Use DSC, TGA, FTIR and Raman for polymers.
- Measure hardness and grain size.
- Plan a failure investigation and interpret fracture surfaces.

=== teach
Explain to a friend how you would find out why a bicycle crank snapped, step by step.

=== walk
### Crystallinity of a PET bottle
q: A DSC run on PET shows a crystallisation peak of 12 J g⁻¹ on heating and a melting peak of 47 J g⁻¹. Fully crystalline PET would need 140 J g⁻¹. How crystalline was the bottle?
1. Which crystals formed during the test? :: Those giving the 12 J g⁻¹ peak were not in the bottle.
2. Subtract them. :: $47 - 12 = 35$ J g⁻¹.
3. Divide by the fully crystalline value. :: $35/140 = 0.25$.
ans: 25%

=== explain
A steel lorry axle has broken. Half of the surface is smooth with curved lines centred on a sharp keyway corner; the rest is rough and dull. Hardness and composition meet the specification. Explain what happened and recommend a change. [5]
ms: The curved lines are beach marks, so the axle failed by fatigue ✓ | The crack started at the keyway corner, where stress was concentrated ✓ | The rough area is the final ductile overload ✓ | The material was correct, so the cause is the design (or loading) and not the steel ✓ | Use a larger corner radius, or shot-peen the area, and inspect axles of the same design ✓
