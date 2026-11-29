---
id: references/materials_mechanics/fff-orthotropic-laminate-infill
schema_version: 1
record_type: reference
domain: materials_mechanics
title: FFF Printed Parts as Orthotropic Laminates & Cellular Infill (CLT, Z Knock-Down, Gibson-Ashby)
summary: Orthotropic lamina constants and raster-angle knock-downs for printed ABS and PLA, classical laminate theory for raster stacks, upright (Z) versus on-edge property ratios, and Gibson-Ashby relative-density scaling for sparse infill and shell-plus-infill beams.
tags:
  - fff
  - orthotropic
  - laminate-theory
  - raster-angle
  - infill
  - cellular-solid
  - printed-parts
  - printsim
verification: measured
used_by:
  - printsim
variables:
  - symbol: "E_1, E_2"
    unit: Pa
    description: In-plane lamina modulus along and transverse to the deposited beads
  - symbol: "G_{12}, \\nu_{12}"
    unit: "Pa, dimensionless"
    description: In-plane lamina shear modulus and major Poisson ratio
  - symbol: "\\theta_k"
    unit: rad
    description: Raster angle of layer k measured from the laminate x-axis
  - symbol: "E_x"
    unit: Pa
    description: Effective in-plane modulus of the raster stack along x
  - symbol: "\\bar\\rho"
    unit: dimensionless
    description: Infill relative density (cellular density / solid density)
  - symbol: "E^*, \\sigma^*"
    unit: Pa
    description: Effective modulus and collapse strength of the cellular infill
constants:
  casavola_abs_e1_gpa: 1.79
  casavola_abs_e2_gpa: 1.15
  casavola_abs_g12_gpa: 0.809
  casavola_abs_nu12_ratio: 0.344
  casavola_abs_uts_0deg_mpa: 26.11
  casavola_abs_uts_90deg_mpa: 6.71
  casavola_pla_e1_gpa: 3.12
  casavola_pla_e2_gpa: 2.77
  casavola_pla_g12_gpa: 1.247
  casavola_pla_nu12_ratio: 0.33
  casavola_pla_uts_0deg_mpa: 50.23
  casavola_pla_uts_90deg_mpa: 22.49
  stratasys_asa_xz_break_strength_mpa: 31.9
  stratasys_asa_zx_break_strength_mpa: 28.3
  stratasys_asa_xz_tensile_modulus_gpa: 2.14
  stratasys_asa_zx_tensile_modulus_gpa: 2.05
  stratasys_asa_xz_break_elongation_pct: 5.9
  stratasys_asa_zx_break_elongation_pct: 1.8
  ashby_bending_modulus_exponent_ratio: 2.0
  ashby_bending_strength_exponent_ratio: 1.5
  ashby_bending_strength_coeff_ratio: 0.3
  ashby_stretch_modulus_coeff_ratio: 0.3333
related_ids:
  - materials/generic-abs
  - materials/generic-pla
  - materials/generic-asa
  - materials/generic-petg
  - references/materials_mechanics/gantry-beam-deflection
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - assemblies/gantries/voron-stock-abs-xy-joints-pair
  - references/materials_mechanics/polymer-creep-findley-burgers-tts
  - references/materials_mechanics/heat-set-inserts-printed-plastic
  - references/materials_mechanics/rough-contact-stiffness-bolted-printed-joints
sources:
  - type: paper
    title: Casavola, Cazzato, Moramarco & Pappalettere (2016), Orthotropic mechanical properties of Fused Deposition Modelling parts described by Classical Laminate Theory, Materials & Design 90, 453-458 (author pre-print)
    url: https://iris.poliba.it/retrieve/handle/11589/58649/329641/Pre_Print%20Materials%20and%20Design%2090%20(2016)%20453%BF458.pdf
    accessed: "2026-11-26"
    notes: "Tables 2-3 single-layer modulus and UTS at 0/45/90 deg raster (0.35 mm layers), G12 by ASTM D3518, measured Poisson ratios 0.344 (ABS) and 0.330 (PLA), CLT prediction 1.88 / 3.17 GPa for a [+30/-30/0/-30/+30] stack. DOI 10.1016/j.matdes.2015.11.009."
  - type: datasheet
    title: Stratasys FDM ASA Material Data Sheet (Table 5, ASA Black, Fortus 900mc, T16 tip, 0.254 mm layers)
    url: https://pocc.techpark.uconn.edu/wp-content/uploads/sites/2880/2020/10/MDS_FDM_ASA_0920a.pdf
    accessed: "2026-11-26"
    notes: XZ (on-edge) versus ZX (upright) tensile, flexural and impact values by ASTM D638 / D790 / D256; copy hosted by a university print centre.
  - type: paper
    title: Ashby (2006), The properties of foams and lattices, Phil. Trans. R. Soc. A 364, 15-30
    url: https://eclass.aegean.gr/modules/document/file.php/511165/projects/foams_lattices.pdf
    accessed: "2026-11-26"
    notes: "Eq. 3.3 and 3.5 (bending-dominated modulus and plastic collapse, constants about 1 and 0.3), Eq. 5.1 and 5.2 (stretch-dominated, factor 1/3). DOI 10.1098/rsta.2005.1678; university-hosted copy."
  - type: paper
    title: SPIROL White Paper, How to Select a Threaded Insert for Your 3D Printed Assembly
    url: https://www.spirol.com/assets/files/inserts-for-3d-printed-assemblies-us.pdf
    accessed: "2026-11-26"
    notes: Observation that fastener performance rises linearly with FDM infill density and with wall loop count.
