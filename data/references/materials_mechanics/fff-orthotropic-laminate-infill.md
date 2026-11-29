---
id: references/materials_mechanics/fff-orthotropic-laminate-infill
schema_version: 1
record_type: reference
domain: materials_mechanics
title: FFF Printed Parts as Orthotropic Laminates & Cellular Infill (CLT, Z Knock-Down, Gibson-Ashby)
summary: Orthotropic lamina constants and raster-angle knock-downs for printed ABS and PLA, classical laminate theory for raster stacks, upright (Z) versus on-edge property ratios, and Gibson-Ashby relative-density scaling for sparse infill and shell-plus-infill beams, with measured Z / X-Y modulus ratios from filament datasheets and measured gyroid-infill modulus fits.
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
  dev_absplus_e11_gpa: 2.47
  dev_absplus_e22_gpa: 1.95
  dev_absplus_e33_gpa: 2.13
  bisin_gyroid_modulus_coeff_ratio: 1.0
  bisin_gyroid_modulus_exponent_ratio: 1.72
  bean_gyroid_modulus_coeff_ratio: 0.79
  bean_gyroid_modulus_exponent_ratio: 1.69
  gyroid_infill_modulus_coeff_ratio: 0.8
  gyroid_infill_modulus_exponent_ratio: 1.7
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
  - materials/bambu-abs
  - materials/polymaker-polylite-abs
  - materials/generic-pet-cf15-annealed
  - materials/generic-ppa-cf-annealed
  - materials/generic-pps-cf-annealed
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
  - type: paper
    title: "Dev & Hansen (2017), Mechanical Testing of FDM Parts for Process Simulation, SIMULIA Science in the Age of Experience 2017"
    url: https://www.3ds.com/assets/invest/2024-01/mechanical-testing-fdm-parts-dev-17.pdf
    accessed: "2026-11-29"
    notes: "Stratasys ABSplus P430 on a Fortus 250mc, 0.254 mm slice, 0.406 mm raster, zero air gap. Table 5 (ASTM D3039, three specimens each): E11 2.47 / 2.44 GPa, E22 1.95 / 2.70 GPa, E33 2.13 / 2.60 GPa for two build orientations; nu12 0.34, nu13 0.32, nu23 0.36. Table 4: injection-moulded ABSplus E 2.80 GPa. Bead volume fraction 96 %."
  - type: paper
    title: "Bisin, Paravan, Alberti & Galfetti (2019), An Innovative Strategy for Paraffin-based Fuels Reinforcement: Part I, Mechanical and Pre-Burning Characterization, 8th EUCASS"
    url: https://re.public.polimi.it/bitstream/11311/1100439/1/BISIR01-19.pdf
    accessed: "2026-11-29"
    notes: "PLA gyroid printed with Prusa Slic3r with perimeters removed (0.45 mm extrusion width), 30 mm x 50 mm cylinders, ISO 604 compression at 1 mm/min. Table 6: 31 / 60 / 109 MPa at 7.8 / 10.2 / 14.6 % relative density; Table 7 (CAD gyroids): 36 / 66 / 88 MPa at 8.4 / 11.8 / 17.5 %. Table 8 fit E/Es = aE rho^nE: aE 1.00, nE 1.72, adjusted R2 0.9996, Es the compression modulus of printed bulk PLA."
  - type: paper
    title: "Bean, Lopez-Anido & Vel (2022), Numerical Modeling and Experimental Investigation of Effective Elastic Properties of the 3D Printed Gyroid Infill, Applied Sciences 12(4), 2180"
    url: https://www.mdpi.com/2076-3417/12/4/2180
    accessed: "2026-11-29"
    notes: "Ultimaker Tough PLA on an Ultimaker 5 (0.4 mm nozzle, 0.2 mm layers, 205 C), wall and top/bottom thickness 0 (bare infill), 152.4 x 50.8 x 50.8 mm blocks in compression, mostly along the printer z axis. Table 1 longitudinal modulus: 145 / 191 MPa at 22 / 25 %, 490 / 520 MPa at 47 / 51 %, 639 / 1420 MPa at 59 / 75 % relative density, 2300 MPa for the 100 % print (94 % dense). A power-law fit to the six infill points (this record) gives n = 1.69 and E(rho = 1) = 1827 MPa, 0.79 of the printed solid. The paper's own Eq. 12 is a modified power law fitted to its FEA, not to these tests."
  - type: datasheet
    title: UltiMaker Tough PLA Technical Data Sheet v2 (UM220509)
    url: https://um-support-files.ultimaker.com/materials/2.85mm/tds/TOUGH-PLA/UM220509-Tough-PLA-TDS-RB-v2.10.pdf
    accessed: "2026-11-29"
    notes: "Filament used by Bean et al. Printed samples (UltiMaker S5, 0.15 mm layers, AA 0.4 core, 100 % infill), ASTM D3039 at 1 mm/min: tensile modulus 2797 +/- 151 MPa XY (flat), 2797 +/- 99 MPa YZ (side), 2696 +/- 180 MPa Z (up); ISO 178 flexural modulus 2882 / 2503 / 2358 MPa."
