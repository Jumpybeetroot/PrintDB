---
id: references/thermal/hotend-lumped-thermal-model
schema_version: 1
record_type: reference
domain: thermal
title: Hotend Lumped Thermal Model, Melt Power & Thermistor Equations
summary: First-order lumped thermal capacitance ODE with filament extrusion load (used by Kalico MPC and printsim) plus Beta and Steinhart-Hart NTC thermistor equations.
tags:
  - thermal
  - hotend
  - mpc
  - pid
  - thermistor
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "C_{\\text{th}}"
    unit: J/K
    description: Effective hotend block thermal heat capacity (mass * specific heat)
  - symbol: "R_{\\text{th}}"
    unit: K/W
    description: Steady-state thermal resistance to ambient (inverse of ambient transfer coefficient h_amb)
  - symbol: "P_{\\text{heater}}"
    unit: W
    description: Instantaneous electrical heater power (duty_cycle * P_max)
  - symbol: "\\dot{V}_f"
    unit: m^3/s
    description: Volumetric filament extrusion flow rate (mm^3/s * 1e-9)
  - symbol: "\\rho_f, c_{p,f}"
    unit: kg/m^3, J/(kg*K)
    description: Filament density and specific heat capacity
  - symbol: "T, T_{\\text{amb}}, T_{\\text{in}}"
    unit: K
    description: Hotend temperature, ambient/chamber temperature, and entering filament temperature
  - symbol: "R(T)"
    unit: ohm
    description: NTC thermistor resistance at absolute temperature T (Kelvin)
constants:
  celsius_to_kelvin_offset: 273.15
related_ids:
  - components/hotends/e3d-revo-voron
  - components/sensors/atc-semitec-104nt-4
  - materials/generic-abs
  - materials/aluminum-6061-t6
  - references/fluid_cooling/fan-pq-operating-point
sources:
  - type: paper
    title: Fundamentals of Heat and Mass Transfer (Incropera & DeWitt) — Lumped Capacitance Method
    url: https://www.wiley.com/
    accessed: "2026-11-26"
  - type: github
    title: Kalico Model Predictive Control (MPC) Thermal Model Documentation
    url: https://docs.kalico.gg/MPC.html
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

A hotend heater block responds to heater power, ambient convective/radiative cooling (including part-cooling fan spillover), and cold filament entering the meltzone. This lumped-capacitance formulation directly underpins **Kalico's MPC** (Model Predictive Control) heater controller and `printsim` thermal simulations.

## Governing Equations

### 1. Lumped Thermal Energy Balance (Kalico MPC Form)
$$
C_{\text{th}}\frac{dT}{dt} = P_{\text{heater}}(t) - h_{\text{amb}}(u_{\text{fan}})\,(T - T_{\text{amb}}) - \dot{m}_f\,c_{p,f}\,(T - T_{\text{in}})
$$

where mass flow rate is $\dot{m}_f = \rho_f\,\dot{V}_f$, and $h_{\text{amb}} = 1 / R_{\text{th}}$ increases linearly (to first order) with part-cooling fan duty $u_{\text{fan}} \in [0, 1]$:
$$
h_{\text{amb}}(u_{\text{fan}}) = h_0 + \Delta h_{\text{fan}}\,u_{\text{fan}}
$$

### 2. Filament Melt Power Requirement
Ignoring latent heat of fusion (amorphous polymers like ABS/PETG have negligible crystallinity; semi-crystalline polymers like PLA/PA/PP add $\dot{m}_f \Delta H_m$):
$$
P_{\text{melt}} = \rho_f\,\dot{V}_f\,\bigl(c_{p,f}(T_{\text{print}} - T_{\text{in}}) + \Delta H_m\bigr)
$$

### 3. Lumped-Capacitance Validity (Biot Number)
$$
\text{Bi} = \frac{h_{\text{conv}} L_c}{k_{\text{block}}} < 0.1
$$
For aluminum or copper heater blocks ($k \ge 167\ \text{W/(m}\cdot\text{K)}$), $\text{Bi} \ll 0.01$, validating the single-node block model (while the polymer filament inside the meltzone itself has high $\text{Bi}$ and requires a finite meltzone residence time for high volumetric flow).

### 4. NTC Thermistor Equations (Beta & Steinhart–Hart)
**Beta approximation** (2-parameter, around $T_0 = 298.15\ \text{K}$):
$$
\frac{1}{T} = \frac{1}{T_0} + \frac{1}{\beta}\ln\!\left(\frac{R(T)}{R_{25}}\right)
$$

**Steinhart–Hart equation** (3-point calibration used by Klipper/Kalico from `__rt.csv`):
$$
\frac{1}{T} = c_1 + c_2 \ln R + c_3 (\ln R)^3
$$

## Assumptions & Valid Domain

- Single-node lumped model captures heater-block bulk temperature dynamics accurately; sensor thermal lag ($\tau_{\text{sensor}} \approx 0.5\text{–}2\ \text{s}$) can be added as a first-order lag filter in `printsim` for PID/MPC tuning validation.
- Ceramic PTC heaters (such as the E3D Revo HeaterCore) exhibit higher cold-start power that tapers near operating temperature compared to constant-resistance nichrome cartridges.

## Simulation Notes (`printsim` / `kalico`)

- Pull `density_g_per_cm3` and `specific_heat_j_per_kgk` from `data/materials/<filament>.yaml` via `.to_si()` to compute exact $P_{\text{melt}}$ feedforward in Kalico MPC (`filament_density`, `filament_heat_capacity`).
- Fit Steinhart–Hart $(c_1, c_2, c_3)$ directly from `components/sensors/atc-semitec-104nt-4`'s `rt` curve CSV.

## Worked Example

Printing `materials/generic-abs` ($\rho_f = 1040\ \text{kg/m}^3$, $c_{p,f} = 1400\ \text{J/(kg}\cdot\text{K)}$) at $\dot{V}_f = 20\ \text{mm}^3/\text{s} = 2.0 \times 10^{-8}\ \text{m}^3/\text{s}$ from $T_{\text{in}} = 45^\circ\text{C}$ to $T_{\text{print}} = 245^\circ\text{C}$ ($\Delta T = 200\ \text{K}$):
- $\dot{m}_f = 1040 \times 2.0 \times 10^{-8} = 2.08 \times 10^{-5}\ \text{kg/s}$ ($0.0208\ \text{g/s}$).
- $P_{\text{melt}} = 2.08 \times 10^{-5} \times 1400 \times 200 \approx 5.82\ \text{W}$ of steady heater power consumed purely by heating the plastic, leaving $\sim 34\ \text{W}$ margin on a 40 W `components/hotends/e3d-revo-voron` minus ambient losses.
