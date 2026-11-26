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
    description: Ball-track roll half-span W_R / 2 (e.g. 4.5 mm MGN9, 6.0 mm MGN12; compare HIWIN M_0X / C_0 = 6.50 mm for MGN12)
  - symbol: "F_p"
    unit: N
    description: Preload force per active ball row (preload fraction * dynamic load rating C)
  - symbol: "k_{rr}, k_{rx}"
    unit: "N/m, N*m/rad"
    description: Carriage radial translation stiffness and axial roll moment stiffness
constants:
  preload_zf_ratio: 0.002
  preload_z0_ratio: 0.01
  preload_z1_ratio: 0.02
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
    notes: "Citation unresolved. The DOI previously listed here (10.1016/j.ijmachtools.2011.06.004) resolves to an unrelated chip-formation paper and was removed 2026-11-26. No paper with this exact title was found; the nearest matches are Lin, Hung & Lo (2010), Int. J. Mach. Tools Manuf. 50(8), 741-746, doi 10.1016/j.ijmachtools.2010.04.002, and Hung, Lai, Lin & Lo (2011), 51(9), 731-739, doi 10.1016/j.ijmachtools.2011.05.002. Neither has been opened to confirm the 15 % skirt-compliance figure. Second attempt 2026-11-26: both are closed access with no open copy indexed (OpenAlex) and neither abstract was read directly; search-result summaries of the 2011 abstract mention a preload-dependent dynamic-stiffness increase but no carriage-skirt or 15 % structural-compliance figure; the open-access sibling paper by the same group (Hung et al. 2016, below) was read in full and contains no such figure either. The 15 % value therefore remains unsourced."
  - type: datasheet
    title: HIWIN Linear Guideways & Accessories catalogue (HIWIN GmbH, edition GW-11-7-EN-2401-K)
    url: https://www.albeco.com.pl/pl/katalog/preview/hiwin-linear-guideways-accessories.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Preload identifiers: Table 3.3 (HG/QH: Z0 0-0.02 Cdyn, ZA 0.05-0.07 Cdyn, ZB over 0.1 Cdyn), Table 3.42 (EG/QE: Z0 0-0.02, ZA 0.03-0.05, ZB 0.06-0.08 Cdyn), Table 3.75 (MGN/MGW: ZF slight backlash 4-10 um, Z0 reduced play to very light preload 0-3 um, Z1 light preload 0-0.02 Cdyn); RG/QR roller series Z0 0.02-0.04, ZA 0.07-0.09, ZB 0.12-0.14 Cdyn. Table 3.76: MGN12H Cdyn 3720 N, C0 5880 N, M0X 38.2 N*m; MGN12C C0 3920 N, M0X 25.5 N*m (M0X / C0 = 6.50 mm). Table 3.77: MGN radial rigidity for Z0 / Z1 (e.g. MGN12H 63 / 81 N/um). Table 3.81: rail width W_R 9 mm (MGN9), 12 mm (MGN12), 15 mm (MGN15). Ball diameters are not given in this catalogue."
  - type: paper
    title: Hung, Lin, Chen & Luo (2016), Investigation of the Machining Stability of a Milling Machine with Hybrid Guideway Systems, Applied Sciences 6(3), 76 (doi 10.3390/app6030076)
    url: https://mdpi-res.com/d_attachment/applsci/applsci-06-00076/article_deploy/applsci-06-00076.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26 (open access). Section 3.1.1, Eqs. (1)-(2): Hertzian rolling contact in a linear guide, Q = K_h delta^(3/2) and contact stiffness K_n = dQ/d(delta) = (3/2) K_h^(2/3) Q^(1/3), with the Hertz constant K_h set by ball-groove contact geometry and material — supports the F_p^(1/3) scaling of section 1. Contains no carriage-skirt compliance figure."
  - type: paper
    title: Wikipedia — Contact mechanics (Hertzian contact between a sphere and a half-space)
    url: https://en.wikipedia.org/wiki/Contact_mechanics
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. F = (4/3) E* R^(1/2) d^(3/2), i.e. K_h = (4/3) E* sqrt(R) for a ball on a flat, giving the closed-form ball-on-flat stiffness in section 1."
  - type: paper
    title: NSK Technical Report CAT. No. E728 — sections 5.2 and 5.4 (Hertz deformation and curvature sum of ball-raceway contacts)
    url: https://www.nsk.com/content/dam/nsk/common/catalogs/ctrgPdf/bearings/e728.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Section 5.2 Eq. (6): elastic approach delta = c Q^(2/3) / D_w^(1/3) (c = Hertz elasticity coefficient), which gives stiffness proportional to D_w^(1/3) Q^(1/3). Section 5.4 Eq. (4): total curvature sum = (1/D_w) (4 - 1/f +/- 2 gamma / (1 -/+ gamma)), with f the ratio of groove radius to ball diameter — the conformity dependence quoted in section 1. Does not state a typical f for linear guides."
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
This follows from the Hertz point-contact law $Q = K_h\,\delta^{3/2}$, whose tangent stiffness is $k = \mathrm{d}Q/\mathrm{d}\delta = \tfrac{3}{2} K_h^{2/3} Q^{1/3}$. For a ball on a flat, $K_h = \tfrac{4}{3} E^* \sqrt{d_b/2}$, so
$$
k_{\text{ball,flat}} = \left(3\,E^{*2}\,d_b\,F_p\right)^{1/3}
$$
A conforming groove keeps the same exponents but changes the constant: conformity enters through the curvature sum $\Sigma\rho = (4 - 1/f)/d_b$ of a straight raceway (the $\gamma \to 0$ limit of the ball-bearing expression) and the associated elliptical-contact coefficient. The value $f \approx 0.52$ is a typical ball-groove conformity that was not traced to a HIWIN or other rail-maker source in the 2026-11-26 audit (unsourced).

