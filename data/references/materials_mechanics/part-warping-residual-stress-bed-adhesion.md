---
id: references/materials_mechanics/part-warping-residual-stress-bed-adhesion
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Printed-Part Warping — Constrained Thermal Contraction, Layer-Shrinkage Bending Moment, Wang–Xi–Jin and Armillotta Warp Models, and the First-Layer Adhesion Condition
summary: Constrained-shrinkage stress E*alpha*(Tg - Tc) in a freshly deposited layer, the bending moment it puts on the part and the bimetal-strip analogue, the one-dimensional Wang-Xi-Jin warp-deflection formula with its dependence on section length, layer thickness, layer count, shrinkage and chamber temperature, the Armillotta multi-layer-shrinkage and yielding corrections with measured ABS warp data, and an energy-release-rate condition for the part peeling off the bed.
tags:
  - warping
  - residual-stress
  - shrinkage
  - bed-adhesion
  - chamber
  - first-layer
  - abs
  - delamination
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\alpha"
    unit: 1/K
    description: Linear thermal expansion (shrinkage) coefficient of the printed polymer
  - symbol: "T_g, T_c, T_m"
    unit: degC
    description: Glass transition, chamber (or part surroundings) and deposition temperatures
  - symbol: "L"
    unit: m
    description: Stacking-section length, the longest in-plane dimension of the part
  - symbol: "\\Delta h, h, n"
    unit: "m, m, count"
    description: Layer thickness, part height and number of layers n = h / Delta h
  - symbol: "\\delta"
    unit: m
    description: Warp deflection (mid-span rise of the released part, equal to corner lift)
  - symbol: "m, a"
    unit: dimensionless
    description: Number of layer thicknesses re-heated above Tg by a new layer, and yield parameter sigma_Y / (E alpha (Tg - Tc)) between Tg and Tc (Armillotta)
  - symbol: "G_{ss}, \\Gamma_i"
    unit: J/m^2
    description: Steady-state interface energy release rate and part-to-bed interface toughness
constants:
  multilayer_shrinkage_coefficient_ratio: 0.484
  armillotta_abs_deposition_temp_c: 270
  armillotta_abs_chamber_temp_c: 75
  armillotta_abs_cte_low_um_per_mk: 40
  armillotta_abs_cte_high_um_per_mk: 80
  armillotta_abs_modulus_tg_to_tc_low_mpa: 1000
  armillotta_abs_modulus_tg_to_tc_high_mpa: 2000
  armillotta_abs_yield_tg_to_tc_low_mpa: 1
  armillotta_abs_yield_tg_to_tc_high_mpa: 2
  armillotta_length_share_of_warp_variance_pct: 95
  armillotta_mean_measured_warp_length_60_mm: 0.43
  armillotta_mean_measured_warp_length_100_mm: 0.64
  armillotta_mean_measured_warp_length_140_mm: 0.99
  yielding_threshold_parameter_ratio: 1.333
related_ids:
  - references/thermal/road-cooling-interlayer-healing
  - references/thermal/semicrystalline-crystallization-kinetics-shrinkage
  - references/materials_mechanics/thermal-expansion-mixed-material-frame
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - references/thermal/enclosure-chamber-heat-balance
  - materials/generic-abs
  - materials/generic-asa
  - materials/generic-pla
