---
id: references/materials_mechanics/hertzian-linear-rail-contact
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Hertzian Linear Rail Carriage Stiffness, Roll Compliance & Dual-Rail Steiner Coupling
summary: Exact elliptical Hertzian ball-raceway contact stiffness for 2-row Gothic-arch (MGN) and 4-row circular-arc (HGH / LMxUU) linear guideways, separated MG/HG preload classes matching HIWIN Tables 3.3/3.5 & 3.75-3.77, and 3D Tet10 carriage saddle & dual-rail Steiner coupling.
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
    description: Steel bearing ball diameter (1.191 mm MGN7, 1.588 mm MGN9, 2.381 mm MGN12, 3.175 mm MGN15/HGH15)
  - symbol: "r_y"
    unit: m
    description: Ball-track roll half-span matching HIWIN Table 3.76 M_0X / C_0 (3.8 mm MGN7, 4.61-4.88 mm MGN9, 6.50 mm MGN12, 8.07 mm MGN15, 7.5 mm HGH15)
  - symbol: "F_p"
    unit: N
    description: Internal radial preload force (series-specific preload fraction * dynamic load rating C_dyn)
  - symbol: "k_{rr}, k_{rx}"
    unit: "N/m, N*m/rad"
    description: Carriage radial translation stiffness and axial roll moment stiffness
constants:
  dual_rail_steiner_2020_ratio: 0.45
  dual_rail_steiner_cf_ratio: 0.07
  elliptical_f2_f0525_ratio: 0.890607
  preload_zf_ratio: 0.002
  preload_z0_ratio: 0.0078
  preload_z1_ratio: 0.0172
  preload_za_ratio: 0.06
  preload_zb_ratio: 0.12
  preload_mg_z0_ratio: 0.0078
  preload_mg_z1_ratio: 0.0172
  preload_hg_z0_ratio: 0.01
  preload_hg_za_ratio: 0.06
  preload_hg_zb_ratio: 0.12
related_ids:
  - components/linear_rails/hiwin-mgn7h
  - components/linear_rails/hiwin-mgn9c
  - components/linear_rails/hiwin-mgn9h
  - components/linear_rails/hiwin-mgn12c
  - components/linear_rails/hiwin-mgn12h
  - components/linear_rails/hiwin-mgn15c
  - components/linear_rails/hiwin-mgn15h
  - components/linear_rails/hiwin-hgh15ca
  - references/materials_mechanics/newmark-composite-beam-rail
  - references/materials_mechanics/tet10-carriage-saddle-compliance
sources:
  - type: datasheet
    title: HIWIN Linear Guideways & Accessories catalogue (HIWIN GmbH, edition GW-11-5-EN-2207-K / GW-11-7-EN-2401-K)
    url: https://www.albeco.com.pl/pl/katalog/preview/hiwin-linear-guideways-accessories.pdf
    accessed: "2026-11-28"
    notes: "Table 3.3 (HG/QH preload: Z0 0-0.02 Cdyn, ZA 0.05-0.07 Cdyn, ZB > 0.1 Cdyn), Table 3.5 (HG_15C radial rigidity: 196 / 365 / 483 N/um for Z0/ZA/ZB), Table 3.75 (MGN/MGW preload: ZF 4-10 um play, Z0 0-3 um play / very light preload, Z1 0-0.02 Cdyn), Table 3.76 (MGN L1, Cdyn, C0, M0X/C0 roll half-spans: MGN07 3.8 mm, MGN09 4.61-4.88 mm, MGN12 6.50 mm, MGN15 8.07 mm), Table 3.77 (MGN radial rigidity Z0/Z1: MGN07C 26/33, MGN07H 39/51, MGN09C 37/48, MGN09H 56/73, MGN12C 44/56, MGN12H 63/81, MGN15C 57/74, MGN15H 87/113 N/um)."
  - type: paper
    title: Johnson, K. L. (1985), Contact Mechanics, Cambridge University Press, section 4.2
    accessed: "2026-11-28"
    notes: "Elliptical Hertzian contact approach delta = (9 Q^2 / (16 R_e E*^2))^(1/3) * F_2(e) with R_e = sqrt(R' R'') = d_b * sqrt(f / (2 (2f - 1))) and exact elliptic-integral factor F_2(0.525) = 0.890607 (0.8326 at f = 0.510, 0.9282 at f = 0.550)."
  - type: paper
    title: Hung, Lin, Chen & Luo (2016), Investigation of the Machining Stability of a Milling Machine with Hybrid Guideway Systems, Applied Sciences 6(3), 76 (doi 10.3390/app6030076)
    url: https://mdpi-res.com/d_attachment/applsci/applsci-06-00076/article_deploy/applsci-06-00076.pdf
    accessed: "2026-11-26"
    notes: "Section 3.1.1 Eqs. (1)-(2): Q = K_h delta^(3/2), tangent stiffness K_n = (3/2) K_h^(2/3) Q^(1/3)."
  - type: paper
    title: NSK Technical Report CAT. No. E728 — sections 5.2 and 5.4 (Hertz deformation and curvature sum of ball-raceway contacts)
    url: https://www.nsk.com/content/dam/nsk/common/catalogs/ctrgPdf/bearings/e728.pdf
    accessed: "2026-11-26"
    notes: "Straight-raceway curvature sum (4 - 1/f)/d_b and elastic approach scaling delta = c Q^(2/3)."