Summing over $n_{\text{rows}}$ active ball tracks along effective carriage length $L_1$ and placing Hung et al.'s (2011) $15\%$ carriage-skirt structural flexibility in series (citation unresolved and figure unverified — see `sources`) gives radial stiffness $k_{yy}, k_{zz}$ and roll stiffness:
$$
k_{rx} = k_{\text{track}}\, r_y^2
$$
with roll half-span $r_y = W_R / 2$ (`6.0 mm` on MGN12; for comparison the HIWIN catalogue ratio is $M_{0X} / C_0 = 38.2\ \text{N·m} / 5880\ \text{N} = 6.50\ \text{mm}$ for MGN12H and $25.5 / 3920 = 6.51\ \text{mm}$ for MGN12C — corrected 2026-11-26 from "6.18 mm", which matches neither).

### 2. Preload Classes & Rail Quality Multipliers
- HIWIN preload fractions of dynamic load rating $C$: `ZF = 0.002`, `Z0 = 0.010`, `Z1 = 0.020`, `ZA = 0.060`, `ZB = 0.100`. Checked against the HIWIN catalogue 2026-11-26:
  - `Z0 = 0.010` is the midpoint of the catalogue range $0\text{–}0.02\,C_{\text{dyn}}$ for HG/QH/EG/QE blocks. For miniature MGN/MGW blocks the catalogue instead defines Z0 as "reduced play to very light preload, 0–3 µm" with no fraction of $C$.
  - `Z1` (MGN/MGW only) is catalogued as light preload $0\text{–}0.02\,C_{\text{dyn}}$; the constant was corrected from `0.030` to the catalogue upper bound `0.020`.
  - `ZA = 0.060` is the midpoint of $0.05\text{–}0.07\,C_{\text{dyn}}$ for HG/QH (EG/QE: $0.03\text{–}0.05$; RG/QR rollers: $0.07\text{–}0.09$).
  - `ZB = 0.100` is the lower bound of "over $0.1\,C_{\text{dyn}}$" for HG/QH (EG/QE: $0.06\text{–}0.08$; RG/QR: $0.12\text{–}0.14$).
  - `ZF = 0.002` is **not** a catalogue figure: HIWIN defines ZF (MGN/MGW) as a clearance class with 4–10 µm backlash, i.e. no preload. The value is left as an unsourced modelling placeholder.
- Quality knockdown multipliers (stiffness / drag): `budget_generic (0.58x / 1.45x)`, `midgrade_matched (0.88x / 1.05x)`, `hiwin_genuine (1.00x / 1.00x)`, `precision_thk_nsk (1.22x / 0.82x)`. These multipliers are project modelling values with no published source (unsourced).

### 3. Dual Top + Bottom Rail Steiner Roll Coupling (3D Tet10 FEA Calibrated)
Mounting opposing rails on top and bottom faces separated by $2 z_{\text{track}}$ adds a parallel-axis roll couple:
$$
\Delta k_{rx,\text{dual}} = \eta_{\text{Steiner}} \cdot 2 k_{yy} z_{\text{track}}^2
$$
268k-DOF 3D Tet10 continuum FEA showed $\eta_{\text{Steiner}} \approx 0.45$ on HFS5-2020 aluminum extrusion vs. $\eta_{\text{Steiner}} \approx 0.07$ on hollow carbon-fiber square tubes due to cross-sectional diamond-lozenge shear distortion.
