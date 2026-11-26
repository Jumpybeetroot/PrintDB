---
id: references/materials_mechanics/mahieux-reifsnider-polymer-temp
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Mahieux-Reifsnider Temperature-Dependent Polymer Modulus & Heated-Chamber Creep
summary: Smooth Weibull glass-transition stiffness retention E(T) and G(T) for printed polymers and carbon-fiber epoxy matrices, plus sustained-load AWD belt tension creep limits.
tags:
  - polymer
  - temperature
  - creep
  - hdt
  - chamber
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "E(T)"
    unit: Pa
    description: Effective elastic modulus at chamber temperature T (in Kelvin)
  - symbol: "T_g"
    unit: K
    description: Polymer or epoxy matrix glass-transition temperature
  - symbol: "m"
    unit: dimensionless
    description: Weibull transition steepness exponent (Mahieux-Reifsnider parameter)
constants:
  abs_creep_limit_n: 35.0
  pa12_cf_creep_limit_n: 65.0
  pet_cf_creep_limit_n: 85.0
  ppa_cf_creep_limit_n: 120.0
  pps_cf_creep_limit_n: 140.0
related_ids:
  - materials/generic-abs
  - materials/generic-pa12-cf15
  - materials/generic-pet-cf15-annealed
  - materials/generic-ppa-cf-annealed
  - materials/generic-pps-cf-annealed
  - materials/carbon-fiber-torsional-45-high-tg
sources:
  - type: paper
    title: Mahieux & Reifsnider (2001), Property modeling across transition temperatures in polymers, Polymer 42(7)
    url: https://doi.org/10.1016/S0032-3861(00)00614-5
    accessed: "2026-11-26"
  - type: datasheet
    title: Bambu Lab / Siraya Tech / Polymaker / MyTechFun Structural Filament TDS Compendium
    url: https://bambulab.com/
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Enclosed 3D printers operating at $55\text{–}90\ ^\circ\text{C}$ chamber temperatures soften both **3D-printed structural mounts** (XY-joints, motor mounts, toolhead carriages) and **standard-epoxy carbon-fiber tubes** ($T_g \approx 75\text{–}80\ ^\circ\text{C}$).

## Governing Equation

### Mahieux–Reifsnider Modulus Retention
Across the glass transition $T_g$ (absolute Kelvin), the glassy modulus $E_g$ decays smoothly toward the rubbery plateau $E_r$:
$$
E(T) = E_r + (E_g - E_r)\exp\!\left[-\left(\frac{T}{T_g}\right)^m\right]
$$
Matrix-dominated shear modulus $G(T)$ in carbon-fiber laminates drops more sharply than fiber-dominated axial modulus $E_1(T)$ as the epoxy approaches $T_g$.

## Empirical Structural Polymer Creep & HDT Benchmarks
| Polymer | Modulus (GPa) | HDT (°C) | Sustained Belt Creep Limit (N) | Heated-Chamber AWD Notes |
| :--- | :---: | :---: | :---: | :--- |
| **ABS / ASA** | 2.1–2.2 | 88–95 | 35–45 | Suitable for 2WD 6 mm belts; creeps under high AWD tension |
| **PA12-CF15 (Conditioned)** | 6.2 | 135–160 | 65 | Moisture absorption lowers modulus ~30–40%; creeps under ~20 lbf AWD |
| **PET-CF15 (Annealed)** | 5.2–6.2 | 110–185 | 75–85 | Very low moisture uptake and strong sustained-load creep resistance |
| **PPA-CF (Annealed)** | 10.8 | 196–220 | 105–120 | High-stiffness AWD motor & idler mount standard |
| **PPS-CF (Annealed)** | 9.2 | 250–252 | 115–140 | Best 70–100 °C chamber creep resistance |
