---
id: references/thermal/polymer-extrusion-rheology-graetz
schema_version: 1
record_type: reference
domain: thermal
title: Hotend Graetz Melt-Zone Conduction & Rabinowitsch Shear-Thinning Nozzle Pressure Drop
summary: Coupled 1D axial FVM heatbreak thermal model, Graetz thermal-penetration melt ceiling, Arrhenius temperature-shifted power-law viscosity, and Rabinowitsch capillary + convergent-cone pressure drop for FDM nozzles.
tags:
  - extrusion
  - rheology
  - graetz
  - rabinowitsch
  - volumetric-flow
  - hotend
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "Q_{\\max}"
    unit: m^3/s
    description: Maximum sustainable volumetric flow rate limited by thermal conduction or extruder push force
  - symbol: "\\Delta P"
    unit: Pa
    description: Total melt pressure drop across melt chamber, convergent cone, and nozzle orifice
  - symbol: "n"
    unit: dimensionless
    description: Ostwald-de Waele shear-thinning power-law index (0.36 PLA, 0.40 PETG, 0.32 ABS/ASA)
  - symbol: "K(T)"
    unit: Pa*s^n
    description: Temperature-shifted polymer melt consistency index via Arrhenius shift a_T(T)
constants:
  pla_power_law_n_ratio: 0.36
  petg_power_law_n_ratio: 0.40
  abs_power_law_n_ratio: 0.32
  pa12_cf_power_law_n_ratio: 0.34
  tpu_95a_power_law_n_ratio: 0.48
related_ids:
  - references/thermal/hotend-lumped-thermal-model
  - references/dynamics/pressure-advance-extruder-flow
  - materials/generic-pla
  - materials/generic-petg
  - materials/generic-abs
  - materials/generic-tpu-95a
  - components/hotends/lukes-lab-chube-conduction
  - components/hotends/tricorn-long
sources:
  - type: paper
    title: Osswald, Puentes & Kattinger (2018), Fused Filament Fabrication Melting Model, Additive Manufacturing 22
    url: https://doi.org/10.1016/j.addma.2018.04.030
    accessed: "2026-11-26"
  - type: paper
    title: Mackay et al. (2017), The performance of the hot end in a plasticating 3D printer, J. Rheology 61(2)
    url: https://doi.org/10.1122/1.4973852
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Maximum hotend volumetric flow $Q_{\max}$ is bounded simultaneously by **heater power**, **radial polymer thermal diffusivity inside the melt zone (Graetz limit)**, and **extruder push-force vs. shear-thinning nozzle pressure drop**.

## Governing Equations

### 1. Graetz Thermal-Penetration Melt Flow Limit
For filament thermal diffusivity $\alpha_p = k_p / (\rho C_p)$ and heated melt-zone length $L_{\text{melt}}$, core-centerline heating requires Graetz number $\text{Gz} = Q / (\alpha_p L_{\text{melt}})$ below a geometry-dependent threshold (higher for CHT split-core nozzles):
$$
Q_{\text{thermal}} \propto \alpha_p \, L_{\text{melt}} \, f_{\text{geom}} \ln\!\left(\frac{T_{\text{block}} - T_{\text{in}}}{T_{\text{block}} - T_{\text{extrudable}}}\right)
$$

### 2. Arrhenius Power-Law Viscosity & Rabinowitsch Pressure Drop
With shear-thinning index $n$ and Arrhenius shift $a_T(T) = \exp\!\left[\frac{E_a}{R}\left(\frac{1}{T} - \frac{1}{T_{\text{ref}}}\right)\right]$, the Rabinowitsch-corrected apparent wall shear rate in a capillary of radius $R_n$ and length $L_n$ is:
$$
\dot{\gamma}_w = \frac{3n + 1}{4n} \cdot \frac{4 Q}{\pi R_n^3}, \qquad \Delta P_{\text{cap}} = \frac{2 L_n}{R_n} K(T)\, \dot{\gamma}_w^n
$$
Summing $\Delta P_{\text{cap}}$ with the convergent nozzle-cone entry drop gives total filament back-pressure force $F_{\text{ext}} = \Delta P_{\text{total}} \cdot \frac{\pi}{4} d_{\text{fil}}^2$, capped by the extruder's maximum push force.
