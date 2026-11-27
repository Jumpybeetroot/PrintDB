---
schema_version: 1
id: references/materials_mechanics/rail-grade-clearance-and-ball-sharing
record_type: reference
domain: materials_mechanics
title: "Linear Guideway Preload Radial Clearance Tables (HIWIN MG/HG, THK SRS/HSR, NSK P4/P5) & ISO 3290 Ball-Tolerance Load Sharing"
summary: "Catalog radial clearance/interference ranges (um), raceway groove conformity ratios f = r_g/d_b, and ISO 3290 ball-diameter tolerances for HIWIN ZF/Z0/Z1/ZA/ZB, THK SRS/HSR Normal/C1/C0, NSK Grade P, matched 3D-printer rails, and budget clones."
verification: datasheet
updated: "2026-11-26"
used_by:
  - printsim
tags:
  - linear-rail
  - preload
  - radial-clearance
  - hiwin
  - thk
  - nsk
  - hertzian
  - printsim
related_ids:
  - references/materials_mechanics/hertzian-linear-rail-contact
  - components/linear_rails/hiwin-mgn12h
  - components/linear_rails/hiwin-mgn9h
  - components/linear_rails/hiwin-hgh15ca
constants:
  hiwin_mgn9h_z0_radial_rigidity_n_per_um: 56.0
  hiwin_mgn9h_z1_radial_rigidity_n_per_um: 73.0
  hiwin_mgn12h_z0_radial_rigidity_n_per_um: 63.0
  hiwin_mgn12h_z1_radial_rigidity_n_per_um: 81.0
  hiwin_mgn15h_z0_radial_rigidity_n_per_um: 87.0
  hiwin_mgn15h_z1_radial_rigidity_n_per_um: 113.0
  hiwin_hgh15c_z0_radial_rigidity_n_per_um: 196.0
  hiwin_hgh15c_za_radial_rigidity_n_per_um: 365.0
  hiwin_mgn_zf_clearance_min_um: 4.0
  hiwin_mgn_zf_clearance_max_um: 10.0
  hiwin_mgn_z0_clearance_max_um: 3.0
  thk_srs9_c1_clearance_min_um: -4.0
  thk_srs12_c1_clearance_min_um: -6.0
  thk_srs15_c1_clearance_min_um: -10.0
  thk_hsr15_c1_clearance_min_um: -5.0
  thk_hsr15_c1_clearance_max_um: -1.0
  precision_grade_p_conformity_ratio: 0.516
  precision_grade_p_ball_tol_um: 0.13
  hiwin_grade_ch_conformity_ratio: 0.525
  hiwin_grade_ch_ball_tol_um: 0.25
  midgrade_matched_conformity_ratio: 0.532
  midgrade_matched_ball_tol_um: 0.55
  budget_clone_conformity_ratio: 0.550
  budget_clone_ball_tol_um: 1.60
variables:
  - symbol: f
    description: "Raceway transverse groove conformity ratio r_g / d_b"
    unit: "dimensionless"
  - symbol: delta_tol
    description: "Combined ISO 3290 ball-diameter & raceway grinding scatter half-band"
    unit: "um"
  - symbol: c_rad
    description: "Radial internal clearance (negative = interference preload)"
    unit: "um"
sources:
  - type: datasheet
    title: "HIWIN GmbH Linear Guideways & Accessories Catalogue (GW-11-7-EN-2401-K), Tables 3.3, 3.75-3.77"
    url: "https://www.albeco.com.pl/pl/katalog/preview/hiwin-linear-guideways-accessories.pdf"
    accessed: "2026-11-26"
    notes: "MGN ZF = +4..+10 um clearance; Z0 = 0..+3 um; Z1 = 0..0.02 Cdyn; Table 3.77 radial rigidity: MGN9H 56/73, MGN12H 63/81, MGN15H 87/113 N/um (Z0/Z1)."
  - type: datasheet
    title: "THK General Catalog — SRS Miniature & HSR LM Guide Radial Clearance Tables (Normal, C1, C0)"
    url: "https://www.thk.com/eu/en/products/lm_guide/"
    accessed: "2026-11-26"
    notes: "SRS9 C1: -4..0 um; SRS12 C1: -6..0 um; SRS15 C1: -10..0 um; HSR15 Normal: -2..+2 um, C1: -5..-1 um."
  - type: paper
    title: "NSK Technical Report CAT. No. E728 — Sections 5.2 & 5.4 (Hertz Deformation & Conformity Curvature Sum)"
    url: "https://www.nsk.com/content/dam/nsk/common/catalogs/ctrgPdf/bearings/e728.pdf"
    accessed: "2026-11-26"
    notes: "Curvature sum (4 - 1/f)/d_b and Hertzian elastic approach delta = c Q^(2/3) / d_b^(1/3) governing preload-dependent active-ball load sharing."
---

## Overview

Replaces flat scalar rail-quality multipliers with catalog radial clearance tables, groove conformity $f = r_g / d_b$, and ISO 3290 ball-diameter scatter load-sharing mechanics. At light preload (`ZF`/`Z0`), Hertzian ball approach $\delta_0 \sim 1\text{–}2\ \mu\text{m}$ is smaller than budget-clone tolerance scatter ($\Delta_{\text{tol}} = 4.2\ \mu\text{m}$), reducing active load-sharing balls; at heavy preload (`ZA`/`ZB`), more balls compress into active contact.
