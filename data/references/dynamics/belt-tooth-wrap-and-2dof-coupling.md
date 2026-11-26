---
id: references/dynamics/belt-tooth-wrap-and-2dof-coupling
schema_version: 1
record_type: reference
domain: dynamics
title: Belt Tooth-Mesh Compliance, Pulley Wrap Bending, 2-DOF Rotor Coupling & Core Shootout
summary: Width-normalized cord crimp, Gerbert/Koyama tooth-flank shear & pulley wrap flexural compliance, 2-DOF rotor-carriage eigenproblem, and Monolith Discord matched-tension 10mm belt core shootout data.
tags:
  - belt
  - stiffness
  - resonance
  - corexy
  - awd
  - aramid
  - printsim
verification: unverified
used_by:
  - printsim
variables:
  - symbol: "q_0"
    unit: N/m
    description: Width-normalized belt line tension T_0 / w
  - symbol: "k_{\\text{tooth}}"
    unit: N/m
    description: Tension-dependent Gerbert tooth-mesh engagement stiffness
  - symbol: "m_{\\text{rot}}, m_{\\text{car}}"
    unit: kg
    description: Reflected motor rotor inertia (J / r^2) and moving carriage + effective belt mass
constants:
  gates_2gt_dynamic_factor_ratio: 2.0
  gates_2gt_tooth_shear_n_per_m_mm: 55000.0
  shootout_gt2_epdm_zv_hz: 113.8
  shootout_gt3_2mgt_zv_hz: 110.6
  shootout_rubber_aramid_zv_hz: 119.4
  shootout_tpu_aramid_zv_hz: 120.4
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - components/belts/gates-2gt-6mm-ll
  - components/belts/gates-2gt-9mm-ll
  - components/belts/gates-2gt-12mm-ll
  - components/belts/gates-gt3-2mgt-10mm
  - components/belts/generic-2gt-10mm-rubber-aramid
  - components/belts/generic-2gt-10mm-tpu-aramid
sources:
  - type: paper
    title: Wang, Si, Chadha, Allison & Patterson (2018), Nominal Stiffness of GT-2 Rubber-Fiberglass Timing Belts for Dynamic System Modeling and Design, Robotics 7(4), 75
    url: https://doi.org/10.3390/robotics7040075
    accessed: "2026-11-26"
    notes: "Title and DOI corrected 2026-11-26 from DOI registry metadata (previously a search URL with a paraphrased title). Full text read 2026-11-26 (open access): it reports quasi-static tensile tests of 400 mm and 760 mm GT-2 rubber-fiberglass belts with cubic / quadratic / linear stress-strain fits (Table 1) and models span stiffness as k = C_sp b / L. It contains no dynamic-to-static stiffness factor and no tooth shear or tooth-mesh stiffness, so neither gates_2gt_dynamic_factor_ratio nor gates_2gt_tooth_shear_n_per_m_mm can be traced to it. Its reference 26 is Gerbert et al. (1978), below."
  - type: paper
    title: Gerbert, Jonsson, Persson & Stensson (1978), Load Distribution in Timing Belts, ASME Journal of Mechanical Design 100(2), 208-215
    url: https://doi.org/10.1115/1.3453902
    accessed: "2026-11-26"
    notes: "Replaces (2026-11-26) the former combined entry 'Gerbert (1972/1981) & Koyama (1979), Synchronous Belt Tooth Load Distribution and Flexural Wrap Mechanics', which pointed at a Scholar search. Bibliographic details and DOI taken from Crossref; no Gerbert synchronous-belt tooth-load paper dated 1972 or 1981 was found in Crossref. Closed access — only the registered abstract was read: tooth load and belt tension distribute exponentially along the wrap, governed by the ratio of tooth spring constant to cord spring constant, with the tooth spring constant found by test and by FEM for a steel-cord urethane belt and a glass-cord neoprene belt. No numeric tooth stiffness could be checked."
  - type: paper
    title: Koyama, Kagotani, Shibata & Hoshiro (1979), A Study on Strength of Toothed Belt (2nd Report, Influence of Pitch Difference on Load Distribution), Bulletin of the JSME 22(169), 982-987
    url: https://doi.org/10.1299/jsme1958.22.982
    accessed: "2026-11-26"
    notes: "Added 2026-11-26 (open access on J-STAGE, full text read; DOI and details from Crossref). Tooth-by-tooth load distribution with belt/pulley pitch difference, tooth deflection modelled by an experimentally fitted tooth compliance f(K), plus land friction and cord modulus. Numerical study uses a 19 mm wide belt with tooth compliance varied parametrically from 0.01 to 0.10 mm/kgf (Fig. 11). It does not treat Gates 2GT belts and does not give the 55000 N/m per mm tooth-shear constant."
  - type: measurement
    title: Monolith Discord Matched-Tension 10mm Belt Core Shootout (CloakedWayne — Road to 50k)
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Beyond simple $k = EA / L$ linear-spring theory, real 3D printer belt resonance exhibits tension sensitivity (low-tension drop-off from cord crimp, pulley wrap fillet curvature, and tooth-flank seating) and 2-DOF coupling between reflected motor rotor inertia $m_{\text{rot}} = J_{\text{rotor}} / r_p^2$ and moving carriage mass $m_{\text{car}}$.