updated: "2026-11-28"
---

## Overview

A printed part is not an isotropic solid with the filament's datasheet modulus. Within a layer the beads behave like a unidirectional lamina (stiff and strong along the bead, weak across the bead-to-bead welds); across layers the interlayer weld sets strength and ductility; and inside the shell the sparse infill is a cellular solid whose stiffness falls faster than its density. `printsim` needs all three effects to assign effective stiffness to printed XY joints, motor mounts and toolhead bodies.

## Governing Equations

### 1. Orthotropic Lamina (one layer, bead axes 1–2)
$$
\mathbf{Q} = \begin{bmatrix} \dfrac{E_1}{1-\nu_{12}\nu_{21}} & \dfrac{\nu_{12}E_2}{1-\nu_{12}\nu_{21}} & 0 \\ \dfrac{\nu_{12}E_2}{1-\nu_{12}\nu_{21}} & \dfrac{E_2}{1-\nu_{12}\nu_{21}} & 0 \\ 0 & 0 & G_{12} \end{bmatrix}, \qquad \nu_{21} = \nu_{12}\frac{E_2}{E_1}
$$
Rotated to raster angle $\theta$, the off-axis modulus of a single layer is
$$
\frac{1}{E_x(\theta)} = \frac{\cos^4\theta}{E_1} + \left(\frac{1}{G_{12}} - \frac{2\nu_{12}}{E_1}\right)\sin^2\theta\cos^2\theta + \frac{\sin^4\theta}{E_2}
$$

### 2. Classical Laminate Theory for a Raster Stack
With $\bar{\mathbf{Q}}_k = \mathbf{T}^{-1}(\theta_k)\,\mathbf{Q}\,\mathbf{T}^{-T}(\theta_k)$ and equal layer height $h_c$, the in-plane stiffness of $n$ layers is
$$
\mathbf{A} = h_c\sum_{k=1}^{n}\bar{\mathbf{Q}}_k, \qquad E_x = \frac{1}{n\,h_c\,(\mathbf{A}^{-1})_{11}}, \qquad G_{xy} = \frac{1}{n\,h_c\,(\mathbf{A}^{-1})_{66}}
$$
valid for symmetric, balanced stacks (no bending–extension coupling). Bending uses the $\mathbf{D}$ matrix with the usual $z^3$ weighting, so the outer layers' raster direction dominates flexural stiffness.

### 3. Measured Lamina Constants and Knock-Downs (Casavola et al., 0.35 mm layers)

| Material | $E_1$ (GPa) | $E_2$ (GPa) | $G_{12}$ (GPa) | $\nu_{12}$ | UTS 0° / 45° / 90° (MPa) | $E_2/E_1$ | UTS 90°/0° |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ABS | 1.79 | 1.15 | 0.809 | 0.344 | 26.1 / 12.0 / 6.7 | 0.64 | 0.26 |
| PLA | 3.12 | 2.77 | 1.247 | 0.330 | 50.2 / 40.7 / 22.5 | 0.89 | 0.45 |

Transverse to the beads the modulus drops 11–36 % but the strength drops 55–74 %: bead welds are stiff but weak.

### 4. Interlayer (Z) Direction (Stratasys ASA, upright ZX vs. on-edge XZ)
Strength at break $28.3$ vs. $31.9\ \text{MPa}$ (ratio 0.89), modulus $2.05$ vs. $2.14\ \text{GPa}$ (0.96), elongation at break $1.8$ vs. $5.9\,\%$ (0.31), unnotched Izod $91$ vs. $285\ \text{J/m}$ (0.32). On an industrial heated-chamber machine the Z modulus is nearly intact and the strength loss modest, but the upright specimens show no yield point: the knock-down is in ductility and toughness. This is a single-vendor, heated-chamber data point and should be read as a best case, not assumed for open-frame desktop prints.

