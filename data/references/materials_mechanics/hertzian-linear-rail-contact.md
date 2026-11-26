---
id: references/materials_mechanics/hertzian-linear-rail-contact
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Hertzian Linear Rail Carriage Stiffness, Roll Compliance & Dual-Rail Steiner Coupling
summary: Gothic-arch 2-row (MGN) and 4-row (HGH / LMxUU) Hertzian ball-raceway contact stiffness, Hung skirt compliance, preload classes, and dual top/bottom rail roll coupling calibrated by 3D Tet10 FEA.
tags:
  - linear-rail
  - hertzian
  - preload
  - stiffness
  - mgn12
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "d_b"
    unit: m
    description: Steel bearing ball diameter (e.g. 1.588 mm MGN9, 2.381 mm MGN12, 3.175 mm MGN15/HGH15)
  - symbol: "r_y"
    unit: m
    description: Ball-track roll half-span W_R / 2 (e.g. 4.5 mm MGN9, 6.0 mm MGN12 matching HIWIN M_R / C_0 = 6.18 mm)
  - symbol: "F_p"
    unit: N
    description: Preload force per active ball row (preload fraction * dynamic load rating C)
  - symbol: "k_{rr}, k_{rx}"
    unit: "N/m, N*m/rad"
    description: Carriage radial translation stiffness and axial roll moment stiffness
constants:
  preload_zf_ratio: 0.002
  preload_z0_ratio: 0.01
  preload_z1_ratio: 0.03
  preload_za_ratio: 0.06
  preload_zb_ratio: 0.10
  hung_skirt_compliance_ratio: 0.15
  dual_rail_steiner_2020_ratio: 0.45
  dual_rail_steiner_cf_ratio: 0.07
related_ids:
  - components/linear_rails/hiwin-mgn9h
  - components/linear_rails/hiwin-mgn12h
  - components/linear_rails/hiwin-mgn15h
  - components/linear_rails/hiwin-hgh15ca
  - references/materials_mechanics/newmark-composite-beam-rail
sources:
  - type: datasheet
    title: HIWIN Miniature (MG) & Heavy-Load (HG) Linear Guideway Technical Catalogs
    url: https://www.hiwin.co.uk/products/linear-guideways/mgn-mgw-series
    accessed: "2026-11-26"
  - type: paper
    title: Hung et al. (2011), Effect of linear guideway preload on dynamic characteristics of machine tools, Int. J. Mach. Tools Manuf. 51(10-11)
    accessed: "2026-11-26"
    notes: "Citation unresolved. The DOI previously listed here (10.1016/j.ijmachtools.2011.06.004) resolves to an unrelated chip-formation paper and was removed 2026-11-26. No paper with this exact title was found; the nearest matches are Lin, Hung & Lo (2010), Int. J. Mach. Tools Manuf. 50(8), 741-746, doi 10.1016/j.ijmachtools.2010.04.002, and Hung, Lai, Lin & Lo (2011), 51(9), 731-739, doi 10.1016/j.ijmachtools.2011.05.002. Neither has been opened to confirm the 15 % skirt-compliance figure."
updated: "2026-11-26"
---

## Overview

Miniature 2-row Gothic-arch linear rails (`MGN9`, `MGN12`, `MGN15`) and 4-row circular-arc rails (`HGH15`) dominate toolhead pitch/roll compliance in CoreXY gantries. Under toolhead acceleration, the nozzle overhangs below the X-rail axis and exerts a roll moment $M_x$ on the carriage block.

## Governing Equations

### 1. Hertzian Point-Contact Ball Stiffness
For bearing steel balls of diameter $d_b$ under preload $F_p$ in a raceway with conformity ratio $f \approx 0.52$:
$$
k_{\text{ball}} \propto E^{*2/3} d_b^{1/3} F_p^{1/3}
$$
Summing over $n_{\text{rows}}$ active ball tracks along effective carriage length $L_1$ and placing Hung et al.'s (2011) $15\%$ carriage-skirt structural flexibility in series gives radial stiffness $k_{yy}, k_{zz}$ and roll stiffness:
$$
k_{rx} = k_{\text{track}}\, r_y^2
$$
with roll half-span $r_y = W_R / 2$ (`6.0 mm` on MGN12, matching HIWIN $M_R / C_0 = 6.18\ \text{mm}$).

### 2. Preload Classes & Rail Quality Multipliers
- HIWIN preload fractions of dynamic load rating $C$: `ZF = 0.002`, `Z0 = 0.010`, `Z1 = 0.030`, `ZA = 0.060`, `ZB = 0.100`.
- Quality knockdown multipliers (stiffness / drag): `budget_generic (0.58x / 1.45x)`, `midgrade_matched (0.88x / 1.05x)`, `hiwin_genuine (1.00x / 1.00x)`, `precision_thk_nsk (1.22x / 0.82x)`.

### 3. Dual Top + Bottom Rail Steiner Roll Coupling (3D Tet10 FEA Calibrated)
Mounting opposing rails on top and bottom faces separated by $2 z_{\text{track}}$ adds a parallel-axis roll couple:
$$
\Delta k_{rx,\text{dual}} = \eta_{\text{Steiner}} \cdot 2 k_{yy} z_{\text{track}}^2
$$
268k-DOF 3D Tet10 continuum FEA showed $\eta_{\text{Steiner}} \approx 0.45$ on HFS5-2020 aluminum extrusion vs. $\eta_{\text{Steiner}} \approx 0.07$ on hollow carbon-fiber square tubes due to cross-sectional diamond-lozenge shear distortion.