## Key Physics Components
1. **Decomposed Belt Modulus:** $EA_{\text{dyn}} = EA_{\text{static}} \times \beta_{\text{dyn}}$ (Gates 2GT uses $\beta_{\text{dyn}} \approx 2.0$ for small-amplitude high-frequency oscillations).
2. **Low-Tension Toe Softening:** Width-normalized line tension $q_0 = T_0 / w$ governs cord crimp straightening, Euler–Bernoulli pulley/idler wrap flexural-fillet seating, Ernst catenary sag, and Gerbert tooth-flank engagement compliance.
3. **2-DOF Rotor–Carriage Eigenproblem:** Coupling electromagnetic motor holding stiffness $k_{\text{em}} = p T_{\text{hold}} / r_p^2$ to $m_{\text{rot}}$ and belt/bracket stiffness $k_{\text{belt}}$ to $m_{\text{car}} + m_{\text{belt,eff}}$ accurately separates 2WD vs. AWD drive resonance and strain-energy shares.

## Source Traceability (2026-11-26 audit)

This record is marked `verification: unverified` (previously `measured`) because the two constants below have no traceable source. The matched-tension belt shootout data remain community-reported measurements.

- `gates_2gt_dynamic_factor_ratio: 2.0` ($\beta_{\text{dyn}}$) is **unsourced**: it does not appear in Wang et al. (2018), which reports static tensile tests only, nor in the other opened sources.
- `gates_2gt_tooth_shear_n_per_m_mm: 55000.0` is **unsourced**: no opened source gives a 2GT tooth-mesh stiffness. For scale only, Koyama et al.'s parametric tooth compliances of 0.01–0.10 mm/kgf on a 19 mm belt convert to roughly 52,000–5,200 N/m per mm of width per tooth ($9.807\ \text{N} / 0.01\ \text{mm} / 19\ \text{mm}$), for a larger-pitch belt.
- The "Gerbert" and "Koyama" labels in this file refer to the tooth-load-distribution models of Gerbert et al. (1978) and Koyama et al. (1979); neither paper was used to derive a numeric constant here.

## Empirical 10 mm Belt Core Shootout (`CloakedWayne`, ~20 lbf / 89 N Matched Tension)
| Belt Construction | 150 mm Pluck (Hz) | Measured ZV Shaper (Hz) | Notes |
| :--- | :---: | :---: | :--- |
| **Gates GT2 EPDM (Fiberglass)** | 283 | **113.8** | Baseline thermally stable 110 °C EPDM body |
| **Gates GT3 2MGT** | 257 | **110.6** | Slightly lower resonance at matched tension |
| **Rubber + Aramid (Kevlar) 2GT** | 266 | **119.4** | ~+5% higher resonance than fiberglass at matched tension |
| **TPU + Aramid (Kevlar) 2GT** | 277 | **120.4** | Highest ambient frequency, but loses tension at 60–70 °C chamber temps |
| **Steel-Core 2GT** | — | — | Avoided on 20T pulleys/idlers due to rapid reverse-bend wire fatigue |
