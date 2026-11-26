---
id: references/materials_mechanics/heated-bed-plate-thermal-warp
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Heated Bed Plate Thermal Bow, Post-Buckling Taco Warp & Kinematic Mount Mechanics
summary: Timoshenko thermal-gradient plate bow, Euler critical-strain post-buckling taco warp for rigid vs. kinematic 3-point bed mounts, and cast tooling plate (MIC-6 / ATP-5) flatness mechanics.
tags:
  - heated-bed
  - thermal-warp
  - kinematic-mount
  - mic6
  - atp5
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\delta_{\\text{bow}}"
    unit: m
    description: Center-to-edge spherical thermal bow due to through-thickness temperature gradient
  - symbol: "\\Delta T_z"
    unit: K
    description: Through-thickness temperature difference between bottom silicone heater and top print surface
  - symbol: "k_{\\text{therm}}"
    unit: N/m
    description: In-plane radial thermal expansion restraint stiffness of bed mount standoffs
constants:
  mic6_cte_per_k: 2.43e-05
  atp5_cte_per_k: 2.38e-05
related_ids:
  - materials/alcoa-mic6-cast-aluminum
  - materials/vista-atp5-cast-aluminum
  - components/bed_mounts/generic-kinematic-3pt-maxwell
  - components/bed_mounts/whopping-pochard-leaf-kinematic
  - components/bed_mounts/voron-trident-3pt-bakelite-ge5c
  - components/bed_mounts/generic-rigid-4pt-standoffs
  - components/z_drives/generic-tr8x4-pom
  - components/z_drives/hiwin-sfu1204-bk10
sources:
  - type: paper
    title: Timoshenko & Woinowsky-Krieger (1959), Theory of Plates and Shells (2nd ed., McGraw-Hill)
    url: https://scholar.google.com/scholar?q=Timoshenko+Theory+of+Plates+and+Shells
    accessed: "2026-11-26"
  - type: paper
    title: Slocum (1992), Precision Machine Design — Exact-Constraint Kinematic Couplings
    url: https://scholar.google.com/scholar?q=Slocum+Precision+Machine+Design
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Cast aluminum tooling plates (`MIC-6`, `ATP-5`) heated to $100\text{–}115\ ^\circ\text{C}$ expand radially by $\Delta L = \alpha L \Delta T \approx 0.65\text{–}0.85\ \text{mm}$ across a 300–350 mm span. Restricting that expansion with rigid 4-point standoffs induces large compressive membrane stresses and **thermal taco buckling**.

## Governing Equations

### 1. Free Through-Thickness Thermal Bow (Timoshenko)
For plate thickness $h$, half-diagonal $R$, CTE $\alpha$, and vertical temperature difference $\Delta T_z$:
$$
\kappa_{\text{bow}} = \frac{\alpha\,\Delta T_z}{h}, \qquad \delta_{\text{bow}} \approx \frac{\kappa_{\text{bow}} R^2}{2}
$$

### 2. In-Plane Restraint & Post-Buckling Taco
When radial mount stiffness $k_{\text{therm}} > 0$ opposes free thermal expansion relative to the cooler bed carrier extrusion, membrane compression approaches the Euler plate buckling load $N_{\text{cr}} \propto D / L^2$ where $D = E h^3 / [12(1-\nu^2)]$. Exact-constraint 3-point kinematic mounts (`Maxwell`, `Whopping Pochard`, `Magnetic Kelvin`, `Belleville`, `Dual-Leaf Ti`) set $k_{\text{therm}} = 0$ while maintaining high vertical stiffness ($24{,}000\text{–}52{,}000\ \text{N/mm}$).
