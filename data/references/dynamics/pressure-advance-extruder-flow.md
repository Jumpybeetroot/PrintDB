---
id: references/dynamics/pressure-advance-extruder-flow
schema_version: 1
record_type: reference
domain: dynamics
title: Pressure Advance, Meltzone Compliance & Nozzle Flow Dynamics
summary: Linear pressure advance kinematics, Hagen-Poiseuille and power-law shear-thinning nozzle pressure drop, and extruder push-force limits.
tags:
  - pressure-advance
  - extruder
  - rheology
  - flow
  - nozzle
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "k_{\\text{PA}}"
    unit: s
    description: Linear pressure advance constant (typically 0.02-0.06 s for direct drive, 0.3-0.8 s for Bowden)
  - symbol: "\\dot{e}"
    unit: m/s
    description: Instantaneous nominal filament feed velocity at the extruder gears
  - symbol: "\\dot{V}"
    unit: m^3/s
    description: Volumetric extrusion rate (A_fil * e_dot)
  - symbol: "\\Delta P"
    unit: Pa
    description: Meltzone gauge pressure driving polymer flow through the nozzle orifice
  - symbol: "R_n, L_n"
    unit: m
    description: Nozzle orifice radius (e.g., 0.2 mm for 0.4 mm nozzle) and capillary land length
  - symbol: "\\mu, K, n"
    unit: "Pa*s, Pa*s^n, dimensionless"
    description: Apparent viscosity, Ostwald-de Waele power-law consistency index, and shear-thinning flow index (n < 1 for polymer melts)
  - symbol: "F_{\\text{push}}"
    unit: N
    description: Axial filament pushing force supplied by the extruder drive gears
related_ids:
  - references/thermal/hotend-lumped-thermal-model
  - references/kinematics/motion-planning-junction-deviation
  - components/hotends/e3d-revo-voron
  - components/motors/ldo-36sth20-1004ahg
  - materials/generic-abs
sources:
  - type: github
    title: Klipper / Kalico Pressure Advance Kinematics Documentation
    url: https://docs.kalico.gg/Kinematics.html
    accessed: "2026-11-26"
  - type: paper
    title: Polymer Processing Principles and Modeling — Power-Law Capillary Flow (Tadmor & Gogos)
    url: https://www.wiley.com/
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Molten polymer in the hotend nozzle behaves like a viscous orifice fed by a compliant filament column (filament compression + Bowden/heatbreak play + melt compressibility). Without compensation, pressure lags behind velocity changes, causing under-extrusion on acceleration and corner blobs on deceleration. **Pressure Advance (PA)** adds a feedforward term proportional to extrusion velocity.

## Governing Equations

### 1. Linear Pressure Advance Law (Klipper / Kalico)
Commanded extruder position $e_{\text{cmd}}(t)$ adds a compliance pre-load proportional to instantaneous extrusion velocity $\dot{e}(t)$:
$$
e_{\text{cmd}}(t) = e(t) + k_{\text{PA}}\,\dot{e}(t)
$$

Differentiating gives the extruder velocity command during motion acceleration $\ddot{e}$:
$$
\dot{e}_{\text{cmd}}(t) = \dot{e}(t) + k_{\text{PA}}\,\ddot{e}(t)
$$

To prevent infinite impulse spikes at velocity corners, Klipper/Kalico smooths $\dot{e}(t)$ over `pressure_advance_smooth_time` ($t_s$, typically $0.02\text{–}0.04\ \text{s}$) using a symmetric weighting kernel.

### 2. Newtonian Capillary Approximation (Hagen–Poiseuille)
For constant apparent viscosity $\mu$ through a cylindrical nozzle orifice of radius $R_n$ and land length $L_n$:
$$
\Delta P = \frac{8\,\mu\,L_n\,\dot{V}}{\pi\,R_n^4}
$$
Notice the extreme **$1/R_n^4$** sensitivity: switching from a $0.4\ \text{mm}$ to a $0.6\ \text{mm}$ nozzle cuts orifice pressure drop by $(0.4/0.6)^4 \approx 5\times$ at the same volumetric flow $\dot{V}$.

### 3. Power-Law Shear-Thinning Polymer Melt (Ostwald–de Waele)
Polymer melts (PLA, ABS, PETG) shear-thin ($\tau = K \dot{\gamma}^n$ with $n \approx 0.25\text{–}0.45$):
$$
\Delta P = \frac{2 K L_n}{R_n}\left(\frac{(3n + 1)\,\dot{V}}{\pi n R_n^3}\right)^n
$$

### 4. Extruder Push Force & Required Motor Torque
For $1.75\ \text{mm}$ filament ($A_{\text{fil}} = \pi (0.875\ \text{mm})^2 = 2.405 \times 10^{-6}\ \text{m}^2$):
$$
F_{\text{push}} = \Delta P \cdot A_{\text{fil}} + F_{\text{friction}}, \qquad \tau_{\text{motor}} = \frac{F_{\text{push}}\,r_{\text{gear}}}{G\,\eta}
$$
where $G$ is the extruder gear ratio (e.g., $5:1$ on Clockwork 2 or $7.5:1$ on Orbiter), $r_{\text{gear}}$ is drive-gear pitch radius, and $\eta$ is gearbox efficiency.

## Assumptions & Valid Domain

- Linear PA assumes $\Delta P \propto \dot{V}$ (effective constant $k_{\text{PA}}$ over the operating flow band). At very high volumetric flows where shear-thinning ($n < 1$) dominates, optimal $k_{\text{PA}}$ drops slightly with flow rate (motivating Kalico's nonlinear PA modes).
- Actual maximum volumetric flow is bounded by whichever hits first: **thermal melt limit** (`references/thermal/hotend-lumped-thermal-model`) or **extruder push-force / slip limit**.

## Simulation Notes (`printsim` / `kalico`)

- **Peak extruder demand happens during PA corner spikes**, not steady cruise: at $a = 10000\ \text{mm/s}^2$, $k_{\text{PA}} = 0.04\ \text{s}$, even moderate print speeds briefly demand rapid extruder reversal/acceleration governed by `components/motors/ldo-36sth20-1004ahg` rotor inertia and gear ratio.

## Worked Example

Printing $1.75\ \text{mm}$ filament at $\dot{V} = 20\ \text{mm}^3/\text{s}$ ($\dot{e} = 8.32\ \text{mm/s}$) through a $0.4\ \text{mm}$ nozzle ($R_n = 0.2\ \text{mm}$, $L_n = 0.6\ \text{mm}$) with effective melt viscosity $\mu = 80\ \text{Pa}\cdot\text{s}$:
- $\Delta P \approx \frac{8 \times 80 \times 6\times 10^{-4} \times 2\times 10^{-8}}{\pi \times (2\times 10^{-4})^4} \approx 1.53 \times 10^6\ \text{Pa}$ ($1.53\ \text{MPa}$).
- Axial filament force: $F_{\text{push}} \approx 1.53\times 10^6 \times 2.405\times 10^{-6} \approx 3.7\ \text{N}$ (plus cold-end/heatbreak friction, typically $5\text{–}15\ \text{N}$ total in normal printing, climbing toward $40\text{–}70\ \text{N}$ when pushing cold or near max flow).
