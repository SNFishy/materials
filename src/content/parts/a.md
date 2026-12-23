%%%% 1
=== meta
title: Density, forces and springs
short: Density and springs
oneline: Density is mass per unit volume, and below its limit of proportionality a spring stretches in proportion to the force on it.
sources: the A-level Physics topics shared by the main UK exam boards
reading: DOE Material Science handbook, Module 2 (stress and strain); OpenStax *College Physics 2e* §5.3 Elasticity
needs:

=== source
## 1.1 Density
**Density** is mass per unit volume, $\rho = \frac{m}{V}$, measured in kg m⁻³. It is a property of the material, not of the object: a steel pin and a steel girder have the same density. To convert, 1 g cm⁻³ = 1000 kg m⁻³. Typical values are 1000 for water, 2700 for aluminium, 7850 for steel and 11 300 for lead.

> [!example] Mass of an aluminium sheet
> A sheet 2.0 m × 1.0 m × 3.0 mm has $V = 6.0\times10^{-3}$ m³, so $m = 2700 \times 6.0\times10^{-3} = 16$ kg.

## 1.2 Density of mixtures and alloys
For an **alloy** made by mixing, add the masses and add the volumes: $\rho = \frac{m_1 + m_2}{V_1 + V_2}$. If the **volume fractions** are $f_1$ and $f_2$, this becomes $\rho = f_1\rho_1 + f_2\rho_2$. This assumes the volumes simply add, which is a good approximation but not exact, because atoms pack differently in the alloy.

## 1.3 Hooke's law
For small loads the extension of a spring or wire is proportional to the force: $F = k\,\Delta L$. The constant $k$ is the **stiffness** (spring constant) in N m⁻¹. The law holds up to the **limit of proportionality**. The **elastic limit** is slightly further on: beyond it the object does not return to its original length when the load is removed.

## 1.4 Springs in series and parallel
In **parallel** each spring takes a share of the load and all stretch equally, so $k = k_1 + k_2$. In **series** each spring carries the full load and the extensions add, so $\frac1k = \frac1{k_1} + \frac1{k_2}$. Two identical springs are twice as stiff side by side and half as stiff end to end. The same idea returns in chapter 25, where fibres and matrix act in parallel or in series.

## 1.5 Elastic strain energy
The work done stretching an object is the area under its force–extension graph. If Hooke's law holds this is a triangle: $E = \frac12 F\Delta L = \frac12 k(\Delta L)^2$. The energy is stored as **elastic strain energy** and is recovered on unloading. If the object has deformed **plastically**, some of the work has gone into moving atoms past each other and is lost as heat.

> [!example] Energy in a spring
> A spring with $k = 40$ N m⁻¹ is stretched by 0.15 m. $E = \frac12 \times 40 \times 0.15^2 = 0.45$ J.

=== simple
> [!oneline] In one sentence
> Density tells you how much mass is packed into a volume; stiffness tells you how hard something is to stretch.

Pull a spring gently and it stretches evenly: double the pull, double the stretch. Pull too hard and it stays longer for good. Everything in this chapter is about those two ideas, plus how heavy a material is for its size.