sources:
  - type: paper
    title: Armillotta, Bellotti & Cavallaro, Warpage of FDM parts - Experimental tests and analytic model, Robotics and Computer-Integrated Manufacturing (author post-print, CC BY-NC-ND, DOI 10.1016/j.rcim.2017.09.007)
    url: https://re.public.polimi.it/bitstream/11311/1048317/4/RCIM-2018%20postprint%20%281%29.pdf
    accessed: "2026-11-26"
    notes: "Eq. 1-3 constrained-shrinkage force, moment and elastic deflection; reproduction of the Wang, Xi & Jin (2007, Int. J. Adv. Manuf. Technol. 33, 1087-1096) cosine formula and proof that eq. 3 is its small-angle form; Eq. 4-6 multi-layer shrinkage factor m and yield parameter a, yielding only for a < 4/3; ABSplus-P430 on a Stratasys Dimension Elite (Tm 270 C, chamber 75 C, layers 0.178 and 0.254 mm); Tables 2-5 measured flatness error versus length, width, height and layer thickness; ANOVA (length explains about 95 percent of the variation, width not significant); assumed ABS ranges between Tg and Tc. The Wang paper itself is paywalled and was not opened; its formula is taken as reproduced in this paper."
  - type: paper
    title: Wikipedia, Bimetallic strip (curvature formula after Villarceau and Timoshenko)
    url: https://en.wikipedia.org/wiki/Bimetallic_strip
    accessed: "2026-11-26"
    notes: Curvature change 1/R = (3/2) a (alpha_2 - alpha_1)(T - T0) / h with total thickness h and a = 1 when the two layers have similar modulus and thickness.
  - type: paper
    title: Yu, He & Hutchinson (2001), Edge effects in thin film delamination, Acta Materialia 49, 93-107
    url: https://groups.seas.harvard.edu/hutchinson/papers/yu_edge_effects.pdf
    accessed: "2026-11-26"
    notes: "Eq. 1 steady-state energy release rate of an interface crack under a residually stressed film, G_ss = (1 - nu^2) sigma^2 h / (2 E); spontaneous delamination expected when G_ss exceeds the interface toughness given a large enough initial flaw; an edge flush with the substrate edge delays initiation, and the release rate falls as a crack converges on a remaining ligament."
  - type: paper
    title: Spoerk et al. (2018), Optimisation of the Adhesion of Polypropylene-Based Materials during Extrusion-Based Additive Manufacturing, Polymers 10(5), 490 (open access)
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6415401
    accessed: "2026-11-26"
    notes: States (citing the authors' earlier bed-temperature study) that printing with the bed just above the glass transition of the filament gives the highest adhesion for PLA and ABS; shear-off adhesion test of printed strands; adhesion rising with thinner first layer, rougher platform (Ra 1.3 to 9.7 um more than doubled the shear-off force) and better wetting; shrinkage and warpage named as the cause of detachment. DOI 10.3390/polym10050490.
updated: "2026-11-26"
---

## Overview

A road is laid at melt temperature onto material that is already near chamber temperature. Above $T_g$ an amorphous polymer relaxes stress almost at once (`references/thermal/road-cooling-interlayer-healing`), so only the contraction from $T_g$ down to the temperature of the layers below is locked in. That contraction is resisted by the part underneath and, through it, by the bed. Each new layer therefore adds a tensile strip on top of the stack; the bed holds the part flat during the build and the part curls, corners up, when the bed lets go, either at removal or earlier if first-layer adhesion fails. Semi-crystalline shrinkage adds to the thermal term and is covered in `references/thermal/semicrystalline-crystallization-kinetics-shrinkage`; free expansion and constraint forces between frame members are in `references/materials_mechanics/thermal-expansion-mixed-material-frame`.

## Governing Equations

### 1. Constrained Contraction of the New Layer
$$
\varepsilon_{\text{sh}} = \alpha\,(T_g - T_c), \qquad \sigma = E\,\alpha\,(T_g - T_c), \qquad F = \sigma\,w\,\Delta h
$$
for a layer of width $w$ fully restrained along its length; $E$ is the modulus between $T_g$ and $T_c$.

### 2. Bending Moment and Elastic Deflection
The force acts at the top of the part, a lever arm $(h - \Delta h)/2$ from mid-height, so the bed must supply
$$
M = \tfrac{1}{2}\,E\,\alpha\,(T_g - T_c)\,w\,h\,\Delta h\left(1 - \frac{\Delta h}{h}\right)
$$
Released, the part bends as a beam under $-M$ ($J = wh^3/12$):
$$
\delta = \frac{M L^2}{8EJ} = \frac{3\,\alpha\,(T_g - T_c)\,L^2\,\Delta h}{4\,h^2}\left(1 - \frac{\Delta h}{h}\right)
$$
$E$ and $w$ cancel: in this model warp is set by shrinkage strain and geometry, not by stiffness or width.

### 3. Bimetal-Strip Analogue
Two bonded layers of total thickness $h$ with misfit strain $\Delta\varepsilon$ curve by
$$
\frac{1}{R} = \frac{3}{2}\,\frac{a\,\Delta\varepsilon}{h}, \qquad a \simeq 1 \ \text{for equal moduli and thicknesses}
$$
With $\Delta\varepsilon = \alpha(T_g - T_c)$ and $h = 2\Delta h$ this is exactly the Wang radius of section 4 at $n = 2$.

### 4. Wang–Xi–Jin Warp Model
Summing the layer-by-layer moments for $n$ layers gives a radius of curvature and a deflection over the section length $L$:
$$
R = \frac{n^3\,\Delta h}{6\,\alpha\,(T_g - T_c)\,(n-1)}, \qquad \delta = R\left[1 - \cos\frac{L}{2R}\right] = \frac{n^3\Delta h}{6\alpha(T_g - T_c)(n-1)}\left\{1 - \cos\!\left[\frac{3\alpha L}{n\,\Delta h}(T_g - T_c)\frac{n-1}{n^2}\right]\right\}
$$
Expanding the cosine to second order returns section 2. Trends: $\delta \propto L^2$ (long sections dominate), $\delta \propto (T_g - T_c)$ (a chamber at $T_g$ removes the driving strain), $\delta \propto \alpha$, $\delta$ rising with $\Delta h$ at fixed height, and $\delta$ falling roughly as $1/h^2$ as layers are added.

### 5. Armillotta Corrections
A new layer re-heats the layers under it above $T_g$, so shrinkage acts over a depth $m\,\Delta h$ (transient conduction from an instantaneous surface heat pulse):
$$
m = \sqrt{\frac{2}{\pi e}}\;\frac{T_m - T_c}{T_g - T_c} \approx 0.484\,\frac{T_m - T_c}{T_g - T_c}, \qquad \delta = \frac{3\,\alpha\,(T_g - T_c)\,L^2\,m\,\Delta h}{4\,h^2}\left(1 - \frac{m\,\Delta h}{h}\right)
$$
The second factor makes $\delta$ peak at a finite height instead of growing without bound for thin parts. Near $T_g$ the stress can also exceed yield, which reduces the released deflection; this happens only if
$$
a = \frac{\sigma_Y}{E\,\alpha\,(T_g - T_c)} < \frac{4}{3}
$$

### 6. First-Layer Adhesion (peel) Condition
While the part is attached the bed carries the edge shear $F$ and the moment $M$ of sections 1–2. Treating the shrinking stack of thickness $h_s$ under stress $\sigma$ as a stressed film on a rigid substrate, an interface crack advances when the released strain energy per unit area reaches the interface toughness:
$$
G_{ss} = \frac{(1-\nu^2)\,\sigma^2\,h_s}{2E} \;\geq\; \Gamma_i
$$
The driving term grows with the square of the shrinkage strain and linearly with stressed thickness, so a part that holds for the first layers can release later; $\Gamma_i$ is raised by bed temperature just above the filament $T_g$, a thinner (more squeezed) first layer, a rougher surface and better wetting.

## Assumptions & Valid Domain

- Sections 1–4 are one-dimensional and elastic, with perfect interlayer bonding, a uniform chamber temperature and instantaneous deposition of each layer. Raster direction, infill, perimeters and cooling-fan gradients are not represented.
- Against measured ABS plates the elastic single-layer formula under-predicts thick, long parts and over-predicts thin ones; even the tuned Armillotta model left about one third of the variation unexplained. Use the formulas for trends and ranking, not for absolute corner lift.
- Measured warp of ABS at a 75 °C chamber had a maximum at part heights of about 2–4 mm and did not depend on width. Its mean rose from 0.43 to 0.64 to 0.99 mm as $L$ went from 60 to 100 to 140 mm (0.254 mm layers, means of the paper's Table 2), a factor 2.3 where $L^2$ predicts 5.4; the flatness error contains a length-independent roughness term.
- Section 6 is a steady-state bound for a long crack under plane strain. Initiation at the part edge needs a flaw, and no interface toughness for a polymer on PEI, glass or textured steel was found in an opened source, so the condition is used comparatively.
- For semi-crystalline polymers replace $\alpha(T_g - T_c)$ by the total shrinkage strain below the crystallization temperature.

## Simulation Notes (`printsim` / `kalico`)

- Rank warp risk per part with $\alpha(T_g - T_c)L^2\Delta h/h^2$ using the chamber temperature from `references/thermal/enclosure-chamber-heat-balance`; the same strain feeds section 6 for the bed-adhesion margin.
- Brims and mouse ears act on section 6 (longer ligament, lower edge stress); chamber heating and lower-$\alpha$ fibre-filled grades act on section 1.
- Corner lift during a print is a nozzle-collision input for motion planning.

## Worked Example

`materials/generic-abs`: $\alpha = 90\ \text{µm/(m·K)}$, $T_g = 105\ ^\circ\text{C}$, $E = 2100\ \text{MPa}$ (room-temperature record value, an upper bound between $T_g$ and $T_c$), print temperature 245 °C. Part $L = 100\ \text{mm}$, $h = 5\ \text{mm}$, $\Delta h = 0.2\ \text{mm}$ ($n = 25$).

- Open printer, part surroundings 25 °C: $\varepsilon_{\text{sh}} = 0.72\,\%$, $\sigma = 2100 \times 90\times10^{-6} \times 80 = 15.1\ \text{MPa}$, $R = 3.0\ \text{m}$, $\delta = 0.41\ \text{mm}$.
- 60 °C chamber: $\varepsilon_{\text{sh}} = 0.405\,\%$, $\sigma = 8.5\ \text{MPa}$, $\delta = 0.23\ \text{mm}$; with $m = 0.484 \times 185/45 = 1.99$ (section 5) $\delta = 0.44\ \text{mm}$.
- Geometry at 60 °C (section 4): $L = 200\ \text{mm}$ gives $0.93\ \text{mm}$; $h = 2\ \text{mm}$ gives $1.37\ \text{mm}$; $h = 10\ \text{mm}$ gives $0.06\ \text{mm}$; $\Delta h = 0.3\ \text{mm}$ at $h = 5\ \text{mm}$ gives $0.34\ \text{mm}$ (section 2 form).
- `materials/generic-pla` ($\alpha = 68$, $T_g = 60\ ^\circ\text{C}$) at 25 °C: $\sigma = 3500 \times 68\times10^{-6} \times 35 = 8.3\ \text{MPa}$ and $\delta = 0.14\ \text{mm}$ for the same part, a shrinkage strain three times smaller than ABS in the open.
- Bed load at 60 °C: $F/w = 1.70\ \text{N/mm}$ per layer and $M/w = 4.1\ \text{N·mm/mm}$. Plane-stress release rate $\sigma^2h_s/(2E)$ (the ABS record stores no Poisson's ratio): $3.4\ \text{J/m}^2$ for one 0.2 mm layer and $17\ \text{J/m}^2$ for 1 mm of stressed stack; at 25 °C these are $10.9$ and $54\ \text{J/m}^2$, a factor 3.2.
- Check against measurement (ABSplus, $T_c = 75\ ^\circ\text{C}$, $\Delta h = 0.254\ \text{mm}$, $L = 100\ \text{mm}$, $h = 5.5\ \text{mm}$; paper's mid-range $\alpha = 60$, $T_g = 95\ ^\circ\text{C}$): section 2 gives $0.07\ \text{mm}$, section 5 with $m = 4.72$ gives $0.28\ \text{mm}$, measured flatness error $0.64$–$0.71\ \text{mm}$ (which includes surface roughness).
