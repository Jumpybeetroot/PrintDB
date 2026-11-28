---
id: references/materials_mechanics/milled-pocketed-linear-rails-tet10-fea
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Milled & Pocketed Linear Rails — 3D Tet10 (P2) Continuum FEA Calibration
summary: 3D quadratic tetrahedral (Tet10) continuum elasticity calibration of continuous bottom-channel hollow MGN12 and periodic underside-pocketed MGN9/MGN12/MGN15 linear rails, covering open-section torsion loss, Timoshenko shear lag, mid-pocket vs over-bridge Gothic-arch raceway backing compliance, and bolted Newmark composite coupling.
verification: cad_estimate
updated: '2026-11-27'
tags:
  - linear-rail
  - hollow-rail
  - pocketed-rail
  - fea
  - tet10
  - torsion
  - raceway
  - printsim
used_by:
  - printsim
variables:
  - symbol: J_{\text{free}}
    description: Free-warping periodic-cell St. Venant torsional constant extracted via 3D Tet10 FEA
    unit: m^4
  - symbol: \kappa_y, \kappa_z
    description: Effective Timoshenko transverse shear correction factors from 2-pitch guided-shear Tet10 stub
    unit: dimensionless
  - symbol: k_{\text{back},\Delta}
    description: Series differential steel raceway-backing stiffness of milled rail vs solid reference rail
    unit: N/m
constants:
  mgn12_hollow_j_ratio_vs_solid: 0.153
  mgn12_pocketed_j_ratio_vs_solid: 0.346
  mgn12_hollow_eta_yy_z1: 0.7917
  mgn12_hollow_eta_zz_z1: 0.9642
  mgn12_hollow_eta_rx_z1: 0.9579
  mgn12_pocketed_eta_yy_z1: 0.9455
  mgn12_pocketed_eta_zz_z1: 0.9757
  mgn12_pocketed_eta_rx_z1: 0.9748
  mgn9_pocketed_eta_yy_z1: 0.9478
  mgn9_pocketed_eta_rx_z1: 0.9803
  mgn15_pocketed_eta_yy_z1: 0.8975
  mgn15_pocketed_eta_rx_z1: 0.9272
  mgn12_hollow_bolt_ks_mult: 0.90
related_ids:
  - components/profiles/profile-mgn9-rail
  - components/profiles/profile-pocketed-mgn9-rail
  - components/profiles/profile-mgn12-rail
  - components/profiles/profile-hollow-mgn12-rail
  - components/profiles/profile-pocketed-mgn12-rail
  - components/profiles/profile-mgn15-rail
  - components/profiles/profile-pocketed-mgn15-rail
  - references/materials_mechanics/gantry-beam-deflection
sources:
  - title: PrintSim 3D Tet10 (P2) Continuum FEA Calibration Script — Milled & Pocketed Linear Rails
    type: cad
    url: https://github.com/jumpybeetroot/printsim/blob/main/scripts/calibrate_pocketed_rails_fea.py
    accessed: '2026-11-27'
    notes: Full build123d + Gmsh + scikit-fem Tet10 calibration suite (bare bending/shear/torsion, unilateral raceway backing, composite 2020/CF/CNC bolted assemblies, and Tet4 vs Tet10 mesh convergence).
  - title: HIWIN MG Series Miniature Linear Guideway Technical Catalog
    type: datasheet
    url: https://www.hiwin.co.uk/products/linear-guideways/mgn-mgw-series
    accessed: '2026-11-27'
    notes: Official MGN9R/MGN12R/MGN15R rail outer dimensions, M3 bolt pitches (20/25/40 mm), and H-block active raceway lengths L1 (28.9/32.4/43.4 mm).
---

## 1. Bare Rail Effective Section, Shear & Torsion Properties

Computed on watertight `build123d` B-Rep solids with exact Gothic-arch side raceways, M3 counterbored bolt holes, and filleted underside channels/pockets via `gmsh` + `scikit-fem` quadratic **Tet10 (P2)** elements ($E = 207\text{ GPa}$, $\nu = 0.29$, $\rho = 7850\text{ kg/m}^3$):

