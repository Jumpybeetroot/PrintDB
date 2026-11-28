---
id: references/materials_mechanics/tet10-carriage-saddle-compliance
schema_version: 1
record_type: reference
domain: materials_mechanics
title: 3D Tet10 (P2) Continuum FEA Carriage Saddle & Solid Rail Shear Calibration
summary: Preload-independent 5-DOF C-block steel saddle structural stiffness (k_skirt_yy, k_skirt_zz, k_skirt_rx, k_skirt_ry, k_skirt_rz) for all 7 HIWIN profiled carriages (MGN9C/H, MGN12C/H, MGN15C/H, HGH15CA) and 6 Misumi cylindrical linear bushings (LM8/10/12UU & LUU), plus solid rail Timoshenko shear factors (kappa_y, kappa_z), replacing the unsourced 15% Hung scalar and flat 1.25 roll opening factor.
tags:
  - linear-rail
  - carriage
  - tet10-fea
  - stiffness
  - mgn9
  - mgn12
  - mgn15
  - hgh15
  - lm8uu
  - printsim
verification: cad_estimate
updated: "2026-11-28"
used_by:
  - printsim
variables:
  - symbol: "k_{\\text{skirt},yy}, k_{\\text{skirt},zz}"
    unit: "MN/m"
    description: Preload-independent 3D Tet10 lateral (Y) and vertical (Z) C-block steel saddle structural stiffness in series with Hertzian ball contact
  - symbol: "k_{\\text{skirt},rx}, k_{\\text{skirt},ry}, k_{\\text{skirt},rz}"
    unit: "N*m/rad"
    description: Preload-independent 3D Tet10 roll (X), pitch (Y), and yaw (Z) C-block steel saddle structural stiffness in series with Hertzian ball contact
  - symbol: "\\kappa_y, \\kappa_z"
    unit: "1"
    description: 3D Tet10-calibrated Timoshenko shear correction factors for solid profiled HIWIN rails
constants:
  mgn9c_k_skirt_yy_mn_per_m: 950.1
  mgn9c_k_skirt_zz_mn_per_m: 1167.4
  mgn9c_k_skirt_rx_nm_per_rad: 24033.0
  mgn9c_k_skirt_ry_nm_per_rad: 37142.0
  mgn9c_k_skirt_rz_nm_per_rad: 37289.0
  mgn9h_k_skirt_yy_mn_per_m: 1375.7
  mgn9h_k_skirt_zz_mn_per_m: 1835.1
  mgn9h_k_skirt_rx_nm_per_rad: 38636.0
  mgn9h_k_skirt_ry_nm_per_rad: 120336.0
  mgn9h_k_skirt_rz_nm_per_rad: 96792.0
  mgn12c_k_skirt_yy_mn_per_m: 1246.7
  mgn12c_k_skirt_zz_mn_per_m: 1391.6
  mgn12c_k_skirt_rx_nm_per_rad: 51832.0
  mgn12c_k_skirt_ry_nm_per_rad: 59411.0
  mgn12c_k_skirt_rz_nm_per_rad: 67014.0
  mgn12h_k_skirt_yy_mn_per_m: 1765.9
  mgn12h_k_skirt_zz_mn_per_m: 2026.4
  mgn12h_k_skirt_rx_nm_per_rad: 75539.0
  mgn12h_k_skirt_ry_nm_per_rad: 176255.0
  mgn12h_k_skirt_rz_nm_per_rad: 166389.0
  mgn15c_k_skirt_yy_mn_per_m: 1276.2
  mgn15c_k_skirt_zz_mn_per_m: 1496.1
  mgn15c_k_skirt_rx_nm_per_rad: 86935.0
  mgn15c_k_skirt_ry_nm_per_rad: 95957.0
  mgn15c_k_skirt_rz_nm_per_rad: 102676.0
  mgn15h_k_skirt_yy_mn_per_m: 1859.5
  mgn15h_k_skirt_zz_mn_per_m: 2261.3
  mgn15h_k_skirt_rx_nm_per_rad: 132976.0
  mgn15h_k_skirt_ry_nm_per_rad: 332985.0
  mgn15h_k_skirt_rz_nm_per_rad: 285707.0
  hgh15ca_k_skirt_yy_mn_per_m: 1160.2
  hgh15ca_k_skirt_zz_mn_per_m: 2146.4
  hgh15ca_k_skirt_rx_nm_per_rad: 206196.0
  hgh15ca_k_skirt_ry_nm_per_rad: 328037.0
  hgh15ca_k_skirt_rz_nm_per_rad: 199830.0
  lm8uu_k_skirt_yy_mn_per_m: 55635.0
  lm8uu_k_skirt_zz_mn_per_m: 55635.0
  lm8uu_k_skirt_rx_nm_per_rad: 1000000000.0
  lm8uu_k_skirt_ry_nm_per_rad: 1428106.0
  lm8uu_k_skirt_rz_nm_per_rad: 1428106.0
  lm8luu_k_skirt_yy_mn_per_m: 76419.2
  lm8luu_k_skirt_zz_mn_per_m: 76419.2
  lm8luu_k_skirt_rx_nm_per_rad: 1000000000.0
  lm8luu_k_skirt_ry_nm_per_rad: 3872341.0
  lm8luu_k_skirt_rz_nm_per_rad: 3872341.0
  lm10uu_k_skirt_yy_mn_per_m: 61653.0
  lm10uu_k_skirt_zz_mn_per_m: 61653.0
  lm10uu_k_skirt_rx_nm_per_rad: 1000000000.0
  lm10uu_k_skirt_ry_nm_per_rad: 2225222.0
  lm10uu_k_skirt_rz_nm_per_rad: 2225222.0
  lm10luu_k_skirt_yy_mn_per_m: 86336.3
  lm10luu_k_skirt_zz_mn_per_m: 86336.3
  lm10luu_k_skirt_rx_nm_per_rad: 1000000000.0
  lm10luu_k_skirt_ry_nm_per_rad: 6423166.0
  lm10luu_k_skirt_rz_nm_per_rad: 6423166.0
  lm12uu_k_skirt_yy_mn_per_m: 88827.3
  lm12uu_k_skirt_zz_mn_per_m: 88827.3
  lm12uu_k_skirt_rx_nm_per_rad: 1000000000.0
  lm12uu_k_skirt_ry_nm_per_rad: 4142404.0
  lm12uu_k_skirt_rz_nm_per_rad: 4142404.0
  lm12luu_k_skirt_yy_mn_per_m: 141980.1
  lm12luu_k_skirt_zz_mn_per_m: 141980.1
  lm12luu_k_skirt_rx_nm_per_rad: 1000000000.0
  lm12luu_k_skirt_ry_nm_per_rad: 16075072.0
  lm12luu_k_skirt_rz_nm_per_rad: 16075072.0
  mgn9_rail_shear_kappa_y_ratio: 0.508
  mgn9_rail_shear_kappa_z_ratio: 0.842
  mgn12_rail_shear_kappa_y_ratio: 0.646
  mgn12_rail_shear_kappa_z_ratio: 0.812
  mgn15_rail_shear_kappa_y_ratio: 0.777
  mgn15_rail_shear_kappa_z_ratio: 0.796
  hgh15_rail_shear_kappa_y_ratio: 0.782
  hgh15_rail_shear_kappa_z_ratio: 0.769