updated: "2026-11-28"
---

## Overview

Miniature 2-row Gothic-arch linear rails (`MGN7`, `MGN9`, `MGN12`, `MGN15`) and 4-row circular-arc rails (`HGH15`) dominate toolhead pitch/roll compliance in CoreXY gantries. Under toolhead acceleration, the nozzle overhangs below the X-rail axis and exerts a roll moment $M_x$ on the carriage block.

## Governing Equations

### 1. Exact Elliptical Hertzian Contact Stiffness
For a bearing steel ball of diameter $d_b$ on a straight groove of transverse radius $r_g = f d_b$:
$$
R' = \frac{d_b}{2}, \qquad R'' = \frac{f d_b}{2f - 1}, \qquad R_e(f) = \sqrt{R' R''} = d_b \sqrt{\frac{f}{2(2f - 1)}}
$$
The single-contact elastic approach (Johnson 1985 section 4.2) is $\delta = c_{\text{hertz}} Q^{2/3}$ with
$$
c_{\text{hertz}}(f) = \left(\frac{9}{16 R_e(f) E^{*2}}\right)^{1/3} F_2(f)
$$
where $F_2(f)$ is solved from the Hertzian complete elliptic integrals $K(e), E(e)$ ($F_2 = 0.890607$ at $f = 0.525$, $0.8326$ at $f = 0.510$, $0.9282$ at $f = 0.550$).

Each ball has two contacts in series (rail + carriage, $\delta_{\text{ball},n} = 2 c_{\text{hertz}} Q^{2/3}$, $k_{\text{ball},n} = \frac{1}{2} k_n$) along the $45^\circ$ contact normal ($\sin^2 45^\circ = 0.5$), contributing $0.25 k_n$ per ball per active row to radial/lateral stiffness:
- **Preload balance**: 2 opposing rows carry radial preload $F_p = f_{\text{pre}} C_{\text{dyn}}$, so $Q_0 = F_p / (2 n_b \sin 45^\circ)$.
- **2-row Gothic-arch MGN ($n_{\text{rows}} = 2$)**: $k_{\text{hertz}} = 0.50\, n_b k_n$.
- **4-row circular-arc HGH ($n_{\text{rows}} = 4$)**: $k_{\text{hertz}} = 1.00\, n_b k_n$.

Placing the 3D Tet10 (P2) calibrated 5-DOF C-block steel saddle stiffness (`references/materials_mechanics/tet10-carriage-saddle-compliance`) in series yields radial stiffness $k_{yy}, k_{zz}$ matching HIWIN Table 3.77 (all 16 MGN07-MGN15 C/H Z0/Z1 points within 5.2% MAPE) and Table 3.5 (HG15C Z0/ZA/ZB), and roll stiffness $k_{rx} = k_{zz} r_y^2$ with Table 3.76 $r_y = M_{0X}/C_0$.

### 2. Separated MG vs HG Preload Classes
- **HIWIN MG/MGN (Table 3.75)**: `ZF = 0.002` (with 0.55 backlash lift-off knockdown), `Z0 = 0.0078` (0-3 um reduced play / very light preload), `Z1 = 0.0172` (within Table 3.75 `0-0.02 Cdyn`), `ZA = 0.045`, `ZB = 0.080`.
- **HIWIN HG/QH (Table 3.3)**: `ZF = 0.002`, `Z0 = 0.010` (`0-0.02 Cdyn`), `Z1 = 0.025`, `ZA = 0.060` (`0.05-0.07 Cdyn`), `ZB = 0.120` (`> 0.1 Cdyn`).

### 3. Dual Top + Bottom Rail Steiner Roll Coupling (3D Tet10 FEA Calibrated)
Mounting opposing rails on top and bottom faces separated by $2 z_{\text{track}}$ adds a parallel-axis roll couple $\Delta k_{rx,\text{dual}} = \eta_{\text{Steiner}} \cdot 2 k_{yy} z_{\text{track}}^2$ with $\eta_{\text{Steiner}} \approx 0.45$ on HFS5-2020 aluminum extrusion vs. $\approx 0.07$ on hollow carbon-fiber square tubes.