updated: "2026-11-29"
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

### 4b. Z / X-Y Tensile Modulus Ratio from Filament Datasheets (ISO 527, 100 % infill)
Only sheets that give both moduli for one specimen series are used.

| Material | Sheet | $E_{XY}$ (MPa) | $E_Z$ (MPa) | $E_Z/E_{XY}$ | Specimens |
| :--- | :--- | :---: | :---: | :---: | :--- |
| ABS | Bambu ABS V3.0 | 2200 | 1960 | 0.89 | annealed 80 C, 12 h |
| ABS | PolyLite ABS V5.6 | 2246.6 | 2080.9 | 0.93 | 90 C environment |
| PET-CF | Bambu PET-CF V3.0 | 4730 | 2160 | 0.46 | annealed 80 C, 12 h |
| PET-CF | Fiberon PET-CF17 V1.0 | 5481 | 3558 | 0.65 | annealed 120 C, 10 h |
| PPA-CF | Bambu PPA-CF V1.0 | 11800 | 4300 | 0.36 | not annealed, 52 C chamber |
| PPS-CF | Bambu PPS-CF V1.0 | 8230 | 2850 | 0.35 | not annealed, 60 C chamber |

Unfilled ABS keeps about 0.9 of its in-plane modulus across layers; Dev & Hansen's ABSplus coupons agree (E33/E11 = 2.13/2.47 = 0.86 on the conforming specimens, 0.96 on the averaged pairs). Short carbon fibre lies in the layer plane and roughly halves the ratio or worse. The generic records `materials/generic-abs` (0.91), `generic-pet-cf15-annealed` (0.55), `generic-ppa-cf-annealed` (0.36) and `generic-pps-cf-annealed` (0.35) carry these as `z_modulus_ratio`. All are heated-chamber prints; open-frame desktop prints may sit lower.

### 5. Sparse Infill as a Cellular Solid (Gibson–Ashby / Ashby 2006)
Bending-dominated cells (most infill patterns loaded out of their extrusion axis):
$$
\frac{E^*}{E_s} \approx \bar\rho^{\,2}, \qquad \frac{\sigma^*}{\sigma_{y,s}} \approx 0.3\,\bar\rho^{\,3/2}
$$
Stretch-dominated lattices (triangulated, or prismatic infill loaded along its walls):
$$
\frac{E^*}{E_s} \approx \frac{\bar\rho}{3}, \qquad \frac{\sigma^*}{\sigma_{y,s}} \approx \frac{\bar\rho}{3}
$$

### 5b. Measured Gyroid Infill (bare infill, no walls or skins)
Two independent compression datasets on PLA gyroid infill with the shell removed give the same exponent, below the textbook 2:

| Study | Relative density | Fit $E^*/E_s = C\,\bar\rho^{\,n}$ | $E_s$ |
| :--- | :---: | :---: | :--- |
| Bisin et al. 2019 (Table 8) | 0.078-0.175 | $C = 1.00$, $n = 1.72$, $R^2_{adj} = 0.9996$ | printed bulk PLA, compression |
| Bean et al. 2022 (Table 1, fit here) | 0.22-0.75 | $C = 0.79$, $n = 1.69$ | the same test on the 100 % print |

For gyroid infill at the 25-60 % used for printer parts use Bean's in-range fit, rounded: $C = 0.8$, $n = 1.7$. At Bisin's densities it sits about 16 % below his fit. Against the textbook $\bar\rho^{\,2}$ it is 30 % stiffer at $\bar\rho = 0.2$, 6 % stiffer at 0.4 and 7 % softer at 0.6. $C$ is a ratio within one test: Bean's blocks over UltiMaker's datasheet tensile modulus for Tough PLA (2797 MPa, printed flat, ASTM D3039) give $C = 0.65$, so the choice of $E_s$ moves $C$ by about 20 %. A 100 % setting is printed as solid layers, not gyroid; Bean's 100 % block (2300 MPa) sits well above the infill law extrapolated to that density, so treat it as solid rather than as infill. Bean's range covers the 25-60 % infill used for printer parts; Bisin's does not. Rectilinear, grid and other prismatic patterns are not covered by these fits.

