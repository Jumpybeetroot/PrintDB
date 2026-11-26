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
verification: measured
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
    notes: Title and DOI corrected 2026-11-26 from DOI registry metadata (previously a search URL with a paraphrased title).
  - type: paper
    title: Gerbert (1972/1981) & Koyama (1979), Synchronous Belt Tooth Load Distribution and Flexural Wrap Mechanics
    url: https://scholar.google.com/scholar?q=Gerbert+Koyama+synchronous+belt+tooth+load+distribution
    accessed: "2026-11-26"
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

## Empirical 10 mm Belt Core Shootout (`CloakedWayne`, ~20 lbf / 89 N Matched Tension)
| Belt Construction | 150 mm Pluck (Hz) | Measured ZV Shaper (Hz) | Notes |
| :--- | :---: | :---: | :--- |
| **Gates GT2 EPDM (Fiberglass)** | 283 | **113.8** | Baseline thermally stable 110 °C EPDM body |
| **Gates GT3 2MGT** | 257 | **110.6** | Slightly lower resonance at matched tension |
| **Rubber + Aramid (Kevlar) 2GT** | 266 | **119.4** | ~+5% higher resonance than fiberglass at matched tension |
| **TPU + Aramid (Kevlar) 2GT** | 277 | **120.4** | Highest ambient frequency, but loses tension at 60–70 °C chamber temps |
| **Steel-Core 2GT** | — | — | Avoided on 20T pulleys/idlers due to rapid reverse-bend wire fatigue |
