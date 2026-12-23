%%%% 15
=== meta
title: Thermodynamics of phases
short: Phase thermodynamics
oneline: The stable state is the one with the lowest Gibbs free energy, and common tangents to free-energy curves generate phase diagrams.
sources: a typical second-year materials course
reading: Averill & Eldredge, chapter 18 (free energy); MIT 3.091 for the background chemistry
needs: 12

=== source
## 15.1 Gibbs free energy
At constant temperature and pressure a system moves towards the lowest **Gibbs free energy**, $G = H - TS$. A change can happen by itself if $\Delta G < 0$. At low temperature the enthalpy term wins and ordered, strongly bonded phases are stable. At high temperature the entropy term wins and disordered phases, such as liquids, are stable.

## 15.2 Melting and driving force
At the melting point $G_{solid} = G_{liquid}$, so $\Delta S_f = \frac{L}{T_m}$. For a small **undercooling** $\Delta T = T_m - T$, the driving force for freezing is $\Delta G_v \approx -\frac{L\,\Delta T}{T_m}$. This result is used throughout chapter 16.

> [!example] Driving force for freezing nickel
> $L = 2.35\times10^9$ J m⁻³, $T_m = 1728$ K, $\Delta T = 100$ K. $\Delta G_v = -\frac{2.35\times10^9\times100}{1728} = -1.4\times10^8$ J m⁻³.

## 15.3 Mixing: the ideal solution
Mixing raises the entropy. For mole fractions $x_A$ and $x_B$, $\Delta S_{mix} = -R(x_A\ln x_A + x_B\ln x_B)$, with a maximum of $R\ln2 = 5.76$ J mol⁻¹ K⁻¹ at 50:50. In an **ideal solution** $\Delta H_{mix} = 0$, so mixing always lowers $G$.

## 15.4 The regular solution
Real atoms have preferences. In a **regular solution** $\Delta H_{mix} = \Omega x_Ax_B$. If $\Omega < 0$ unlike atoms attract and the alloy tends to order. If $\Omega > 0$ like atoms cluster, and below a critical temperature $T_c = \frac{\Omega}{2R}$ the alloy separates into two phases: a **miscibility gap**.

## 15.5 Common tangents
Plot $G$ against composition for each phase. Where two curves share a **common tangent**, the tangent points are the compositions of the two phases in equilibrium. There, each component has the same **chemical potential** in both phases. Repeating this at each temperature draws the phase diagram. Three curves touching one tangent give a eutectic.

## 15.6 Spinodal decomposition
Inside a miscibility gap, where $\frac{\partial^2G}{\partial x^2} < 0$, any small fluctuation lowers the free energy, so the alloy unmixes everywhere at once with no nucleation barrier. This is **spinodal decomposition**. Between the spinodal and the edge of the gap, nucleation is needed.

=== simple
> [!oneline] In one sentence
> Nature balances strong bonds against disorder, and temperature decides which one wins.

Think of a tidy bedroom and a messy one. Tidy takes effort but has everything in its best place (low energy); messy has far more ways to be (high entropy). Heat favours the mess. Materials choose solid or liquid, mixed or separate, by the same trade-off.