## Density (1.1–1.2)
- [[01 Definitions#Density|Density]] $\rho = m/V$, in kg m⁻³.
- 1 g cm⁻³ = 1000 kg m⁻³.
- Mixture: total mass ÷ total volume.

## Hooke's law (1.3–1.4)
- $F = k\Delta L$ up to the [[01 Definitions#Limit of proportionality|limit of proportionality]].
- Parallel springs: add $k$. Series springs: add $1/k$.

## Stored energy (1.5)
- Area under the force–extension graph.
- $E = \frac12 F\Delta L = \frac12 k(\Delta L)^2$ while Hooke's law holds.

## Common mistakes
- Averaging two densities by mass fraction instead of volume fraction.
- Using $E = F\Delta L$ and losing the ½.

## Links to related chapters
- [[02 Simple Notes|2 · Stress, strain and the Young modulus]]: the same ideas without the shape of the object.
- [[25 Simple Notes|25 · Composite theory]]: parallel and series, with fibres.

=== defs
Density :: Mass per unit volume of a material, $\rho = m/V$.
Hooke's law :: The extension is proportional to the force applied, up to the limit of proportionality.
Stiffness :: The force needed per unit extension, $k = F/\Delta L$.
Limit of proportionality :: The point beyond which force is no longer proportional to extension.
Elastic limit :: The largest load after which the object still returns to its original length.
Elastic strain energy :: The energy stored in a stretched or compressed object, recovered when it is unloaded.
Alloy :: A metal made of two or more elements, at least one of which is a metal.

=== eqns
### Density
$$ \rho = \frac{m}{V} $$
where $\rho$ = density, $m$ = mass, $V$ = volume.
Use it to link the size of an object to its mass.

### Hooke's law
$$ F = k\,\Delta L $$
where $F$ = force, $k$ = stiffness of the spring, $\Delta L$ = extension.
Use it below the limit of proportionality.

### Springs in parallel
$$ k = k_1 + k_2 $$
where $k_1$ = stiffness of the first spring, $k_2$ = stiffness of the second spring.
Use it when both springs stretch by the same amount.

### Springs in series
$$ \frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2} $$
where $k$ = combined stiffness.
Use it when both springs carry the same force.

### Elastic strain energy
$$ E = \tfrac12 F\Delta L = \tfrac12 k(\Delta L)^2 $$
where $E$ = energy stored, $F$ = final force.
Use it only while Hooke's law holds; otherwise find the area under the graph.

=== cards
Unit of density? :: kg m⁻³.
Convert 7.85 g cm⁻³ to SI. :: 7850 kg m⁻³.
State Hooke's law. :: Extension is proportional to force, up to the limit of proportionality.
Two identical springs in series: combined $k$? :: Half of one spring's $k$.
Two identical springs in parallel: combined $k$? :: Twice one spring's $k$.
What does the area under a force–extension graph give? :: The work done stretching the object.
Difference between elastic limit and limit of proportionality? :: Beyond the first, deformation is permanent; beyond the second, the graph is no longer straight.

=== why
Why is the energy stored in a spring ½FΔL and not FΔL? :: The force is not constant: it rises from zero to F as the spring stretches. The average force is half of F, so the work done is ½FΔL. :: rises from zero | not constant; average force | half
Why are springs in series less stiff than one spring alone? :: Each spring carries the full load and each one stretches. The extensions add, so the same force gives a larger total extension. :: full load | same force; extensions add | larger extension
Why is energy lost when a wire is stretched past its elastic limit? :: Planes of atoms slide past each other during plastic deformation. That work is transferred to thermal energy and is not recovered on unloading. :: slide | plastic; thermal | heat

=== mcq
Which unit is correct for stiffness $k$?
* N m⁻¹
- N m
- N m⁻²
- J m⁻¹ s⁻¹
? $k = F/\Delta L$, so newtons per metre.

A spring stores 2 J when stretched by $x$. How much does it store when stretched by $2x$?
* 8 J
- 4 J
- 2 J
- 16 J
? $E \propto x^2$, so doubling the extension gives four times the energy.

Three identical springs of stiffness $k$ hang in parallel. The combined stiffness is
* $3k$
- $k/3$
- $k$
- $9k$
? In parallel the stiffnesses add.

An alloy is half copper and half zinc by volume. Its density is
* the mean of the two densities
- the sum of the two densities
- the density of copper
- the product of the two densities
? With equal volume fractions, $\rho = \frac12\rho_1 + \frac12\rho_2$.

=== tf
Density depends on the size of the object. :: F :: It is a property of the material.
The elastic limit is always exactly at the limit of proportionality. :: F :: It is usually slightly beyond it.
Springs in series carry the same force. :: T :: The extensions add, the force is shared by none of them.
The gradient of a force–extension graph is the stiffness. :: T :: $k = F/\Delta L$.

=== short
A spring of stiffness 25 N m⁻¹ is hung in series with an identical spring and a 2.0 N load is added. Find the total extension. [3]
ms: Combined stiffness $k = 12.5$ N m⁻¹ ✓ | $\Delta L = F/k = 2.0/12.5$ ✓ | $\Delta L = 0.16$ m ✓
kw: 12.5; 0.16

State what is meant by the elastic limit and describe what happens beyond it. [2]
ms: The maximum load for which the object returns to its original length ✓ | Beyond it there is permanent (plastic) deformation ✓
kw: returns | original length; permanent | plastic

=== derivs
### Energy stored in a stretched spring
start: Hooke's law, $F = kx$.
1. The work done over a small extension $dx$ is $dE = F\,dx$.
2. Substitute Hooke's law: $dE = kx\,dx$.
3. Integrate from 0 to $\Delta L$: $E = \int_0^{\Delta L} kx\,dx$.
4. Evaluate: $E = \frac12 k(\Delta L)^2$, and with $F = k\Delta L$ this is $\frac12 F\Delta L$.
goal: $E = \frac12 k(\Delta L)^2$

### Stiffness of two springs in series
start: The same force $F$ acts in both springs.
1. The extensions are $\Delta L_1 = F/k_1$ and $\Delta L_2 = F/k_2$.
2. The total extension is $\Delta L = \Delta L_1 + \Delta L_2$.
3. Write the total as $F/k = F/k_1 + F/k_2$.
4. Divide every term by $F$.
goal: $\frac1k = \frac1{k_1} + \frac1{k_2}$

=== order
### Measuring the stiffness of a spring
- Hang the spring from a clamp beside a ruler
- Record the unloaded length
- Add masses one at a time and record each length
- Calculate each extension and weight
- Plot force against extension
- Find the gradient of the straight part

=== oddone
kg m⁻³; g cm⁻³; N m⁻¹; tonne per cubic metre :: N m⁻¹ :: It is a unit of stiffness; the others are units of density.
steel; copper; water; aluminium :: water :: It is the only one of these that is a liquid at room temperature, and not a metal.

=== classify
### Elastic or plastic? :: elastic; plastic
returns to its original length :: elastic
energy is recovered on unloading :: elastic
permanent change of shape :: plastic
planes of atoms slip past each other :: plastic
atoms are pulled slightly apart and spring back :: elastic
work done becomes heat :: plastic

=== cause
Load a spring past its elastic limit :: It is permanently longer when unloaded
Put a second identical spring in parallel :: The extension for the same load halves
Put a second identical spring in series :: The extension for the same load doubles
Double the extension of a Hookean spring :: The stored energy becomes four times larger

=== mistakes
The energy stored in a spring is $F\Delta L$. :: The force rises from zero, so it is $\frac12F\Delta L$.
A heavier object must have a higher density. :: Density is mass per unit volume; a large object can be heavy with a low density.
Springs in series have $k = k_1 + k_2$. :: That is parallel. In series the reciprocals add.

=== spec
### Density and Hooke's law
- Use $\rho = m/V$, including unit conversions.
- Find the density of an alloy or mixture.
- State Hooke's law and know its limits.
- Combine springs in series and parallel.
- Find elastic strain energy from a formula or from the area under a graph.

=== teach
Explain to a friend why two springs end to end are easier to stretch than one, and where the ½ in the energy formula comes from.

=== walk
### A brass block
q: A brass is 65% copper (8960 kg m⁻³) and 35% zinc (7140 kg m⁻³) by volume. Find the mass of a 20 cm³ block.
1. What does "by volume" let you use? :: The density is the volume-weighted mean: $\rho = f_1\rho_1 + f_2\rho_2$.
2. Put the numbers in. :: $\rho = 0.65\times8960 + 0.35\times7140 = 8323$ kg m⁻³.
3. Convert the volume. :: $20$ cm³ $= 2.0\times10^{-5}$ m³.
4. Find the mass. :: $m = \rho V = 8323\times2.0\times10^{-5} = 0.166$ kg.
ans: 0.17 kg

=== explain
A student stretches a rubber band and a steel spring and then releases both. The spring returns all the energy but the band becomes warm. Explain both observations. [4]
ms: The spring is deformed elastically ✓ | so the work done is stored as elastic strain energy and recovered ✓ | In rubber the unloading curve lies below the loading curve (hysteresis) ✓ | The area between the curves is energy transferred to thermal energy ✓

%%%% 2
=== meta
title: Stress, strain and the Young modulus
short: Stress and strain
oneline: Stress and strain remove the shape of the sample, so their ratio, the Young modulus, is a property of the material itself.
sources: the A-level Physics topics shared by the main UK exam boards, with values checked against the free handbooks in the source list
reading: Roylance, *Introduction to Elastic Response* (MIT 3.11); DOE Material Science handbook, Module 2
needs: 1

=== source
## 2.1 Tensile stress
**Tensile stress** is the force per unit cross-sectional area, $\sigma = \frac FA$, in pascals (1 Pa = 1 N m⁻²). A thick wire and a thin wire of the same metal break at different forces but at about the same stress. Engineering stresses are usually in MPa, and 1 MPa = 1 N mm⁻².

## 2.2 Tensile strain
**Tensile strain** is the extension per unit original length, $\varepsilon = \frac{\Delta L}{L}$. It is a ratio, so it has no units, though it is often given as a percentage. Metals stay elastic only up to strains of about 0.1–0.5%; rubber can reach several hundred per cent.

## 2.3 The Young modulus
Below the limit of proportionality stress is proportional to strain. The constant is the **Young modulus** $E = \frac{\sigma}{\varepsilon} = \frac{FL}{A\,\Delta L}$, in Pa. It measures the stiffness of the material. Typical values: diamond about 1000 GPa, steel 210 GPa, copper 120–130 GPa, aluminium 70 GPa, glass 70 GPa, nylon 2–4 GPa, rubber 0.001–0.1 GPa.

> [!example] Extension of a steel wire
> A 2.0 m wire of diameter 0.50 mm holds 80 N. $A = \pi(0.25\times10^{-3})^2 = 1.96\times10^{-7}$ m². $\Delta L = \frac{FL}{AE} = \frac{80\times2.0}{1.96\times10^{-7}\times2.1\times10^{11}} = 3.9$ mm.

## 2.4 Measuring the Young modulus
Use a long, thin wire so the extension is large enough to measure. Measure the diameter with a **micrometer** in several places and directions, measure the original length with a tape, then add loads and read the extension on a vernier scale. Plot stress against strain: the gradient of the straight part is $E$. The diameter usually dominates the uncertainty, because it is small and is squared. Wear eye protection and keep feet clear in case the wire snaps.

## 2.5 Energy per unit volume
The area under a stress–strain graph is the energy stored **per unit volume**. In the linear region it is $\frac12\sigma\varepsilon = \frac{\sigma^2}{2E}$, in J m⁻³. A material that can store a lot of elastic energy has a high strength and a low modulus.

## 2.6 Shear and Poisson's ratio
A sideways force gives a **shear stress** $\tau = F/A$ and a shear strain $\gamma$ (an angle), with **shear modulus** $G = \tau/\gamma$. A stretched bar also gets thinner. **Poisson's ratio** is $\nu = -\frac{\text{sideways strain}}{\text{lengthways strain}}$, about 0.3 for most metals and close to 0.5 for rubber. For a material that is the same in every direction, $G = \frac{E}{2(1+\nu)}$. This section goes a little beyond most A-level courses.

=== simple
> [!oneline] In one sentence
> Stress is force ÷ area, strain is stretch ÷ length, and the Young modulus is stress ÷ strain.

A thick rope is harder to stretch than a thin one made of the same stuff. Dividing force by area and stretch by length takes the size away, so you can compare the materials fairly. The Young modulus is the answer to "how stiff is this material?"

## Stress and strain (2.1–2.2)
- [[02 Definitions#Tensile stress|Stress]] $\sigma = F/A$ in Pa.
- [[02 Definitions#Tensile strain|Strain]] $\varepsilon = \Delta L/L$, no units.

## Young modulus (2.3–2.4)
- $E = \sigma/\varepsilon = FL/(A\Delta L)$.
- Steel 210 GPa, aluminium 70 GPa, polymers a few GPa.
- Long thin wire, micrometer for the diameter.

## Energy and shear (2.5–2.6)
- Energy per unit volume $= \frac12\sigma\varepsilon$.
- [[02 Definitions#Poisson's ratio|Poisson's ratio]]: how much it thins as it stretches.

## Common mistakes
- Using the diameter instead of the radius in $A = \pi r^2$.
- Forgetting to convert mm² to m² ($\times10^{-6}$).

## Links to related chapters
- [[03 Simple Notes|3 · Stress–strain curves]]: what happens after the straight part.
- [[04 Simple Notes|4 · Bonding and structure]]: why diamond is stiff and rubber is not.

=== defs
Tensile stress :: Force per unit cross-sectional area, $\sigma = F/A$.
Tensile strain :: Extension per unit original length, $\varepsilon = \Delta L/L$.
Young modulus :: The ratio of tensile stress to tensile strain below the limit of proportionality.
Shear modulus :: The ratio of shear stress to shear strain, $G = \tau/\gamma$.
Poisson's ratio :: Minus the sideways strain divided by the lengthways strain in a tensile test.
Ultimate tensile strength :: The maximum engineering stress a material can withstand.
Strain energy density :: Energy stored per unit volume, the area under the stress–strain graph.

=== eqns
### Tensile stress
$$ \sigma = \frac{F}{A} $$
where $\sigma$ = tensile stress, $F$ = force, $A$ = cross-sectional area.
Use it to compare loads on samples of different size.

### Tensile strain
$$ \varepsilon = \frac{\Delta L}{L} $$
where $\varepsilon$ = tensile strain, $\Delta L$ = extension, $L$ = original length.
Use it to compare extensions of samples of different length.

### Young modulus
$$ E = \frac{\sigma}{\varepsilon} = \frac{FL}{A\,\Delta L} $$
where $E$ = Young modulus, $L$ = original length.
Use it in the straight part of the graph.

### Elastic energy per unit volume
$$ u = \tfrac12\sigma\varepsilon = \frac{\sigma^2}{2E} $$
where $u$ = energy stored per unit volume.
Use it in the linear region only.

### Isotropic elastic constants
$$ G = \frac{E}{2(1+\nu)} $$
where $G$ = shear modulus, $\nu$ = Poisson's ratio.
Use it for a material with the same properties in all directions.

=== cards
Unit of stress? :: Pa (N m⁻²).
Unit of strain? :: None: it is a ratio.
Young modulus of steel? :: About 210 GPa.
Young modulus of aluminium? :: About 70 GPa.
1 N mm⁻² in Pa? :: $10^6$ Pa = 1 MPa.
Why use a long, thin wire to measure $E$? :: It gives a larger, more measurable extension for a safe load.
Poisson's ratio of most metals? :: About 0.3.

=== why
Why is the Young modulus a property of the material and not of the sample? :: It is stress divided by strain. Stress takes out the effect of area and strain takes out the effect of length, so the shape of the sample cancels. :: stress | area; strain | length; cancels | independent
Why does the diameter dominate the uncertainty in a Young modulus experiment? :: The diameter is small, so its percentage uncertainty is large. It is squared when finding the area, which doubles that percentage uncertainty. :: small; squared | doubles
Why does a bar get thinner when it is stretched? :: Atoms pulled apart lengthways are drawn closer together sideways to keep their bonds near the equilibrium length. The sideways contraction is described by Poisson's ratio. :: sideways | closer; Poisson

=== mcq
Two wires of the same steel have the same length; one has twice the diameter. Under the same load the thicker wire extends by
* one quarter as much
- half as much
- twice as much
- the same amount
? $\Delta L \propto 1/A$ and $A \propto d^2$.

The area under a linear stress–strain graph represents
* energy per unit volume
- total energy
- force per unit area
- the Young modulus
? $\frac12\sigma\varepsilon$ has units J m⁻³.

Which material has the highest Young modulus?
* diamond
- steel
- aluminium
- nylon
? About 1000 GPa, because of its strong, directional covalent bonds.

A strain of 0.002 is the same as
* 0.2%
- 2%
- 0.02%
- 20%
? Multiply by 100.

=== tf
Strain is measured in metres. :: F :: It has no unit.
A stiffer material has a larger Young modulus. :: T :: It strains less for the same stress.
A material with a high modulus must also be strong. :: F :: Glass is as stiff as aluminium but breaks easily in tension.
$1$ MPa $= 1$ N mm⁻². :: T :: $10^6$ N m⁻² $= 1$ N per $10^{-6}$ m².

=== short
A wire of length 1.5 m and cross-sectional area $2.0\times10^{-7}$ m² extends by 1.2 mm under a 20 N load. Calculate its Young modulus. [3]
ms: Stress $= 20/(2.0\times10^{-7}) = 1.0\times10^{8}$ Pa ✓ | Strain $= 1.2\times10^{-3}/1.5 = 8.0\times10^{-4}$ ✓ | $E = 1.25\times10^{11}$ Pa ✓
kw: 1.0 × 10⁸; 8.0 × 10⁻⁴; 1.25 × 10¹¹ | 125 GPa

Explain why a micrometer reading should be taken at several points along the wire and in perpendicular directions. [2]
ms: The wire may not be uniform along its length or perfectly circular ✓ | Averaging reduces the random uncertainty in the diameter ✓
kw: uniform | circular; average | mean

=== derivs
### Extension of a loaded wire
start: $E = \sigma/\varepsilon$.
1. Write the stress as $\sigma = F/A$.
2. Write the strain as $\varepsilon = \Delta L/L$.
3. Substitute: $E = \frac{F/A}{\Delta L/L} = \frac{FL}{A\Delta L}$.
4. Rearrange to make $\Delta L$ the subject.
goal: $\Delta L = \frac{FL}{AE}$

### Elastic energy per unit volume
start: Energy stored $W = \frac12F\Delta L$.
1. The volume of the wire is $V = AL$.
2. Divide: $\frac WV = \frac{F\Delta L}{2AL}$.
3. Group the terms: $\frac12\cdot\frac FA\cdot\frac{\Delta L}{L}$.
4. Recognise stress and strain, then use $\varepsilon = \sigma/E$.
goal: $u = \frac12\sigma\varepsilon = \frac{\sigma^2}{2E}$

=== order
### Measuring the Young modulus of a wire
- Clamp a long thin wire and hang a small load to straighten it
- Measure the diameter in several places with a micrometer
- Measure the original length to the marker
- Add loads and record the extension each time
- Calculate the stress and strain for each load
- Plot stress against strain
- Take the gradient of the straight part

=== oddone
stress; pressure; Young modulus; strain :: strain :: It has no unit; the others are measured in pascals.
micrometer; vernier scale; tape measure; voltmeter :: voltmeter :: The others are used to measure the Young modulus of a wire.

=== classify
### Property of the material or of the sample? :: material; sample
Young modulus :: material
density :: material
stiffness k :: sample
breaking force :: sample
ultimate tensile strength :: material
extension under 10 N :: sample

=== cause
Double the length of a loaded wire :: The extension doubles but the strain stays the same
Double the cross-sectional area :: The stress halves
Replace steel with aluminium of the same size :: The extension becomes about three times larger
Halve the diameter at the same load :: The stress becomes four times larger

=== mistakes
A longer wire of the same metal has a larger Young modulus. :: The modulus is a material property; only the extension changes.
Strain is extension divided by the new length. :: Engineering strain uses the original length.
The area of a wire is $\pi d^2$. :: It is $\pi r^2 = \pi d^2/4$.

=== spec
### Stress, strain and stiffness
- Define and calculate tensile stress and strain.
- Use $E = FL/(A\Delta L)$ and find $E$ from a graph.
- Describe an experiment to measure $E$ and evaluate its uncertainties.
- Find energy per unit volume from a stress–strain graph.
- Know shear modulus and Poisson's ratio (extension).

=== teach
Explain to a friend why engineers use stress and strain instead of force and extension, and how you would measure the Young modulus of copper.

=== walk
### A lift cable
q: A steel cable ($E = 210$ GPa) is 30 m long with cross-section 1.5 cm². It holds a 1200 kg lift at rest. Find the extension. ($g = 9.81$ N kg⁻¹)
1. What force does the cable carry? :: $F = mg = 1200\times9.81 = 1.18\times10^4$ N.
2. Convert the area. :: $1.5$ cm² $= 1.5\times10^{-4}$ m².
3. Find the stress. :: $\sigma = 1.18\times10^4/1.5\times10^{-4} = 7.85\times10^7$ Pa.
4. Find the strain. :: $\varepsilon = \sigma/E = 7.85\times10^7/2.1\times10^{11} = 3.74\times10^{-4}$.
5. Find the extension. :: $\Delta L = \varepsilon L = 3.74\times10^{-4}\times30 = 0.011$ m.
ans: 11 mm

=== explain
Two students measure the Young modulus of the same copper wire. One uses a 0.30 m length, the other a 3.0 m length. Discuss which gives the better result. [4]
ms: For the same load and wire the strain is the same ✓ | so the 3.0 m wire has ten times the extension ✓ | The percentage uncertainty in the extension is about ten times smaller ✓ | The percentage uncertainty in the diameter is unchanged and may still dominate ✓

%%%% 3
=== meta
title: Stress–strain curves and how materials fail
short: Stress–strain curves
oneline: The shape of a stress–strain curve shows whether a material is stiff, strong, ductile, brittle or tough.
sources: the A-level Physics topics shared by the main UK exam boards, plus the MIT 3.11 module on stress–strain curves
reading: Roylance, *Stress–Strain Curves* (MIT 3.11); try the Tensile Tester lab
needs: 2

=== source
## 3.1 Reading the curve
Start at the origin. The straight line has gradient $E$ and ends at the **limit of proportionality**. Just beyond is the **elastic limit**, after which some strain is permanent. At the **yield point** the material deforms a lot for little extra stress. The highest point is the **ultimate tensile strength** (UTS). The curve ends at **fracture**.

## 3.2 Yield and proof stress
Mild steel has a clear yield point: an upper yield, then a drop to a lower one. Most other metals, such as aluminium and copper, yield gradually. For them engineers use the **0.2% proof stress**: draw a line parallel to the elastic part starting from a strain of 0.002, and read the stress where it meets the curve.

## 3.3 Ductile, brittle and polymeric
A **ductile** material (copper, mild steel) has a long plastic region, so it can be drawn into wire and gives warning before it breaks. A **brittle** material (glass, cast iron) breaks with little or no plastic deformation. **Polymers** vary: polythene deforms plastically and stays stretched, while rubber stretches to several times its length and returns. Rubber's loading and unloading curves form a loop called **hysteresis**; the area of the loop is energy lost as heat in each cycle.

## 3.4 Strength, toughness and hardness
**Strength** is the stress a material can bear. **Toughness** is the energy it absorbs before breaking, shown by the total area under the curve. **Hardness** is its resistance to being scratched or indented. These are different: glass is strong in theory and hard, but not tough. Ductility can be given as the percentage elongation at fracture, $\frac{L_f - L_0}{L_0}\times100\%$.

## 3.5 Necking and true stress
At the UTS a ductile bar starts to form a **neck**. The load then falls because the neck is thinner, so the **engineering stress** $F/A_0$ goes down. The **true stress** $F/A$, which uses the real area, keeps rising. Before necking the volume is constant, so $\sigma_t = \sigma(1+\varepsilon)$ and $\varepsilon_t = \ln(1+\varepsilon)$. If the plastic part follows $\sigma_t = K\varepsilon_t^{\,n}$, necking begins when $\varepsilon_t = n$.

> [!example] True stress
> At an engineering stress of 400 MPa and strain 0.15, $\sigma_t = 400\times1.15 = 460$ MPa and $\varepsilon_t = \ln1.15 = 0.140$.

## 3.6 Loading and unloading
If a metal is stretched past yield and unloaded, it goes back along a line **parallel** to the original elastic line. The strain left is the plastic (permanent) strain. If it is loaded again it now yields at the higher stress it had reached. This is **work hardening**, explained by dislocations in chapter 11.

=== simple
> [!oneline] In one sentence
> The slope tells you stiffness, the height tells you strength, the length tells you ductility and the area tells you toughness.

Imagine pulling a paper clip, a glass rod and an elastic band. The clip bends and stays bent, the rod snaps, the band springs back. Their stress–strain curves are pictures of those three stories.

## Parts of the curve (3.1–3.2)
- Straight part, then [[03 Definitions#Yield point|yield]], then the peak ([[03 Definitions#Ultimate tensile strength|UTS]]), then fracture.
- No clear yield? Use the [[03 Definitions#Proof stress|0.2% proof stress]].

## Types of material (3.3–3.4)
- Ductile: long plastic region.
- Brittle: snaps with almost no plastic strain.
- Rubber: huge elastic strain, with [[03 Definitions#Hysteresis|hysteresis]].
- Area under the curve = [[03 Definitions#Toughness|toughness]].

## Necking and unloading (3.5–3.6)
- After the UTS a neck forms; true stress keeps rising.
- Unloading is parallel to the elastic line.

## Common mistakes
- Saying "strong" when you mean "stiff" or "tough".
- Thinking the metal gets weaker after the UTS: it is just getting thinner.

## Links to related chapters
- [[11 Simple Notes|11 · Dislocations and strengthening]]: why metals work-harden.
- [[19 Simple Notes|19 · Fracture]]: why brittle materials snap.

=== defs
Yield point :: The stress at which a material starts to deform plastically with little increase in load.
Proof stress :: The stress that leaves a stated permanent strain, usually 0.2%.
Ductile :: Able to undergo large plastic deformation before fracture.
Brittle :: Fracturing with little or no plastic deformation.
Toughness :: The energy a material absorbs per unit volume before fracture.
Hardness :: Resistance to indentation or scratching.
Hysteresis :: The difference between loading and unloading curves; the loop area is energy lost per cycle.
Necking :: The local thinning of a ductile sample that starts at the ultimate tensile strength.
True stress :: The force divided by the actual cross-sectional area at that moment.
Work hardening :: The increase in yield stress caused by plastic deformation.

=== eqns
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

=== cards
What does the gradient of the straight part give? :: The Young modulus.
What does the area under the whole curve give? :: Energy absorbed per unit volume (toughness).
What is the 0.2% proof stress? :: The stress that leaves a permanent strain of 0.002.
At what true strain does a power-law metal neck? :: When $\varepsilon_t = n$.
What is the area of a rubber hysteresis loop? :: Energy per unit volume lost as heat in each cycle.
Which way does a metal unload after yielding? :: Along a line parallel to the elastic line.
Name a brittle and a ductile material. :: Glass is brittle; copper is ductile.

=== why
Why does the engineering stress fall after the ultimate tensile strength? :: A neck forms, so the real area gets smaller and the load needed falls. Engineering stress still divides by the original area, so it goes down even though the true stress rises. :: neck; original area; true stress
Why do engineers prefer ductile materials for structures? :: They deform plastically before breaking. This gives a visible warning, absorbs energy and lets high local stresses spread out. :: plastic; warning | visible; energy | redistribute | spread
Why does glass break at a low stress in tension? :: It has tiny surface cracks that concentrate the stress. It cannot deform plastically to blunt them, so a crack runs straight through. :: crack | flaw; concentrat; plastic | blunt

=== mcq
A material has a steep straight line that ends suddenly in fracture. It is
* stiff and brittle
- flexible and tough
- stiff and ductile
- soft and brittle
? Steep means stiff; no plastic region means brittle.

Which quantity is the area of the loop for rubber?
* energy per unit volume lost each cycle
- the Young modulus
- the elastic limit
- the breaking stress
? Loading work minus the work recovered.

A metal is loaded past yield, unloaded and loaded again. Compared with the first loading its yield stress is
* higher
- lower
- the same
- zero
? It has work-hardened.

At the start of necking in a tensile test
* the load is at its maximum
- the strain is zero
- the stress equals the proof stress
- the true stress is at its maximum
? The UTS is the maximum load divided by the original area.

=== tf
A strong material is always tough. :: F :: It may absorb little energy if it is brittle.
Rubber obeys Hooke's law up to breaking. :: F :: Its curve is S-shaped.
True stress is larger than engineering stress in tension. :: T :: The real area is smaller than the original one.
Cast iron is more brittle than mild steel. :: T :: It breaks with little plastic strain.

=== short
Describe how the 0.2% proof stress is found from a stress–strain graph. [2]
ms: Draw a line from a strain of 0.002 parallel to the elastic (straight) part ✓ | Read the stress where this line crosses the curve ✓
kw: 0.002 | 0.2%; parallel; crosses | meets

A metal sample reaches an engineering stress of 350 MPa at a strain of 0.20 without necking. Find the true stress and the true strain. [3]
ms: $\sigma_t = \sigma(1+\varepsilon)$ used ✓ | $\sigma_t = 420$ MPa ✓ | $\varepsilon_t = \ln1.20 = 0.182$ ✓
kw: 420; 0.182

=== derivs
### True stress from engineering stress
start: Plastic deformation keeps the volume constant.
1. Constant volume: $A L = A_0 L_0$.
2. So $\frac{A_0}{A} = \frac{L}{L_0} = 1+\varepsilon$.
3. True stress is $\sigma_t = \frac FA = \frac{F}{A_0}\cdot\frac{A_0}{A}$.
4. Substitute the ratio of areas.
goal: $\sigma_t = \sigma(1+\varepsilon)$

### Necking condition (Considère)
start: At maximum load $dF = 0$ with $F = \sigma_tA$.
1. Differentiate: $\sigma_t\,dA + A\,d\sigma_t = 0$.
2. Constant volume gives $-\frac{dA}{A} = d\varepsilon_t$.
3. So necking starts when $\frac{d\sigma_t}{d\varepsilon_t} = \sigma_t$.
4. For $\sigma_t = K\varepsilon_t^{\,n}$ the left side is $nK\varepsilon_t^{\,n-1}$.
5. Set this equal to $K\varepsilon_t^{\,n}$ and cancel.
goal: $\varepsilon_t = n$ at necking

=== order
### Life of a ductile metal in a tensile test
- Elastic stretching in proportion to the load
- Limit of proportionality is passed
- Yield begins
- Uniform plastic deformation with work hardening
- Maximum load is reached
- A neck forms
- Fracture

=== oddone
copper; mild steel; glass; gold :: glass :: It is brittle; the others are ductile.
strength; toughness; stiffness; density :: density :: The others can be read from a stress–strain curve.

=== classify
### Ductile or brittle at room temperature? :: ductile; brittle
copper :: ductile
window glass :: brittle
cast iron :: brittle
mild steel :: ductile
aluminium :: ductile
alumina :: brittle
gold :: ductile
concrete in tension :: brittle

=== cause
A curve has a large area beneath it :: The material is tough
A curve has a steep initial gradient :: The material is stiff
A neck forms :: The engineering stress falls while the true stress rises
Rubber is stretched and released many times :: It warms up

=== mistakes
After the UTS the metal itself becomes weaker. :: The neck is thinner; the true stress is still rising.
Toughness is the maximum stress. :: That is strength. Toughness is the energy absorbed, the area under the curve.
Hard materials are always tough. :: Glass and alumina are hard but brittle.

=== spec
### Stress–strain behaviour
- Identify the limit of proportionality, elastic limit, yield point, UTS and fracture.
- Compare ductile, brittle and polymeric curves.
- Find proof stress, modulus and energy from a graph.
- Explain hysteresis in rubber.
- Convert between engineering and true stress and strain (extension).

=== teach
Sketch the stress–strain curves of mild steel, glass and rubber for a friend and explain what each part shows.

=== walk
### Permanent stretch
q: An aluminium bar ($E = 70$ GPa) is loaded to 280 MPa, where the total strain is 0.0100. It is then unloaded. What permanent strain is left?
1. How does it unload? :: Along a line parallel to the elastic part, with gradient $E$.
2. Find the elastic strain that is recovered. :: $\varepsilon_e = \sigma/E = 280\times10^6/70\times10^9 = 0.0040$.
3. Subtract it from the total. :: $\varepsilon_p = 0.0100 - 0.0040 = 0.0060$.
ans: 0.0060 (0.60%)

=== explain
Car crumple zones are made from mild steel, not from a stronger but more brittle steel. Explain why, using ideas from stress–strain curves. [4]
ms: Mild steel is ductile with a large plastic region ✓ | so the area under its curve is large ✓ | It absorbs a lot of energy as it deforms ✓ | A brittle steel would fracture early and absorb little energy, so the forces on passengers would be larger ✓

%%%% 4
=== meta
title: Bonding and the structure of solids
short: Bonding and structure
oneline: The strength and direction of the bonds between atoms decide whether a solid is stiff, conducting, brittle or easily melted.
sources: the A-level Chemistry topics shared by the main UK exam boards, with extra detail checked against Averill and Eldredge, *General Chemistry* (chapter 12)
reading: Averill & Eldredge §12.1, §12.5 and §12.6
needs: 2

=== source
## 4.1 The bond as a spring
Two atoms attract at long range and repel strongly when their electron clouds overlap. The energy is lowest at the **equilibrium separation** $r_0$. A deep energy well means a strong bond and a high melting point. A sharply curved well means a stiff bond and a high Young modulus. Heating makes atoms vibrate more; because the well is lopsided, their average separation grows, which is **thermal expansion**.

## 4.2 Four types of bonding
**Metallic** bonding is attraction between positive ions and a sea of delocalised electrons. **Ionic** bonding is attraction between oppositely charged ions. **Covalent** bonding is a shared pair of electrons between two nuclei. **Intermolecular forces** (London forces, permanent dipole forces and hydrogen bonds) act between molecules and are much weaker.

## 4.3 Structure explains properties
| Structure | Example | Melting point | Conducts? | Mechanical |
|---|---|---|---|---|
| Giant metallic | Cu | usually high | yes | ductile |
| Giant ionic | NaCl | high | only molten or dissolved | brittle |
| Giant covalent | diamond, SiO₂ | very high | usually no | very hard, brittle |
| Molecular | I₂, ice, polythene | low | no | soft |

Metals are ductile because layers of ions can slide without breaking the bonding. In an ionic crystal a small slide puts like charges next to each other, they repel, and the crystal splits.

## 4.4 Carbon: one element, many materials
**Diamond** has every atom bonded to four others: extremely hard and an electrical insulator. **Graphite** has layers with three bonds per atom, so one electron per atom is free to conduct; weak forces between layers let them slide. **Graphene** is a single layer, very strong for its thickness. **Carbon fibre** is made of graphite-like sheets lined up along the fibre.

## 4.5 Crystalline, polycrystalline and amorphous
A **crystalline** solid has a regular repeating pattern. Most metals are **polycrystalline**: many small crystals, or **grains**, meeting at grain boundaries. An **amorphous** solid such as glass has no long-range order; it softens over a range of temperatures instead of melting sharply. Many polymers are **semi-crystalline**: ordered regions in an amorphous background.

=== simple
> [!oneline] In one sentence
> Strong bonds make stiff, high-melting solids; free electrons make conductors; layers that can slide make ductile ones.

Think of atoms as balls joined by springs. Stiff, strong springs give diamond. Balls in a shared cloud of electrons give metals, whose layers can slide without falling apart. Long chains held to each other by weak forces give plastics.

## Bonds (4.1–4.2)
- Deep energy well: strong bond, high melting point.
- [[04 Definitions#Metallic bonding|Metallic]], [[04 Definitions#Ionic bonding|ionic]] and [[04 Definitions#Covalent bond|covalent]] are strong; intermolecular forces are weak.

## Structure and properties (4.3–4.4)
- Metals conduct because electrons are delocalised.
- Ionic solids are brittle: like charges line up and repel.
- Diamond is hard; graphite is slippery and conducts.

## Order (4.5)
- Crystalline: regular pattern. Amorphous: no long-range order.
- Most metals are made of many [[04 Definitions#Grain|grains]].

## Common mistakes
- Saying covalent bonds break when polythene melts: only the weak forces between chains are overcome.
- Saying ions "share electrons".

## Links to related chapters
- [[07 Simple Notes|7 · Crystal structures]]: the regular patterns in detail.
- [[13 Simple Notes|13 · Polymers]]: long chains and weak forces.

=== defs
Metallic bonding :: Electrostatic attraction between positive metal ions and delocalised electrons.
Ionic bonding :: Electrostatic attraction between oppositely charged ions.
Covalent bond :: The attraction between a shared pair of electrons and the nuclei of the two bonded atoms.
Intermolecular force :: A weak attraction between molecules, such as a London force or a hydrogen bond.
Equilibrium separation :: The distance between two atoms at which their potential energy is lowest.
Crystalline :: Having a regular, repeating arrangement of atoms over long distances.
Amorphous :: Having no long-range order in the arrangement of atoms.
Grain :: A single crystal within a polycrystalline solid.
Allotrope :: One of the different structural forms of the same element.

=== eqns
### Coulomb force between two ions
$$ F = \frac{q_1q_2}{4\pi\varepsilon_0r^2} $$
where $q_1$ = charge on the first ion, $r$ = distance between the ion centres, $\varepsilon_0$ = permittivity of free space.
Use it to compare ionic bond strengths: larger charges and smaller ions give stronger bonding.

### Linear thermal expansion
$$ \Delta L = \alpha L\,\Delta T $$
where $\alpha$ = coefficient of linear thermal expansion, $L$ = original length, $\Delta T$ = temperature change.
Use it to find how much a solid grows when heated.

### Estimate of modulus from bond stiffness
$$ E \approx \frac{S_0}{r_0} $$
where $S_0$ = stiffness of one bond, $r_0$ = equilibrium separation.
Use it to see why stiff, short bonds give a high modulus.

=== cards
What holds a metal together? :: Attraction between positive ions and delocalised electrons.
Why does solid NaCl not conduct? :: Its ions are held in fixed positions.
Why does graphite conduct? :: Each carbon has one delocalised electron.
What does amorphous mean? :: No long-range order.
What does a deep energy well mean for melting point? :: A high melting point.
What is a polycrystalline solid? :: One made of many small crystals (grains).
Which intermolecular force is strongest? :: Hydrogen bonding (usually).

=== why
Why are ionic crystals brittle while metals are ductile? :: When layers of an ionic crystal shift, ions of the same charge come next to each other and repel, so the crystal splits. In a metal the delocalised electrons keep holding the ions together as the layers slide. :: same charge | like charges; repel; delocalised
Why do metals with stronger bonding tend to have a higher Young modulus and melting point? :: A strong bond has a deep and sharply curved energy well. The curve sets how hard it is to pull atoms apart slightly, and the depth sets the thermal energy needed to separate them. :: deep; curv | stiff; energy
Why does glass soften gradually instead of melting at one temperature? :: It is amorphous, so its bonds are in many slightly different environments. They loosen over a range of temperatures. :: amorphous | no long-range order; range

=== mcq
Magnesium oxide melts at a much higher temperature than sodium chloride mainly because
* its ions have larger charges
- its ions are heavier
- it has covalent bonds
- it has delocalised electrons
? Mg²⁺ and O²⁻ attract far more strongly than Na⁺ and Cl⁻.

Which solid conducts electricity through mobile electrons?
* graphite
- diamond
- sodium chloride
- polythene
? One electron per carbon atom is delocalised.

Heating most solids makes them expand because
* the energy well is asymmetric
- atoms get bigger
- bonds break
- density rises
? As vibration grows the mean separation shifts outwards.

An amorphous solid
* has no long-range order
- has no bonds
- is always a liquid
- has large grains
? Its atoms are bonded but not in a repeating pattern.

=== tf
Covalent bonds break when candle wax melts. :: F :: Only the intermolecular forces are overcome.
Diamond and graphite are allotropes. :: T :: Both are forms of carbon.
Metals conduct because their ions move. :: F :: Delocalised electrons carry the charge.
Most engineering metals are polycrystalline. :: T :: They contain many grains.

=== short
Explain, in terms of structure and bonding, why copper can be drawn into wire. [3]
ms: Copper is a lattice of positive ions in a sea of delocalised electrons ✓ | Layers of ions can slide over each other ✓ | The delocalised electrons keep the ions bonded as they move ✓
kw: positive ions; layers | slide; delocalised

Explain why graphite is used as a dry lubricant. [2]
ms: It has layers with only weak forces between them ✓ | so the layers slide over one another easily ✓
kw: weak; slide

=== derivs
### Young modulus from bond stiffness
start: Each bond acts like a spring of stiffness $S_0$ and length $r_0$.
1. Stretch each bond by $\Delta r$: the force per bond is $F = S_0\Delta r$.
2. Each bond occupies an area of about $r_0^2$, so $\sigma = \frac{S_0\Delta r}{r_0^2}$.
3. The strain is $\varepsilon = \Delta r/r_0$.
4. Divide stress by strain.
goal: $E \approx S_0/r_0$

=== order
### From strongest to weakest typical attraction
- Covalent bonds in diamond
- Metallic bonding in copper
- Hydrogen bonds in ice
- London forces between small molecules

=== oddone
diamond; graphite; graphene; quartz :: quartz :: It is SiO₂; the others are forms of carbon.
NaCl; MgO; CaF₂; Cu :: Cu :: It is metallic; the others are ionic.

=== classify
### What type of structure? :: metallic; ionic; giant covalent; molecular
copper :: metallic
magnesium oxide :: ionic
diamond :: giant covalent
iodine :: molecular
tungsten :: metallic
silicon dioxide :: giant covalent
ice :: molecular
sodium chloride :: ionic

=== cause
An ionic crystal is struck so that a layer shifts :: Like charges meet and the crystal cleaves
A metal is melted :: It still conducts because its electrons remain mobile
Salt is melted :: It conducts because its ions can move
Ion charges are doubled :: The lattice becomes much harder to melt

=== mistakes
Graphite conducts because its layers slide. :: It conducts because it has delocalised electrons; the sliding explains lubrication.
Glass is a slow-flowing liquid at room temperature. :: It is an amorphous solid; it does not measurably flow at room temperature.
Polymers have high melting points because covalent bonds are strong. :: Melting only separates the chains, which are held by weak intermolecular forces or crosslinks.

=== spec
### Bonding and structure
- Describe metallic, ionic, covalent and intermolecular bonding.
- Relate the energy–separation curve to stiffness, melting point and expansion.
- Explain conductivity, hardness and brittleness from structure.
- Compare diamond, graphite and graphene.
- Distinguish crystalline, polycrystalline and amorphous solids.

=== teach
Explain to a friend why copper bends, salt shatters and graphite writes on paper.

=== walk
### Expansion gap
q: Steel rails 25 m long are laid at 10 °C. The hottest expected day is 40 °C. For steel $\alpha = 12\times10^{-6}$ K⁻¹. What gap is needed between rails?
1. Which equation links length and temperature? :: $\Delta L = \alpha L\Delta T$.
2. Find the temperature change. :: $\Delta T = 40 - 10 = 30$ K.
3. Substitute. :: $\Delta L = 12\times10^{-6}\times25\times30 = 9.0\times10^{-3}$ m.
ans: 9.0 mm

=== explain
Silicon dioxide melts at about 1700 °C but carbon dioxide is a gas at room temperature, although both have strong covalent bonds. Explain the difference. [4]
ms: Silicon dioxide is a giant covalent structure ✓ | Melting it means breaking many strong covalent bonds ✓ | Carbon dioxide is made of small separate molecules ✓ | Only weak intermolecular forces hold its molecules together, so little energy is needed ✓

%%%% 5
=== meta
title: Metals, polymers, ceramics and composites
short: Families of materials
oneline: Engineering materials fall into four families whose typical properties follow from their bonding and structure.
sources: A-level Physics, Chemistry and Design & Technology content, with composition data checked against Averill and Eldredge (chapter 12) and the DOE Material Science handbook
reading: Averill & Eldredge §12.8 and §12.9; DOE Material Science handbook, Module 1
needs: 3, 4

=== source
## 5.1 Metals and alloys
Metals are stiff, tough, ductile and conduct well. Pure metals are often too soft to use, so they are **alloyed**. Different-sized atoms distort the layers and make them harder to slide. Steel is iron with up to about 2% carbon; brass is copper and zinc; bronze is copper and tin; duralumin is aluminium with about 4% copper. **Stainless steel** has at least about 10.5% chromium, which forms a thin protective oxide layer.

## 5.2 Polymers
**Polymers** are long chain molecules. **Thermoplastics** (polythene, PVC, nylon) have separate chains, soften on heating and can be reshaped. **Thermosets** (epoxy, Bakelite) are heavily **crosslinked** and char instead of melting. **Elastomers** (rubber) are lightly crosslinked, coiled chains that can stretch a long way and spring back. Polymers are light, cheap and insulating, but not very stiff, and they weaken at modest temperatures.

## 5.3 Ceramics and glasses
**Ceramics** are inorganic, non-metallic solids such as alumina, silicon carbide, brick and porcelain. They are hard, stiff, heat-resistant and chemically stable, but brittle. They are much stronger in compression than in tension, because compression closes cracks and tension opens them. **Glass** is an amorphous ceramic. Toughened glass is cooled quickly on the outside so that its surface is left in compression.

## 5.4 Composites
A **composite** combines two or more materials that stay separate: a **matrix** that holds the shape and a **reinforcement** that carries load. Examples are fibreglass, carbon-fibre reinforced polymer (CFRP), reinforced concrete, plywood and bone. CFRP is stiff and strong for its weight along the fibres, but weak across them. Plywood avoids this by crossing the grain in alternate layers.

## 5.5 Changing the properties of metals
**Cold working** (hammering or rolling) makes a metal harder but less ductile. **Annealing** (heating then cooling slowly) makes it soft and ductile again. **Quenching** steel (heating, then cooling fast) makes it very hard but brittle. **Tempering** (gentle reheating) gives back some toughness. The reasons are in chapters 11 and 17.

=== simple
> [!oneline] In one sentence
> Metals are tough, polymers are light, ceramics are hard, and composites mix two families to get the best of both.

Look round a kitchen: a steel pan, a plastic bowl, a china plate, a carbon-fibre tennis racket in the hall. Each belongs to a family, and once you know the family you can guess most of its properties.

## Metals (5.1, 5.5)
- [[05 Definitions#Alloying|Alloying]] distorts the layers and makes them harder.
- Cold work hardens; [[05 Definitions#Annealing|annealing]] softens; quench then temper for tough, hard steel.

## Polymers (5.2)
- [[05 Definitions#Thermoplastic|Thermoplastic]]: softens on heating.
- [[05 Definitions#Thermoset|Thermoset]]: crosslinked, does not remelt.
- [[05 Definitions#Elastomer|Elastomer]]: springs back from large strains.

## Ceramics and composites (5.3–5.4)
- Ceramics: hard, stiff, brittle, strong in compression.
- Composite = matrix + reinforcement.

## Common mistakes
- Calling an alloy a composite: an alloy is mixed at the atomic scale.
- Saying ceramics are "weak": they are weak in tension, strong in compression.

## Links to related chapters
- [[06 Simple Notes|6 · Choosing materials]]: picking the right family.
- [[17 Simple Notes|17 · Steels]]: what quenching really does.

=== defs
Alloying :: Mixing elements into a metal to change its properties.
Thermoplastic :: A polymer that softens on heating and can be reshaped repeatedly.
Thermoset :: A heavily crosslinked polymer that does not melt once it has set.
Elastomer :: A lightly crosslinked polymer that recovers from very large strains.
Crosslink :: A covalent bond joining one polymer chain to another.
Ceramic :: An inorganic, non-metallic solid, usually hard, brittle and heat-resistant.
Composite :: A material made of two or more distinct materials that remain separate, such as a matrix and fibres.
Matrix :: The continuous material in a composite that surrounds the reinforcement.
Annealing :: Heating a metal and cooling it slowly to make it softer and more ductile.
Quenching :: Cooling a hot metal rapidly, for example in water or oil.
Tempering :: Reheating a quenched steel gently to regain toughness.

=== eqns
### Density of a composite
$$ \rho_c = V_f\rho_f + (1 - V_f)\rho_m $$
where $\rho_c$ = density of the composite, $V_f$ = volume fraction of fibres, $\rho_f$ = density of the fibres, $\rho_m$ = density of the matrix.
Use it for any composite without voids.

### Stiffness along the fibres
$$ E_c = V_fE_f + (1 - V_f)E_m $$
where $E_c$ = modulus of the composite along the fibres, $E_f$ = modulus of the fibres, $E_m$ = modulus of the matrix.
Use it when fibres and matrix stretch together.

### Percentage by mass
$$ w = \frac{m_X}{m_{total}}\times100 $$
where $w$ = percentage by mass, $m_X$ = mass of element X.
Use it to describe an alloy composition.

=== cards
What makes stainless steel stainless? :: Chromium (at least about 10.5%) forms a protective oxide layer.
Brass is an alloy of? :: Copper and zinc.
Bronze is an alloy of? :: Copper and tin.
Which polymers cannot be remelted? :: Thermosets.
Why is concrete reinforced with steel? :: Concrete is weak in tension; steel carries the tension.
What does annealing do? :: Makes a metal softer and more ductile.
Give a natural composite. :: Wood or bone.

=== why
Why is an alloy usually harder than the pure metal? :: Atoms of a different size distort the regular layers. The layers can no longer slide over each other as easily, so more stress is needed. :: different size; distort; slide
Why do thermosets char instead of melting? :: Their chains are joined by many covalent crosslinks. The chains cannot separate and flow, so heating eventually breaks the covalent bonds and the material decomposes. :: crosslink; cannot separate | cannot flow; decompos | break
Why is reinforced concrete better than concrete alone? :: Concrete is strong in compression but cracks easily in tension. Steel bars are strong in tension, so they carry the load where the beam is stretched. :: compression; tension; steel

=== mcq
Which is a composite?
* fibreglass
- brass
- polythene
- alumina
? Glass fibres stay separate inside a polymer matrix.

A polymer softens every time it is heated. It is
* a thermoplastic
- a thermoset
- a ceramic
- an epoxy
? Its chains are not crosslinked.

Toughened glass is stronger in bending because
* its surface is in compression
- it is crystalline
- it contains metal
- it has no surface
? Surface cracks must overcome the compression before they open.

After quenching, steel is tempered to
* reduce its brittleness
- make it as hard as possible
- melt it
- add carbon
? Gentle reheating gives back toughness for a little hardness.

=== tf
An alloy is the same as a composite. :: F :: In an alloy the elements mix at the atomic scale.
Ceramics are usually stronger in compression than in tension. :: T :: Compression closes cracks.
Rubber is a heavily crosslinked thermoset. :: F :: It is lightly crosslinked, so its chains can still uncoil.
CFRP is equally stiff in every direction. :: F :: It is much stiffer along the fibres.

=== short
Compare the behaviour of a thermoplastic and a thermoset when heated, and explain the difference. [4]
ms: A thermoplastic softens and can be remoulded ✓ | A thermoset does not soften much and eventually chars ✓ | Thermoplastic chains are held by weak intermolecular forces ✓ | Thermoset chains are joined by covalent crosslinks ✓
kw: softens; char | does not melt; intermolecular; crosslink

Give two properties that make CFRP suitable for aircraft wings and one drawback. [3]
ms: High stiffness (or strength) for its weight ✓ | Does not corrode like metal, or resists fatigue ✓ | Expensive, or weak across the fibres, or hard to inspect and repair ✓
kw: low density | stiff | strong; corrode | fatigue; expensive | weak across | repair

=== derivs
### Density of a composite
start: A composite of volume $V$ contains fibres of volume $V_fV$.
1. Mass of fibres: $\rho_fV_fV$.
2. Mass of matrix: $\rho_m(1-V_f)V$.
3. Total mass: $[V_f\rho_f + (1-V_f)\rho_m]V$.
4. Divide by the volume $V$.
goal: $\rho_c = V_f\rho_f + (1-V_f)\rho_m$

=== order
### Making a tough steel tool
- Shape the steel while it is soft
- Heat it until it is red hot
- Quench it in water or oil
- Clean the surface
- Reheat gently to temper it
- Let it cool

=== oddone
polythene; nylon; PVC; epoxy :: epoxy :: It is a thermoset; the others are thermoplastics.
brass; bronze; steel; fibreglass :: fibreglass :: It is a composite; the others are alloys.

=== classify
### Which family? :: metal; polymer; ceramic; composite
brass :: metal
nylon :: polymer
alumina :: ceramic
CFRP :: composite
silicon carbide :: ceramic
plywood :: composite
duralumin :: metal
epoxy :: polymer

=== cause
Chromium is added to steel :: A thin oxide layer protects it from rusting
A metal is hammered cold :: It becomes harder and less ductile
Rubber is heavily crosslinked with sulfur :: It becomes hard and rigid
The layers of plywood are crossed :: It is strong in both directions

=== mistakes
Alloys are harder because the bonds are stronger. :: The main reason is that different-sized atoms stop layers sliding.
All plastics can be recycled by melting. :: Thermosets cannot be remelted.
Quenched steel is ready to use. :: It is usually too brittle; it needs tempering.

=== spec
### Families of materials
- Describe the typical properties of metals, polymers, ceramics and composites.
- Explain alloy hardening with layers and atom size.
- Compare thermoplastics, thermosets and elastomers.
- Explain why ceramics are brittle and how glass is toughened.
- Describe cold working, annealing, quenching and tempering.

=== teach
Explain to a friend why a bike frame can be made of steel, aluminium or carbon fibre, and what each choice trades away.

=== walk
### Density of a racing panel
q: A CFRP panel is 60% carbon fibre (1800 kg m⁻³) and 40% epoxy (1200 kg m⁻³) by volume. How does its density compare with aluminium (2700 kg m⁻³)?
1. Which rule applies? :: Volumes add, so $\rho_c = V_f\rho_f + (1-V_f)\rho_m$.
2. Substitute. :: $\rho_c = 0.60\times1800 + 0.40\times1200 = 1560$ kg m⁻³.
3. Compare. :: $1560/2700 = 0.58$, so it has 58% of the density.
ans: 1560 kg m⁻³, about 42% less dense than aluminium

=== explain
Prince Rupert's drops and toughened glass both have surfaces in compression. Explain how a compressed surface makes glass harder to break. [3]
ms: Glass breaks when tension opens tiny surface cracks ✓ | A surface in compression holds these cracks closed ✓ | An applied tension must first cancel the compression before a crack can grow ✓

%%%% 6
=== meta
title: Choosing materials
short: Choosing materials
oneline: A good choice comes from turning the job into limits and a performance index, then comparing materials on a chart.
sources: A-level Design & Technology and Engineering content, extended with the standard materials-selection method taught in first-year engineering
reading: try the Materials Chart lab; MIL-HDBK-5J for design values of aerospace alloys
needs: 2, 3, 5

=== source
## 6.1 Function, limits, objective
Start by asking what the part must **do** (carry a load, conduct heat), which **limits** it must meet (does not melt, does not break, safe with food), and what should be made as small or large as possible: the **objective** (mass, cost, carbon footprint). First screen out materials that fail a limit, then rank what is left.

## 6.2 Specific properties
For anything that moves, weight matters. The **specific stiffness** is $E/\rho$ and the **specific strength** is $\sigma/\rho$. Steel, aluminium, titanium and magnesium all have nearly the same specific stiffness, about 25–27 MJ kg⁻¹. That is why swapping steel for aluminium does not save weight in a simple tie rod designed for stiffness.

## 6.3 Performance indices
Different shapes give different best combinations. For a light, stiff **tie** (pulled) maximise $E/\rho$. For a light, stiff **beam** (bent) with a cross-section that can grow in both directions, maximise $E^{1/2}/\rho$. For a light, stiff **panel**, maximise $E^{1/3}/\rho$. The lower the power on $E$, the more a low density helps, so aluminium, wood and CFRP win for beams and panels.

> [!example] Steel or aluminium for a light, stiff beam?
> With $E$ in GPa and $\rho$ in Mg m⁻³: steel $\sqrt{210}/7.85 = 1.85$; aluminium $\sqrt{70}/2.7 = 3.10$. The aluminium beam is lighter for the same stiffness.

## 6.4 Factor of safety
The **factor of safety** is the failure stress divided by the working stress. It allows for uncertain loads, flaws, wear and variation between batches. Typical values run from about 1.5 in aircraft, where weight matters and loads are well known, to 5 or more for lifting gear.

## 6.5 Cost, life cycle and the environment
The cheapest material per kilogram is not always the cheapest part. Compare **cost per part**, including making it. A **life-cycle assessment** adds up the effects of extracting, making, using and disposing of a product. Recycling aluminium takes only about 5% of the energy needed to make it from ore. For a car most of the energy is used while driving, so light materials can pay back their extra manufacturing energy.

=== simple
> [!oneline] In one sentence
> Write down what the part must do, throw out materials that can't, then rank the rest by the right combination of properties.

You would not make a hammer from glass or a window from steel. Good engineers do the same thing with numbers: they turn the job into a short formula and pick the material with the highest score.

## The method (6.1)
- [[06 Definitions#Function|Function]], limits, objective.
- Screen first, then rank.

## Light and stiff (6.2–6.3)
- Tie: $E/\rho$. Beam: $E^{1/2}/\rho$. Panel: $E^{1/3}/\rho$.
- Steel, aluminium and titanium are nearly equal in $E/\rho$.

## Safety and the planet (6.4–6.5)
- [[06 Definitions#Factor of safety|Factor of safety]] = failure stress ÷ working stress.
- Count the whole [[06 Definitions#Life-cycle assessment|life cycle]], not just the making.

## Common mistakes
- Always choosing the strongest material.
- Using $E/\rho$ for a beam in bending.

## Links to related chapters
- [[05 Simple Notes|5 · Families of materials]]: typical properties.
- [[19 Simple Notes|19 · Fracture]]: when toughness is the limit.

=== defs
Function :: What a component must do, such as carry tension or conduct heat.
Constraint :: A limit that a material must meet to be considered at all.
Performance index :: The combination of material properties that should be maximised for a given job.
Specific stiffness :: Young modulus divided by density, $E/\rho$.
Specific strength :: Strength divided by density, $\sigma/\rho$.
Factor of safety :: The failure stress divided by the maximum working stress.
Life-cycle assessment :: An account of the environmental effects of a product from raw material to disposal.

=== eqns
### Specific stiffness
$$ M = \frac{E}{\rho} $$
where $M$ = performance index, $E$ = Young modulus, $\rho$ = density.
Use it for a light, stiff tie.

### Index for a light, stiff beam
$$ M = \frac{E^{1/2}}{\rho} $$
where $M$ = performance index.
Use it for bending when the section can grow in both directions.

### Index for a light, stiff panel
$$ M = \frac{E^{1/3}}{\rho} $$
where $M$ = performance index.
Use it for bending when only the thickness can change.

### Factor of safety
$$ S = \frac{\sigma_f}{\sigma_w} $$
where $S$ = factor of safety, $\sigma_f$ = failure stress, $\sigma_w$ = maximum working stress.
Use it to set the allowed stress.

=== cards
Index for a light, stiff tie? :: $E/\rho$.
Index for a light, stiff beam? :: $E^{1/2}/\rho$.
Index for a light, stiff panel? :: $E^{1/3}/\rho$.
What is a factor of safety? :: Failure stress ÷ working stress.
Energy saved by recycling aluminium? :: About 95%.
What are the four questions of selection? :: Function, constraints, objective, free variable.

=== why
Why is aluminium better than steel for a light, stiff beam but not for a tie? :: A beam's index is $E^{1/2}/\rho$, so the lower modulus counts for less and the low density wins. A tie's index is $E/\rho$, which is almost the same for both metals. :: square root | E^{1/2} | power; density; same
Why is a factor of safety needed? :: Loads may be higher than expected and materials vary from batch to batch. There may be hidden flaws, wear or corrosion, so the working stress is kept well below the failure stress. :: loads; vary | flaws | corrosion
Why is the strongest material not always the best choice? :: The job may be limited by stiffness, weight, toughness, cost or corrosion instead of strength. A strong material may also be brittle or hard to shape. :: stiffness | weight | cost; brittle | shape | toughness

=== mcq
Which index should be maximised for a light, stiff panel?
* $E^{1/3}/\rho$
- $E/\rho$
- $\sigma/\rho$
- $\rho/E$
? The free variable is the thickness, and stiffness varies as thickness cubed.

A rod fails at 400 MPa and works at 100 MPa. The factor of safety is
* 4
- 0.25
- 300
- 40 000
? $400/100$.

Steel and aluminium have nearly the same
* specific stiffness
- density
- Young modulus
- melting point
? Both are close to 26 MJ kg⁻¹.

A constraint in materials selection is
* a limit that must be met
- the quantity to minimise
- the shape of the part
- the cheapest option
? Materials that fail it are screened out.

=== tf
For a tie of fixed stiffness and length, the lightest material has the highest $E/\rho$. :: T :: Mass is proportional to $\rho/E$.
The factor of safety is less than 1 in a safe design. :: F :: It must be greater than 1.
Recycling aluminium uses more energy than making it from ore. :: F :: It uses about 5% as much.
Wood has a competitive $E^{1/2}/\rho$. :: T :: Its low density makes up for its low modulus.

=== short
A tie rod must be as light as possible for a given stiffness. Show why $E/\rho$ should be maximised. [3]
ms: Stiffness $k = EA/L$ so $A = kL/E$ ✓ | Mass $m = \rho AL = \rho kL^2/E$ ✓ | $k$ and $L$ are fixed, so minimum mass needs maximum $E/\rho$ ✓
kw: EA/L; ρ; E/ρ

State two reasons why lifting equipment has a larger factor of safety than an aircraft wing. [2]
ms: Loads on lifting gear are less well known (shock loads, misuse) ✓ | Extra weight matters much less than in an aircraft ✓
kw: loads | shock; weight

=== derivs
### Index for a light, stiff tie
start: Stiffness of a tie, $k = \frac{EA}{L}$.
1. Rearrange for the free variable: $A = \frac{kL}{E}$.
2. Mass is $m = \rho AL$.
3. Substitute $A$: $m = kL^2\cdot\frac{\rho}{E}$.
4. $k$ and $L$ are fixed, so mass is least when $\rho/E$ is least.
goal: Maximise $M = E/\rho$

### Index for a light, stiff square beam
start: Bending stiffness is proportional to $EI$, with $I = \frac{b^4}{12}$ and $A = b^2$.
1. So $I = A^2/12$ and stiffness $S \propto EA^2$.
2. Rearrange: $A \propto (S/E)^{1/2}$.
3. Mass is $m = \rho AL$.
4. Substitute: $m \propto \frac{\rho}{E^{1/2}}$ for fixed $S$ and $L$.
goal: Maximise $M = E^{1/2}/\rho$

=== order
### Selecting a material
- State the function of the part
- List the constraints
- Choose the objective, such as least mass
- Screen out materials that fail a constraint
- Rank the rest with a performance index
- Check cost, making and past experience

=== oddone
low cost; low mass; low carbon footprint; melting point above 500 °C :: melting point above 500 °C :: It is a constraint; the others are objectives.
$E/\rho$; $E^{1/2}/\rho$; $E^{1/3}/\rho$; $\rho V$ :: $\rho V$ :: It is a mass; the others are performance indices.

=== classify
### Constraint or objective? :: constraint; objective
must not melt below 300 °C :: constraint
as light as possible :: objective
must be food safe :: constraint
as cheap as possible :: objective
must be an electrical insulator :: constraint
smallest carbon footprint :: objective

=== cause
A beam's section can grow in both directions :: The index becomes $E^{1/2}/\rho$
Loads on a part are poorly known :: A larger factor of safety is used
A car is made lighter :: It uses less energy while driving
A material fails a constraint :: It is removed before ranking

=== mistakes
Aluminium is stiffer than steel because aircraft use it. :: Its modulus is one third of steel's; it wins on $E^{1/2}/\rho$.
A factor of safety of 2 means the part lasts twice as long. :: It means the failure stress is twice the working stress.
The best material is the one with the best single property. :: It depends on a combination set by the job.

=== spec
### Materials selection
- Turn a design brief into function, constraints and objective.
- Use specific stiffness and specific strength.
- Derive and use indices for ties, beams and panels.
- Calculate with factors of safety.
- Discuss life cycle, recycling and cost.

=== teach
Explain to a friend how you would choose a material for a bicycle frame, using function, constraints, objective and a performance index.

=== walk
### Allowed load
q: A steel rod with yield stress 250 MPa and area 80 mm² must have a factor of safety of 4. What is the largest safe load?
1. What working stress is allowed? :: $\sigma_w = 250/4 = 62.5$ MPa.
2. Put the area in useful units. :: $80$ mm², and 1 MPa = 1 N mm⁻².
3. Find the load. :: $F = \sigma_wA = 62.5\times80 = 5000$ N.
ans: 5.0 kN

=== explain
A company plans to replace the steel body of a car with aluminium. Discuss the effect on energy use over the whole life of the car. [4]
ms: Making aluminium from ore takes much more energy per kilogram than steel ✓ | A lighter body reduces the energy used when driving ✓ | Most of a car's lifetime energy has usually been used on the road, so there can be a net saving over a long life ✓ | Recycling the aluminium at the end recovers most of the manufacturing energy ✓
