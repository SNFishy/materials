%%%% 7
=== meta
title: Crystal structures and unit cells
short: Crystal structures
oneline: Most metals pack as FCC, BCC or HCP, and the unit cell alone gives the coordination number, packing factor and density.
sources: a typical first-year materials course, with worked values checked against Averill and Eldredge (chapter 12) and the DOE Material Science handbook
reading: Averill & Eldredge §12.2 and §12.3; try the Unit Cell Viewer lab
needs: 4

=== source
## 7.1 Lattice, motif and unit cell
A **lattice** is a repeating array of points. A **motif** is the group of atoms placed at each point. Together they make the crystal. The **unit cell** is a box that repeats to fill space; its edges are the **lattice parameters** $a$, $b$, $c$. There are 7 crystal systems and 14 **Bravais lattices**. Atoms on a face are shared by 2 cells, on an edge by 4 and at a corner by 8.

## 7.2 The three metal structures
| Structure | Atoms per cell | Coordination number | $a$ and $r$ | Packing factor | Examples |
|---|---|---|---|---|---|
| FCC | 4 | 12 | $a = 2\sqrt2\,r$ | 0.74 | Al, Cu, Ni, Au, γ-Fe |
| BCC | 2 | 8 | $a = \frac{4r}{\sqrt3}$ | 0.68 | α-Fe, Cr, W, Mo |
| HCP | 6 (hexagonal prism) | 12 | $a = 2r$, $\frac ca = 1.633$ | 0.74 | Mg, Zn, α-Ti, Co |

In FCC atoms touch along the **face diagonal**; in BCC along the **body diagonal**. Simple cubic, with packing factor 0.52, is rare: polonium is the standard example.

## 7.3 Close packing
FCC and HCP are both **close-packed**: the densest way to stack equal spheres. The layers are identical and only the order differs: ABCABC… for FCC and ABABAB… for HCP. The close-packed planes are {111} in FCC and (0001) in HCP. Real HCP metals differ a little from the ideal $c/a$: magnesium is 1.624 and zinc 1.856.

## 7.4 Theoretical density
$\rho = \frac{nM}{V_cN_A}$, where $n$ is the number of atoms per cell. It is a powerful check: if the measured density is a little lower than this, the crystal contains vacancies or pores.

> [!example] Density of iron
> BCC iron has $a = 0.2866$ nm. $\rho = \frac{2\times55.85\times10^{-3}}{(0.2866\times10^{-9})^3\times6.022\times10^{23}} = 7880$ kg m⁻³. The measured value is about 7870.

## 7.5 Holes between atoms
Small atoms fit in **interstitial sites**. FCC has one large **octahedral** hole per atom (radius $0.414r$) and two **tetrahedral** holes per atom ($0.225r$). In BCC the largest hole is tetrahedral ($0.291r$). FCC is packed more densely but has bigger individual holes, which is why γ-iron dissolves far more carbon than α-iron.

## 7.6 Ionic and covalent crystals
Most simple ionic crystals are close-packed anions with cations in the holes. The **radius ratio** $r_c/r_a$ suggests the coordination: 0.225–0.414 tetrahedral, 0.414–0.732 octahedral (NaCl), above 0.732 cubic (CsCl). It is a guide with many exceptions. **Diamond cubic** (C, Si, Ge) has 8 atoms per cell and a packing factor of only 0.34, because its directional bonds matter more than close packing.

## 7.7 Polymorphism
Some elements change structure with temperature. Pure iron is BCC (α) up to 912 °C, FCC (γ) to 1394 °C, then BCC (δ) until it melts at 1538 °C. Titanium changes from HCP to BCC at 882 °C. These changes make heat treatment possible.

=== simple
> [!oneline] In one sentence
> A crystal is one small box of atoms repeated millions of times, and the box tells you almost everything.

Stack oranges in a crate and you naturally make the densest packing there is. Many metals do exactly that. Count the atoms in one repeating box, allow for sharing with the boxes next door, and you can work out the density of the whole metal.