related_ids:
  - components/profiles/profile-mgn9-rail
  - components/profiles/profile-mgn12-rail
  - components/profiles/profile-mgn15-rail
  - components/profiles/profile-hgh15-rail
  - components/linear_rails/hiwin-mgn9c
  - components/linear_rails/hiwin-mgn9h
  - components/linear_rails/hiwin-mgn12c
  - components/linear_rails/hiwin-mgn12h
  - components/linear_rails/hiwin-mgn15c
  - components/linear_rails/hiwin-mgn15h
  - components/linear_rails/hiwin-hgh15ca
  - components/linear_rails/misumi-lm8uu-8mm-rod
  - components/linear_rails/misumi-lm10uu-10mm-rod
  - components/linear_rails/misumi-lm12uu-12mm-rod
  - references/materials_mechanics/hertzian-linear-rail-contact
sources:
  - title: PrintSim 3D Tet10 (P2) Continuum FEA Calibration — All Linear Rails & Carriages
    type: cad
    url: https://github.com/jumpybeetroot/printsim/blob/main/scripts/calibrate_all_rails_and_carriages_fea.py
    accessed: "2026-11-28"
    notes: "Gmsh + scikit-fem quadratic Tet10 (P2) two-run differential compliance separation (rigid vs 207 GPa SUJ2 steel saddle) verified to <2% mesh convergence (80k-186k DOFs) and <1% preload invariance across Z0/Z1/ZA."
  - title: HIWIN Miniature (MG) & Heavy-Load (HG) Linear Guideway Technical Catalogs
    type: datasheet
    url: https://www.hiwin.co.uk/products/linear-guideways/mgn-mgw-series
    accessed: "2026-11-28"
    notes: "Official block envelope (W, L1, H, H1, B x C bolt pattern), ball diameter, and rail cross-section geometry."
  - title: Misumi Linear Bushings LM Series Technical Catalog (LM8UU/LM10UU/LM12UU)
    type: datasheet
    url: https://us.misumi-ec.com/vona2/mech/M0100000000/M0104000000/
    accessed: "2026-11-28"
    notes: "Cylindrical steel sleeve OD/ID/L1 dimensions for LM8/10/12UU and LUU bushings."
---

# 3D Tet10 (P2) Continuum FEA Carriage Saddle & Solid Rail Shear Calibration

Replaces the previously unsourced 15% Hung isotropic carriage-skirt compliance scalar and flat `1.25` roll opening factor with exact two-run differential 3D quadratic tetrahedral (Tet10 / P2) continuum elasticity of all 7 HIWIN profiled linear carriage steel saddles (`MGN9C/H`, `MGN12C/H`, `MGN15C/H`, `HGH15CA`) and 6 Misumi cylindrical linear bushings (`LM8/10/12UU` & `LUU`).

## Key Findings

1. **Preload-Independent Series Structural Spring**: Across a 6x change in preload (`Z0` to `ZA` on `MGN12H`), differential saddle stiffness `k_skirt` varies by `< 1.0%` across all 5 DOFs, proving exact series decomposition `1/k_total = 1/k_hertz(preload) + 1/k_skirt`.
2. **True C-Block Anisotropy**: Lateral saddle compliance (`12.9%–15.6%` on MGN, `21.4%` on tall 28 mm HGH15CA) is consistently softer than vertical arch compliance (`9.2%–12.1%`), and true roll skirt opening compliance is `8.7%–11.8%` on MGN (`6.8%` on thick-crown HGH15CA) rather than the double-counted `15% + 1.25x` legacy penalty.
3. **Closed Cylindrical Bushings (`LMxUU`)**: Hardened bearing-steel cylindrical sleeves seated in a clamped pillow housing exhibit `< 0.1%` steel sleeve compliance (`k_skirt_rad = 55–142 GN/m`) relative to their convex-shaft Hertzian ball contacts (`25–50 MN/m`).