| Profile | Mass (g/m) | $A$ ($\text{mm}^2$) | $I_y$ ($\text{mm}^4$) | $I_z$ ($\text{mm}^4$) | $J_{\text{free}}$ ($\text{mm}^4$) | $\kappa_y$ / $\kappa_z$ | Min Raceway Wall (mm) | Peak Fillet Stress @ 1 N·m Tor (MPa) |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| `mgn9_rail` (solid ref) | 388.0 | 49.43 | 149.7 | 330.1 | 287.4 | 0.533 / — | 3.65 | 44.6 |
| `mgn9_pocketed_rail` | **299.0** (-22.9%) | 38.09 | 114.9 | 310.5 | 123.9 | 0.329 / 0.85 | 1.35 | 75.2 |
| `mgn12_rail` (solid ref) | 659.3 | 83.99 | 424.0 | 987.5 | 851.2 | 0.656 / — | 4.75 | 16.7 |
| `mgn12_hollow_rail` | **440.9** (-33.1%) | 56.16 | 297.5 | 888.2 | **130.1** (-84.7%) | 0.179 / 0.769 | 1.45 | 45.0 |
| `mgn12_pocketed_rail` | **484.6** (-26.5%) | 61.74 | 309.0 | 896.4 | **294.2** (2.26× hollow) | 0.329 / 0.690 | 1.45 | 37.0 |
| `mgn15_rail` (solid ref) | 1066.4 | 135.85 | 1121.4 | 2394.5 | 2155.0 | 0.779 / — | 5.85 | 7.9 |
| `mgn15_pocketed_rail` | **730.6** (-31.5%) | 93.07 | 775.6 | 2145.2 | 527.2 | 0.237 / 0.557 | 1.65 | 22.7 |

### Key Structural Findings
1. **Open-Section C-Channel Torsion Loss**: Cutting a continuous underside channel in `mgn12_hollow_rail` converts the closed solid rectangle into an open C-section, dropping bare St. Venant torsion $J$ by **-84.7%** (`851.2 -> 130.1 mm^4`). Preserving 9 mm solid M3 bolt bridges in `mgn12_pocketed_rail` restrains pocket warping and yields **2.26× higher bare $GJ$** (`294.2 mm^4`) and **2.03× higher lateral shear stiffness $GA_y$**.
2. **Tet4 Shear Locking**: Linear Tet4 elements on `mgn12_pocketed_rail` over-predict $EI_y$ by +12.7% and $GJ$ by **+75%** (`40.46` vs `23.15 N·m²`), whereas Tet10 converges to `<0.6%` in bending and `<1.9%` in torsion between medium (`176k` DOFs) and fine (`225k` DOFs) meshes.

## 2. Direct Gothic-Arch Raceway Backing Compliance (Mid-Pocket vs Over-Bridge)

Evaluated with unilateral roll/lift-off seating (compression foot seated on rigid substrate, tension foot restrained only at M3 bolt pads) and Hertzian raceway strips calibrated to HIWIN Z1 H-block stiffness:

| Profile | $\eta_{yy}$ (mid / bridge / avg) | $\eta_{zz}$ (mid / bridge / avg) | $\eta_{rx}$ (mid / bridge / avg) | Series $k_{\text{back},\Delta yy}$ (MN/m) | Series $k_{\text{back},\Delta zz}$ (MN/m) | Series $k_{\text{back},\Delta rx}$ (N·m/rad) |
| :--- | :---: | :---: | :---: | ---: | ---: | ---: |
| `mgn9_pocketed_rail` | 0.960 / 0.936 / **0.948** | 0.987 / 0.976 / **0.981** | 0.988 / 0.972 / **0.980** | 3,411 | 9,821 | 183,303 |
| `mgn12_hollow_rail` | 0.798 / 0.785 / **0.792** | 0.967 / 0.961 / **0.964** | 0.963 / 0.953 / **0.958** | **784** | 5,568 | 156,807 |
| `mgn12_pocketed_rail` | 0.953 / 0.938 / **0.946** | 0.980 / 0.972 / **0.976** | 0.980 / 0.969 / **0.975** | **3,578** | 8,279 | 266,097 |
| `mgn15_pocketed_rail` | 0.883 / 0.913 / **0.898** | 0.944 / 0.951 / **0.947** | 0.920 / 0.934 / **0.927** | 2,288 | 4,686 | 165,637 |

## 3. Bolted Composite Newmark Coupling (250 mm Span, 25 mm Pitch)

- **2020 Al Extrusion**: Solid `1814.9 N·m²` → Pocketed `1747.4 N·m²` (**-3.7%**) → Hollow `1616.3 N·m²` (**-10.9%**).
- **Carbonara 2-Wall CF Tube**: Solid `1583.6 N·m²` (`k_s = 48.3 MN/m`) → Pocketed `1544.8 N·m²` (**-2.5%**, full bolt bridges) → Hollow `1438.9 N·m²` (**-9.1%**, `k_s = 43.5 MN/m = 0.90x` solid due to open channel straddling M3 bolt axis).
- **CNC Solid-Flange Al Beam**: Solid `1712.9 N·m²` → Pocketed `1642.7 N·m²` (**-4.1%**) → Hollow `1559.1 N·m²` (**-9.0%**).