## Building blocks (7.1)
- Crystal = [[07 Definitions#Lattice|lattice]] + [[07 Definitions#Motif|motif]].
- Corner atoms count ⅛, edge ¼, face ½, centre 1.

## FCC, BCC, HCP (7.2–7.3)
- FCC: 4 atoms, touches along the face diagonal, 0.74.
- BCC: 2 atoms, touches along the body diagonal, 0.68.
- HCP: same density as FCC, stacked ABAB.

## Using the cell (7.4–7.7)
- $\rho = nM/(V_cN_A)$.
- FCC has bigger holes than BCC, so it dissolves more carbon.
- Iron changes BCC → FCC at 912 °C.

## Common mistakes
- Forgetting to convert nm to m before cubing.
- Using the cube edge as twice the radius in FCC or BCC.

## Links to related chapters
- [[08 Simple Notes|8 · Miller indices]]: naming planes and directions.
- [[11 Simple Notes|11 · Dislocations]]: why FCC metals are ductile.

=== defs
Lattice :: An infinite array of points in which every point has identical surroundings.
Motif :: The atom or group of atoms associated with each lattice point.
Unit cell :: A box that repeats by translation to build the whole crystal.
Lattice parameter :: The length of a unit cell edge.
Coordination number :: The number of nearest neighbours of an atom.
Atomic packing factor :: The fraction of the unit cell volume filled by atoms treated as hard spheres.
Close-packed :: Packed as densely as equal spheres can be, with packing factor 0.74.
Interstitial site :: A gap between atoms in a crystal that can hold a smaller atom.
Polymorphism :: The existence of more than one crystal structure for the same material.

=== eqns
### FCC geometry
$$ a = 2\sqrt2\,r $$
where $a$ = lattice parameter, $r$ = atomic radius.
Use it because atoms touch along the face diagonal, $\sqrt2a = 4r$.

### BCC geometry
$$ a = \frac{4r}{\sqrt3} $$
where $a$ = lattice parameter, $r$ = atomic radius.
Use it because atoms touch along the body diagonal, $\sqrt3a = 4r$.

### Theoretical density
$$ \rho = \frac{nM}{V_cN_A} $$
where $n$ = atoms per unit cell, $M$ = molar mass, $V_c$ = volume of the unit cell, $N_A$ = Avogadro constant.
Use it with kg mol⁻¹ and m³ to get kg m⁻³.

### Atomic packing factor
$$ APF = \frac{n\cdot\frac43\pi r^3}{V_c} $$
where $n$ = atoms per unit cell, $r$ = atomic radius.
Use it to compare how tightly structures are packed.

=== cards
Atoms per FCC cell? :: 4.
Atoms per BCC cell? :: 2.
Packing factor of FCC and HCP? :: 0.74.
Packing factor of BCC? :: 0.68.
Coordination number of BCC? :: 8.
Stacking sequence of FCC and HCP? :: ABCABC and ABABAB.
Structure of iron at room temperature? :: BCC (α, ferrite).
Ideal $c/a$ for HCP? :: 1.633.
Which direction do atoms touch along in FCC? :: The face diagonal, ⟨110⟩.

=== why
Why does FCC iron dissolve much more carbon than BCC iron, even though it is more densely packed? :: The space in FCC is gathered into larger octahedral holes, while in BCC it is split among many smaller ones. Carbon fits much better in the larger holes. :: larger | bigger; octahedral; smaller
Why do FCC and HCP have the same packing factor? :: Both are made of identical close-packed layers sitting in the hollows of the layer below. Only the stacking order of the layers differs, which does not change the space filled. :: close-packed layers; stacking | order
Why does silicon have such a low packing factor? :: Its atoms form four directional covalent bonds in a tetrahedral arrangement. The bond directions fix the structure and leave it open instead of close-packed. :: directional; tetrahedral | four; open

=== mcq
An atom at the corner of a cubic unit cell contributes
* one eighth of an atom
- one quarter of an atom
- half an atom
- a whole atom
? A corner is shared by eight cells.

Which pair are both FCC at room temperature?
* copper and aluminium
- iron and tungsten
- magnesium and zinc
- chromium and titanium
? Fe, W and Cr are BCC; Mg, Zn and Ti are HCP.

For BCC the relation between $a$ and $r$ is
* $\sqrt3\,a = 4r$
- $a = 2r$
- $\sqrt2\,a = 4r$
- $a = 4r$
? Atoms touch along the body diagonal.

The number of octahedral sites per atom in FCC is
* 1
- 2
- 4
- 8
? There are 4 atoms and 4 octahedral sites in the cell.

=== tf
HCP and FCC have the same coordination number. :: T :: Both are 12.
BCC is close-packed. :: F :: Its packing factor is 0.68.
Titanium is HCP at room temperature. :: T :: It turns BCC at 882 °C.
The measured density of a real crystal is usually slightly above the theoretical value. :: F :: Vacancies and pores make it slightly lower.

=== short
Nickel is FCC with atomic radius 0.1246 nm. Calculate its lattice parameter. [2]
ms: $a = 2\sqrt2\,r$ ✓ | $a = 0.352$ nm ✓
kw: 2√2 | face diagonal; 0.352

Explain how measuring density can reveal vacancies in a crystal. [3]
ms: The lattice parameter from X-ray diffraction gives the theoretical density ✓ | Vacancies remove mass but leave the volume almost unchanged ✓ | So the measured density is lower than the theoretical value ✓
kw: X-ray | theoretical; mass; lower

=== derivs
### Packing factor of FCC
start: 4 atoms per cell, touching along the face diagonal.
1. The face diagonal is $\sqrt2a = 4r$, so $a = 2\sqrt2r$.
2. The cell volume is $a^3 = 16\sqrt2\,r^3$.
3. The atoms fill $4\times\frac43\pi r^3 = \frac{16}{3}\pi r^3$.
4. Divide the filled volume by the cell volume.
goal: $APF = \frac{\pi}{3\sqrt2} = 0.74$

### Packing factor of BCC
start: 2 atoms per cell, touching along the body diagonal.
1. The body diagonal is $\sqrt3a = 4r$, so $a = \frac{4r}{\sqrt3}$.
2. The cell volume is $a^3 = \frac{64r^3}{3\sqrt3}$.
3. The atoms fill $2\times\frac43\pi r^3 = \frac83\pi r^3$.
4. Divide the filled volume by the cell volume.
goal: $APF = \frac{\sqrt3\,\pi}{8} = 0.68$

=== order
### Finding a theoretical density
- Identify the crystal structure
- Count the atoms in the unit cell
- Find the lattice parameter from the atomic radius
- Calculate the volume of the cell
- Calculate the mass of the atoms in it
- Divide mass by volume

=== oddone
Cu; Al; Ni; W :: W :: Tungsten is BCC; the others are FCC.
Mg; Zn; Ti; Cr :: Cr :: Chromium is BCC; the others are HCP at room temperature.

=== classify
### Which structure at room temperature? :: FCC; BCC; HCP
copper :: FCC
α-iron :: BCC
magnesium :: HCP
gold :: FCC
tungsten :: BCC
zinc :: HCP
aluminium :: FCC
chromium :: BCC

=== cause
Iron is heated through 912 °C :: It changes from BCC to FCC and shrinks slightly
Close-packed layers are stacked ABAB :: The structure is HCP
Atoms form directional bonds :: The structure is open rather than close-packed
The radius ratio rises above 0.732 :: Eight-fold (cubic) coordination becomes likely

=== mistakes
In FCC the atoms touch along the cube edge, so $a = 2r$. :: That is simple cubic. In FCC they touch along the face diagonal.
A unit cell of BCC contains 9 atoms. :: It contains $8\times\frac18 + 1 = 2$.
FCC iron holds less carbon because it is denser. :: Its individual holes are larger, so it holds much more.

=== spec
### Crystal structures
- Define lattice, motif, unit cell and coordination number.
- Describe FCC, BCC and HCP and their stacking.
- Derive $a(r)$ and the packing factor for cubic cells.
- Calculate theoretical density.
- Locate interstitial sites and use the radius ratio.
- Describe the polymorphism of iron and titanium.

=== teach
Explain to a friend how to get the density of copper from nothing but its atomic radius, structure and molar mass.

=== walk
### Density of copper from its atoms
q: Copper is FCC, with $r = 0.1278$ nm and $M = 63.55$ g mol⁻¹. Find its theoretical density.
1. How many atoms are in the cell? :: FCC: $n = 4$.
2. Find the lattice parameter. :: $a = 2\sqrt2\times0.1278 = 0.3615$ nm.
3. Find the volume in m³. :: $V_c = (0.3615\times10^{-9})^3 = 4.72\times10^{-29}$ m³.
4. Substitute. :: $\rho = \frac{4\times0.06355}{4.72\times10^{-29}\times6.022\times10^{23}} = 8.94\times10^3$ kg m⁻³.
ans: About 8940 kg m⁻³

=== explain
When a steel bar is heated slowly its length increases steadily, then drops suddenly near 900 °C, then increases again. Explain this behaviour. [4]
ms: Heating increases atomic vibration, so the lattice expands ✓ | Near 900 °C the iron changes from BCC to FCC ✓ | FCC has a higher packing factor (0.74 compared with 0.68), so the volume falls ✓ | Further heating expands the FCC phase as normal ✓

%%%% 8
=== meta
title: Miller indices and X-ray diffraction
short: Miller indices and XRD
oneline: Miller indices name planes and directions, and Bragg's law turns the angles of X-ray peaks into the spacing of those planes.
sources: a typical first-year materials course
reading: Averill & Eldredge §12.3 (X-ray diffraction); try the Unit Cell Viewer lab in plane mode
needs: 7

=== source
## 8.1 Directions
A direction $[uvw]$ is the vector from the origin in units of the cell edges, reduced to the smallest whole numbers. A negative index is written with a bar, $[\bar110]$. Angle brackets $\langle110\rangle$ mean the whole **family** of equivalent directions.

## 8.2 Planes
To index a plane: find its intercepts on the axes in units of $a$, $b$, $c$; take **reciprocals**; clear fractions. A plane parallel to an axis has an intercept at infinity, so its index is 0. Round brackets $(hkl)$ mean one plane and curly brackets $\{hkl\}$ a family. If the plane passes through the origin, move the origin. In cubic crystals only, the direction $[hkl]$ is perpendicular to the plane $(hkl)$.

> [!example] Index a plane
> Intercepts at $x = \frac12a$, $y = b$, parallel to $z$. Reciprocals: 2, 1, 0. The plane is $(210)$.

## 8.3 Spacing and angles in cubic crystals
Neighbouring $(hkl)$ planes are separated by $d_{hkl} = \frac{a}{\sqrt{h^2+k^2+l^2}}$. The angle between two directions follows from the dot product: $\cos\theta = \frac{u_1u_2 + v_1v_2 + w_1w_2}{\sqrt{u_1^2+v_1^2+w_1^2}\sqrt{u_2^2+v_2^2+w_2^2}}$. Low-index planes are widely spaced and densely packed.

## 8.4 Bragg's law
X-rays reflected from parallel planes reinforce when the extra path is a whole number of wavelengths: $n\lambda = 2d\sin\theta$. Here $\theta$ is the angle between the beam and the **plane**, not the normal. Diffractometers plot intensity against $2\theta$. The most common source is Cu Kα, with $\lambda = 0.1542$ nm.

## 8.5 Which peaks appear
Extra atoms in the cell cancel some reflections (**systematic absences**). Simple cubic shows all; **BCC** shows only planes with $h+k+l$ **even**; **FCC** only planes with $h, k, l$ **all odd or all even**. So the ratios of $\sin^2\theta$ for successive peaks run 2, 4, 6, 8… for BCC and 3, 4, 8, 11, 12… for FCC.

## 8.6 What a diffraction pattern tells you
Peak positions give the lattice parameter and the phases present. Peak widths increase when crystallites are very small, as in the Scherrer equation $t = \frac{K\lambda}{\beta\cos\theta}$, with $K \approx 0.9$ and $\beta$ in radians. Changed intensities show **texture**. Shifted peaks show elastic strain or a change of composition. A broad hump shows an amorphous material.

=== simple
> [!oneline] In one sentence
> Miller indices are addresses for planes, and Bragg's law measures how far apart those planes are.

Shine X-rays at a crystal and you get bright reflections only at special angles, like the colours from the grooves of a CD. Each angle belongs to one set of planes. Measure the angles and you can name the structure and size the unit cell without ever seeing an atom.

## Naming (8.1–8.2)
- [[08 Definitions#Direction indices|Direction]] $[uvw]$; plane $(hkl)$; families $\langle\rangle$ and $\{\}$.
- Intercepts → reciprocals → whole numbers.

## Measuring (8.3–8.4)
- Cubic spacing $d = a/\sqrt{h^2+k^2+l^2}$.
- [[08 Definitions#Bragg's law|Bragg's law]] $n\lambda = 2d\sin\theta$.

## Patterns (8.5–8.6)
- BCC: $h+k+l$ even. FCC: all odd or all even.
- Wide peaks mean tiny crystals; a hump means amorphous.

## Common mistakes
- Using $2\theta$ from the graph in Bragg's law without halving it.
- Forgetting to take reciprocals of the intercepts.

## Links to related chapters
- [[07 Simple Notes|7 · Crystal structures]]: the cells being measured.
- [[27 Simple Notes|27 · Characterisation]]: XRD next to microscopes and spectroscopy.

=== defs
Miller indices :: Three integers $(hkl)$ found from the reciprocals of a plane's intercepts on the crystal axes.
Direction indices :: The smallest whole-number components $[uvw]$ of a vector along a crystal direction.
Family of planes :: All the planes equivalent by symmetry, written $\{hkl\}$.
Interplanar spacing :: The perpendicular distance between neighbouring parallel planes of the same indices.
Bragg's law :: The condition $n\lambda = 2d\sin\theta$ for constructive interference from crystal planes.
Systematic absence :: A reflection with zero intensity because waves from atoms in the cell cancel.
Texture :: A non-random distribution of grain orientations.

=== eqns
### Interplanar spacing, cubic
$$ d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}} $$
where $d_{hkl}$ = spacing of the planes, $a$ = lattice parameter.
Use it for cubic crystals only.

### Bragg's law
$$ n\lambda = 2d\sin\theta $$
where $\lambda$ = X-ray wavelength, $d$ = plane spacing, $\theta$ = angle between beam and plane, $n$ = order of the reflection.
Use it to turn a peak angle into a spacing.

### Lattice parameter from a peak
$$ a = \frac{\lambda\sqrt{h^2+k^2+l^2}}{2\sin\theta} $$
where $a$ = lattice parameter.
Use it for a first-order peak of a cubic crystal.

### Scherrer equation
$$ t = \frac{K\lambda}{\beta\cos\theta} $$
where $t$ = crystallite size, $\beta$ = extra peak width in radians, $K$ = shape factor of about 0.9.
Use it for crystallites smaller than about 100 nm.

=== cards
What do round brackets $(hkl)$ mean? :: One specific plane.
What do angle brackets $\langle uvw\rangle$ mean? :: A family of equivalent directions.
Index of a plane parallel to the $z$ axis? :: $l = 0$.
Reflection rule for BCC? :: $h+k+l$ even.
Reflection rule for FCC? :: $h$, $k$, $l$ all odd or all even.
First FCC peak? :: 111.
First BCC peak? :: 110.
Wavelength of Cu Kα? :: 0.1542 nm.

=== why
Why are X-rays used to study crystals and not visible light? :: Diffraction needs a wavelength close to the spacing of the planes, which is about 0.1 to 0.3 nm. Visible light has a wavelength over a thousand times longer. :: wavelength; spacing; longer
Why does BCC show no 100 reflection? :: Waves from the plane of body-centre atoms, halfway between the corner planes, are exactly half a wavelength out of step. They cancel the waves from the corner atoms. :: halfway | body-centre; half a wavelength | out of phase; cancel
Why do very small crystals give broad peaks? :: There are too few planes to cancel completely the waves at angles slightly away from the Bragg angle. Some intensity is left on each side, so the peak is wide. :: few planes; cancel; angle

=== mcq
A plane cuts the axes at $a$, $b$ and $c/2$. Its Miller indices are
* (112)
- (221)
- (11½)
- (122)
? Reciprocals of 1, 1, ½ are 1, 1, 2.

Which reflection is absent for an FCC metal?
* 110
- 111
- 200
- 220
? 1, 1, 0 are mixed odd and even.

In Bragg's law $\theta$ is the angle between the beam and
* the crystal plane
- the normal to the plane
- the detector
- the sample edge
? The detector sits at $2\theta$ to the incoming beam.

Which cubic planes have the largest spacing?
* {100}
- {110}
- {111}
- {210}
? $d$ falls as $h^2+k^2+l^2$ rises.

=== tf
In a cubic crystal [111] is perpendicular to (111). :: T :: This is true for cubic crystals only.
A plane with intercept at infinity has index 0. :: T :: $1/\infty = 0$.
A larger lattice parameter moves peaks to higher angles. :: F :: Larger $d$ means smaller $\sin\theta$.
An amorphous solid gives sharp peaks. :: F :: It gives broad humps.

=== short
Copper ($a = 0.3615$ nm) is studied with X-rays of wavelength 0.1542 nm. Find $2\theta$ for the 111 peak. [3]
ms: $d_{111} = 0.3615/\sqrt3 = 0.2087$ nm ✓ | $\sin\theta = 0.1542/(2\times0.2087) = 0.369$ ✓ | $\theta = 21.7°$, so $2\theta = 43.4°$ ✓
kw: 0.2087 | 0.209; 0.369; 43.4 | 43.3

Explain how XRD could show whether an unknown cubic metal is BCC or FCC. [3]
ms: Measure $\theta$ for several peaks and find $\sin^2\theta$ ✓ | Ratios 2:4:6:8 show BCC ✓ | Ratios 3:4:8:11 show FCC ✓
kw: sin²; 2 | 4 | 6; 3 | 8 | 11

=== derivs
### Bragg's law
start: Two rays reflect from neighbouring planes a distance $d$ apart at angle $\theta$.
1. The lower ray travels an extra distance on the way in: $d\sin\theta$.
2. It travels the same extra distance on the way out.
3. The total path difference is $2d\sin\theta$.
4. Constructive interference needs a whole number of wavelengths.
goal: $n\lambda = 2d\sin\theta$

### Peak ratios for a cubic crystal
start: $\lambda = 2d\sin\theta$ and $d = a/\sqrt{h^2+k^2+l^2}$.
1. Substitute for $d$: $\sin\theta = \frac{\lambda\sqrt{h^2+k^2+l^2}}{2a}$.
2. Square both sides.
3. $\frac{\lambda^2}{4a^2}$ is the same for every peak.
4. So the ratios of $\sin^2\theta$ equal the ratios of $h^2+k^2+l^2$.
goal: $\sin^2\theta = \frac{\lambda^2}{4a^2}(h^2+k^2+l^2)$

=== order
### Indexing a cubic diffraction pattern
- Read $2\theta$ for each peak
- Halve each angle to get $\theta$
- Calculate $\sin^2\theta$
- Find the ratios to the first peak
- Match the ratios to SC, BCC or FCC
- Assign $hkl$ to each peak
- Calculate the lattice parameter

=== oddone
111; 200; 220; 210 :: 210 :: It is mixed odd and even, so FCC does not show it.
110; 200; 211; 111 :: 111 :: $h+k+l$ is odd, so BCC does not show it.

=== classify
### Allowed reflection? :: FCC only; BCC only; both; neither
111 :: FCC only
110 :: BCC only
200 :: both
100 :: neither
211 :: BCC only
220 :: both
311 :: FCC only
210 :: neither

=== cause
The sample is heated and expands :: Peaks move to lower angles
Crystallites shrink to a few nanometres :: Peaks become broader
The sample is a rolled sheet with texture :: The relative peak intensities change
A second phase forms :: An extra set of peaks appears

=== mistakes
The peak is at $2\theta = 40°$, so $\sin40°$ goes in Bragg's law. :: Use $\theta = 20°$.
The plane with intercepts 1, 2, 3 is (123). :: Take reciprocals: $1, \frac12, \frac13$ gives (632).
$[hkl]$ is always normal to $(hkl)$. :: Only in cubic crystals.

=== spec
### Indices and diffraction
- Index directions and planes, including negative indices and families.
- Use the cubic spacing formula and angles between directions.
- Derive and use Bragg's law.
- Apply the reflection rules for BCC and FCC.
- Interpret peak position, width and intensity.

=== teach
Explain to a friend how an X-ray pattern can prove that a metal is FCC and tell you the size of its unit cell.

=== walk
### Identify the metal
q: With $\lambda = 0.1542$ nm, a cubic metal gives its first three peaks at $2\theta = 44.7°$, $65.0°$ and $82.3°$. Find the structure and lattice parameter.
1. Halve the angles and find $\sin^2\theta$. :: $\theta = 22.35°, 32.5°, 41.15°$ give 0.1446, 0.2887, 0.4330.
2. Take the ratios. :: 1 : 2.00 : 2.99, which is 2 : 4 : 6.
3. Match to a structure. :: 2, 4, 6 is BCC (or simple cubic 1, 2, 3; BCC is far more likely for a metal), so the peaks are 110, 200, 211.
4. Find $a$ from the first peak. :: $a = \frac{0.1542\sqrt2}{2\sin22.35°} = 0.287$ nm.
5. Compare with known metals. :: This matches α-iron (0.2866 nm).
ans: BCC, $a = 0.287$ nm: iron

=== explain
An X-ray pattern of a cold-rolled copper sheet has the same peak positions as copper powder, but the peaks are broader and their relative heights are different. Explain what each observation shows. [3]
ms: The same positions show the same phase and lattice parameter ✓ | Broader peaks show small crystallites or non-uniform strain from cold work ✓ | Different relative heights show that the grains have a preferred orientation (texture) ✓

%%%% 9
=== meta
title: Defects in crystals
short: Crystal defects
oneline: Real crystals always contain defects, and controlling them is how most useful properties are made.
sources: a typical first-year materials course, checked against Averill and Eldredge (section 12.4) and the DOE Material Science handbook
reading: Averill & Eldredge §12.4; DOE Material Science handbook, Module 1 (imperfections)
needs: 7

=== source
## 9.1 Vacancies
A **vacancy** is a missing atom. Making one costs energy, but it increases entropy, so at any temperature above absolute zero some are present at equilibrium: $\frac{n_v}{N} = \exp\left(-\frac{Q_v}{kT}\right)$. For copper $Q_v \approx 0.9$ eV. The fraction is negligible at room temperature and about $10^{-4}$ just below the melting point. Rapid quenching can trap extra vacancies.

## 9.2 Solute atoms
A **substitutional** atom replaces a host atom. The **Hume-Rothery rules** favour wide solubility when the atomic radii differ by less than about 15%, the crystal structures match, the electronegativities are similar and the valencies are equal. Copper and nickel meet all of these and mix in any proportion. An **interstitial** atom, such as C, N or H in iron, sits in a gap between host atoms.

## 9.3 Defects in ionic crystals
Charge must stay balanced. A **Schottky** defect is a matched set of cation and anion vacancies. A **Frenkel** defect is an ion moved from its site to an interstitial one, leaving a vacancy. Adding ions of a different charge also makes vacancies: each Ca²⁺ replacing a Zr⁴⁺ in zirconia creates one oxygen vacancy, which lets oxygen ions move. That is how oxygen sensors and solid-oxide fuel cells work.

## 9.4 Dislocations
A **dislocation** is a line defect. An **edge** dislocation is the edge of an extra half-plane of atoms; its **Burgers vector** $\mathbf b$ is perpendicular to the line. A **screw** dislocation has $\mathbf b$ parallel to the line. Most are mixed. The **dislocation density** is the line length per unit volume: roughly $10^{10}$ m⁻² in annealed metal and $10^{15}$–$10^{16}$ m⁻² after heavy cold work. A dislocation cannot end inside a perfect crystal: it ends at a surface or grain boundary, or forms a loop or a node.

## 9.5 Surfaces and boundaries
**Grain boundaries** separate crystals of different orientation. Atoms there are less well bonded, so boundaries have energy, diffuse faster and corrode more easily. A **twin boundary** is a mirror plane with low energy. A **stacking fault** is a mistake in the order of close-packed planes. Grains grow when a metal is hot, because this reduces the total boundary area.

## 9.6 Volume defects
**Pores**, cracks and **inclusions** (such as slag or sulfides) are three-dimensional. They act as stress concentrators and often start failures.

=== simple
> [!oneline] In one sentence
> No crystal is perfect, and the imperfections are what make metals bend, alloys strong and semiconductors work.

Picture a huge marching band. One person is missing (a vacancy), one is the wrong height (a solute atom), an extra row has squeezed in halfway back (a dislocation), and two bands meet at an angle (a grain boundary). Each kind of flaw changes how the whole thing behaves.

## Point defects (9.1–9.3)
- [[09 Definitions#Vacancy|Vacancies]] rise exponentially with temperature.
- [[09 Definitions#Substitutional solute|Substitutional]] or [[09 Definitions#Interstitial solute|interstitial]] solute.
- Ionic crystals: Schottky (pairs) and Frenkel (moved ion).

## Line defects (9.4)
- Edge: $\mathbf b \perp$ line. Screw: $\mathbf b \parallel$ line.
- Cold work raises the [[09 Definitions#Dislocation density|dislocation density]] enormously.

## Area and volume defects (9.5–9.6)
- Grain boundaries, twins and stacking faults.
- Pores and inclusions start cracks.

## Common mistakes
- Using °C instead of K in the exponential.
- Mixing up eV per atom ($k$) with J per mole ($R$).

## Links to related chapters
- [[10 Simple Notes|10 · Diffusion]]: atoms move by using vacancies.
- [[11 Simple Notes|11 · Dislocations and strengthening]]: defects that control strength.

=== defs
Vacancy :: A lattice site with its atom missing.
Substitutional solute :: A foreign atom that takes the place of a host atom.
Interstitial solute :: A small foreign atom in the gap between host atoms.
Schottky defect :: A charge-balanced set of cation and anion vacancies.
Frenkel defect :: An ion displaced from its normal site to an interstitial site, leaving a vacancy.
Edge dislocation :: A line defect at the edge of an extra half-plane of atoms, with the Burgers vector perpendicular to the line.
Screw dislocation :: A line defect whose Burgers vector is parallel to the line.
Burgers vector :: The vector that gives the size and direction of the slip a dislocation causes.
Dislocation density :: The total length of dislocation line per unit volume.
Grain boundary :: The surface between two crystals of different orientation.
Inclusion :: A particle of foreign material trapped in a solid.

=== eqns
### Equilibrium vacancy fraction
$$ \frac{n_v}{N} = \exp\left(-\frac{Q_v}{kT}\right) $$
where $n_v$ = number of vacancies, $N$ = number of atomic sites, $Q_v$ = energy to form a vacancy, $k$ = Boltzmann constant, $T$ = absolute temperature.
Use it with $k = 8.617\times10^{-5}$ eV K⁻¹ when $Q_v$ is in eV.

### Number of atomic sites
$$ N = \frac{\rho N_A}{M} $$
where $N$ = sites per unit volume, $\rho$ = density, $M$ = molar mass.
Use it to turn the fraction into vacancies per cubic metre.

### Weight per cent to atomic per cent
$$ x_A = \frac{w_A/M_A}{w_A/M_A + w_B/M_B} $$
where $x_A$ = atomic fraction of A, $w_A$ = weight fraction of A, $M_A$ = molar mass of A.
Use it to convert alloy compositions.

=== cards
What is a vacancy? :: A missing atom.
Three interstitial solutes in iron? :: Carbon, nitrogen, hydrogen.
Size limit in the Hume-Rothery rules? :: Radii within about 15%.
Burgers vector of an edge dislocation? :: Perpendicular to the line.
Burgers vector of a screw dislocation? :: Parallel to the line.
Schottky or Frenkel: which changes the density more? :: Schottky, because ions are missing.
Dislocation density of annealed metal? :: About $10^{10}$ m⁻².

=== why
Why do crystals contain vacancies even at equilibrium? :: Creating a vacancy raises the energy but also increases the entropy of the crystal. At temperatures above absolute zero, a certain number of vacancies gives the lowest free energy. :: energy; entropy; free energy
Why do Frenkel defects usually involve the cation? :: Cations are generally smaller than anions, so they fit into interstitial sites more easily. :: smaller; interstitial
Why do grains grow when a metal is held at high temperature? :: Grain boundaries have extra energy because atoms there are less well bonded. Growth of large grains at the expense of small ones reduces the total boundary area and energy. :: energy; area; reduces

=== mcq
Raising the temperature makes the equilibrium vacancy fraction
* increase exponentially
- increase linearly
- decrease
- stay constant
? It follows $\exp(-Q_v/kT)$.

Copper and nickel dissolve in each other completely because
* they have the same structure and similar atoms
- nickel is interstitial
- they have very different radii
- they form an ionic compound
? They satisfy all the Hume-Rothery rules.

A dislocation line cannot
* end inside a perfect crystal
- form a loop
- end at a free surface
- be curved
? Its Burgers vector must be conserved along the line.

Doping ZrO₂ with CaO increases oxygen-ion conduction because it creates
* oxygen vacancies
- free electrons
- zirconium vacancies
- dislocations
? Each Ca²⁺ on a Zr⁴⁺ site needs one O²⁻ to be missing.

=== tf
Dislocations are equilibrium defects like vacancies. :: F :: Their energy is too high; they come from solidification and deformation.
Carbon in iron is an interstitial solute. :: T :: It sits in the gaps.
A twin boundary has higher energy than a normal grain boundary. :: F :: It is a well-fitting, low-energy boundary.
Cold work increases dislocation density. :: T :: From about $10^{10}$ to $10^{15}$ m⁻² or more.

=== short
Calculate the fraction of vacant sites in copper at 1000 K, taking $Q_v = 0.90$ eV and $k = 8.62\times10^{-5}$ eV K⁻¹. [2]
ms: $\exp\left(-0.90/(8.62\times10^{-5}\times1000)\right)$ ✓ | $2.9\times10^{-5}$ ✓
kw: exp; 2.9 × 10⁻⁵

State two Hume-Rothery rules for extensive substitutional solubility. [2]
ms: Atomic radii within about 15% ✓ | Same crystal structure, similar electronegativity, or same valency ✓
kw: 15%; structure | electronegativity | valency

=== derivs
### Equilibrium number of vacancies
start: Free energy change on adding $n$ vacancies to $N$ sites ($n \ll N$): $\Delta G = nQ_v - T\Delta S$.
1. The number of arrangements is $W = \frac{(N+n)!}{N!\,n!}$, and $\Delta S = k\ln W$.
2. With Stirling's approximation, $\frac{d\Delta S}{dn} = k\ln\frac{N+n}{n} \approx k\ln\frac Nn$.
3. At equilibrium $\frac{d\Delta G}{dn} = 0$, so $Q_v = kT\ln\frac Nn$.
4. Rearrange for $n/N$.
goal: $\frac{n_v}{N} = \exp(-Q_v/kT)$

=== order
### Defects from zero to three dimensions
- Vacancy
- Dislocation
- Grain boundary
- Pore

=== oddone
vacancy; interstitial atom; substitutional atom; screw dislocation :: screw dislocation :: It is a line defect; the others are point defects.
grain boundary; twin boundary; stacking fault; inclusion :: inclusion :: It is a volume defect; the others are planar.

=== classify
### What dimension is the defect? :: point; line; planar; volume
vacancy :: point
edge dislocation :: line
grain boundary :: planar
pore :: volume
interstitial carbon :: point
stacking fault :: planar
slag inclusion :: volume
screw dislocation :: line

=== cause
A metal is quenched from near its melting point :: Extra vacancies are trapped
A metal is heavily cold-worked :: Its dislocation density rises by many orders of magnitude
Ca²⁺ replaces Zr⁴⁺ in zirconia :: Oxygen vacancies form
A metal is held hot for a long time :: Its grains grow

=== mistakes
A pure crystal cooled slowly has no defects. :: It still contains equilibrium vacancies.
The Burgers vector of an edge dislocation lies along the line. :: It is perpendicular; parallel is a screw.
At 500 °C use $T = 500$ in the exponential. :: Use kelvin: 773 K.

=== spec
### Crystal defects
- Calculate equilibrium vacancy fractions.
- Apply the Hume-Rothery rules.
- Describe Schottky and Frenkel defects and charge balance.
- Describe edge and screw dislocations and the Burgers vector.
- Describe grain boundaries, twins, stacking faults and volume defects.
- Convert between weight and atomic per cent.

=== teach
Explain to a friend why a perfect crystal would be less useful than an imperfect one, with three examples.

=== walk
### Vacancies per cubic metre
q: Find the number of vacancies per m³ in copper at 1300 K. $\rho = 8900$ kg m⁻³, $M = 63.5$ g mol⁻¹, $Q_v = 0.90$ eV.
1. Find the number of sites per m³. :: $N = \frac{8900\times6.022\times10^{23}}{0.0635} = 8.44\times10^{28}$ m⁻³.
2. Work out $kT$. :: $8.617\times10^{-5}\times1300 = 0.1120$ eV.
3. Find the fraction. :: $\exp(-0.90/0.1120) = 3.2\times10^{-4}$.
4. Multiply. :: $n_v = 8.44\times10^{28}\times3.2\times10^{-4} = 2.7\times10^{25}$ m⁻³.
ans: About $2.7\times10^{25}$ m⁻³

=== explain
Explain why carbon forms an interstitial solid solution in iron, while nickel forms a substitutional one. [3]
ms: Carbon atoms are much smaller than iron atoms ✓ | so they fit into the gaps between iron atoms ✓ | Nickel atoms are close in size to iron (within 15%), so they replace iron atoms on lattice sites ✓

%%%% 10
=== meta
title: Diffusion
short: Diffusion
oneline: Atoms in solids move by random jumps, giving a net flow down a concentration gradient that speeds up exponentially with temperature.
sources: a typical first-year materials course
reading: MIT 3.091 (diffusion lectures and problems)
needs: 9

=== source
## 10.1 How atoms move
In **vacancy diffusion** an atom hops into a neighbouring empty site. In **interstitial diffusion** a small atom hops between gaps, with no need for a vacancy, so carbon moves in iron far faster than iron itself. Each jump needs enough thermal energy to squeeze between neighbours. The jumps are random; the net flow appears because more atoms leave a crowded region than enter it.

## 10.2 Fick's first law
In the **steady state** (concentration at each point does not change), $J = -D\frac{dc}{dx}$. The **flux** $J$ is the amount crossing unit area per second, and $D$ is the **diffusion coefficient** in m² s⁻¹. The minus sign means flow is down the gradient. An example is hydrogen passing through the wall of a steel tank.

> [!example] Gas through a wall
> $D = 2.0\times10^{-10}$ m² s⁻¹, and $c$ falls by 1.5 kg m⁻³ across 3.0 mm. $J = 2.0\times10^{-10}\times\frac{1.5}{3.0\times10^{-3}} = 1.0\times10^{-7}$ kg m⁻² s⁻¹.

## 10.3 Temperature
$D = D_0\exp\left(-\frac{Q}{RT}\right)$. A plot of $\ln D$ against $1/T$ is a straight line of gradient $-Q/R$: an **Arrhenius plot**. A high activation energy $Q$ means a steep line and a strong dependence on temperature.

## 10.4 Fick's second law
When concentration changes with time, $\frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2}$. For a thick solid whose surface is held at $c_s$, starting from uniform $c_0$, $\frac{c - c_0}{c_s - c_0} = 1 - \text{erf}\left(\frac{x}{2\sqrt{Dt}}\right)$.

## 10.5 The square-root rule
The useful idea is the **diffusion distance**, $x \approx \sqrt{Dt}$. To diffuse twice as far takes four times as long. For the same result at a different temperature, keep $Dt$ constant.

## 10.6 Fast paths and uses
Diffusion is faster along dislocations, grain boundaries and surfaces than through the lattice. These paths matter most at lower temperatures and in fine-grained materials. Diffusion controls **carburising** (hardening a steel surface with carbon), doping silicon, sintering, creep, and joining by diffusion bonding.

=== simple
> [!oneline] In one sentence
> Atoms jiggle and hop at random, and the result is a slow spread from crowded to empty that heat makes much faster.

Put a drop of ink in still water and it spreads. The same happens inside solids, only far more slowly. Heat the solid and the atoms hop much more often, so a job that would take centuries at room temperature takes hours in a furnace.

## Mechanisms (10.1)
- [[10 Definitions#Vacancy diffusion|Vacancy]] (slow) and [[10 Definitions#Interstitial diffusion|interstitial]] (fast).

## Fick's laws (10.2, 10.4)
- Steady: $J = -D\,dc/dx$.
- Changing: use the error function solution.

## Rules of thumb (10.3, 10.5–10.6)
- $D = D_0e^{-Q/RT}$.
- Distance $\approx \sqrt{Dt}$: twice as far takes four times as long.
- Grain boundaries and surfaces are fast paths.

## Common mistakes
- Doubling the time to double the depth: it needs four times.
- Using °C in the Arrhenius equation.

## Links to related chapters
- [[16 Simple Notes|16 · Nucleation and growth]]: diffusion sets the pace.
- [[20 Simple Notes|20 · Fatigue and creep]]: diffusion lets hot metals flow.

=== defs
Diffusion :: The net movement of atoms down a concentration (strictly, chemical potential) gradient by random thermal jumps.
Vacancy diffusion :: Diffusion in which atoms jump into neighbouring vacant sites.
Interstitial diffusion :: Diffusion in which small atoms jump between interstitial sites.
Flux :: The amount of substance crossing unit area per unit time.
Diffusion coefficient :: The constant $D$ that links flux to concentration gradient.
Activation energy :: The energy barrier that must be overcome for a jump or reaction.
Carburising :: Diffusing carbon into the surface of steel to make it harder.
Steady state :: A condition in which the concentration at each point does not change with time.

=== eqns
### Fick's first law
$$ J = -D\frac{dc}{dx} $$
where $J$ = flux, $D$ = diffusion coefficient, $c$ = concentration.
Use it in the steady state.

### Fick's second law
$$ \frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2} $$
where $c$ = concentration, $t$ = time.
Use it when concentration changes with time and $D$ is constant.

### Arrhenius equation for diffusion
$$ D = D_0\exp\left(-\frac{Q}{RT}\right) $$
where $D_0$ = pre-exponential factor, $Q$ = activation energy, $R$ = gas constant, $T$ = absolute temperature.
Use it to find $D$ at any temperature.

### Constant surface concentration
$$ \frac{c - c_0}{c_s - c_0} = 1 - \text{erf}\left(\frac{x}{2\sqrt{Dt}}\right) $$
where $c_0$ = starting concentration, $c_s$ = surface concentration, $x$ = depth.
Use it for carburising a thick piece.

### Diffusion distance
$$ x \approx \sqrt{Dt} $$
where $x$ = characteristic distance.
Use it for quick estimates and scaling.

=== cards
Units of $D$? :: m² s⁻¹.
Gradient of $\ln D$ against $1/T$? :: $-Q/R$.
Time to diffuse three times as far? :: Nine times as long.
Which is faster in iron: C or Fe? :: Carbon, because it is interstitial.
Which paths are fastest: lattice, grain boundary, surface? :: Surface, then grain boundary, then lattice.
When can you use Fick's first law? :: In the steady state.

=== why
Why does carbon diffuse much faster than nickel in iron? :: Carbon is small and moves between interstitial sites, most of which are empty. Nickel is substitutional and must wait for a vacancy next to it, and its activation energy is higher. :: interstitial; vacancy; activation energy
Why does diffusion speed up so strongly with temperature? :: Each jump needs enough thermal energy to pass an activation barrier. The fraction of atoms with that energy rises exponentially with temperature. :: activation | barrier; exponential
Why is grain-boundary diffusion important at low temperatures? :: It has a lower activation energy than lattice diffusion because the packing is more open. At low temperatures lattice diffusion becomes very slow, so the boundary path dominates. :: lower activation energy; lattice; slow

=== mcq
A carburised layer 0.5 mm deep forms in 2 h. At the same temperature a 1.0 mm layer takes
* 8 h
- 4 h
- 2.8 h
- 16 h
? $x \propto \sqrt t$, so time goes up fourfold.

The minus sign in Fick's first law shows that
* atoms flow from high to low concentration
- $D$ is negative
- the flux is always zero
- the temperature falls
? Flow is down the gradient.

On an Arrhenius plot, a steeper line means
* a higher activation energy
- a larger $D_0$
- faster diffusion at all temperatures
- a lower melting point
? Gradient $= -Q/R$.

For the same carbon profile at a higher temperature, keep constant
* $Dt$
- $D/t$
- $t$
- $Q$
? The solution depends on $x/\sqrt{Dt}$.

=== tf
Diffusion needs a concentration gradient for atoms to jump. :: F :: Atoms jump at random anyway; the gradient gives a net flow.
Self-diffusion occurs in pure metals. :: T :: It can be followed with radioactive tracers.
Doubling $T$ doubles $D$. :: F :: The dependence is exponential.
A fine-grained metal has more fast diffusion paths. :: T :: It has more grain boundary.

=== short
For carbon in γ-iron $D_0 = 2.3\times10^{-5}$ m² s⁻¹ and $Q = 148$ kJ mol⁻¹. Calculate $D$ at 1200 K. [3]
ms: $Q/RT = 148\,000/(8.314\times1200) = 14.83$ ✓ | $D = 2.3\times10^{-5}\times e^{-14.83}$ ✓ | $D = 8.3\times10^{-12}$ m² s⁻¹ ✓
kw: 14.8; exp; 8.3 × 10⁻¹²

Explain why steel is carburised at about 900–950 °C and not at 600 °C. [3]
ms: $D$ rises exponentially with temperature so carburising is much faster ✓ | Above about 912 °C (lower in steel) the iron is FCC austenite ✓ | which dissolves much more carbon than ferrite ✓
kw: faster | D; austenite | FCC; dissolve

=== derivs
### Fick's second law
start: Consider a thin slice between $x$ and $x + dx$.
1. The rate of build-up in the slice is flux in minus flux out: $J(x) - J(x+dx) = -\frac{\partial J}{\partial x}dx$.
2. This equals the rate of change of amount per unit area: $\frac{\partial c}{\partial t}dx$.
3. So $\frac{\partial c}{\partial t} = -\frac{\partial J}{\partial x}$.
4. Substitute Fick's first law with constant $D$.
goal: $\frac{\partial c}{\partial t} = D\frac{\partial^2c}{\partial x^2}$

### Activation energy from two measurements
start: $D_1 = D_0e^{-Q/RT_1}$ and $D_2 = D_0e^{-Q/RT_2}$.
1. Divide: $\frac{D_2}{D_1} = \exp\left[-\frac QR\left(\frac1{T_2} - \frac1{T_1}\right)\right]$.
2. Take logarithms: $\ln\frac{D_2}{D_1} = \frac QR\left(\frac1{T_1} - \frac1{T_2}\right)$.
3. Rearrange for $Q$.
goal: $Q = \frac{R\ln(D_2/D_1)}{1/T_1 - 1/T_2}$

=== order
### Case-hardening a gear by carburising
- Machine the gear from low-carbon steel
- Heat it into the austenite range
- Hold it in a carbon-rich gas
- Carbon diffuses into the surface
- Quench to form hard martensite at the surface
- Temper gently

=== oddone
C in Fe; H in Fe; N in Fe; Ni in Fe :: Ni in Fe :: Nickel is substitutional; the others are interstitial.

=== classify
### Interstitial or vacancy diffusion? :: interstitial; vacancy
carbon in iron :: interstitial
copper in copper :: vacancy
hydrogen in steel :: interstitial
nickel in copper :: vacancy
nitrogen in iron :: interstitial
zinc in copper :: vacancy

=== cause
The temperature is raised :: $D$ increases exponentially
The time is quadrupled :: The diffusion distance doubles
The grain size is reduced :: Grain-boundary diffusion becomes more important
A wall is made twice as thick in the steady state :: The flux halves

=== mistakes
Twice the time gives twice the depth. :: Depth goes as $\sqrt t$, so it gives 1.41 times the depth.
$D$ has units m s⁻¹. :: They are m² s⁻¹.
Diffusion stops when the concentration is uniform. :: Atoms keep jumping; only the net flow stops.

=== spec
### Diffusion
- Describe vacancy and interstitial mechanisms.
- Use Fick's first law in the steady state.
- Use the Arrhenius equation and find $Q$ from data.
- Apply the error-function solution and $x \approx \sqrt{Dt}$.
- Explain fast diffusion paths and industrial uses.

=== teach
Explain to a friend how carbon gets into the surface of a steel gear and how you would choose the furnace time.

=== walk
### Same depth, higher temperature
q: Carburising takes 10 h at 1173 K. $Q = 148$ kJ mol⁻¹. How long for the same depth at 1273 K?
1. What must stay the same? :: $D_1t_1 = D_2t_2$.
2. Find the ratio of $D$. :: $\ln\frac{D_2}{D_1} = \frac{148\,000}{8.314}\left(\frac1{1173} - \frac1{1273}\right) = 1.192$.
3. Take the exponential. :: $D_2/D_1 = 3.29$.
4. Find the new time. :: $t_2 = 10/3.29 = 3.0$ h.
ans: About 3.0 h

=== explain
A steel tank stores hydrogen at high pressure. Suggest and explain three ways to reduce the rate at which hydrogen leaks through the wall by diffusion. [3]
ms: Use a thicker wall, which reduces the concentration gradient ✓ | Keep the tank cooler, which reduces $D$ exponentially ✓ | Line the tank with a material in which hydrogen has a low solubility or diffusion coefficient ✓

%%%% 11
=== meta
title: Dislocations and strengthening
short: Strengthening
oneline: Metals deform by moving dislocations, so every way of strengthening a metal is a way of getting in their way.
sources: a typical first-year materials course, checked against the MIT 3.11 module on dislocations
reading: Roylance, *Dislocation Basis of Yield and Creep* (MIT 3.11)
needs: 8, 9

=== source
## 11.1 Why metals are weaker than theory predicts
To slide a whole plane of atoms at once would need a shear stress of about $G/2\pi$, several GPa. Real metals yield at stresses hundreds or thousands of times lower, because slip happens one row at a time: a **dislocation** glides through, like moving a carpet by pushing a ruck across it.

## 11.2 Slip systems
Slip happens on the most closely packed planes in the most closely packed directions. A plane and a direction in it form a **slip system**. FCC has 12: {111}⟨110⟩. BCC slips along ⟨111⟩ on {110} and other planes. HCP has only 3 easy ones on the basal plane. A polycrystal needs **5 independent systems** to change shape freely (the von Mises condition), which is why many HCP metals are less ductile.

## 11.3 Schmid's law
For a single crystal pulled with stress $\sigma$, the **resolved shear stress** on a slip system is $\tau = \sigma\cos\phi\cos\lambda$. The angles are from the load to the plane normal ($\phi$) and to the slip direction ($\lambda$). Slip starts when $\tau$ reaches the **critical resolved shear stress**. The largest possible **Schmid factor** $\cos\phi\cos\lambda$ is 0.5, at 45°.

> [!example] Yield of a single crystal
> $\phi = 40°$, $\lambda = 55°$ and $\tau_c = 1.0$ MPa. $\sigma_y = \frac{1.0}{\cos40°\cos55°} = \frac{1.0}{0.439} = 2.3$ MPa.

## 11.4 Four ways to strengthen
**Grain refinement**: boundaries block dislocations. The **Hall–Petch** equation is $\sigma_y = \sigma_0 + k_yd^{-1/2}$. It is the only common method that also improves toughness. **Solid solution**: misfitting atoms strain the lattice; the effect grows roughly as $\sqrt c$. **Work hardening**: more dislocations tangle; $\tau = \tau_0 + \alpha Gb\sqrt\rho$ with $\alpha \approx 0.3$–0.6. **Precipitation hardening**: small particles spaced $L$ apart force dislocations to bow around them, needing $\tau \approx \frac{Gb}{L}$ (**Orowan** bowing).

## 11.5 Annealing
Cold-worked metal stores energy. Heating it brings three stages. **Recovery**: dislocations rearrange and stresses relax, with little loss of strength. **Recrystallisation**: new strain-free grains form, strength falls and ductility returns; it typically happens at about 0.3–0.5 of the melting temperature in kelvin. **Grain growth**: grains coarsen. Working above the recrystallisation temperature is **hot working**; below it is **cold working**.

## 11.6 Age hardening
An alloy such as Al–4% Cu is **solution treated** (heated until the copper dissolves), **quenched** to trap it, then **aged** at a modest temperature. Fine precipitates grow and the strength rises to a peak. If aged too long the particles coarsen and spread apart, and strength falls: **overageing**.

=== simple
> [!oneline] In one sentence
> A metal is as strong as the obstacles in the path of its dislocations.

Moving a big carpet is hard, but push a ruck across it and it creeps along easily. Metals deform the same way: a line of misplaced atoms ripples through. Put things in its way, such as grain walls, odd-sized atoms, tangles or tiny particles, and the metal gets stronger.

## Slip (11.1–11.3)
- [[11 Definitions#Slip system|Slip system]] = close-packed plane + close-packed direction.
- [[11 Definitions#Schmid factor|Schmid]]: $\tau = \sigma\cos\phi\cos\lambda$, maximum factor 0.5.

## Four obstacles (11.4)
- Smaller grains, solute atoms, tangled dislocations, fine particles.
- [[11 Definitions#Hall–Petch relation|Hall–Petch]]: $\sigma_y = \sigma_0 + k_y/\sqrt d$.

## Heat treatment (11.5–11.6)
- Recovery → [[11 Definitions#Recrystallisation|recrystallisation]] → grain growth.
- Age hardening: dissolve, quench, age. Not too long.

## Common mistakes
- Saying "bonds get stronger" when a metal work-hardens.
- Using mm in Hall–Petch when $k_y$ is in MPa m^½.

## Links to related chapters
- [[18 Simple Notes|18 · Light alloys]]: age hardening in practice.
- [[22 Simple Notes|22 · Crystal plasticity]]: from one crystal to many.

=== defs
Slip :: Plastic deformation by the movement of dislocations on crystal planes.
Slip system :: A slip plane together with a slip direction lying in it.
Schmid factor :: The product $\cos\phi\cos\lambda$ that converts applied stress to resolved shear stress.
Critical resolved shear stress :: The shear stress on a slip system at which slip begins.
Hall–Petch relation :: The rise of yield stress with the inverse square root of grain size.
Solid-solution strengthening :: Strengthening by solute atoms that strain the lattice and hinder dislocations.
Precipitation hardening :: Strengthening by a fine dispersion of particles formed by heat treatment.
Recovery :: The first stage of annealing, in which dislocations rearrange and internal stress falls.
Recrystallisation :: The formation of new strain-free grains in a deformed metal on heating.
Overageing :: Loss of strength when precipitates coarsen during prolonged ageing.
Orowan bowing :: The bending of dislocations between particles, leaving loops around them.

=== eqns
### Schmid's law
$$ \tau = \sigma\cos\phi\cos\lambda $$
where $\tau$ = resolved shear stress, $\sigma$ = applied tensile stress, $\phi$ = angle between load and plane normal, $\lambda$ = angle between load and slip direction.
Use it for single crystals.

### Hall–Petch equation
$$ \sigma_y = \sigma_0 + \frac{k_y}{\sqrt d} $$
where $\sigma_y$ = yield stress, $\sigma_0$ = friction stress, $k_y$ = strengthening coefficient, $d$ = grain diameter.
Use it for grain sizes down to roughly 20 nm.

### Dislocation (Taylor) hardening
$$ \tau = \tau_0 + \alpha Gb\sqrt\rho $$
where $\alpha$ = constant of about 0.3, $G$ = shear modulus, $b$ = Burgers vector length, $\rho$ = dislocation density.
Use it for work-hardened metals.

### Orowan stress
$$ \tau = \frac{Gb}{L} $$
where $L$ = spacing between obstacles.
Use it as an estimate for hard particles that dislocations cannot cut.

### Percentage cold work
$$ \%CW = \frac{A_0 - A}{A_0}\times100 $$
where $A_0$ = original cross-sectional area, $A$ = final cross-sectional area.
Use it to describe how much a metal has been deformed.

=== cards
Slip system of FCC metals? :: {111}⟨110⟩.
How many slip systems does FCC have? :: 12.
Largest possible Schmid factor? :: 0.5.
Four strengthening mechanisms? :: Grain refinement, solid solution, work hardening, precipitation.
Which one also improves toughness? :: Grain refinement.
Three stages of annealing? :: Recovery, recrystallisation, grain growth.
Three steps of age hardening? :: Solution treat, quench, age.
What is overageing? :: Precipitates coarsen and strength falls.

=== why
Why does reducing the grain size make a metal stronger? :: Neighbouring grains have different orientations, so dislocations cannot pass straight through a boundary and pile up there. Smaller grains have more boundary and shorter pile-ups, so a higher stress is needed. :: boundary | boundaries; pile; higher stress
Why does cold working make a metal harder but less ductile? :: Deformation multiplies dislocations, which tangle and block one another. Slip becomes harder, so the yield stress rises, but there is less capacity left for further slip before fracture. :: dislocation; tangle | block; ductil | further slip
Why does strength pass through a peak during ageing? :: At first more and larger precipitates form and block dislocations. With longer ageing they coarsen and the spacing between them grows, so dislocations bow between them more easily. :: precipitate; coarsen; spacing

=== mcq
A crystal has $\phi = \lambda = 45°$. Its Schmid factor is
* 0.5
- 1.0
- 0.707
- 0.25
? $\cos^245° = 0.5$.

The yield stress rises when the grain size is reduced because
* grain boundaries block dislocations
- the atoms bond more strongly
- the density rises
- vacancies are removed
? Hall–Petch strengthening.

During recrystallisation
* new strain-free grains form
- the metal melts
- dislocations multiply
- precipitates dissolve
? Strength falls and ductility returns.

Zinc single crystals are less ductile in most orientations than copper because HCP has
* fewer slip systems
- a higher packing factor
- no dislocations
- stronger bonds
? Only three easy basal systems.

=== tf
Work hardening strengthens the atomic bonds. :: F :: It adds dislocations; the bonds are unchanged.
Smaller grains improve both strength and toughness. :: T :: The only common mechanism that does.
The Young modulus rises a lot with cold work. :: F :: It depends on bonding and hardly changes.
Slip occurs most easily on close-packed planes. :: T :: They are the most widely spaced and smoothest.

=== short
A steel has $\sigma_0 = 70$ MPa and $k_y = 0.74$ MPa m^½. Calculate its yield stress for a grain size of 25 μm. [2]
ms: $\sigma_y = 70 + 0.74/\sqrt{25\times10^{-6}}$ ✓ | $\sigma_y = 218$ MPa ✓
kw: 25 × 10⁻⁶; 218

Describe the three heat-treatment steps used to age-harden an aluminium–copper alloy and the purpose of each. [3]
ms: Solution treatment: heat to dissolve the copper into one phase ✓ | Quench: trap the copper in supersaturated solid solution ✓ | Age: hold at moderate temperature so fine precipitates form ✓
kw: dissolve; supersaturated | trap; precipitate

=== derivs
### Schmid's law
start: A bar of area $A$ carries a force $F$. The slip-plane normal is at $\phi$ to the load.
1. The area of the slip plane is $A/\cos\phi$.
2. The component of force along the slip direction is $F\cos\lambda$.
3. The resolved shear stress is $\tau = \frac{F\cos\lambda}{A/\cos\phi}$.
4. Use $\sigma = F/A$.
goal: $\tau = \sigma\cos\phi\cos\lambda$

### Theoretical shear strength
start: Planes a distance $h$ apart slide over atoms spaced $b$ apart.
1. Assume the stress varies as $\tau = \tau_{max}\sin\frac{2\pi x}{b}$.
2. For small $x$ this is $\tau \approx \tau_{max}\frac{2\pi x}{b}$.
3. Hooke's law for small shear gives $\tau = G\frac xh$.
4. Equate the two: $\tau_{max} = \frac{Gb}{2\pi h}$, and take $h \approx b$.
goal: $\tau_{max} \approx \frac{G}{2\pi}$

=== order
### Annealing a cold-worked metal
- Metal is cold-worked and full of dislocations
- Recovery relaxes internal stress
- New strain-free grains nucleate
- New grains replace the deformed ones
- Grains grow larger if heating goes on

=== oddone
grain refinement; solid solution; work hardening; annealing :: annealing :: It softens a metal; the others strengthen it.
{111}⟨110⟩; FCC; 12 systems; basal plane :: basal plane :: It belongs to HCP; the others describe FCC slip.

=== classify
### Which mechanism is this? :: grain boundary; solid solution; work hardening; precipitation
adding zinc to copper :: solid solution
ageing Al–Cu :: precipitation
wire drawing at room temperature :: work hardening
fine-grained steel :: grain boundary
hammering a copper sheet :: work hardening
γ′ particles in a nickel alloy :: precipitation
controlled rolling to small grains :: grain boundary
nickel dissolved in copper :: solid solution

=== cause
The grain size is divided by four :: The Hall–Petch term doubles
An alloy is aged too long :: Its precipitates coarsen and it softens
A cold-worked metal is heated above its recrystallisation temperature :: It becomes soft and ductile
The dislocation density rises :: The metal becomes stronger

=== mistakes
The Schmid factor can be as high as 1. :: The maximum is 0.5.
The Hall–Petch term is proportional to $d$. :: It is proportional to $d^{-1/2}$.
Precipitates harden most when they are as large as possible. :: Fine, closely spaced particles harden most.

=== spec
### Dislocations and strengthening
- Explain why real strength is far below the theoretical value.
- Identify slip systems in FCC, BCC and HCP.
- Use Schmid's law.
- Explain and calculate the four strengthening mechanisms.
- Describe annealing and age hardening.

=== teach
Explain to a friend, using the carpet idea, why metals bend and four ways to make them stronger.

=== walk
### What grain size is needed?
q: A brass has yield stresses of 75 MPa at $d = 100$ μm and 135 MPa at $d = 16$ μm. What grain size gives 180 MPa?
1. Find $d^{-1/2}$ for each. :: $100$ m^−½ and $250$ m^−½.
2. Find $k_y$. :: $\frac{135 - 75}{250 - 100} = 0.40$ MPa m^½.
3. Find $\sigma_0$. :: $75 - 0.40\times100 = 35$ MPa.
4. Solve for the new $d^{-1/2}$. :: $\frac{180 - 35}{0.40} = 362.5$ m^−½.
5. Convert to $d$. :: $d = 362.5^{-2} = 7.6\times10^{-6}$ m.
ans: 7.6 μm

=== explain
A copper wire bends easily the first time, but becomes harder to bend each time and finally snaps. Heating it red hot and cooling it makes it easy to bend again. Explain all of these observations. [5]
ms: The first bend moves the few existing dislocations easily ✓ | Bending multiplies dislocations, which tangle and block each other ✓ | so the wire work-hardens and its ductility is used up until it cracks ✓ | Heating causes recrystallisation, giving new strain-free grains ✓ | with a low dislocation density, so it is soft and ductile again ✓

%%%% 12
=== meta
title: Phase diagrams
short: Phase diagrams
oneline: A phase diagram shows which phases are stable at each temperature and composition, and the lever rule says how much of each.
sources: a typical first-year materials course
reading: try the Phase Diagram lab; Averill & Eldredge §11.7 for single-component diagrams
needs: 7, 9

=== source
## 12.1 Phases and components
A **phase** is a region with uniform structure and composition. **Components** are the elements or compounds the system is made from. A **solid solution** is one phase even though it contains two elements. The **solubility limit** is the most solute a phase can hold; beyond it a second phase appears.

## 12.2 Gibbs phase rule
At constant pressure $F = C - P + 1$, where $F$ is the number of **degrees of freedom**, $C$ of components and $P$ of phases. In a binary system one phase has $F = 2$; two phases have $F = 1$; three phases have $F = 0$, so three phases can coexist only at one fixed temperature and with fixed compositions.

## 12.3 Reading a binary diagram
In a two-phase region draw a horizontal **tie line**. Its ends give the **compositions** of the two phases. The **lever rule** gives their amounts: the fraction of a phase is the length of the *opposite* arm divided by the whole line, e.g. $W_L = \frac{C_\alpha - C_0}{C_\alpha - C_L}$.

> [!example] Lever rule
> An alloy with 35% B at a temperature where liquid has 25% B and solid has 43% B. $W_L = \frac{43 - 35}{43 - 25} = 0.44$, so 44% is liquid and 56% solid.

## 12.4 Isomorphous systems
Copper and nickel are completely soluble in each other in both liquid and solid. The diagram has a **liquidus** (above it all is liquid) and a **solidus** (below it all is solid), with a freezing range between. If cooling is too fast for diffusion, grain centres and edges have different compositions: **coring**. It can be removed by a homogenising anneal.

## 12.5 Eutectic systems
In a **eutectic** reaction, one liquid freezes to two solids at a fixed temperature: L → α + β. The eutectic composition has the lowest melting point. In lead–tin it is 61.9 wt% Sn at 183 °C. A **hypoeutectic** alloy (less solute than the eutectic) forms primary α first; a **hypereutectic** one forms primary β. The remaining liquid then freezes as a fine layered eutectic mixture.

## 12.6 Other reactions
| Name | On cooling |
|---|---|
| Eutectic | L → α + β |
| Eutectoid | γ → α + β |
| Peritectic | L + α → β |
| Peritectoid | α + β → γ |

## 12.7 Iron and carbon
The most important diagram is Fe–Fe₃C. **Ferrite** (α, BCC) holds at most 0.022 wt% C; **austenite** (γ, FCC) up to 2.14 wt% C; **cementite** Fe₃C has 6.70 wt% C. At 727 °C and 0.76 wt% C austenite transforms to **pearlite**, a layered mixture of ferrite and cementite. (Slightly different values, such as 0.77 or 0.8%, appear in some books.) Steels contain less than about 2% C; cast irons more. Cementite is metastable: given enough time it turns into iron and graphite.

=== simple
> [!oneline] In one sentence
> A phase diagram is a map: pick a temperature and a composition, and it tells you what you will find there.

Salt on an icy road makes a mixture that melts at a lower temperature than either salt or ice. A phase diagram draws that behaviour as a map. Find your spot, look sideways to the edges of the region to see what the phases are made of, and use a see-saw rule to find how much of each there is.

## Basics (12.1–12.2)
- [[12 Definitions#Phase|Phase]]: uniform structure and composition.
- $F = C - P + 1$ at constant pressure.

## Tie line and lever (12.3)
- Ends of the [[12 Definitions#Tie line|tie line]] = compositions.
- [[12 Definitions#Lever rule|Lever rule]]: opposite arm ÷ whole line = amount.

## Shapes to know (12.4–12.7)
- Lens: complete solubility (Cu–Ni).
- V: eutectic (Pb–Sn, 183 °C).
- Steel: eutectoid at 727 °C and 0.76% C gives pearlite.

## Common mistakes
- Using the near arm of the lever, not the far one.
- Reading the overall composition as the composition of a phase.

## Links to related chapters
- [[15 Simple Notes|15 · Thermodynamics of phases]]: where the diagrams come from.
- [[17 Simple Notes|17 · Steels]]: using the iron–carbon diagram.

=== defs
Phase :: A region of a material with uniform structure, composition and properties.
Component :: One of the chemical species needed to describe the composition of a system.
Solubility limit :: The maximum concentration of solute that can dissolve in a phase at a given temperature.
Tie line :: A horizontal line across a two-phase region that joins the compositions of the two phases.
Lever rule :: The method for finding phase fractions from the lengths of the arms of a tie line.
Liquidus :: The line above which the alloy is completely liquid.
Solidus :: The line below which the alloy is completely solid.
Eutectic reaction :: The change of one liquid into two solids at a fixed temperature on cooling.
Eutectoid reaction :: The change of one solid into two other solids at a fixed temperature on cooling.
Pearlite :: The layered mixture of ferrite and cementite formed by the eutectoid reaction in steel.
Coring :: Composition differences within grains caused by cooling too fast for diffusion.

=== eqns
### Lever rule
$$ W_\alpha = \frac{C_0 - C_L}{C_\alpha - C_L} $$
where $W_\alpha$ = fraction of the solid phase, $C_0$ = overall composition, $C_L$ = composition of the liquid, $C_\alpha$ = composition of the solid.
Use it in any two-phase region; use weight per cent to get weight fractions.

### Gibbs phase rule (constant pressure)
$$ F = C - P + 1 $$
where $F$ = degrees of freedom, $C$ = number of components, $P$ = number of phases.
Use it for ordinary alloy diagrams at fixed pressure.

### Pearlite fraction in a hypoeutectoid steel
$$ W_p = \frac{C_0 - 0.022}{0.76 - 0.022} $$
where $W_p$ = weight fraction of pearlite, $C_0$ = carbon content in wt%.
Use it just below 727 °C for steels with less than 0.76% C.

=== cards
What do the ends of a tie line give? :: The compositions of the two phases.
What does the lever rule give? :: The fraction of each phase.
Eutectic composition of Pb–Sn? :: 61.9 wt% Sn, at 183 °C.
Eutectic reaction? :: L → α + β.
Eutectoid temperature of steel? :: 727 °C.
Eutectoid composition of steel? :: 0.76 wt% C.
Maximum carbon in austenite? :: 2.14 wt%.
What is pearlite? :: Layers of ferrite and cementite.
Degrees of freedom at a binary eutectic? :: 0 (at constant pressure).

=== why
Why does a eutectic alloy freeze at a single temperature? :: At the eutectic three phases coexist in a two-component system. The phase rule gives zero degrees of freedom, so neither temperature nor composition can change until one phase has gone. :: three phases; zero degrees | no degrees; until
Why is eutectic solder useful? :: It has the lowest melting temperature in the system, so components are not overheated. It freezes at one temperature with no pasty range, giving quick, sound joints. :: lowest melting; no pasty | single temperature | one temperature
Why do cored grains form when an alloy cools quickly? :: The solid that forms first has a different composition from the solid that forms later. Diffusion in the solid is too slow to even out the difference during fast cooling. :: first; diffusion; slow

=== mcq
At a temperature in a two-phase region, the compositions of the phases are given by
* the ends of the tie line
- the overall composition
- the lever rule
- the eutectic point
? The lever rule gives amounts, not compositions.

A steel with 0.76 wt% C cooled slowly to room temperature is
* entirely pearlite
- entirely ferrite
- entirely cementite
- martensite
? It has the eutectoid composition.

A Pb–40 wt% Sn alloy is cooled from the melt. The first solid to form is
* α (lead-rich)
- β (tin-rich)
- eutectic
- Pb₃Sn
? 40% is less than 61.9%, so it is hypoeutectic.

Which reaction is peritectic?
* L + α → β
- L → α + β
- γ → α + β
- α + β → γ
? Liquid and one solid give a second solid.

=== tf
A solid solution of nickel in copper is two phases. :: F :: It is one phase with uniform structure and composition.
Phase diagrams show how fast changes happen. :: F :: They show equilibrium; time needs a TTT diagram.
In the lever rule you use the arm opposite the phase. :: T :: As on a see-saw.
Pearlite is a single phase. :: F :: It is a mixture of ferrite and cementite.

=== short
A Pb–Sn alloy with 40 wt% Sn is held just below 183 °C, where α contains 18.3% Sn and β contains 97.8% Sn. Find the weight fraction of α. [2]
ms: $W_\alpha = \frac{97.8 - 40}{97.8 - 18.3}$ ✓ | $W_\alpha = 0.73$ ✓
kw: 97.8 − 40; 0.73

A steel contains 0.40 wt% C. Calculate the weight fraction of pearlite just below 727 °C. [2]
ms: $W_p = \frac{0.40 - 0.022}{0.76 - 0.022}$ ✓ | $W_p = 0.51$ ✓
kw: 0.738 | 0.378; 0.51

=== derivs
### The lever rule
start: Total mass 1, with fractions $W_\alpha + W_L = 1$.
1. Solute balance: $W_\alpha C_\alpha + W_LC_L = C_0$.
2. Substitute $W_L = 1 - W_\alpha$: $W_\alpha C_\alpha + (1-W_\alpha)C_L = C_0$.
3. Collect terms: $W_\alpha(C_\alpha - C_L) = C_0 - C_L$.
4. Divide by $C_\alpha - C_L$.
goal: $W_\alpha = \frac{C_0 - C_L}{C_\alpha - C_L}$

=== order
### Slow cooling of a 0.4% carbon steel from 900 °C
- All austenite
- Ferrite forms at the austenite grain boundaries
- The remaining austenite becomes richer in carbon
- The austenite reaches 0.76% C at 727 °C
- It transforms to pearlite
- The final structure is ferrite and pearlite

=== oddone
ferrite; austenite; cementite; pearlite :: pearlite :: It is a mixture of two phases; the others are single phases.
eutectic; peritectic; eutectoid; liquidus :: liquidus :: It is a line; the others are reactions at a fixed temperature.

=== classify
### Hypoeutectoid or hypereutectoid steel? :: hypoeutectoid; hypereutectoid
0.2% C :: hypoeutectoid
1.2% C :: hypereutectoid
forms ferrite before pearlite :: hypoeutectoid
forms grain-boundary cementite first :: hypereutectoid
0.45% C :: hypoeutectoid
1.0% C tool steel :: hypereutectoid

=== cause
An alloy cools fast through its freezing range :: The grains are cored
A steel has 0.76% C and cools slowly :: The structure is all pearlite
The composition passes the solubility limit :: A second phase appears
Three phases meet in a binary alloy at constant pressure :: The temperature cannot change until one is used up

=== mistakes
The lever rule gives the composition of each phase. :: It gives the amounts; the tie-line ends give the compositions.
Austenite is always stable only above 912 °C. :: Carbon lowers its limit to 727 °C at 0.76% C.
A steel with 0.4% C is 40% pearlite. :: It is about 51%.

=== spec
### Phase diagrams
- Define phase, component and solubility limit.
- Use the Gibbs phase rule at constant pressure.
- Use tie lines and the lever rule.
- Describe isomorphous, eutectic, eutectoid and peritectic systems.
- Predict microstructures on slow cooling.
- Label and use the Fe–Fe₃C diagram.

=== teach
Explain to a friend how to use a phase diagram to find what is in a solder at 200 °C and how much of each phase there is.

=== walk
### Solder at 200 °C
q: A Pb–30 wt% Sn alloy is at 200 °C, where solid α has 18 wt% Sn and liquid has 57 wt% Sn. Find the mass of liquid in 500 g.
1. Which phases are present? :: Solid α and liquid: the point is between the solidus and liquidus.
2. Write the lever rule for the liquid. :: $W_L = \frac{C_0 - C_\alpha}{C_L - C_\alpha}$.
3. Substitute. :: $W_L = \frac{30 - 18}{57 - 18} = 0.308$.
4. Multiply by the mass. :: $0.308\times500 = 154$ g.
ans: About 154 g

=== explain
Compare the microstructures of slowly cooled steels with 0.2% C and 1.2% C, and explain how each affects properties. [4]
ms: 0.2% C has mostly ferrite with a little pearlite ✓ | so it is soft and ductile ✓ | 1.2% C has pearlite with a network of cementite at the old austenite grain boundaries ✓ | so it is hard but brittle, because cracks follow the brittle network ✓

%%%% 13
=== meta
title: Polymer structure and properties
short: Polymers
oneline: The length, shape, tacticity and crosslinking of polymer chains, and the temperature compared with the glass transition, decide how a polymer behaves.
sources: a typical first-year materials course, checked against Averill and Eldredge (section 12.8)
reading: Averill & Eldredge §12.8; DoITPoMS packages on the glass transition and polymer crystallinity
needs: 4, 5

=== source
## 13.1 Making chains
**Addition (chain-growth)** polymerisation opens double bonds one after another at a growing chain end, with no by-product: polythene, polystyrene, PVC. **Condensation (step-growth)** polymerisation joins monomers with two reactive ends and usually releases a small molecule such as water: nylon, polyesters.

## 13.2 Molar mass
Chains vary in length, so averages are used. The **number average** is $M_n = \sum x_iM_i$ and the **weight average** is $M_w = \sum w_iM_i$, where $x_i$ and $w_i$ are number and weight fractions. $M_w \ge M_n$ always. The **dispersity** $M_w/M_n$ measures the spread. The **degree of polymerisation** is $n = M_n/m$, with $m$ the repeat-unit mass. Strength rises with chain length because long chains tangle.

## 13.3 Shape of the chains
Chains can be linear, branched, crosslinked or networks. **Tacticity** describes how side groups are arranged: isotactic (all on one side), syndiotactic (alternating) or atactic (random). Regular chains pack and crystallise; atactic polystyrene cannot, so it is a clear glass. A freely jointed chain of $n$ links of length $l$ is a random coil with root-mean-square end-to-end distance $l\sqrt n$, much shorter than its full length $nl$.

## 13.4 Crystallinity
Many polymers are **semi-crystalline**. Chains fold into thin **lamellae** that radiate to form **spherulites**, with amorphous material between. Crystallinity raises density, stiffness and strength. It is found from density: $\%c = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)}\times100$. HDPE has few branches and is about 70–80% crystalline; LDPE is branched and less so.

## 13.5 The glass transition
Below the **glass transition temperature** $T_g$ chains in the amorphous part are frozen and the polymer is stiff and often brittle. Above it segments can move and it becomes leathery, then rubbery; the modulus drops by about a factor of 1000 in an amorphous polymer. $T_g$ rises with stiffer chains, bulky side groups, stronger polar forces and crosslinks. **Plasticisers** lower it: they turn rigid PVC into flexible PVC. Examples: polystyrene about 100 °C, PVC about 80 °C, natural rubber about −70 °C. $T_m$ is the melting temperature of the crystals.

## 13.6 Rubber elasticity
A stretched rubber has uncoiled chains with lower **entropy**. The pull back is mainly entropic, not from stretched bonds. So rubber gets stiffer when heated and warms up when stretched quickly. For an ideal rubber $G = \frac{\rho RT}{M_c}$, where $M_c$ is the molar mass between crosslinks.

## 13.7 Deformation
Glassy polymers may **craze** (open fine voids bridged by fibrils) or form shear bands. Semi-crystalline polymers neck, and the neck spreads as chains line up: **cold drawing**. Drawn fibres are much stiffer and stronger along their length.

=== simple
> [!oneline] In one sentence
> A polymer is a bowl of spaghetti: long strands, tangles and temperature decide whether it is a glass, a leather or a rubber.

Cold spaghetti sets in one stiff lump; hot spaghetti slithers. Tie the strands together in a few places and you have rubber; tie them everywhere and you have a hard thermoset. Line the strands up neatly and you get tough, cloudy polythene.

## Chains (13.1–13.3)
- Addition: no by-product. Condensation: releases a small molecule.
- $M_n = \sum x_iM_i$, $M_w = \sum w_iM_i$, and $M_w \ge M_n$.
- Regular ([[13 Definitions#Tacticity|isotactic]]) chains crystallise.

## Order and temperature (13.4–13.5)
- More crystalline: denser, stiffer, less clear.
- Below [[13 Definitions#Glass transition temperature|$T_g$]]: glassy. Above: rubbery.
- Plasticiser lowers $T_g$.

## Stretching (13.6–13.7)
- Rubber pulls back because of [[13 Definitions#Entropic elasticity|entropy]].
- Drawing lines up chains and strengthens the polymer.

## Common mistakes
- Confusing $T_g$ (amorphous part softens) with $T_m$ (crystals melt).
- Using weight fractions in $M_n$.

## Links to related chapters
- [[24 Simple Notes|24 · Viscoelasticity]]: polymers over time.
- [[25 Simple Notes|25 · Composites]]: polymers as a matrix.

=== defs
Degree of polymerisation :: The average number of repeat units in a chain.
Number-average molar mass :: The total mass of polymer divided by the number of moles of chains.
Weight-average molar mass :: The average molar mass weighted by the mass of each fraction.
Dispersity :: The ratio $M_w/M_n$, a measure of the spread of chain lengths.
Tacticity :: The arrangement of side groups along a polymer chain.
Glass transition temperature :: The temperature at which the amorphous part of a polymer changes from glassy to rubbery.
Spherulite :: A rounded cluster of crystalline lamellae growing out from a centre.
Plasticiser :: A small molecule added to a polymer to lower its glass transition temperature.
Entropic elasticity :: The tendency of stretched chains to return to more disordered, coiled shapes.
Craze :: A crack-like region in a polymer bridged by fine load-bearing fibrils.

=== eqns
### Number-average molar mass
$$ M_n = \sum x_iM_i $$
where $M_n$ = number-average molar mass, $x_i$ = number fraction of chains of size $i$, $M_i$ = molar mass of size $i$.
Use it for properties that depend on the number of chains.

### Weight-average molar mass
$$ M_w = \sum w_iM_i $$
where $M_w$ = weight-average molar mass, $w_i$ = weight fraction of chains of size $i$.
Use it for properties dominated by long chains, such as melt viscosity.

### Degree of polymerisation
$$ n = \frac{M_n}{m} $$
where $n$ = degree of polymerisation, $m$ = molar mass of the repeat unit.
Use it to find the number of repeat units.

### Crystallinity from density
$$ \%c = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)}\times100 $$
where $\rho_s$ = density of the sample, $\rho_c$ = density of the crystal, $\rho_a$ = density of the amorphous polymer.
Use it to find the weight per cent crystallinity.

### Rubber elasticity
$$ G = \frac{\rho RT}{M_c} $$
where $G$ = shear modulus, $\rho$ = density, $M_c$ = molar mass between crosslinks.
Use it for an ideal rubber well above $T_g$.

=== cards
Two types of polymerisation? :: Addition (chain-growth) and condensation (step-growth).
Which is larger, $M_w$ or $M_n$? :: $M_w$ (equal only if all chains are the same length).
What does a plasticiser do? :: Lowers $T_g$ and makes the polymer flexible.
What happens at $T_g$? :: The amorphous regions change from glassy to rubbery.
Why is atactic polystyrene transparent? :: It is amorphous, so there are no crystals to scatter light.
What pulls a stretched rubber back? :: Entropy.
RMS end-to-end distance of a chain? :: $l\sqrt n$.

=== why
Why does a stretched rubber band become stiffer when it is heated? :: Its elasticity comes from entropy. Higher temperature makes the chains pull more strongly towards coiled shapes, and the modulus is proportional to absolute temperature. :: entropy; coil; temperature
Why is HDPE stiffer and denser than LDPE? :: HDPE chains have very few branches, so they pack closely and crystallise more. The higher crystallinity gives a higher density and stiffness. :: branch; pack; crystall
Why does a bulky side group raise the glass transition temperature? :: It makes rotation about the backbone harder. More thermal energy is needed before segments of the chain can move. :: rotation; energy

=== mcq
A polymer is used at a temperature well below its $T_g$. It is likely to be
* stiff and brittle
- rubbery
- liquid
- crosslinked
? Its chain segments are frozen.

Which polymer cannot crystallise?
* atactic polystyrene
- isotactic polypropylene
- HDPE
- nylon 6,6
? Its irregular side groups stop the chains packing.

A chain is made four times longer. Its RMS end-to-end distance becomes
* twice as large
- four times as large
- the same
- half as large
? It goes as $\sqrt n$.

Increasing the crosslink density of a rubber
* increases its modulus
- lowers its modulus
- makes it soluble
- lowers $T_g$
? Smaller $M_c$ gives a larger $G$.

=== tf
$M_n$ can be larger than $M_w$. :: F :: $M_w \ge M_n$ always.
Semi-crystalline polymers have both $T_g$ and $T_m$. :: T :: One for the amorphous part, one for the crystals.
Nylon is made by addition polymerisation. :: F :: It is a condensation polymer.
Rubber cools when it is stretched quickly. :: F :: It warms up.

=== short
A sample has equal numbers of chains of molar mass 20 000 and 60 000 g mol⁻¹. Find $M_n$ and $M_w$. [3]
ms: $M_n = 40\,000$ g mol⁻¹ ✓ | Weight fractions are 0.25 and 0.75 ✓ | $M_w = 50\,000$ g mol⁻¹ ✓
kw: 40 000; 0.25 | 0.75; 50 000

Explain why adding a plasticiser makes PVC flexible at room temperature. [2]
ms: Small molecules separate the chains and weaken the forces between them ✓ | $T_g$ falls below room temperature so chain segments can move ✓
kw: between chains | separate; Tg

=== derivs
### Crystallinity from density
start: A sample of mass $m_s$ and volume $V_s$ has crystalline mass $m_c$.
1. Volumes add: $V_s = V_c + V_a$.
2. Masses: $\rho_sV_s = \rho_cV_c + \rho_a(V_s - V_c)$.
3. Solve for the volume fraction: $\frac{V_c}{V_s} = \frac{\rho_s - \rho_a}{\rho_c - \rho_a}$.
4. Convert to mass: $\frac{m_c}{m_s} = \frac{\rho_cV_c}{\rho_sV_s}$.
goal: $\%c = \frac{\rho_c(\rho_s-\rho_a)}{\rho_s(\rho_c-\rho_a)}\times100$

### Size of a random coil
start: A chain of $n$ freely jointed links $\mathbf l_i$, each of length $l$.
1. The end-to-end vector is $\mathbf r = \sum\mathbf l_i$.
2. So $\langle r^2\rangle = \sum\langle l_i^2\rangle + \sum_{i\ne j}\langle\mathbf l_i\cdot\mathbf l_j\rangle$.
3. The directions are independent, so the cross terms average to zero.
4. That leaves $\langle r^2\rangle = nl^2$.
goal: $r_{rms} = l\sqrt n$

=== order
### An amorphous polymer as it is heated
- Glassy and stiff
- Leathery at the glass transition
- Rubbery plateau
- Viscous flow
- Chemical decomposition

=== oddone
polythene; PVC; polystyrene; nylon :: nylon :: It is a condensation polymer; the others are addition polymers.
bulky side group; crosslinks; plasticiser; polar groups :: plasticiser :: It lowers $T_g$; the others raise it.

=== classify
### Raises or lowers $T_g$? :: raises; lowers
crosslinking :: raises
adding a plasticiser :: lowers
bulky side groups :: raises
a flexible –O– link in the backbone :: lowers
stiff aromatic rings in the backbone :: raises
very short chains :: lowers

=== cause
A polymer has many branches :: It is less crystalline and less dense
A rubber is stretched quickly :: It warms up
Polythene is drawn into fibre :: Its chains line up and it becomes stiffer along the fibre
A polymer is cooled below $T_g$ :: It becomes stiff and brittle

=== mistakes
$T_g$ is the melting point of the polymer. :: It is where the amorphous part softens; crystals melt at the higher $T_m$.
Rubber springs back because its covalent bonds are stretched. :: The force is mainly entropic, from uncoiled chains.
All polymers are partly crystalline. :: Atactic, crosslinked or very bulky ones can be fully amorphous.

=== spec
### Polymers
- Distinguish addition and condensation polymerisation.
- Calculate $M_n$, $M_w$, dispersity and degree of polymerisation.
- Relate branching and tacticity to crystallinity.
- Explain the glass transition and what affects it.
- Explain rubber elasticity with entropy.
- Describe drawing, crazing and shear banding.

=== teach
Explain to a friend why a plastic ruler snaps, a carrier bag stretches and a rubber band springs back, using chains.

=== walk
### Molar mass averages
q: A polymer has 0.30 mol of chains at 10 kg mol⁻¹, 0.50 mol at 20 kg mol⁻¹ and 0.20 mol at 40 kg mol⁻¹. Find $M_n$, $M_w$ and the dispersity.
1. Find $M_n$ with number fractions. :: $0.30\times10 + 0.50\times20 + 0.20\times40 = 21$ kg mol⁻¹.
2. Find the mass of each part. :: 3.0, 10.0 and 8.0 kg, total 21 kg.
3. Find the weight fractions. :: 0.143, 0.476, 0.381.
4. Find $M_w$. :: $0.143\times10 + 0.476\times20 + 0.381\times40 = 26.2$ kg mol⁻¹.
5. Find the ratio. :: $26.2/21 = 1.25$.
ans: $M_n = 21$, $M_w = 26.2$ kg mol⁻¹, dispersity 1.25

=== explain
On 28 January 1986 the rubber O-rings in the space shuttle Challenger did not seal on a cold morning. Explain, using the glass transition, why a cold rubber seal can fail. [3]
ms: As a rubber is cooled towards its $T_g$, the movement of its chain segments slows down ✓ | so the seal becomes stiffer and recovers its shape much more slowly ✓ | It cannot follow a gap that opens quickly, so gas leaks past ✓

%%%% 14
=== meta
title: Ceramics and glasses
short: Ceramics and glasses
oneline: Ceramics are hard and heat-resistant but brittle, so their strength is controlled by the largest flaw and must be treated statistically.
sources: a typical first-year materials course, checked against Averill and Eldredge (section 12.9) and the MIT 3.11 module on statistics of fracture
reading: Averill & Eldredge §12.9; Roylance, *Statistics of Fracture* (MIT 3.11)
needs: 7, 9

=== source
## 14.1 Structure and bonding
Ceramics are bonded ionically, covalently or a mixture. Slip is difficult: ionic crystals resist bringing like charges together, and covalent bonds are directional. **Silicates** are built from SiO₄ tetrahedra joined at corners: isolated in olivine, in chains, sheets in clay and mica, or a full network in quartz.

## 14.2 Glass
**Glass** forms when a liquid cools too fast to crystallise. Pure silica is a random network of tetrahedra. **Network modifiers** such as Na₂O and CaO break some links and lower the working temperature. Glass is worked by viscosity: the **working point** is $10^3$ Pa s, the **softening point** $4\times10^6$ Pa s and the **annealing point** $10^{12}$ Pa s. Above $T_g$ viscosity falls smoothly as temperature rises.

## 14.3 Processing
Most ceramics melt too high to cast, so powder is shaped (pressing, slip casting) and fired. In **sintering**, atoms diffuse to the necks between particles, pores shrink and the part becomes dense. The driving force is the reduction of surface area. Fine powder sinters faster.

## 14.4 Strength
Ceramics are usually tested in bending because they are hard to grip in tension. For a rectangular bar in three-point bending the **flexural strength** is $\sigma = \frac{3FL}{2bd^2}$. Pores reduce both strength and stiffness; for example $\sigma = \sigma_0e^{-nP}$ for a pore fraction $P$.

## 14.5 Weibull statistics
Strength depends on the worst flaw, so samples vary. The **Weibull** probability of survival is $P_s = \exp\left[-\left(\frac{\sigma}{\sigma_0}\right)^m\right]$ for a fixed volume. The **Weibull modulus** $m$ measures reliability: about 5–20 for ceramics and up to about 100 for metals. A larger volume is weaker, because it is more likely to hold a bad flaw: $\frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m}$.

> [!example] Survival at half the characteristic stress
> With $m = 10$ and $\sigma = 0.5\sigma_0$, $P_s = \exp(-0.5^{10}) = 0.99902$. About 1 in 1000 fails.

## 14.6 Making ceramics tougher
**Transformation toughening**: in partly stabilised zirconia, stress at a crack tip makes tetragonal grains change to monoclinic; they expand and squeeze the crack. Fibres and whiskers bridge cracks. Glass can be **tempered** (heat) or **ion-exchanged** (K⁺ replacing smaller Na⁺) to put its surface in compression.

=== simple
> [!oneline] In one sentence
> A ceramic is only as strong as its worst crack, so you design with probabilities.

A china plate can last a century or break the first time you knock it. It depends on a scratch too small to see. That is why engineers don't ask "how strong is this ceramic?" but "what fraction would survive this stress?"

## Structure (14.1–14.2)
- Slip is hard, so ceramics are brittle.
- [[14 Definitions#Glass|Glass]]: no crystal order. Soda lowers the working temperature.

## Making and testing (14.3–14.4)
- [[14 Definitions#Sintering|Sintering]]: powder particles join by diffusion.
- Three-point bend: $\sigma = 3FL/(2bd^2)$.

## Reliability and toughness (14.5–14.6)
- $P_s = \exp[-(\sigma/\sigma_0)^m]$; high [[14 Definitions#Weibull modulus|$m$]] = consistent.
- Bigger parts are weaker.
- Surface compression or zirconia grains stop cracks.

## Common mistakes
- Thinking $\sigma_0$ is the average strength: 37% survive at $\sigma_0$.
- Forgetting the size effect.

## Links to related chapters
- [[19 Simple Notes|19 · Fracture]]: cracks and stress.
- [[10 Simple Notes|10 · Diffusion]]: what drives sintering forward.

=== defs
Glass :: A solid with no long-range order, formed by cooling a liquid too fast for it to crystallise.
Network modifier :: An oxide such as Na₂O that breaks links in a silica network and lowers its viscosity.
Sintering :: The joining and densifying of powder particles by diffusion at high temperature.
Flexural strength :: The maximum tensile stress at fracture in a bend test.
Weibull modulus :: The exponent $m$ that measures how little the strength of a material varies.
Characteristic strength :: The stress $\sigma_0$ at which 37% of samples survive.
Transformation toughening :: Toughening by a stress-triggered phase change that squeezes a crack tip.
Refractory :: A material that keeps its strength and shape at very high temperature.

=== eqns
### Flexural strength, three-point bend
$$ \sigma = \frac{3FL}{2bd^2} $$
where $\sigma$ = flexural strength, $F$ = load at fracture, $L$ = distance between supports, $b$ = width of the bar, $d$ = depth of the bar.
Use it for a rectangular bar loaded at the centre.

### Weibull survival probability
$$ P_s = \exp\left[-\left(\frac{\sigma}{\sigma_0}\right)^m\right] $$
where $P_s$ = probability of survival, $\sigma$ = applied stress, $\sigma_0$ = characteristic strength, $m$ = Weibull modulus.
Use it for samples of the same volume as the test pieces.

### Weibull size effect
$$ \frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m} $$
where $\sigma_1$ = strength of a part of volume $V_1$, $\sigma_2$ = strength of a part of volume $V_2$.
Use it to scale from a small test bar to a large part at the same survival probability.

### Strength and porosity
$$ \sigma = \sigma_0e^{-nP} $$
where $P$ = volume fraction of pores, $n$ = an experimental constant of about 4 to 7.
Use it as an empirical guide.

=== cards
What drives sintering? :: Reduction of surface energy (area).
What does a high Weibull modulus mean? :: Strength varies little: more reliable.
What fraction survives at $\sigma = \sigma_0$? :: 37% ($e^{-1}$).
Why add Na₂O to silica glass? :: It breaks up the network and lowers the working temperature.
How does ion exchange strengthen glass? :: Larger K⁺ ions replace Na⁺ and compress the surface.
Which phase change toughens zirconia? :: Tetragonal to monoclinic.
Why test ceramics in bending? :: They are hard to grip and align in tension.

=== why
Why are ceramics brittle? :: Dislocations move with great difficulty because slip would bring like charges together or break directional bonds. With no plastic flow to blunt them, cracks stay sharp and grow quickly. :: dislocation | slip; like charges | directional; blunt | sharp
Why is a large ceramic part usually weaker than a small one? :: Strength is set by the largest flaw. A larger volume is more likely to contain a severe flaw. :: flaw; larger volume | more likely
Why does fine powder sinter faster than coarse powder? :: Fine powder has more surface area, so the driving force is larger. The distances over which atoms must diffuse are also shorter. :: surface; distance | shorter

=== mcq
A material with $m = 50$ compared with one with $m = 5$ is
* more consistent in strength
- always stronger
- more brittle
- more porous
? $m$ measures the spread, not the size, of the strength.

At $\sigma = \sigma_0$ the probability of survival is
* 0.37
- 0.50
- 0.63
- 0
? $e^{-1} = 0.368$.

The driving force for sintering is
* the reduction of surface area
- gravity
- melting
- a chemical reaction
? Surfaces have excess energy.

Window glass has a lower working temperature than pure silica because of
* sodium and calcium ions breaking the network
- its crystals
- its higher density
- trapped air
? Modifiers cut Si–O–Si links.

=== tf
Glass has a sharp melting point. :: F :: Its viscosity falls gradually.
Pores lower the strength of a ceramic. :: T :: They reduce the area and act as flaws.
Ceramics are always electrical insulators. :: F :: Some conduct or superconduct, and silicon carbide is a semiconductor.
Tempered glass has a surface in compression. :: T :: The inside is in tension.

=== short
An alumina bar 10 mm wide and 5.0 mm deep breaks at 1200 N in three-point bending with supports 50 mm apart. Find its flexural strength. [2]
ms: $\sigma = \frac{3\times1200\times0.050}{2\times0.010\times(0.0050)^2}$ ✓ | $\sigma = 360$ MPa ✓
kw: 3FL; 360

A ceramic has $m = 12$ and $\sigma_0 = 300$ MPa. Find the probability that it survives 240 MPa. [2]
ms: $P_s = \exp[-(240/300)^{12}]$ ✓ | $P_s = 0.93$ ✓
kw: 0.8; 0.93

=== derivs
### Weibull size effect
start: Survival of volume $V$: $P_s = \exp\left[-\frac V{V_0}\left(\frac\sigma{\sigma_0}\right)^m\right]$.
1. Two parts have the same survival probability when their exponents are equal.
2. So $V_1\sigma_1^m = V_2\sigma_2^m$.
3. Rearrange: $\left(\frac{\sigma_1}{\sigma_2}\right)^m = \frac{V_2}{V_1}$.
4. Take the $m$th root.
goal: $\frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m}$

### Straight-line Weibull plot
start: $P_s = \exp[-(\sigma/\sigma_0)^m]$.
1. Invert: $\frac1{P_s} = \exp[(\sigma/\sigma_0)^m]$.
2. Take logs once: $\ln\frac1{P_s} = \left(\frac\sigma{\sigma_0}\right)^m$.
3. Take logs again: $\ln\ln\frac1{P_s} = m\ln\sigma - m\ln\sigma_0$.
4. Plot $\ln\ln(1/P_s)$ against $\ln\sigma$.
goal: A straight line of gradient $m$

=== order
### Making a dense alumina part
- Mill the powder to a fine size
- Mix with a binder
- Press it to shape
- Burn out the binder
- Sinter at high temperature
- Grind to final size

=== oddone
alumina; silicon nitride; zirconia; duralumin :: duralumin :: It is an aluminium alloy; the others are ceramics.
Na₂O; CaO; K₂O; SiO₂ :: SiO₂ :: It forms the glass network; the others modify it.

=== classify
### Makes a ceramic more or less reliable? :: more reliable; less reliable
removing pores :: more reliable
surface scratches :: less reliable
finer, cleaner powder :: more reliable
putting the surface in compression :: more reliable
large inclusions :: less reliable
transformation toughening :: more reliable

=== cause
Glass is quenched with air jets :: Its surface is left in compression
The volume of a ceramic part is increased :: Its strength at a given survival probability falls
Na₂O is added to silica :: The glass can be worked at a lower temperature
Stress reaches tetragonal zirconia near a crack :: The grains transform and expand

=== mistakes
$\sigma_0$ is the stress at which half the samples survive. :: At $\sigma_0$ only 37% survive.
A high Weibull modulus means a strong ceramic. :: It means a consistent one.
Sintering means melting the powder. :: Particles join by diffusion below the melting point.

=== spec
### Ceramics and glasses
- Explain why ceramics are hard and brittle.
- Describe silicate structures, glass and network modifiers.
- Describe powder processing and sintering.
- Calculate flexural strength.
- Use Weibull statistics, including the size effect.
- Explain toughening of zirconia and glass.

=== teach
Explain to a friend why you can't quote one number for the strength of a ceramic, and what you would quote instead.

=== walk
### Scaling from test bar to part
q: Test bars of 1.0 cm³ have a strength of 400 MPa at 50% survival, with $m = 10$. Estimate the strength of a 100 cm³ part at the same survival probability.
1. Which formula applies? :: $\frac{\sigma_1}{\sigma_2} = \left(\frac{V_2}{V_1}\right)^{1/m}$.
2. Put in the volumes. :: $\frac{\sigma}{400} = \left(\frac{1}{100}\right)^{1/10}$.
3. Evaluate the power. :: $100^{-0.1} = 0.631$.
4. Multiply. :: $\sigma = 252$ MPa.
ans: About 250 MPa

=== explain
A company tests 20 ceramic blades and finds a mean strength of 500 MPa. An engineer says this is not enough information to set a safe working stress. Explain why. [4]
ms: Ceramic strength depends on the largest flaw, so it varies from blade to blade ✓ | The mean says nothing about the spread, which needs the Weibull modulus ✓ | At the mean strength about half of the blades would fail ✓ | The design needs the stress for a very high survival probability, corrected for volume ✓
