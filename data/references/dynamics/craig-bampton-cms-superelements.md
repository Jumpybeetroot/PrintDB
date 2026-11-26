---
id: references/dynamics/craig-bampton-cms-superelements
schema_version: 1
record_type: reference
domain: dynamics
title: Craig-Bampton Component Mode Synthesis (CMS) Superelements for CAD Hardware
summary: Static Guyan + fixed-interface Craig-Bampton model order reduction with RBE3 virtual-point ports for high-fidelity 3D CAD toolheads and hotends, plus condensed stiffness results for Chube, Tricorn, and Microwaved Bowden.
tags:
  - cms
  - craig-bampton
  - superelement
  - fea
  - cad
  - toolhead
  - hotend
  - printsim
verification: cad_estimate
used_by:
  - printsim
variables:
  - symbol: "K_{bb}, M_{bb}"
    unit: "N/m, kg"
    description: Condensed 6-DOF boundary-port stiffness and mass matrices
  - symbol: "\\Phi_R"
    unit: dimensionless
    description: Static Guyan constraint-mode matrix mapping boundary DOFs to interior solid DOFs
constants:
  chube_compact_tip_k_n_per_mm: 2975.0
  chube_air_tip_k_n_per_mm: 560.0
  chube_conduction_tip_k_n_per_mm: 815.0
  tricorn_short_tip_k_n_per_mm: 440.0
  tricorn_long_unbraced_tip_k_n_per_mm: 265.0
  tricorn_long_braced_x_k_n_per_mm: 2285.0
  tricorn_long_braced_y_k_n_per_mm: 2179.0
  microwaved_bowden_chube_xy_k_n_per_mm: 2990.0
related_ids:
  - components/hotends/lukes-lab-chube-compact
  - components/hotends/lukes-lab-chube-air
  - components/hotends/lukes-lab-chube-conduction
  - components/hotends/tricorn-short
  - components/hotends/tricorn-long
  - assemblies/toolheads/microwaved-bowden-tricorn-v2
  - assemblies/toolheads/microwaved-bowden-chube-v1
sources:
  - type: paper
    title: Craig & Bampton (1968), Coupling of Substructures for Dynamic Analyses, AIAA Journal 6(7)
    url: https://doi.org/10.2514/3.4741
    accessed: "2026-11-26"
  - type: cad
    title: PrintSim Phase 1 Tet4 Conforming CAD CMS Superelement Suite (Gmsh + scikit-fem)
    url: https://github.com/Jumpybeetroot/printsim
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

High-resolution 3D tetrahedral meshes of complex hotends and SLM aluminum toolheads (`49k–125k` Tet4 elements) are condensed offline into compact **Craig–Bampton superelements** (`12–24` DOFs across 2–3 mounting/nozzle 6-DOF ports) that assemble into full-printer beam/shell FEM in `< 0.5 ms` with exact 3D elasticity and 6 rigid-body modes `< 0.011 Hz`.

## Condensed CAD Hardware Stiffness Results (PrintSim Tet4 CMS)
| Hardware Asset | Mesh Size | Bare / CAD Mass | Tip / XY Stiffness | Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Luke's Lab Chube Compact** | 49,320 Tet4 | 50 g bare / 63 g dressed | **2,975 N/mm** (3,020 X / 2,931 Y) | Exact 4x Ø12.5 mm Ti cutouts, 4x M3 16 mm PCD |
| **Luke's Lab Chube Air** | 70,652 Tet4 | 69 g bare / 79 g dressed | **560 N/mm** (549 X / 568 Y) | Exact 6x Ø19.0 mm staggered Rev A cutouts, 6x M3 18 mm PCD |
| **Luke's Lab Chube Conduction** | 80,181 Tet4 | 74 g bare / 90 g dressed | **815 N/mm** (801 X / 830 Y) | Exact Rev A windowed Ti shell + 52 mm Cu core |
| **Tricorn Short** | 112,199 Tet4 | 50 g dressed | **440 N/mm** (437 X / 442 Y) | Inverted Ti-6Al-4V 0.45 mm wall heatbreak + SLM crown |
| **Tricorn Long (Unbraced)** | 116,000 Tet4 | 62 g dressed | **265 N/mm** (262 X / 264 Y) | 66 mm OAL cantilever |
| **Tricorn Long + Microwaved Ti Bottom Brace** | 125,357 Tet4 | +1.67 g brace+bolts | **2,285 X / 2,179 Y N/mm** | **8.71× X / 8.26× Y** stiffness gain from 0.31 g Ti brace |
| **Microwaved Bowden — Chube V1 Body** | 75,310 Tet4 | 56.5 g bare Al body | **2,990 N/mm** XY | Integrated 6-bolt Ø18 mm PCD conduction boss |