## Free energy (15.1–15.2)
- $G = H - TS$; the lowest $G$ is stable.
- [[15 Definitions#Undercooling|Undercooling]] gives a driving force $L\Delta T/T_m$.

## Mixing (15.3–15.4)
- Ideal: entropy only, always mixes.
- $\Omega > 0$: like atoms cluster, a [[15 Definitions#Miscibility gap|miscibility gap]] below $T_c = \Omega/2R$.

## Building diagrams (15.5–15.6)
- [[15 Definitions#Common tangent|Common tangent]] = compositions in equilibrium.
- [[15 Definitions#Spinodal decomposition|Spinodal]]: unmixing with no barrier.

## Common mistakes
- Thinking the lowest point of each curve gives the equilibrium compositions: the tangent points do.
- Forgetting that $\ln x$ is negative, so $\Delta S_{mix}$ is positive.

## Links to related chapters
- [[12 Simple Notes|12 · Phase diagrams]]: the maps these curves draw.
- [[16 Simple Notes|16 · Nucleation and growth]]: how fast the change happens.

=== defs
Gibbs free energy :: The quantity $G = H - TS$ that is lowest at equilibrium at constant temperature and pressure.
Undercooling :: The amount by which a phase is cooled below its equilibrium transformation temperature.
Latent heat :: The enthalpy change of a phase transformation such as melting.
Ideal solution :: A solution in which the enthalpy of mixing is zero.
Regular solution :: A solution with $\Delta H_{mix} = \Omega x_Ax_B$ and ideal entropy of mixing.
Miscibility gap :: A range of temperature and composition in which a single solution splits into two.
Common tangent :: The straight line touching two free-energy curves, whose contact points give the equilibrium compositions.
Chemical potential :: The change in free energy per mole of a component added at constant temperature, pressure and other amounts.
Spinodal decomposition :: Unmixing without a nucleation barrier, where the free-energy curve is concave down.

=== eqns
### Gibbs free energy
$$ \Delta G = \Delta H - T\Delta S $$
where $\Delta G$ = change in Gibbs free energy, $\Delta H$ = enthalpy change, $\Delta S$ = entropy change, $T$ = absolute temperature.
Use it to decide whether a change is favourable.

### Driving force at small undercooling
$$ \Delta G_v = -\frac{L\,\Delta T}{T_m} $$
where $\Delta G_v$ = free energy change per unit volume, $L$ = latent heat per unit volume, $\Delta T$ = undercooling, $T_m$ = melting temperature.
Use it when $\Delta T$ is small compared with $T_m$.

### Ideal entropy of mixing
$$ \Delta S_{mix} = -R(x_A\ln x_A + x_B\ln x_B) $$
where $\Delta S_{mix}$ = molar entropy of mixing, $x_A$ = mole fraction of A.
Use it for ideal and regular solutions.

### Regular solution
$$ \Delta G_{mix} = \Omega x_Ax_B + RT(x_A\ln x_A + x_B\ln x_B) $$
where $\Omega$ = interaction parameter, $R$ = gas constant.
Use it to predict clustering or ordering.

### Critical temperature of a miscibility gap
$$ T_c = \frac{\Omega}{2R} $$
where $T_c$ = temperature above which the solution is single phase.
Use it for a symmetrical regular solution with $\Omega > 0$.

=== cards
Condition for equilibrium at constant $T$ and $P$? :: $G$ is a minimum.
Entropy of fusion? :: $\Delta S_f = L/T_m$.
Maximum ideal entropy of mixing? :: $R\ln2 = 5.76$ J mol⁻¹ K⁻¹.
What does $\Omega > 0$ mean? :: Like atoms prefer each other: clustering.
What do common tangent points give? :: The compositions of the phases in equilibrium.
What defines the spinodal? :: $\partial^2G/\partial x^2 = 0$.
Critical temperature of a regular solution? :: $T_c = \Omega/2R$.

=== why
Why do solids melt when heated? :: The liquid has higher enthalpy but also higher entropy. As temperature rises the $-TS$ term grows until the liquid has the lower free energy. :: entropy; TS | T; free energy
Why is a single tangent used to find equilibrium compositions rather than the minima of the curves? :: At equilibrium each component must have the same chemical potential in both phases. Chemical potentials are the intercepts of the tangent, so both phases must lie on the same tangent line. :: chemical potential; same tangent | same
Why does spinodal decomposition need no nucleation? :: Where the free-energy curve is concave down, any small change in composition lowers the total free energy. There is no barrier, so fluctuations grow by themselves. :: concave | second derivative; lowers; no barrier

=== mcq
At the melting point
* solid and liquid have equal free energy
- solid and liquid have equal entropy
- $\Delta H = 0$
- the liquid has lower enthalpy
? $\Delta G = 0$, so $\Delta H = T_m\Delta S$.

In a regular solution with $\Omega < 0$
* unlike neighbours are favoured
- like atoms cluster
- the atoms cannot mix
- the entropy of mixing is zero
? This leads to ordering.

Doubling the undercooling
* doubles the driving force
- halves the driving force
- leaves it unchanged
- quadruples it
? $\Delta G_v \propto \Delta T$.

A common tangent touching three free-energy curves corresponds to
* a eutectic (three-phase) temperature
- a single phase
- the critical point
- the boiling point
? Three phases are in equilibrium.

=== tf
A reaction with $\Delta G < 0$ must happen quickly. :: F :: Thermodynamics gives direction, not speed.
The ideal entropy of mixing is always positive. :: T :: The logarithms of fractions are negative.
Diamond is unstable relative to graphite at room temperature and pressure. :: T :: It is metastable because the change is extremely slow.
Above $T_c$ a regular solution with $\Omega > 0$ is single phase. :: T :: Entropy wins.

=== short
Calculate the ideal molar entropy of mixing for an alloy with $x_B = 0.25$. [2]
ms: $-8.314(0.75\ln0.75 + 0.25\ln0.25)$ ✓ | $4.68$ J mol⁻¹ K⁻¹ ✓
kw: 0.75 ln; 4.68

A regular solution has $\Omega = 20$ kJ mol⁻¹. Find the temperature above which it is a single phase at all compositions. [2]
ms: $T_c = \frac{20\,000}{2\times8.314}$ ✓ | $T_c = 1200$ K ✓
kw: Ω/2R | 2 × 8.314; 1200 | 1203

=== derivs
### Driving force at small undercooling
start: $\Delta G = \Delta H - T\Delta S$ for freezing.
1. At $T_m$, $\Delta G = 0$, so $\Delta S = \Delta H/T_m$.
2. Assume $\Delta H$ and $\Delta S$ do not vary much near $T_m$.
3. Then $\Delta G = \Delta H\left(1 - \frac T{T_m}\right) = \Delta H\frac{T_m - T}{T_m}$.
4. For freezing $\Delta H = -L$.
goal: $\Delta G_v = -\frac{L\Delta T}{T_m}$

### Critical temperature of a regular solution
start: $\Delta G_{mix} = \Omega x(1-x) + RT[x\ln x + (1-x)\ln(1-x)]$.
1. First derivative: $\Omega(1-2x) + RT\ln\frac{x}{1-x}$.
2. Second derivative: $-2\Omega + \frac{RT}{x(1-x)}$.
3. The spinodal is where this is zero: $T = \frac{2\Omega x(1-x)}{R}$.
4. This is largest at $x = \frac12$.
goal: $T_c = \frac{\Omega}{2R}$

=== order
### Building a phase diagram from free energy
- Choose a temperature
- Draw the free-energy curve of each phase
- Find the common tangents
- Read off the tangent-point compositions
- Repeat at other temperatures
- Join the points to make the phase boundaries

=== oddone
$H$; $S$; $G$; $D$ :: $D$ :: The diffusion coefficient is kinetic; the others are thermodynamic quantities.

=== classify
### Sign of the interaction parameter $\Omega$ :: positive; negative
like atoms cluster :: positive
ordered compound forms :: negative
miscibility gap at low temperature :: positive
heat given out on mixing :: negative
spinodal decomposition possible :: positive
unlike neighbours preferred :: negative

=== cause
The temperature rises :: The entropy term becomes more important
A liquid is cooled just below its melting point :: There is a small driving force to freeze
$\Omega$ is large and positive :: The alloy separates into two phases at low temperature
A composition fluctuation occurs inside the spinodal :: It grows by itself

=== mistakes
A negative $\Delta G$ means the change will be fast. :: It means it is favourable; the rate depends on kinetics.
The equilibrium phases sit at the minimum of each $G$ curve. :: They sit at the common-tangent points.
Ideal solutions release heat on mixing. :: $\Delta H_{mix} = 0$ for an ideal solution.

=== spec
### Thermodynamics
- Use $G = H - TS$ to discuss phase stability.
- Calculate driving forces for transformation.
- Use ideal and regular solution models.
- Construct equilibrium with common tangents.
- Explain miscibility gaps and spinodal decomposition.

=== teach
Explain to a friend how free-energy curves and a ruler (the common tangent) can produce a phase diagram.

=== walk
### Free energy of a regular solution
q: For $\Omega = 12$ kJ mol⁻¹ find $\Delta G_{mix}$ at $x = 0.5$ and 600 K. Is the alloy stable as a single phase?
1. Find the enthalpy term. :: $\Omega x(1-x) = 12\,000\times0.25 = 3000$ J mol⁻¹.
2. Find the entropy term. :: $RT\times(-\ln2) = -8.314\times600\times0.693 = -3458$ J mol⁻¹.
3. Add. :: $\Delta G_{mix} = -458$ J mol⁻¹.
4. Compare with the critical temperature. :: $T_c = 12\,000/(2\times8.314) = 722$ K, and 600 K is below it.
ans: −458 J mol⁻¹; negative, but not stable as one phase because $T < T_c$, so it separates

=== explain
Tin changes slowly from metallic white tin to crumbly grey tin below 13 °C. Explain why it happens at low temperature and why it is often not seen. [4]
ms: Grey tin has the lower enthalpy because of its stronger directional bonding ✓ | White tin has the higher entropy ✓ | Below 13 °C the enthalpy term wins, so grey tin has the lower free energy ✓ | The transformation is slow because nucleation is difficult and atomic movement is slow when cold ✓

%%%% 16
=== meta
title: Nucleation, growth and transformation kinetics
short: Nucleation and growth
oneline: New phases must first overcome a surface-energy barrier to nucleate, then grow at a rate set by diffusion, giving C-shaped transformation curves.
sources: a typical second-year materials course
reading: DoITPoMS packages on solidification and phase transformations; Bhadeshia's teaching pages
needs: 10, 15

=== source
## 16.1 The nucleation barrier
A small sphere of new phase gains volume free energy but must pay for its surface: $\Delta G = \frac43\pi r^3\Delta G_v + 4\pi r^2\gamma$, with $\Delta G_v$ negative. The curve has a maximum at the **critical radius** $r^* = -\frac{2\gamma}{\Delta G_v}$, of height $\Delta G^* = \frac{16\pi\gamma^3}{3\Delta G_v^2}$. Clusters smaller than $r^*$ shrink; larger ones grow. Because $\Delta G_v \propto \Delta T$, more undercooling gives a smaller radius and a much lower barrier.

> [!example] Critical radius
> $\gamma = 0.25$ J m⁻² and $\Delta G_v = -1.4\times10^8$ J m⁻³. $r^* = \frac{2\times0.25}{1.4\times10^8} = 3.6$ nm.

## 16.2 Heterogeneous nucleation
In practice nuclei form on mould walls, impurities, grain boundaries or dislocations, which supply part of the surface. The critical radius is unchanged but the barrier is multiplied by $S(\theta) = \frac14(2+\cos\theta)(1-\cos\theta)^2$, where $\theta$ is the wetting angle. Foundries add **inoculants** (grain refiners) such as TiB₂ to aluminium to give many nuclei and fine grains.

## 16.3 Solidification structures
A casting often has a fine **chill zone** at the wall, **columnar** grains growing inwards against the heat flow, and an **equiaxed** centre. In alloys, solute builds up ahead of the freezing front. If the liquid there is below its own freezing temperature (**constitutional undercooling**) the front breaks up into tree-like **dendrites**. The secondary arm spacing gets smaller with faster cooling.

## 16.4 Overall rate
The fraction transformed at constant temperature often follows the **Avrami** equation, $y = 1 - \exp(-kt^n)$. The curve is S-shaped. The exponent $n$, usually 1–4, depends on how nuclei form and on the shape of growth.

## 16.5 TTT diagrams
Just below the equilibrium temperature the driving force is small, so nucleation is slow. Far below it, diffusion is slow. In between the change is fastest. Plotting start and finish times against temperature gives **C-curves**: a time–temperature–transformation (**TTT**) diagram. A **CCT** diagram does the same for continuous cooling.

## 16.6 Transformations without diffusion
If cooling misses the nose of the C-curve, some alloys transform by **shear**: atoms move together by less than one atomic spacing. This is a **martensitic** transformation. It is very fast, keeps the composition unchanged, and the amount depends on temperature, not time.

## 16.7 Coarsening
After a transformation, large particles grow while small ones dissolve, to cut the total interface: **Ostwald ripening**. For diffusion control $\bar r^3 - \bar r_0^3 = Kt$.

=== simple
> [!oneline] In one sentence
> Starting is the hard part: a new phase has to reach a critical size before it can grow by itself.

Soap bubbles, raindrops and frost all begin with a tiny seed. If the seed is too small, its surface costs more than its inside gains, so it vanishes. Get past a critical size and it keeps growing. That is why clean water can be cooled well below 0 °C without freezing.

## Nucleation (16.1–16.2)
- $r^* = 2\gamma/|\Delta G_v|$: smaller with more undercooling.
- [[16 Definitions#Heterogeneous nucleation|Heterogeneous]] sites lower the barrier.

## Freezing metals (16.3)
- Chill, columnar, equiaxed zones; [[16 Definitions#Dendrite|dendrites]] in alloys.

## Speed (16.4–16.7)
- $y = 1 - e^{-kt^n}$.
- [[16 Definitions#TTT diagram|TTT]] C-curves: fastest in the middle.
- [[16 Definitions#Martensitic transformation|Martensite]]: shear, no diffusion.
- [[16 Definitions#Ostwald ripening|Coarsening]]: big particles eat small ones.

## Common mistakes
- Saying heterogeneous nucleation has a smaller critical radius: the radius is the same, the volume is smaller.
- Thinking lower temperature always means faster transformation.

## Links to related chapters
- [[17 Simple Notes|17 · Steels]]: TTT diagrams at work.
- [[15 Simple Notes|15 · Thermodynamics]]: where the driving force comes from.

=== defs
Nucleation :: The formation of the first stable particles of a new phase.
Critical radius :: The size above which a nucleus lowers its free energy by growing.
Homogeneous nucleation :: Nucleation at random within a uniform parent phase.
Heterogeneous nucleation :: Nucleation on an existing surface or defect, which lowers the barrier.
Inoculant :: Particles added to a melt to give many nucleation sites and fine grains.
Dendrite :: A tree-shaped crystal that grows into undercooled liquid.
Constitutional undercooling :: Undercooling ahead of a freezing front caused by rejected solute.
Avrami equation :: The equation $y = 1 - \exp(-kt^n)$ for fraction transformed at constant temperature.
TTT diagram :: A plot of the times for a transformation to start and finish at each constant temperature.
Martensitic transformation :: A diffusionless change of crystal structure by coordinated shear.
Ostwald ripening :: The growth of large particles at the expense of small ones, driven by interface energy.

=== eqns
### Critical radius
$$ r^* = -\frac{2\gamma}{\Delta G_v} = \frac{2\gamma T_m}{L\,\Delta T} $$
where $r^*$ = critical radius, $\gamma$ = interface energy, $\Delta G_v$ = free energy change per unit volume, $L$ = latent heat per unit volume.
Use it for homogeneous or heterogeneous nucleation.

### Nucleation barrier
$$ \Delta G^* = \frac{16\pi\gamma^3}{3\,\Delta G_v^2} $$
where $\Delta G^*$ = energy barrier for homogeneous nucleation, $\gamma$ = interface energy.
Use it for a spherical nucleus.

### Avrami equation
$$ y = 1 - \exp(-kt^n) $$
where $y$ = fraction transformed, $k$ = rate constant, $t$ = time, $n$ = Avrami exponent.
Use it at constant temperature.

### Coarsening
$$ \bar r^3 - \bar r_0^3 = Kt $$
where $\bar r$ = mean particle radius, $\bar r_0$ = starting mean radius, $K$ = coarsening rate constant.
Use it when diffusion through the matrix controls growth.

### Nucleation rate
$$ I = I_0\exp\left(-\frac{\Delta G^* + Q}{kT}\right) $$
where $I$ = nucleation rate, $Q$ = activation energy for atomic movement, $k$ = Boltzmann constant.
Use it to explain why the rate peaks at an intermediate temperature.

=== cards
What happens to a cluster smaller than $r^*$? :: It shrinks (redissolves).
Effect of undercooling on $r^*$? :: More undercooling, smaller $r^*$.
How does heterogeneous nucleation help? :: It lowers the energy barrier.
What is an inoculant for? :: Many nuclei and fine grains.
Shape of the Avrami curve? :: S-shaped (sigmoidal).
Why is a TTT curve C-shaped? :: Slow nucleation at high $T$, slow diffusion at low $T$.
What is Ostwald ripening? :: Large particles grow while small ones dissolve.

=== why
Why does a TTT curve have a C shape? :: Near the equilibrium temperature the driving force is small, so nucleation is slow. At low temperatures diffusion is slow. The transformation is fastest in between. :: driving force; diffusion; between
Why do castings usually nucleate on the mould wall or on particles? :: An existing surface replaces part of the new interface. This lowers the energy barrier, so nucleation needs far less undercooling. :: surface | interface; barrier; undercooling
Why do fine precipitates coarsen when an alloy is kept hot? :: Small particles have more interface per unit volume and a higher solubility around them. Solute diffuses from small to large particles, which reduces the total interface energy. :: interface; diffus; energy

=== mcq
If the undercooling is doubled, the critical radius
* halves
- doubles
- is unchanged
- falls to a quarter
? $r^* \propto 1/\Delta T$.

If the undercooling is doubled, the homogeneous barrier $\Delta G^*$
* falls to a quarter
- halves
- doubles
- is unchanged
? $\Delta G^* \propto 1/\Delta T^2$.

Martensitic transformations are
* diffusionless
- controlled by carbon diffusion
- very slow
- only found above the eutectoid
? Atoms move together by shear.

TiB₂ is added to molten aluminium to
* refine the grain size
- raise the melting point
- remove hydrogen
- form dendrites
? It supplies nucleation sites.

=== tf
A larger undercooling always gives a faster transformation. :: F :: At low temperature slow diffusion takes over.
Heterogeneous nucleation has the same critical radius as homogeneous. :: T :: Only the volume, and so the barrier, is smaller.
Faster cooling gives finer dendrite arms. :: T :: There is less time for coarsening.
Pure water always freezes at 0 °C. :: F :: Clean droplets can be undercooled to nearly −40 °C.

=== short
For a metal $\gamma = 0.20$ J m⁻², $L = 1.0\times10^9$ J m⁻³ and $T_m = 1000$ K. Find $r^*$ at an undercooling of 50 K. [3]
ms: $|\Delta G_v| = \frac{1.0\times10^9\times50}{1000} = 5.0\times10^7$ J m⁻³ ✓ | $r^* = \frac{2\times0.20}{5.0\times10^7}$ ✓ | $r^* = 8.0$ nm ✓
kw: 5.0 × 10⁷; 8.0

Explain the purpose of adding grain refiners to a casting alloy. [2]
ms: They provide many sites for heterogeneous nucleation ✓ | giving fine equiaxed grains, which improves strength and toughness ✓
kw: heterogeneous | sites; fine

=== derivs
### Critical radius and barrier
start: $\Delta G(r) = \frac43\pi r^3\Delta G_v + 4\pi r^2\gamma$.
1. Differentiate: $\frac{d\Delta G}{dr} = 4\pi r^2\Delta G_v + 8\pi r\gamma$.
2. Set to zero at the maximum: $r\Delta G_v + 2\gamma = 0$.
3. So $r^* = -\frac{2\gamma}{\Delta G_v}$.
4. Substitute back into $\Delta G(r)$.
goal: $\Delta G^* = \frac{16\pi\gamma^3}{3\Delta G_v^2}$

### Finding the Avrami exponent from data
start: $y = 1 - \exp(-kt^n)$.
1. Rearrange: $1 - y = \exp(-kt^n)$.
2. Take logs: $-\ln(1-y) = kt^n$.
3. Take logs again: $\ln[-\ln(1-y)] = \ln k + n\ln t$.
4. Plot the left side against $\ln t$.
goal: The gradient is $n$ and the intercept is $\ln k$

=== order
### Freezing of an alloy casting
- Liquid cools below the liquidus
- Nuclei form on the mould wall
- Fine chill grains form
- Columnar dendrites grow inwards
- Equiaxed grains form in the centre
- The last solute-rich liquid freezes

=== oddone
mould wall; inclusion; grain boundary; perfect crystal interior :: perfect crystal interior :: It gives homogeneous nucleation; the others are heterogeneous sites.
pearlite growth; precipitation; Ostwald ripening; martensite formation :: martensite formation :: It is diffusionless.

=== classify
### Needs diffusion or not? :: diffusion; diffusionless
pearlite from austenite :: diffusion
martensite from austenite :: diffusionless
precipitation in Al–Cu :: diffusion
mechanical twinning :: diffusionless
Ostwald ripening :: diffusion
tetragonal to monoclinic zirconia :: diffusionless

=== cause
Undercooling increases :: The critical radius becomes smaller
Inoculants are added to a melt :: The casting has finer grains
Cooling misses the nose of the C-curve :: Martensite can form
An alloy is held hot for a long time :: Its precipitates coarsen

=== mistakes
Every cluster of new phase grows. :: Only those larger than $r^*$ do.
Transformations get faster and faster as temperature falls. :: Below the nose, slow diffusion slows them.
Martensite forms slowly by diffusion of iron. :: It forms almost instantly by shear.

=== spec
### Kinetics
- Derive the critical radius and barrier for homogeneous nucleation.
- Explain heterogeneous nucleation and grain refinement.
- Describe casting structures and dendrites.
- Use the Avrami equation.
- Explain and use TTT diagrams.
- Compare diffusional and martensitic transformations; describe coarsening.

=== teach
Explain to a friend why very clean water can stay liquid at −20 °C and freeze at once when a speck of dust falls in.

=== walk
### Time for 90% transformation
q: A transformation is 50% complete after 100 s with Avrami exponent $n = 3$. How long does 90% take?
1. Find $k$ from the 50% point. :: $k = \frac{-\ln0.5}{100^3} = 6.93\times10^{-7}$ s⁻³.
2. Rearrange for $t$ at $y = 0.90$. :: $t = \left(\frac{-\ln0.10}{k}\right)^{1/3}$.
3. Substitute. :: $t = \left(\frac{2.303}{6.93\times10^{-7}}\right)^{1/3} = (3.32\times10^6)^{1/3}$.
4. Evaluate. :: $t = 149$ s.
ans: About 150 s

=== explain
Explain why sand-cast aluminium usually has coarser grains and lower strength than the same alloy cast in a cold metal mould. [4]
ms: Sand conducts heat poorly so the casting cools slowly ✓ | The undercooling is small, so few nuclei form ✓ | Few nuclei give large grains and widely spaced dendrite arms ✓ | Large grains have less boundary to block dislocations, so the strength is lower ✓

%%%% 17
=== meta
title: Steels and heat treatment
short: Steels
oneline: By controlling carbon content and cooling rate, the same iron can be made soft and ductile or hard and strong.
sources: a typical second-year materials course, with free teaching material by H. K. D. H. Bhadeshia listed as further reading
reading: Bhadeshia's teaching pages (steels, martensite, bainite); try the Phase Diagram lab on Fe–C
needs: 11, 12, 16

=== source
## 17.1 Why steel is so adaptable
Iron changes from FCC to BCC on cooling. **Austenite** dissolves up to 2.14 wt% C; **ferrite** at most 0.022%. The carbon must go somewhere, and how much time it has decides the microstructure.

## 17.2 Pearlite and ferrite
Slow cooling of a hypoeutectoid steel gives ferrite and **pearlite**. Pearlite is lamellar: carbon diffuses sideways ahead of the growing layers. At lower transformation temperatures diffusion distances are shorter, so the lamellae are finer and the steel is harder.

## 17.3 Bainite
Between about 250 and 550 °C austenite can form **bainite**: fine plates of ferrite with tiny carbides. It is stronger than coarse pearlite and tougher than untempered martensite of similar strength.

## 17.4 Martensite
If austenite is cooled fast enough to miss the C-curve, it shears into **martensite**: a body-centred tetragonal (BCT) structure with carbon trapped in it. The trapped carbon strains the lattice strongly, and the fine structure is full of dislocations, so it is very hard but brittle. It starts to form at $M_s$ and finishes at $M_f$. The fraction depends only on how far below $M_s$ the steel is cooled: $f = 1 - \exp[-0.011(M_s - T)]$ (**Koistinen–Marburger**). More carbon lowers $M_s$, so high-carbon steel may keep some **retained austenite**.

## 17.5 Tempering
Reheating to about 150–650 °C lets carbon leave the martensite as fine carbides. Hardness falls and toughness rises. Some alloy steels lose toughness if held or slowly cooled through about 375–575 °C: **temper embrittlement**, caused by impurities such as P and Sb at grain boundaries.

## 17.6 Hardenability
**Hardenability** is how deep martensite forms, not how hard it is. Alloying elements such as Cr, Mo, Mn and Ni delay diffusion and shift the C-curves to longer times, so thick sections harden through. It is measured with the **Jominy** end-quench test. Maximum *hardness* depends almost only on the carbon content.

## 17.7 Stainless and structural steels
Stainless steels have at least about 10.5% Cr. **Austenitic** grades (such as 304: about 18% Cr, 8% Ni) are FCC, tough at low temperature and mostly non-magnetic. **Ferritic** ones are magnetic and cheaper. **Martensitic** ones can be hardened for knives. **Sensitisation** at about 500–800 °C forms chromium carbides at grain boundaries and leaves a chromium-poor zone that corrodes; low-carbon or titanium-stabilised grades avoid it. **HSLA** steels gain strength from very fine grains and small amounts of Nb, V or Ti.

## 17.8 Weldability
Carbon and alloy content raise the risk of hard martensite and cracking near a weld. The **carbon equivalent** is $CE = C + \frac{Mn}{6} + \frac{Cr+Mo+V}{5} + \frac{Ni+Cu}{15}$ in wt%. Above roughly 0.4, precautions such as preheating are usual.

=== simple
> [!oneline] In one sentence
> Cool steel slowly and carbon finds its place, giving soft steel; cool it fast and carbon gets trapped, giving hard steel.

A blacksmith heats a blade red hot, plunges it into water and it comes out hard as glass, and about as brittle. Gentle reheating makes it tough. Those three steps, heat, quench, temper, are all about where the carbon atoms have time to go.

## Slow cooling (17.1–17.3)
- Ferrite + [[17 Definitions#Pearlite|pearlite]]: finer layers are harder.
- [[17 Definitions#Bainite|Bainite]]: strong and fairly tough.

## Fast cooling (17.4–17.5)
- [[17 Definitions#Martensite|Martensite]]: trapped carbon, very hard, brittle.
- [[17 Definitions#Tempering|Temper]] to regain toughness.

## Alloy steels (17.6–17.8)
- [[17 Definitions#Hardenability|Hardenability]] = depth of hardening.
- 304 stainless: 18% Cr, 8% Ni, FCC.
- High carbon equivalent = harder to weld.

## Common mistakes
- Mixing up hardness and hardenability.
- Saying martensite appears on the equilibrium phase diagram: it does not.

## Links to related chapters
- [[12 Simple Notes|12 · Phase diagrams]]: the Fe–C map.
- [[21 Simple Notes|21 · Corrosion]]: how stainless steel protects itself.

=== defs
Ferrite :: The BCC solid solution of carbon in iron, soft and ductile.
Austenite :: The FCC solid solution of carbon in iron, stable at high temperature.
Cementite :: The hard, brittle compound Fe₃C.
Pearlite :: A layered mixture of ferrite and cementite.
Bainite :: A fine mixture of ferrite plates and carbides formed between pearlite and martensite temperatures.
Martensite :: A hard, supersaturated body-centred tetragonal phase formed without diffusion by rapid cooling.
Tempering :: Reheating martensite so that carbides form and toughness improves.
Hardenability :: The ability of a steel to form martensite to a given depth.
Retained austenite :: Austenite that has not transformed on cooling to room temperature.
Sensitisation :: Loss of corrosion resistance in stainless steel when chromium carbides form at grain boundaries.
Carbon equivalent :: A single number that estimates the effect of all alloying elements on weldability.

=== eqns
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

=== cards
Crystal structure of martensite? :: Body-centred tetragonal.
What sets the maximum hardness of a steel? :: Its carbon content.
What does alloying do to the C-curves? :: Shifts them to longer times.
What test measures hardenability? :: The Jominy end-quench test.
Typical composition of 304 stainless? :: About 18% Cr and 8% Ni.
What is sensitisation? :: Chromium carbides at grain boundaries leave a chromium-poor zone.
Why temper martensite? :: To regain toughness.

=== why
Why is martensite so hard? :: Carbon is trapped in the lattice and distorts it strongly, which blocks dislocations. The structure is also very fine and has a high dislocation density. :: carbon; distort | strain; dislocation
Why does adding molybdenum allow thicker parts to be hardened? :: Molybdenum slows the diffusion needed to form pearlite and bainite, moving the C-curves to longer times. The slower cooling in the centre of a thick part can then still give martensite. :: slow; C-curve | longer times; centre
Why does high-carbon steel often contain retained austenite after quenching? :: Carbon lowers the martensite start and finish temperatures. If the finish temperature is below room temperature, some austenite does not transform. :: lowers; finish | Mf; room temperature

=== mcq
Hardenability is a measure of
* how deep martensite can form
- the maximum hardness
- the carbon content
- toughness
? Hardness itself depends mostly on carbon.

Which microstructure is not at equilibrium?
* martensite
- pearlite
- ferrite
- austenite at 900 °C
? It is a supersaturated, metastable phase.

304 stainless steel at room temperature is
* FCC
- BCC
- HCP
- BCT
? Nickel stabilises austenite.

Finer pearlite forms when
* transformation happens at a lower temperature
- cooling is very slow
- carbon is absent
- the steel is held at 1000 °C
? Diffusion distances are shorter.

=== tf
Martensite forms by diffusion of carbon. :: F :: It forms by shear with no diffusion.
Quenching a 0.05% C steel makes it as hard as a 0.6% C steel. :: F :: Hardness of martensite depends on carbon.
Tempering increases hardness in plain carbon steels. :: F :: It lowers hardness and raises toughness.
Austenitic stainless steels stay tough at very low temperature. :: T :: FCC metals have no ductile–brittle transition.

=== short
A steel has $M_s = 320$ °C and is quenched to 20 °C. Use the Koistinen–Marburger equation to find the fraction of martensite. [2]
ms: $f = 1 - \exp(-0.011\times300)$ ✓ | $f = 0.96$ ✓
kw: 300; 0.96

Calculate the carbon equivalent of a steel with 0.18% C, 1.20% Mn, 0.10% Cr and 0.15% Ni, and comment on its weldability. [3]
ms: $CE = 0.18 + 1.20/6 + 0.10/5 + 0.15/15$ ✓ | $CE = 0.41$ ✓ | It is about 0.4, so it can be welded, but preheating may be needed for thick sections ✓
kw: 0.20 | 1.20/6; 0.41; preheat | weld

=== derivs
### Lamellar spacing and undercooling
start: Pearlite growing with lamellar spacing $\lambda$ at undercooling $\Delta T$.
1. The driving force per unit volume is $\frac{\Delta H\Delta T}{T_E}$.
2. New interface per unit volume is $\frac2\lambda$, costing $\frac{2\gamma}{\lambda}$.
3. Growth needs the driving force to exceed the interface cost.
4. The minimum spacing is where they are equal.
goal: $\lambda_{min} = \frac{2\gamma T_E}{\Delta H\,\Delta T}$, so spacing falls as undercooling rises

=== order
### Making a quenched and tempered gear
- Machine the soft steel
- Heat until fully austenitic
- Hold so carbon is uniform
- Quench in oil to form martensite
- Temper at a chosen temperature
- Finish-grind the surfaces

=== oddone
pearlite; bainite; martensite; graphite :: graphite :: The others form directly from austenite in ordinary steels.
Cr; Mo; Mn; C :: C :: Carbon sets the hardness of martensite; the others mainly raise hardenability.

=== classify
### Cooling rate from austenite: slow, medium or fast? :: slow; medium; fast
coarse pearlite :: slow
martensite :: fast
fine pearlite :: medium
bainite in an alloy steel :: medium
furnace-annealed ferrite and pearlite :: slow
water-quenched structure :: fast

=== cause
Carbon content rises :: The martensite start temperature falls
Alloying elements are added :: The C-curves move to longer times
Stainless steel is held at 650 °C :: It may become sensitised
Martensite is reheated to 500 °C :: Carbides form and it becomes tougher

=== mistakes
Hardenability means how hard a steel can get. :: It means how deep it hardens.
Martensite is a region on the Fe–C phase diagram. :: It is metastable, so it appears only on TTT and CCT diagrams.
Stainless steel cannot rust. :: It can, if its chromium oxide film is damaged or starved of chromium.

=== spec
### Steels
- Describe ferrite, austenite, cementite, pearlite, bainite and martensite.
- Predict microstructures from TTT and CCT diagrams.
- Use the Koistinen–Marburger and $M_s$ equations.
- Explain tempering and hardenability.
- Compare types of stainless steel; explain sensitisation.
- Use carbon equivalent to judge weldability.

=== teach
Explain to a friend why quenching makes steel hard, why the smith then reheats it, and why a thick bar is harder to harden than a thin one.

=== walk
### How much austenite is left?
q: A steel has 0.90% C, 0.40% Mn and no other alloying. Estimate the retained austenite after quenching to 20 °C.
1. Estimate $M_s$. :: $539 - 423\times0.90 - 30.4\times0.40 = 146$ °C.
2. Find the cooling below $M_s$. :: $146 - 20 = 126$ °C.
3. Find the martensite fraction. :: $f = 1 - \exp(-0.011\times126) = 0.75$.
4. Subtract from 1. :: Retained austenite $= 0.25$.
ans: About 25%

=== explain
A 100 mm diameter bar of plain 0.4% C steel and one of 0.4% C steel with Cr, Ni and Mo are both oil quenched. Compare their hardness at the surface and at the centre. [4]
ms: Both have similar surface hardness, because martensite hardness depends on carbon ✓ | The centre of a thick bar cools more slowly than the surface ✓ | In plain carbon steel the centre transforms to ferrite and pearlite, so it is softer ✓ | Alloying delays these transformations, so the alloy steel can form martensite or bainite to a much greater depth ✓

%%%% 18
=== meta
title: Light alloys and superalloys
short: Light alloys and superalloys
oneline: Aluminium, titanium, magnesium and nickel alloys each rely on particular phases and precipitates to be light, strong or creep-resistant.
sources: a typical second-year materials course, with property ranges checked against MIL-HDBK-5J
reading: MIL-HDBK-5J, chapters 3 (aluminium), 4 (magnesium), 5 (titanium) and 6 (heat-resistant alloys)
needs: 11, 12

=== source
## 18.1 Aluminium alloys
Aluminium has a density of 2700 kg m⁻³, resists corrosion thanks to its oxide and is easily formed. **Non-heat-treatable** series are strengthened by cold work and solid solution: 1xxx (nearly pure), 3xxx (Mn), 5xxx (Mg). **Heat-treatable** series are age-hardened: 2xxx (Cu), 6xxx (Mg–Si), 7xxx (Zn–Mg). The **temper** code says how: T6 is solution-treated and artificially aged to peak strength; H means strain-hardened.

## 18.2 The ageing sequence
In Al–Cu the precipitates form in the order: **GP zones** → θ″ → θ′ → θ (Al₂Cu). Early ones are **coherent**: their planes match the matrix, which creates strain fields that block dislocations and lets dislocations cut them. Later ones are incoherent and coarse, so dislocations bow round them and strength falls. Peak strength is near the change from cutting to bowing.

## 18.3 Titanium alloys
Titanium (4500 kg m⁻³) is HCP α at room temperature and BCC β above 882 °C. Al and O stabilise α; V, Mo and Fe stabilise β. The workhorse **Ti–6Al–4V** is α + β, with strength around 900–1000 MPa, and is used in jet engine fans and hip implants. It is expensive because of the difficult **Kroll process** and because hot titanium absorbs oxygen and nitrogen.

## 18.4 Magnesium alloys
Magnesium (1740 kg m⁻³) is the lightest structural metal. Its HCP structure has few easy slip systems, so it is usually cast or hot-formed. AZ91 (Al and Zn) is a common casting alloy. Corrosion and flammability of fine chips are its weak points.

## 18.5 Nickel superalloys
Turbine blades work near 1000 °C under stress. Nickel superalloys have an FCC **γ** matrix with 60–70% of ordered **γ′** (Ni₃Al) precipitates that are coherent, so they resist coarsening. A dislocation cutting γ′ creates an **antiphase boundary**, so dislocations travel in pairs. Unusually, the yield strength of γ′ *rises* with temperature up to about 700–800 °C. Cr and Al protect against oxidation; W, Mo and Re slow diffusion.

## 18.6 Making blades better
**Directional solidification** removes grain boundaries across the load, and **single-crystal** blades have none at all, which greatly improves creep life. Internal cooling channels and ceramic **thermal barrier coatings** (yttria-stabilised zirconia) let the gas be hotter than the alloy could bear.

## 18.7 Copper alloys
Brasses (Cu–Zn) are easily formed; bronzes (Cu–Sn) resist wear and seawater; cupronickel resists marine corrosion. Cu–Be can be age-hardened to over 1200 MPa for springs and non-sparking tools; beryllium dust is toxic.

=== simple
> [!oneline] In one sentence
> Light metals and jet-engine alloys get their strength from tiny, well-matched particles that dislocations struggle to pass.

An aircraft is mostly aluminium (or carbon fibre), its engine fan is titanium, and its hottest blades are nickel. Each metal is chosen for what it does best, and each has its own trick for getting strong.

## Aluminium (18.1–18.2)
- 2xxx, 6xxx, 7xxx are [[18 Definitions#Heat-treatable alloy|heat-treatable]]; 5xxx is not.
- [[18 Definitions#GP zone|GP zones]] → θ″ → θ′ → θ.
- T6 = peak aged.

## Titanium and magnesium (18.3–18.4)
- Ti–6Al–4V: α + β, about 900–1000 MPa.
- Mg: lightest, but hard to form cold.

## Nickel (18.5–18.6)
- γ matrix + [[18 Definitions#Gamma prime|γ′]] (Ni₃Al).
- Single crystals have no grain boundaries to creep.

## Common mistakes
- Thinking all aluminium alloys can be age-hardened.
- Calling γ′ "gamma iron": it is Ni₃Al.

## Links to related chapters
- [[11 Simple Notes|11 · Strengthening]]: the principles.
- [[20 Simple Notes|20 · Fatigue and creep]]: why blades need them.

=== defs
Heat-treatable alloy :: An alloy that can be strengthened by precipitation hardening.
Temper designation :: A code such as T6 or H14 that gives the treatment of an aluminium alloy.
GP zone :: A tiny coherent cluster of solute atoms, the first stage of precipitation in Al–Cu.
Coherent precipitate :: A precipitate whose lattice planes are continuous with those of the matrix.
Gamma prime :: The ordered precipitate Ni₃Al that strengthens nickel superalloys.
Antiphase boundary :: A fault in an ordered crystal where the wrong atoms are neighbours.
Beta transus :: The temperature above which a titanium alloy is entirely β.
Superalloy :: An alloy, usually nickel-based, that keeps its strength close to its melting point.
Thermal barrier coating :: A ceramic layer that insulates a metal part from hot gas.

=== eqns
### Orowan stress for non-cut particles
$$ \Delta\tau = \frac{Gb}{L} $$
where $\Delta\tau$ = increase in shear strength, $G$ = shear modulus, $b$ = Burgers vector length, $L$ = gap between particles.
Use it for overaged alloys.

### Specific strength
$$ M = \frac{\sigma_y}{\rho} $$
where $M$ = specific strength, $\sigma_y$ = yield stress, $\rho$ = density.
Use it to compare alloys for light structures.

### Lattice misfit
$$ \delta = \frac{2(a_{\gamma'} - a_\gamma)}{a_{\gamma'} + a_\gamma} $$
where $\delta$ = lattice misfit, $a_{\gamma'}$ = lattice parameter of the precipitate, $a_\gamma$ = lattice parameter of the matrix.
Use it to judge how well precipitates resist coarsening.

=== cards
Which aluminium series are heat-treatable? :: 2xxx, 6xxx and 7xxx.
What does T6 mean? :: Solution treated and artificially aged to peak strength.
Ageing sequence in Al–Cu? :: GP zones → θ″ → θ′ → θ.
Most used titanium alloy? :: Ti–6Al–4V.
What is γ′? :: Ordered Ni₃Al.
Lightest structural metal? :: Magnesium.
Why single-crystal blades? :: No grain boundaries, so better creep resistance.

=== why
Why are turbine blades made as single crystals? :: At high temperature grain boundaries slide and let atoms diffuse quickly, which speeds up creep. A single crystal has no grain boundaries, so creep is slower. :: grain boundar; creep; slid | diffus
Why does γ′ resist coarsening so well? :: Its lattice nearly matches the nickel matrix, so the interface energy is very low. The driving force for coarsening is therefore small. :: match | coherent | misfit; interface energy; small
Why is magnesium hard to form at room temperature? :: It is HCP with few easy slip systems, mostly on the basal plane. It cannot meet the five independent systems needed for grains to deform together. :: HCP; few | basal; five

=== mcq
Which alloy series gets its main strength from age hardening?
* 7xxx
- 1xxx
- 3xxx
- 5xxx
? Zn–Mg precipitates.

Which element stabilises β titanium?
* vanadium
- aluminium
- oxygen
- nitrogen
? Al, O and N stabilise α.

γ′ in nickel superalloys is
* an ordered FCC-based phase, Ni₃Al
- a BCC iron phase
- a carbide
- an oxide coating
? It is coherent with the γ matrix.

An overaged 2xxx alloy is weaker because
* its precipitates are coarse and widely spaced
- the copper has evaporated
- its grains have vanished
- it has become a superalloy
? Dislocations bow between them easily.

=== tf
All aluminium alloys can be strengthened by ageing. :: F :: 1xxx, 3xxx and 5xxx cannot in the usual way.
Titanium is denser than aluminium. :: T :: 4500 against 2700 kg m⁻³.
γ′ gets stronger with temperature over some range. :: T :: Up to roughly 700–800 °C.
Welding a 6061-T6 part leaves its strength unchanged. :: F :: The heat overages or dissolves the precipitates near the weld.

=== short
Compare the specific strengths of Ti–6Al–4V (900 MPa, 4430 kg m⁻³) and 7075-T6 aluminium (500 MPa, 2800 kg m⁻³). [3]
ms: Ti: $900\times10^6/4430 = 2.03\times10^5$ J kg⁻¹ ✓ | Al: $500\times10^6/2800 = 1.79\times10^5$ J kg⁻¹ ✓ | Titanium is about 14% better, and keeps its strength to higher temperatures ✓
kw: 2.03 | 203; 1.79 | 179; better | higher

Explain why 6061-T6 is weaker near a weld. [2]
ms: The heat coarsens or dissolves the fine precipitates ✓ | so dislocations move more easily in the heat-affected zone ✓
kw: precipitate | coarsen | dissolve; dislocation

=== derivs
### Peak-aged particle size
start: Cutting stress rises with radius, $\tau_c = A\sqrt r$, and bowing stress falls, $\tau_b = B/r$ (fixed volume fraction).
1. Dislocations take the easier route, so the strength is the smaller of the two.
2. For small particles $\tau_c < \tau_b$: cutting, and strength rises with $r$.
3. For large particles $\tau_b < \tau_c$: bowing, and strength falls with $r$.
4. The peak is where $A\sqrt r = B/r$.
goal: $r_{peak} = (B/A)^{2/3}$

=== order
### Precipitation in Al–4% Cu during ageing
- Supersaturated solid solution
- GP zones
- θ″
- θ′
- θ (Al₂Cu)

=== oddone
2024; 6061; 7075; 5083 :: 5083 :: It is not heat-treatable; the others are age-hardened.
γ; γ′; Ni₃Al; Fe₃C :: Fe₃C :: It belongs to steels; the others are in nickel superalloys.

=== classify
### Match the use to the alloy :: aluminium; titanium; nickel; magnesium
fuselage skin :: aluminium
turbine blade :: nickel
hip implant :: titanium
light die-cast gearbox housing :: magnesium
drinks can :: aluminium
jet engine fan blade :: titanium

=== cause
An Al–Cu alloy is held too long at its ageing temperature :: θ forms and the strength drops
Aluminium is added to titanium :: The α phase is stabilised
Grain boundaries are removed from a blade :: Its creep life improves
A dislocation cuts through γ′ :: An antiphase boundary is created

=== mistakes
Aluminium does not oxidise. :: It oxidises at once, forming a thin protective film.
Titanium is used in aircraft because it is lighter than aluminium. :: It is denser; it is used for strength at higher temperature.
Superalloys are strong because they have very high melting points. :: Nickel melts at 1455 °C; the strength comes from γ′ and solid solution.

=== spec
### Non-ferrous alloys
- Know the aluminium series and temper codes.
- Explain the ageing sequence and coherence.
- Describe α and β titanium alloys.
- Explain the limits of magnesium alloys.
- Explain the strength of nickel superalloys and blade design.

=== teach
Explain to a friend why different metals are used in the wing, the fan and the hot end of a jet engine.

=== walk
### Particle spacing for a target strength
q: An aluminium alloy ($G = 26$ GPa, $b = 0.286$ nm) must gain 100 MPa of shear strength by Orowan bowing. What particle gap is needed?
1. Write the Orowan equation. :: $\Delta\tau = Gb/L$.
2. Rearrange. :: $L = Gb/\Delta\tau$.
3. Substitute. :: $L = \frac{26\times10^9\times0.286\times10^{-9}}{100\times10^6}$.
4. Evaluate. :: $L = 7.4\times10^{-8}$ m.
ans: 74 nm

=== explain
A nickel superalloy blade runs at gas temperatures above its own melting point. Explain how this is possible. [4]
ms: Cooling air flows through channels inside the blade ✓ | Air leaving small holes forms a cool film over the surface ✓ | A ceramic thermal barrier coating conducts heat poorly, so the metal is cooler than the gas ✓ | The alloy keeps its strength at the metal temperature because of its stable γ′ precipitates ✓

%%%% 19
=== meta
title: Fracture
short: Fracture
oneline: Materials break at stresses far below their bond strength because cracks concentrate stress, and toughness measures how well they resist this.
sources: a typical second-year materials course, checked against the MIT 3.11 module on fracture and the DOE handbook
reading: Roylance, *Introduction to Fracture Mechanics* (MIT 3.11); DOE Material Science handbook, Module 4 (brittle fracture)
needs: 3, 11, 14

=== source
## 19.1 Ductile and brittle fracture
**Ductile** fracture follows necking. Voids form at inclusions, grow and join; the surface shows a **cup and cone** and, under a microscope, **dimples**. **Brittle** fracture is fast with little plastic flow. It can run through grains (**transgranular cleavage**, shiny flat facets with river lines) or along boundaries (**intergranular**).

## 19.2 Stress concentration
A notch or hole raises the local stress. For an elliptical hole of half-length $a$ and tip radius $\rho$, $\sigma_{max} = \sigma\left(1 + 2\sqrt{\frac a\rho}\right)$. For a circular hole ($a = \rho$) the factor is 3. Sharp cracks have huge factors, so rounding corners is one of the cheapest ways to make a part safer.

## 19.3 Griffith's energy argument
A crack grows when the elastic energy released is at least the energy needed to make new surface. For a central crack of length $2a$ in plane stress, $\sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$. This works for glass. In metals plastic work $\gamma_p$ is much larger than $\gamma_s$, so the tougher form uses the **critical energy release rate** $G_c$: $\sigma_f = \sqrt{\frac{EG_c}{\pi a}}$.

## 19.4 Fracture toughness
The **stress intensity factor** $K = Y\sigma\sqrt{\pi a}$ describes the stress near a crack tip. Fast fracture happens when $K$ reaches the **fracture toughness** $K_{Ic}$, in MPa m^½. $Y$ is a geometry factor: 1 for a central crack in a wide plate, 1.12 for an edge crack. Typical $K_{Ic}$: glass 0.7, alumina 3–5, PMMA about 1, aluminium alloys 20–45, steels 50–200.

> [!example] Critical crack length
> An aluminium alloy has $K_{Ic} = 30$ MPa m^½ and is stressed to 200 MPa with $Y = 1.12$. $a_c = \frac1\pi\left(\frac{30}{1.12\times200}\right)^2 = 5.7$ mm.

## 19.5 Design against fracture
Any two of stress, crack size and toughness fix the third. Choose a safe stress for the largest crack that inspection could miss, or find how often to inspect. In a pressure vessel, **leak before break** means a crack grows through the wall and leaks before it is long enough to run.

## 19.6 Ductile–brittle transition
BCC metals become brittle when cold, because it gets much harder for their dislocations to move. The **Charpy** test measures the energy to break a notched bar at different temperatures. The transition temperature is lowered by fine grains and low carbon, sulfur and phosphorus. Many wartime **Liberty ships** cracked in cold seas because of poor steel, welds without crack stoppers and sharp hatch corners. FCC metals usually show no transition.

=== simple
> [!oneline] In one sentence
> Things break where a crack squeezes the stress into a tiny space, so the size of the flaw matters as much as the size of the load.

Try to tear a plastic packet: impossible, until you find the little notch. The notch focuses your pull on a few atoms at its tip. Every solid has notches of its own, and toughness is how well it copes with them.

## How things break (19.1–19.2)
- Ductile: dimples, cup and cone. Brittle: flat, shiny, sudden.
- Round hole: stress ×3. Sharp crack: far more.

## Calculating (19.3–19.5)
- $K = Y\sigma\sqrt{\pi a}$; breaks when $K = $ [[19 Definitions#Fracture toughness|$K_{Ic}$]].
- Twice the crack length: strength falls by $\sqrt2$.
- [[19 Definitions#Leak before break|Leak before break]] is a safe design.

## Cold and brittle (19.6)
- BCC steel becomes brittle in the cold; FCC does not.
- Fine grains help.

## Common mistakes
- Using the full length $2a$ of a central crack in the formula.
- Mixing mm and m inside the square root.

## Links to related chapters
- [[20 Simple Notes|20 · Fatigue and creep]]: how cracks grow slowly first.
- [[23 Simple Notes|23 · Fracture mechanics]]: plastic zones and testing.

=== defs
Stress concentration factor :: The ratio of the maximum local stress to the applied stress.
Fracture toughness :: The critical stress intensity factor $K_{Ic}$ at which a crack runs in plane strain.
Stress intensity factor :: The quantity $K = Y\sigma\sqrt{\pi a}$ that sets the stress near a crack tip.
Energy release rate :: The elastic energy released per unit area of crack growth.
Cleavage :: Brittle fracture along particular crystal planes.
Intergranular fracture :: Fracture that follows grain boundaries.
Dimple :: A cup-shaped hollow on a ductile fracture surface left by a void.
Charpy test :: An impact test that measures the energy to break a notched bar.
Ductile–brittle transition temperature :: The temperature below which a material fractures in a brittle way.
Leak before break :: A design in which a crack passes through the wall and leaks before fast fracture.

=== eqns
### Stress at an elliptical hole
$$ \sigma_{max} = \sigma\left(1 + 2\sqrt{\frac a\rho}\right) $$
where $\sigma_{max}$ = largest stress at the hole, $\sigma$ = applied stress, $a$ = half-length of the hole, $\rho$ = radius of the tip.
Use it for a hole in a wide plate.

### Griffith equation
$$ \sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}} $$
where $\sigma_f$ = fracture stress, $\gamma_s$ = surface energy, $a$ = half-length of an internal crack.
Use it for ideally brittle solids in plane stress.

### Stress intensity factor
$$ K = Y\sigma\sqrt{\pi a} $$
where $K$ = stress intensity factor, $Y$ = geometry factor, $\sigma$ = applied stress, $a$ = crack length (half-length if internal).
Use it to predict fast fracture when $K = K_{Ic}$.

### Critical crack length
$$ a_c = \frac1\pi\left(\frac{K_{Ic}}{Y\sigma}\right)^2 $$
where $a_c$ = critical crack length, $K_{Ic}$ = fracture toughness.
Use it to set inspection limits.

### Toughness and energy
$$ K_{Ic}^2 = \frac{EG_c}{1 - \nu^2} $$
where $G_c$ = critical energy release rate, $\nu$ = Poisson's ratio.
Use it in plane strain; drop the $1-\nu^2$ for plane stress.

=== cards
Stress concentration at a circular hole? :: 3.
Units of $K_{Ic}$? :: MPa m^½.
$K_{Ic}$ of window glass? :: About 0.7 MPa m^½.
Geometry factor for an edge crack? :: 1.12.
Sign of ductile fracture under a microscope? :: Dimples.
Which metals show a ductile–brittle transition? :: BCC metals.
What does the Charpy test measure? :: Impact energy of a notched bar.
Leak before break needs what? :: Critical crack length greater than the wall thickness.

=== why
Why do real solids break at stresses far below their theoretical strength? :: They contain cracks and flaws that concentrate the stress. At the crack tip the local stress reaches the bond strength although the average stress is low. :: crack | flaw; concentrat; tip
Why are metals much tougher than ceramics? :: At a crack tip a metal deforms plastically. This absorbs a lot of energy and blunts the crack, while in a ceramic the crack stays sharp. :: plastic; energy; blunt
Why does steel become brittle in the cold but copper does not? :: In BCC steel dislocation motion needs thermal help, so the yield stress rises sharply when cold until cleavage is easier. In FCC copper the yield stress depends little on temperature. :: BCC; yield stress | dislocation; cleavage | FCC

=== mcq
If the crack length is made four times larger, the fracture stress
* halves
- falls to a quarter
- doubles
- is unchanged
? $\sigma_f \propto a^{-1/2}$.

Shiny flat facets with river lines on a fracture surface show
* cleavage
- creep
- ductile rupture
- corrosion
? Brittle transgranular fracture.

Which change lowers the ductile–brittle transition temperature of steel?
* finer grains
- more carbon
- more phosphorus
- a sharper notch
? Grain refinement improves both strength and toughness.

Rounding the corner of a window in a pressurised aircraft
* reduces the stress concentration
- raises the fracture toughness
- increases the crack length
- makes it lighter
? The Comet disasters showed why this matters.

=== tf
A material with high strength always has high fracture toughness. :: F :: Within an alloy family, toughness usually falls as strength rises.
In $K = Y\sigma\sqrt{\pi a}$, $a$ is half the length of an internal crack. :: T :: For an edge crack it is the full depth.
Glass is weak because its bonds are weak. :: F :: Its bonds are strong; surface cracks make it weak.
Austenitic steel is used for liquid-gas tanks because it stays tough when cold. :: T :: It is FCC.

=== short
A steel plate ($K_{Ic} = 60$ MPa m^½) has a central crack 20 mm long. Find the fracture stress, taking $Y = 1$. [3]
ms: $a = 10$ mm $= 0.010$ m ✓ | $\sigma = 60/\sqrt{\pi\times0.010}$ ✓ | $\sigma = 340$ MPa ✓
kw: 0.010 | 10 mm; 338 | 340

Describe the appearance of a ductile fracture surface at low and high magnification. [2]
ms: Low: necked, dull, cup-and-cone shape ✓ | High: dimples formed by void growth, often with inclusions in them ✓
kw: cup; dimple

=== derivs
### Griffith's fracture stress
start: A crack of length $2a$ in a plate of unit thickness under stress $\sigma$.
1. Elastic energy released: $U_e = -\frac{\pi\sigma^2a^2}{E}$.
2. Surface energy needed: $U_s = 4a\gamma_s$ (two surfaces, each $2a$ long).
3. The crack is just unstable when $\frac{d}{da}(U_e + U_s) = 0$.
4. So $\frac{2\pi\sigma^2a}{E} = 4\gamma_s$.
goal: $\sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$

### Leak-before-break condition
start: Hoop stress $\sigma = \frac{pr}{t}$ in a thin vessel of wall thickness $t$.
1. Fast fracture occurs at $a_c = \frac1\pi\left(\frac{K_{Ic}}{\sigma}\right)^2$, taking $Y \approx 1$.
2. A crack leaks when $a = t$.
3. Leak before break needs $a_c > t$.
4. Substitute $a_c$.
goal: $\left(\frac{K_{Ic}}{\sigma}\right)^2 > \pi t$

=== order
### Ductile fracture in a tensile test
- A neck forms
- Small voids open at inclusions
- Voids grow under the stress
- Voids join to make a central crack
- The rim shears at about 45° to give a cup and cone

=== oddone
dimples; cup and cone; necking; river lines :: river lines :: They show cleavage; the others show ductile fracture.
glass; alumina; PMMA; mild steel :: mild steel :: It has a high fracture toughness; the others are brittle.

=== classify
### Ductile or brittle feature? :: ductile; brittle
dimples :: ductile
cleavage facets :: brittle
necking :: ductile
chevron marks pointing to the origin :: brittle
high Charpy energy :: ductile
little plastic strain :: brittle

=== cause
The radius of a notch tip is made smaller :: The stress concentration rises
A BCC steel is cooled well below its transition temperature :: It can cleave
The crack length doubles :: The fracture stress falls by a factor of $\sqrt2$
The wall of a vessel is thinner than the critical crack length :: It leaks before it breaks

=== mistakes
$K_{Ic}$ is a stress. :: It has units of stress times the square root of length.
A bigger, thicker part is always safer. :: Thick sections are more likely to be in plane strain and less tough.
Any crack means the part must be scrapped at once. :: If it is well below the critical length the part can be safe, with inspection.

=== spec
### Fracture
- Identify ductile, cleavage and intergranular fracture.
- Calculate stress concentrations.
- Derive and use Griffith's equation.
- Use $K = Y\sigma\sqrt{\pi a}$ for design.
- Explain leak before break.
- Explain the ductile–brittle transition and the Charpy test.

=== teach
Explain to a friend why a small scratch can decide whether a pane of glass survives, but hardly matters on a steel spoon.

=== walk
### Will the vessel leak or burst?
q: A steel vessel has radius 0.50 m, wall 20 mm, pressure 8.0 MPa and $K_{Ic} = 80$ MPa m^½. Does it leak before it breaks? (Take $Y = 1$.)
1. Find the hoop stress. :: $\sigma = \frac{pr}{t} = \frac{8.0\times0.50}{0.020} = 200$ MPa.
2. Find the critical crack length. :: $a_c = \frac1\pi\left(\frac{80}{200}\right)^2 = 0.051$ m.
3. Compare with the wall. :: $51$ mm $> 20$ mm.
ans: It leaks before it breaks

=== explain
Discuss how design, material and temperature each contributed to the cracking of Liberty ships in the Second World War. [4]
ms: Square hatch corners concentrated the stress ✓ | Welded hulls gave cracks a continuous path, unlike riveted plates ✓ | The steel had a high transition temperature because of its impurities (sulfur and phosphorus) ✓ | Cold seas took the BCC steel below that temperature, so it cleaved ✓

%%%% 20
=== meta
title: Fatigue and creep
short: Fatigue and creep
oneline: Repeated loads grow cracks slowly and hot loads stretch metals slowly, so parts can fail in time at stresses that look safe.
sources: a typical second-year materials course, checked against the MIT 3.11 module on fatigue
reading: Roylance, *Fatigue* and *Dislocation Basis of Yield and Creep* (MIT 3.11); the Damage Tolerant Design Handbook
needs: 10, 19

=== source
## 20.1 What fatigue is
**Fatigue** is failure under repeated loading at stresses that may be well below the yield stress. It has three stages: a crack **initiates**, usually at the surface; it **grows** a little each cycle; then the remaining section breaks quickly. The surface shows **beach marks** by eye and finer **striations** under a microscope.

## 20.2 Describing the cycle
Mean stress $\sigma_m = \frac{\sigma_{max}+\sigma_{min}}{2}$, stress range $\Delta\sigma = \sigma_{max} - \sigma_{min}$, amplitude $\sigma_a = \frac{\Delta\sigma}{2}$ and stress ratio $R = \frac{\sigma_{min}}{\sigma_{max}}$. Fully reversed loading has $R = -1$.

## 20.3 S–N curves
Plot stress amplitude against cycles to failure. Many steels show a **fatigue limit**, a stress below which they do not normally fail; aluminium alloys do not, so a **fatigue strength** at a stated life is quoted. For high-cycle fatigue **Basquin's law** is $\sigma_a = \sigma_f'(2N_f)^b$. For low-cycle fatigue, where each cycle is plastic, the **Coffin–Manson** law is $\frac{\Delta\varepsilon_p}{2} = \varepsilon_f'(2N_f)^c$.

## 20.4 Mean stress and mixed loading
A tensile mean stress shortens life. The **Goodman** line is $\sigma_a = \sigma_{fl}\left(1 - \frac{\sigma_m}{\sigma_{UTS}}\right)$. For a mixture of loads **Miner's rule** adds the fractions of life used: failure is expected when $\sum\frac{n_i}{N_i} = 1$. It ignores the order of loading, so it is only a guide.

## 20.5 Crack growth
In the steady region growth follows the **Paris law**, $\frac{da}{dN} = C(\Delta K)^m$, with $\Delta K = Y\Delta\sigma\sqrt{\pi a}$ and $m$ about 2–4 for most metals. Below a **threshold** $\Delta K_{th}$ cracks hardly grow. Integrating gives the number of cycles to grow from a detectable size to the critical size. This is **damage-tolerant** design.

## 20.6 Resisting fatigue
Avoid sharp corners, polish surfaces, and put the surface in compression by **shot peening** or carburising. Avoid corrosion, which removes the benefit of a fatigue limit.

## 20.7 Creep
**Creep** is slow plastic strain under constant load, important above about 0.3–0.4 of the melting temperature in kelvin. It has a primary stage (slowing), a **secondary** or steady stage and a tertiary stage (speeding up to rupture). The steady rate is $\dot\varepsilon = A\sigma^n\exp\left(-\frac{Q}{RT}\right)$. For **dislocation creep** $n$ is about 3–8. For **diffusion creep** $n = 1$, with rates proportional to $d^{-2}$ (**Nabarro–Herring**, through grains) or $d^{-3}$ (**Coble**, along boundaries).

## 20.8 Predicting creep life
Short, hot tests can predict long lives with the **Larson–Miller parameter** $P = T(C + \log_{10}t_r)$, with $C \approx 20$, $T$ in kelvin and $t_r$ in hours. For a given stress $P$ is constant. Coarse grains or single crystals, stable precipitates and a high melting point all resist creep.

=== simple
> [!oneline] In one sentence
> Fatigue is damage by repetition; creep is damage by heat and time.

Bend a paper clip once and nothing happens; bend it twenty times and it snaps. That is fatigue. A lead pipe on an old church slowly sags over a century. That is creep. In both, a load that looks harmless wins in the end.

## Fatigue (20.1–20.4)
- Start, grow, snap: [[20 Definitions#Beach marks|beach marks]] show the growth.
- Many steels have a [[20 Definitions#Fatigue limit|fatigue limit]]; aluminium does not.
- [[20 Definitions#Miner's rule|Miner]]: add up $n/N$ until it reaches 1.

## Crack growth (20.5–20.6)
- [[20 Definitions#Paris law|Paris law]]: $da/dN = C\Delta K^m$.
- Smooth, compressed surfaces last longest.

## Creep (20.7–20.8)
- Matters above about 0.3–0.4 $T_m$.
- $\dot\varepsilon = A\sigma^ne^{-Q/RT}$.
- Larson–Miller links temperature and time.

## Common mistakes
- Using the stress amplitude where the range $\Delta\sigma$ is needed.
- Saying small grains are always good: for creep, large ones are better.

## Links to related chapters
- [[19 Simple Notes|19 · Fracture]]: the final fast break.
- [[18 Simple Notes|18 · Superalloys]]: metals built to resist creep.

=== defs
Fatigue :: Failure under repeated or varying stress, often below the yield stress.
Fatigue limit :: A stress amplitude below which failure does not normally occur, however many cycles are applied.
Stress ratio :: The minimum stress divided by the maximum stress in a cycle.
Beach marks :: Curved lines visible by eye on a fatigue fracture that show where the crack front paused.
Striation :: A microscopic ridge on a fatigue surface, often made by one cycle.
Miner's rule :: The rule that failure occurs when the fractions of life used add to one.
Paris law :: The relation $da/dN = C(\Delta K)^m$ for steady fatigue crack growth.
Creep :: Slow, time-dependent plastic strain under constant load at high temperature.
Steady-state creep :: The stage of creep with a constant strain rate.
Larson–Miller parameter :: A combination of temperature and rupture time used to extrapolate creep life.
Shot peening :: Bombarding a surface with small balls to leave it in compression.

=== eqns
### Stress amplitude and mean
$$ \sigma_a = \frac{\sigma_{max} - \sigma_{min}}{2},\quad \sigma_m = \frac{\sigma_{max} + \sigma_{min}}{2} $$
where $\sigma_a$ = stress amplitude, $\sigma_m$ = mean stress, $\sigma_{max}$ = largest stress in the cycle.
Use it to describe any constant-amplitude cycle.

### Goodman relation
$$ \sigma_a = \sigma_{fl}\left(1 - \frac{\sigma_m}{\sigma_{UTS}}\right) $$
where $\sigma_{fl}$ = fatigue limit for zero mean stress, $\sigma_{UTS}$ = ultimate tensile strength.
Use it to allow for a tensile mean stress.

### Miner's rule
$$ \sum_i\frac{n_i}{N_i} = 1 $$
where $n_i$ = cycles applied at level $i$, $N_i$ = cycles to failure at level $i$.
Use it as an estimate for mixed loading.

### Paris law
$$ \frac{da}{dN} = C(\Delta K)^m $$
where $a$ = crack length, $N$ = number of cycles, $\Delta K$ = range of stress intensity factor, $m$ = Paris exponent, $C$ = Paris constant.
Use it between the threshold and fast fracture.

### Steady-state creep rate
$$ \dot\varepsilon = A\sigma^n\exp\left(-\frac{Q}{RT}\right) $$
where $\dot\varepsilon$ = creep strain rate, $n$ = stress exponent, $Q$ = activation energy for creep.
Use it to compare temperatures and stresses.

### Larson–Miller parameter
$$ P = T(C + \log_{10}t_r) $$
where $P$ = Larson–Miller parameter, $t_r$ = rupture time in hours, $C$ = a constant of about 20.
Use it with $T$ in kelvin, at a fixed stress.

=== cards
Three stages of fatigue? :: Initiation, growth, fast fracture.
$R$ for fully reversed loading? :: −1.
Which common metal has no fatigue limit? :: Aluminium.
What does shot peening do? :: Leaves the surface in compression.
Typical Paris exponent for metals? :: About 2–4.
Above what fraction of $T_m$ does creep matter? :: About 0.3–0.4 (in kelvin).
Stress exponent for diffusion creep? :: 1.
Nabarro–Herring creep depends on grain size as? :: $d^{-2}$.

=== why
Why do fatigue cracks usually start at the surface? :: Stresses in bending and torsion are highest at the surface, and scratches and corners concentrate them there. Repeated slip also makes the surface rough, creating tiny notches. :: highest | surface; concentrat; slip | rough
Why does shot peening improve fatigue life? :: It leaves the surface in residual compression. The applied tension must first cancel this, so cracks start and grow much more slowly. :: compress; tension; crack
Why are large grains better for creep but small grains better for strength at room temperature? :: At high temperature atoms diffuse along boundaries and grains slide, so fewer boundaries mean slower creep. At room temperature boundaries block dislocations, so more of them mean higher strength. :: diffus | slide; boundar; block

=== mcq
A part has used 40% of its life at one stress. At a second stress its life would be 10 000 cycles. Miner's rule predicts it will survive
* 6000 more cycles
- 4000 more cycles
- 10 000 more cycles
- 16 000 more cycles
? The remaining 60% of 10 000.

With $m = 4$, doubling the stress range multiplies the crack growth rate by
* 16
- 2
- 4
- 8
? $2^4$.

Coble creep is controlled by diffusion
* along grain boundaries
- through the lattice
- in the liquid
- along dislocations only
? It varies as $d^{-3}$.

Striations are best seen with
* a scanning electron microscope
- the naked eye
- X-ray diffraction
- a hardness tester
? They are usually microns or less apart.

=== tf
Fatigue failure only happens above the yield stress. :: F :: It can happen well below it.
Beach marks and striations are the same thing. :: F :: Beach marks are visible by eye; each may cover thousands of cycles.
Creep can be ignored for lead at room temperature. :: F :: Room temperature is about half of lead's melting temperature in kelvin.
A compressive mean stress lengthens fatigue life. :: T :: It holds cracks closed.

=== short
A steel has a fatigue limit of 250 MPa and UTS of 600 MPa. Use Goodman to find the safe amplitude at a mean stress of 180 MPa. [2]
ms: $\sigma_a = 250(1 - 180/600)$ ✓ | $\sigma_a = 175$ MPa ✓
kw: 0.7 | 180/600; 175

At a fixed stress an alloy ruptures after 100 h at 900 K. Estimate its life at 800 K with $C = 20$. [3]
ms: $P = 900(20 + 2) = 19\,800$ ✓ | $\log t = 19\,800/800 - 20 = 4.75$ ✓ | $t = 5.6\times10^4$ h ✓
kw: 19 800; 4.75; 5.6 × 10⁴ | 56 000

=== derivs
### Cycles to failure from the Paris law
start: $\frac{da}{dN} = C(Y\Delta\sigma\sqrt{\pi a})^m$ with constant $Y$ and $m \ne 2$.
1. Separate the variables: $dN = \frac{da}{C(Y\Delta\sigma\sqrt\pi)^ma^{m/2}}$.
2. Integrate from $a_0$ to $a_f$.
3. $\int a^{-m/2}da = \frac{a^{1-m/2}}{1-m/2}$.
4. Substitute the limits.
goal: $N_f = \frac{a_f^{1-m/2} - a_0^{1-m/2}}{C(Y\Delta\sigma\sqrt\pi)^m(1-m/2)}$

### Activation energy for creep
start: $\dot\varepsilon = A\sigma^ne^{-Q/RT}$ measured at $T_1$ and $T_2$ for one stress.
1. Divide the rates: $\frac{\dot\varepsilon_2}{\dot\varepsilon_1} = \exp\left[\frac QR\left(\frac1{T_1}-\frac1{T_2}\right)\right]$.
2. Take logarithms.
3. Rearrange for $Q$.
goal: $Q = \frac{R\ln(\dot\varepsilon_2/\dot\varepsilon_1)}{1/T_1 - 1/T_2}$

=== order
### Life of a fatigue crack
- Repeated slip roughens the surface
- A tiny crack starts
- The crack grows a little each cycle
- Beach marks form as the loading changes
- The crack reaches its critical length
- The rest breaks in one go

=== oddone
Basquin; Coffin–Manson; Paris; Hall–Petch :: Hall–Petch :: It is about grain size and yield; the others describe fatigue.
primary; secondary; tertiary; threshold :: threshold :: It belongs to fatigue crack growth; the others are stages of creep.

=== classify
### Fatigue or creep? :: fatigue; creep
beach marks :: fatigue
Larson–Miller parameter :: creep
S–N curve :: fatigue
grain-boundary voids at high temperature :: creep
shot peening helps :: fatigue
single-crystal blades help :: creep

=== cause
The stress range doubles with $m = 3$ :: The crack grows eight times faster per cycle
The surface is polished :: Fatigue cracks take longer to start
The temperature of a creeping part rises :: The strain rate rises exponentially
The mean stress becomes more tensile :: The fatigue life falls

=== mistakes
Below the yield stress a part lasts for ever. :: Repeated loading can still cause fatigue.
Use $T$ in °C in the Larson–Miller equation. :: It must be in kelvin.
Small grains always improve a metal. :: They speed up creep at high temperature.

=== spec
### Fatigue and creep
- Describe the stages and fracture surfaces of fatigue.
- Use $S$–$N$ data, Goodman and Miner's rule.
- Use and integrate the Paris law.
- Describe the stages and mechanisms of creep.
- Use the creep rate equation and Larson–Miller parameter.
- Suggest ways to resist fatigue and creep.

=== teach
Explain to a friend why aircraft are inspected for cracks on a schedule, and how the Paris law helps to set it.

=== walk
### Cycles between inspections
q: An aluminium panel has $\Delta\sigma = 80$ MPa, $Y = 1$, $C = 1.0\times10^{-11}$ (m/cycle with $\Delta K$ in MPa m^½) and $m = 4$. How many cycles does a crack take to grow from 2.0 mm to 20 mm?
1. Write the integrated law for $m = 4$. :: $N = \frac{1/a_0 - 1/a_f}{C(\Delta\sigma\sqrt\pi)^4}$.
2. Find the top line. :: $\frac1{0.0020} - \frac1{0.020} = 450$ m⁻¹.
3. Find $(\Delta\sigma\sqrt\pi)^4$. :: $80^4\times\pi^2 = 4.04\times10^8$.
4. Divide. :: $N = \frac{450}{1.0\times10^{-11}\times4.04\times10^8} = 1.11\times10^5$.
ans: About $1.1\times10^5$ cycles

=== explain
Two broken bolts are examined. One has a smooth area with beach marks and a small rough area; the other has a smooth area that is small and a large rough area. What can you say about the load on each? [4]
ms: Both failed by fatigue, because both have a smooth crack-growth region ✓ | The rough area is the final fast fracture ✓ | In the first bolt the crack grew across most of the section before it broke, so the load was low ✓ | In the second the crack broke while still short, so the load was high (or the material less tough) ✓

%%%% 21
=== meta
title: Corrosion and degradation
short: Corrosion
oneline: Corrosion is electrochemistry: metal dissolves at an anode while a cathode uses up the electrons, and protection means breaking that circuit.
sources: a typical second-year materials course, checked against the DOE Material Science handbook and Averill and Eldredge (section 19.6)
reading: Averill & Eldredge §19.6 Corrosion; DOE Material Science handbook, Module 2 (corrosion)
needs: 5, 10

=== source
## 21.1 The corrosion cell
At the **anode** metal dissolves: Fe → Fe²⁺ + 2e⁻. At the **cathode** electrons are used up: in neutral water O₂ + 2H₂O + 4e⁻ → 4OH⁻, and in acid 2H⁺ + 2e⁻ → H₂. Four things are needed: an anode, a cathode, an electrical connection and an **electrolyte**. Remove any one and corrosion stops.

## 21.2 Potentials
**Standard electrode potentials** rank the tendency to dissolve: Mg −2.37 V, Al −1.66, Zn −0.76, Fe −0.44, Cu +0.34, Au +1.50. In a couple the more negative metal is the anode. For other concentrations use the **Nernst equation**, $E = E^\circ + \frac{0.0592}{n}\log_{10}[M^{n+}]$ at 25 °C. In real environments a **galvanic series** (for example in seawater) is a better guide, because it includes oxide films.

## 21.3 Corrosion rate
By **Faraday's laws** the mass lost is $m = \frac{ItM}{nF}$. The thickness lost per second is $\frac{iM}{nF\rho}$ for current density $i$. **Polarisation** (activation or concentration) limits the current. On an **Evans diagram** the corrosion current is where the anodic and cathodic lines cross.

> [!example] Mass lost
> A current of 5.0 mA flows for 30 days from iron. $m = \frac{0.0050\times2.59\times10^6\times55.85}{2\times96485} = 3.8$ g.

## 21.4 Forms of corrosion
**Uniform** attack is easy to predict. **Galvanic** attack occurs where unlike metals touch; a small anode with a large cathode is worst. **Crevice** and **pitting** corrosion are local, driven by low oxygen and chloride ions, and can hole a pipe with little total loss. **Intergranular** attack follows sensitised boundaries. **Stress-corrosion cracking** needs tension, a susceptible alloy and a particular environment, e.g. stainless steel in hot chloride. **Hydrogen embrittlement** cracks high-strength steels.

## 21.5 Passivity
Some metals form a thin, tight oxide film that nearly stops corrosion: Al, Ti, Cr and stainless steel. This is **passivity**. A **Pourbaix diagram** shows, for each pH and potential, whether a metal is immune, corroding or passive. Chloride ions break down the film locally.

## 21.6 Protection
Choose a better material or design (no crevices, no unlike metals together); **coat** it with paint, plating or galvanising; use **cathodic protection**, either with a **sacrificial anode** (zinc on a hull) or an **impressed current**; or add **inhibitors**. Zinc still protects scratched steel, but a scratched tin coating makes the steel rust faster, because tin is more noble than iron in air and water.

## 21.7 Oxidation and polymer degradation
In hot dry air a metal reacts directly. If the **Pilling–Bedworth ratio** (oxide volume ÷ metal volume used) is between about 1 and 2, the oxide can protect; below 1 it is porous and above 2 it may spall. A protective film grows **parabolically**, $x^2 = k_pt$, since diffusion through it gets slower. Polymers do not corrode, but they swell in solvents, and ultraviolet light, heat and ozone cut or crosslink their chains.

=== simple
> [!oneline] In one sentence
> Rusting is a tiny battery that eats the metal, so stop it by cutting the circuit.

A battery has two terminals, a wire and a liquid. A wet nail has the same: some patches act as one terminal, others as the other, the metal itself is the wire and the water is the liquid. Keep the water out, or give the battery something it prefers to eat, and the nail survives.

## The cell (21.1–21.3)
- Metal dissolves at the [[21 Definitions#Anode|anode]].
- More negative potential = anode.
- $m = ItM/(nF)$.

## Types (21.4–21.5)
- Galvanic, crevice, pitting, intergranular, stress corrosion.
- [[21 Definitions#Passivity|Passive]] films protect Al, Ti and stainless steel.

## Stopping it (21.6–21.7)
- Coat, design well, [[21 Definitions#Cathodic protection|cathodic protection]], inhibitors.
- Zinc sacrifices itself; tin does not.
- Protective oxides thicken as $\sqrt t$.

## Common mistakes
- Saying a large anode next to a small cathode is the worst case: it is the other way round.
- Calling polymer ageing "corrosion".

## Links to related chapters
- [[17 Simple Notes|17 · Steels]]: sensitisation of stainless steel.
- [[20 Simple Notes|20 · Fatigue and creep]]: corrosion speeds up fatigue.

=== defs
Anode :: The electrode where oxidation takes place and metal dissolves.
Cathode :: The electrode where reduction takes place.
Electrolyte :: A liquid or solid that conducts by the movement of ions.
Galvanic corrosion :: Faster corrosion of the more active of two metals in electrical contact in an electrolyte.
Pitting :: Highly localised corrosion that makes small, deep holes.
Stress-corrosion cracking :: Cracking caused by tensile stress and a specific corrosive environment together.
Passivity :: Loss of chemical reactivity because of a thin protective oxide film.
Cathodic protection :: Making a structure the cathode so that it does not dissolve.
Sacrificial anode :: A more active metal attached to a structure so that it corrodes instead.
Pourbaix diagram :: A map of stable species of a metal in water against pH and potential.
Pilling–Bedworth ratio :: The volume of oxide formed divided by the volume of metal consumed.

=== eqns
### Faraday's law for corrosion
$$ m = \frac{ItM}{nF} $$
where $m$ = mass of metal lost, $I$ = current, $t$ = time, $M$ = molar mass, $n$ = electrons per metal atom, $F$ = Faraday constant.
Use it to turn a corrosion current into mass lost.

### Penetration rate
$$ r = \frac{iM}{nF\rho} $$
where $r$ = thickness lost per unit time, $i$ = current density, $\rho$ = density of the metal.
Use it for uniform corrosion.

### Nernst equation at 25 °C
$$ E = E^\circ + \frac{0.0592}{n}\log_{10}[M^{n+}] $$
where $E$ = electrode potential, $E^\circ$ = standard electrode potential.
Use it for a metal dipping in a solution of its own ions.

### Pilling–Bedworth ratio
$$ PB = \frac{M_{ox}\,\rho_m}{a\,M_m\,\rho_{ox}} $$
where $PB$ = Pilling–Bedworth ratio, $M_{ox}$ = molar mass of the oxide, $\rho_m$ = density of the metal, $a$ = metal atoms per formula unit of oxide.
Use it to judge whether an oxide film may protect.

### Parabolic oxidation
$$ x^2 = k_pt $$
where $x$ = oxide thickness, $k_p$ = parabolic rate constant.
Use it for a dense oxide that grows by diffusion.

=== cards
What happens at the anode? :: Metal is oxidised and dissolves.
Cathode reaction in neutral aerated water? :: O₂ + 2H₂O + 4e⁻ → 4OH⁻.
Which dissolves when Zn and Fe touch in seawater? :: Zinc.
Three needs for stress-corrosion cracking? :: Tension, susceptible alloy, specific environment.
Which ion breaks down passive films? :: Chloride.
Pilling–Bedworth ratio for a protective oxide? :: About 1 to 2.
Growth law of a protective oxide? :: Parabolic, $x^2 = k_pt$.

=== why
Why does galvanised steel resist rusting even when scratched? :: Zinc is more active than iron, so it becomes the anode and dissolves. The exposed steel is the cathode and is protected. :: anode; cathode; more active | more negative
Why is a small anode joined to a large cathode dangerous? :: The large cathode can support a large total current. All of this current leaves through the small anode, so its current density and rate of attack are very high. :: current; small; density | rate
Why does a protective oxide grow more and more slowly? :: Ions must diffuse through the oxide to react. As the film thickens the diffusion distance grows, so the flux and the growth rate fall. :: diffus; thick; slow | fall

=== mcq
Steel bolts hold a large copper plate in seawater. The bolts
* corrode rapidly
- are protected
- corrode at the normal rate
- become passive
? Small anode, large cathode.

Aluminium resists corrosion in air because
* its oxide film is dense and adherent
- it is a noble metal
- it does not react with oxygen
- it has a high melting point
? It is very reactive but passive.

The most common cathode reaction in seawater is
* reduction of oxygen
- reduction of chloride
- oxidation of iron
- evolution of chlorine
? Seawater is close to neutral and contains dissolved oxygen.

If a protective oxide is 2 μm thick after 1 h, after 4 h it is
* 4 μm
- 8 μm
- 2.8 μm
- 16 μm
? $x \propto \sqrt t$.

=== tf
A tin coating protects steel even when scratched. :: F :: Tin is more noble than iron in this case, so the steel corrodes faster.
Corrosion needs an electrolyte. :: T :: It completes the circuit.
Stainless steel can pit in seawater. :: T :: Chloride ions break down the film.
In a galvanic couple the metal with the more positive potential dissolves. :: F :: The more negative one is the anode.

=== short
Explain how a block of magnesium protects a buried steel pipe. [3]
ms: Magnesium has a more negative electrode potential than iron ✓ | It becomes the anode and dissolves ✓ | Electrons flow to the steel, which becomes the cathode and does not dissolve ✓
kw: more negative | more active; anode; cathode

Iron corrodes with a current density of 0.10 A m⁻². Find the thickness lost in a year. ($M = 55.85$ g mol⁻¹, $n = 2$, $\rho = 7870$ kg m⁻³) [3]
ms: $r = \frac{0.10\times0.05585}{2\times96485\times7870}$ ✓ | $r = 3.7\times10^{-12}$ m s⁻¹ ✓ | $0.12$ mm per year ✓
kw: 96485 | 96 485; 3.7 × 10⁻¹²; 0.12

=== derivs
### Parabolic growth of an oxide
start: An oxide of thickness $x$ grows as ions diffuse through it.
1. The concentration difference $\Delta c$ across the film is fixed.
2. Fick's first law gives the flux $J = \frac{D\Delta c}{x}$.
3. The growth rate is proportional to the flux: $\frac{dx}{dt} = \frac kx$.
4. Separate and integrate from $x = 0$: $\frac{x^2}{2} = kt$.
goal: $x^2 = k_pt$ with $k_p = 2k$

### Penetration rate from current density
start: $m = \frac{ItM}{nF}$.
1. Divide by the area: $\frac mA = \frac{itM}{nF}$.
2. The thickness lost is $\frac{m}{A\rho}$.
3. Divide by the time.
goal: $r = \frac{iM}{nF\rho}$

=== order
### How a pit forms in stainless steel
- Chloride ions gather at a weak spot in the film
- The film breaks down locally
- Metal dissolves and metal ions build up
- The solution in the pit becomes acidic
- The acid stops the film from healing
- The pit grows deeper

=== oddone
painting; galvanising; sacrificial anode; adding salt :: adding salt :: It speeds corrosion up; the others protect.
Mg; Zn; Al; Au :: Au :: Gold is noble; the others are active enough to use as sacrificial anodes.

=== classify
### Which form of corrosion? :: galvanic; crevice; intergranular; stress corrosion
steel screw in a brass plate :: galvanic
attack under a washer :: crevice
sensitised stainless steel weld :: intergranular
cracks in stressed stainless steel in hot salt water :: stress corrosion
aluminium panel with copper rivets :: galvanic
attack beneath a gasket :: crevice

=== cause
Steel is joined to zinc in seawater :: The zinc dissolves and the steel is protected
Chloride ions reach a passive film :: Pits can start
The anode area is made much smaller than the cathode :: The anode corrodes faster
The Pilling–Bedworth ratio is less than 1 :: The oxide is porous and gives little protection

=== mistakes
Oxygen-rich areas always corrode fastest. :: The oxygen-poor area becomes the anode and corrodes.
Aluminium is unreactive. :: It is very reactive but protected by its oxide.
Coating only the anode of a couple is a good idea. :: A scratch then gives a tiny anode and very fast attack; coat the cathode.

=== spec
### Corrosion
- Write anode and cathode reactions.
- Use electrode potentials, the Nernst equation and the galvanic series.
- Calculate corrosion rates with Faraday's law.
- Recognise the main forms of corrosion.
- Explain passivity and Pourbaix diagrams.
- Choose protection methods; describe oxidation and polymer degradation.

=== teach
Explain to a friend why ships carry blocks of zinc on their hulls and why aluminium window frames do not rust away.

=== walk
### Does magnesium form a protective oxide?
q: Find the Pilling–Bedworth ratio for MgO on Mg. $M_{Mg} = 24.31$, $M_{MgO} = 40.30$ g mol⁻¹, $\rho_{Mg} = 1.74$, $\rho_{MgO} = 3.58$ g cm⁻³.
1. How many metal atoms per formula unit? :: One, so $a = 1$.
2. Write the ratio. :: $PB = \frac{M_{ox}\rho_m}{aM_m\rho_{ox}}$.
3. Substitute. :: $PB = \frac{40.30\times1.74}{24.31\times3.58} = 0.806$.
4. Interpret. :: Less than 1: the oxide cannot cover the metal.
ans: 0.81, so the oxide is porous and not protective at high temperature

=== explain
A car's steel panel rusts first underneath a chip in the paint and at overlapping seams. Explain both observations. [4]
ms: The chip exposes steel to water, oxygen and salt, which completes the corrosion cell ✓ | Under the edge of the paint oxygen is scarce, so that area becomes the anode and rust spreads beneath the paint ✓ | Seams form crevices that trap water and salt ✓ | Low oxygen inside the crevice makes it the anode, so it dissolves ✓