### 6. Shell + Infill Beam (derived)
For a rectangular section $b\times h$ with solid skins of thickness $t$ and infill core:
$$
(EI)_\text{eff} = E_s\,\frac{b\,[h^3-(h-2t)^3]}{12} + E^*\,\frac{b\,(h-2t)^3}{12}
$$

## Assumptions & Valid Domain

- Lamina constants are for one printer, one layer height and near-zero air gap; treat them as ratios to apply to a filament's own modulus rather than as absolute values. The transformation in section 1 over-predicts the measured 45° single-layer modulus (1.75 vs. 1.38 GPa for ABS), so use CLT for balanced stacks, where it was validated, not for single off-axis layers.
- The cellular scaling laws are derived for slender cell edges ($t \ll L$, i.e. low relative density); at high infill fractions they are extrapolations, and the bending-dominated constant is only fixed by requiring $E^* \to E_s$ at $\bar\rho = 1$. Section 5b gives measured gyroid constants (two PLA datasets); no honeycomb, grid or rectilinear coefficients were confirmed from an opened source.
- Strength values are short-term; for sustained loads apply creep models on top.

## Simulation Notes (`printsim` / `kalico`)

- For stiffness of slicer-default $\pm45^\circ$ alternating parts use the CLT $E_x$, $G_{xy}$ (nearly isotropic in-plane) and the filament's Z modulus ratio for the build direction.
- For bending-dominated printed brackets the perimeters carry almost everything: adding walls is far more effective than adding infill (see example).
- `printsim.fea.print_structure` applies sections 4-6 per finite element instead of as one factor per part: an element is solid skin when it lies within `walls x line width` of a side surface or `top/bottom layers x layer height` of an up- or down-facing one (an ellipse in the angle between), with the filament's transversely isotropic stiffness turned to the part's build direction; everything deeper is isotropic infill at the measured gyroid law of section 5b, $E^*/E_s = 0.8\,\bar\rho^{\,1.7}$ below 100 % infill (it used $\bar\rho^{\,2}$ before 2026-11-29). The build-direction modulus of the skin is $E_3 = E_s \times$ `z_modulus_ratio` of the material's generic record (section 4b). Used for the explicit-joint toolhead assets together with `references/materials_mechanics/rough-contact-stiffness-bolted-printed-joints`.
- Use the Z elongation ratio, not the Z strength ratio, when judging crash and impact survivability of parts loaded across layers.

## Worked Example

**CLT check.** ABS stack $[+30/-30/0/-30/+30]$ with the constants above: summing $\bar{\mathbf{Q}}_k$ and inverting gives $E_x = 1.879\ \text{GPa}$, $\nu_{xy} = 0.19$, $G_{xy} = 0.67\ \text{GPa}$; PLA gives $E_x = 3.18\ \text{GPa}$. The paper reports CLT values of 1.88 and 3.17 GPa and measured 1.86 and 3.35 GPa. A $\pm45^\circ$ ABS stack gives $E_x = 1.80\ \text{GPa}$, $G_{xy} = 0.58\ \text{GPa}$; a $0/90$ stack $E_x = 1.48\ \text{GPa}$, $G_{xy} = 0.81\ \text{GPa}$.

**Infill.** At $\bar\rho = 0.20$: bending-dominated $E^*/E_s = 0.04$ (measured gyroid law $0.8\times0.2^{1.7} = 0.052$), $\sigma^*/\sigma_{y,s} = 0.3\times0.2^{1.5} = 0.027$; stretch-dominated $E^*/E_s = 0.067$. At $\bar\rho = 0.40$: $0.16$ and $0.076$ vs. $0.133$.

**Shell + infill beam.** $b = 20$, $h = 10$, skins $t = 1.2\ \text{mm}$: the skins alone give $1 - (7.6/10)^3 = 56\,\%$ of the solid $EI$. Adding 20 % bending-dominated infill raises this to $56 + 0.04\times43.9 = 57.9\,\%$ at 39 % of the solid mass; 40 % infill reaches 63.1 % at 54 % mass.