### 5. Sparse Infill as a Cellular Solid (Gibson–Ashby / Ashby 2006)
Bending-dominated cells (most infill patterns loaded out of their extrusion axis):
$$
\frac{E^*}{E_s} \approx \bar\rho^{\,2}, \qquad \frac{\sigma^*}{\sigma_{y,s}} \approx 0.3\,\bar\rho^{\,3/2}
$$
Stretch-dominated lattices (triangulated, or prismatic infill loaded along its walls):
$$
\frac{E^*}{E_s} \approx \frac{\bar\rho}{3}, \qquad \frac{\sigma^*}{\sigma_{y,s}} \approx \frac{\bar\rho}{3}
$$

### 6. Shell + Infill Beam (derived)
For a rectangular section $b\times h$ with solid skins of thickness $t$ and infill core:
$$
(EI)_\text{eff} = E_s\,\frac{b\,[h^3-(h-2t)^3]}{12} + E^*\,\frac{b\,(h-2t)^3}{12}
$$

## Assumptions & Valid Domain

- Lamina constants are for one printer, one layer height and near-zero air gap; treat them as ratios to apply to a filament's own modulus rather than as absolute values. The transformation in section 1 over-predicts the measured 45° single-layer modulus (1.75 vs. 1.38 GPa for ABS), so use CLT for balanced stacks, where it was validated, not for single off-axis layers.
- The cellular scaling laws are derived for slender cell edges ($t \ll L$, i.e. low relative density); at high infill fractions they are extrapolations, and the bending-dominated constant is only fixed by requiring $E^* \to E_s$ at $\bar\rho = 1$. No gyroid- or honeycomb-specific coefficients could be confirmed from an opened source, so pattern-specific constants are not given.
- Strength values are short-term; for sustained loads apply creep models on top.

## Simulation Notes (`printsim` / `kalico`)

- For stiffness of slicer-default $\pm45^\circ$ alternating parts use the CLT $E_x$, $G_{xy}$ (nearly isotropic in-plane) and the filament's Z modulus ratio for the build direction.
- For bending-dominated printed brackets the perimeters carry almost everything: adding walls is far more effective than adding infill (see example).
- `printsim.fea.print_structure` applies sections 4-6 per finite element instead of as one factor per part: an element is solid skin when it lies within `walls x line width` of a side surface or `top/bottom layers x layer height` of an up- or down-facing one (an ellipse in the angle between), with the filament's transversely isotropic stiffness turned to the part's build direction; everything deeper is isotropic infill at $E^*/E_s = \bar\rho^{\,2}$ (coefficient 1, exponent 2, not adjusted). Used for the `dreadnaught_cpap` and `archetype_cpap` toolhead assets together with `references/materials_mechanics/rough-contact-stiffness-bolted-printed-joints`.
- Use the Z elongation ratio, not the Z strength ratio, when judging crash and impact survivability of parts loaded across layers.

## Worked Example

**CLT check.** ABS stack $[+30/-30/0/-30/+30]$ with the constants above: summing $\bar{\mathbf{Q}}_k$ and inverting gives $E_x = 1.879\ \text{GPa}$, $\nu_{xy} = 0.19$, $G_{xy} = 0.67\ \text{GPa}$; PLA gives $E_x = 3.18\ \text{GPa}$. The paper reports CLT values of 1.88 and 3.17 GPa and measured 1.86 and 3.35 GPa. A $\pm45^\circ$ ABS stack gives $E_x = 1.80\ \text{GPa}$, $G_{xy} = 0.58\ \text{GPa}$; a $0/90$ stack $E_x = 1.48\ \text{GPa}$, $G_{xy} = 0.81\ \text{GPa}$.

**Infill.** At $\bar\rho = 0.20$: bending-dominated $E^*/E_s = 0.04$, $\sigma^*/\sigma_{y,s} = 0.3\times0.2^{1.5} = 0.027$; stretch-dominated $E^*/E_s = 0.067$. At $\bar\rho = 0.40$: $0.16$ and $0.076$ vs. $0.133$.

**Shell + infill beam.** $b = 20$, $h = 10$, skins $t = 1.2\ \text{mm}$: the skins alone give $1 - (7.6/10)^3 = 56\,\%$ of the solid $EI$. Adding 20 % bending-dominated infill raises this to $56 + 0.04\times43.9 = 57.9\,\%$ at 39 % of the solid mass; 40 % infill reaches 63.1 % at 54 % mass.
