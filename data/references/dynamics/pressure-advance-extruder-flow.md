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
    description: Linear pressure advance constant (typically 0.02-0.06 s for direct drive, 0.3-0.8 s for Bowden; these two bands are unsourced community rules of thumb, the Klipper docs give 0.050-1.000 s as typical with the high end only for Bowden)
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
  - references/dynamics/nonlinear-pressure-advance-kalico
  - references/kinematics/motion-planning-junction-deviation
  - components/hotends/e3d-revo-voron
  - components/motors/ldo-36sth20-1004ahg
  - materials/generic-abs
sources:
  - type: github
    title: Klipper / Kalico Pressure Advance Kinematics Documentation
    url: https://docs.kalico.gg/Kinematics.html
    accessed: "2026-11-26"
    notes: Rendered docs page; not re-opened in the 2026-11-26 audit. The same text was read from the raw Markdown sources listed below.
  - type: paper
    title: Polymer Processing Principles and Modeling — Power-Law Capillary Flow (Tadmor & Gogos)
    url: https://www.wiley.com/
    accessed: "2026-11-26"
    notes: Textbook pointer only (publisher homepage); not opened in the 2026-11-26 audit. The capillary equations were checked against the open sources listed below.
  - type: github
    title: Klipper klippy/chelper/kin_extruder.c — pressure advance position formula and smoothing integral
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/chelper/kin_extruder.c
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Header comment: pa_position(t) = nominal_position(t) + pressure_advance * nominal_velocity(t), then a weighted average with weight (smooth_time/2 - abs(t-x)) over t +/- smooth_time/2 divided by (smooth_time/2)^2; pa_move_integrate adds pressure_advance * 2 * half_accel to the start velocity. Supports section 1. The Kalico main-branch file https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/chelper/kin_extruder.c was fetched the same day and is byte-identical."
  - type: github
    title: Klipper docs/Kinematics.md (Pressure advance) and docs/Pressure_Advance.md
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Kinematics.md
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Kinematics.md: pa_position = nominal_position + pressure_advance_coefficient * nominal_velocity, motivated by Hooke's law plus Poiseuille's law, and the smoothed-PA integral. Pressure_Advance.md (https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Pressure_Advance.md): typical values 0.050 to 1.000, high end usually only with Bowden; values over about 0.200 can make the extruder skip at high acceleration."
  - type: github
    title: Klipper docs/Config_Reference.md — [extruder] pressure_advance and pressure_advance_smooth_time
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
    notes: Added 2026-11-26. pressure_advance is in mm per mm/s (i.e. seconds), default 0; pressure_advance_smooth_time default 0.040 s, may not exceed 0.200 s.
  - type: github
    title: Kalico bleeding-edge-v2 docs/Nonlinear_Pressure_Advance.md and docs/Bleeding_Edge.md
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/docs/Nonlinear_Pressure_Advance.md
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Nonlinear PA (tanh and recipr models with linear_advance, nonlinear_offset, linearization_velocity) exists only on the bleeding-edge-v2 branch; the doc motivates it by filament buckling, non-elastic compliance and melting behaviour, not by shear thinning. Bleeding_Edge.md suggests reducing pressure_advance_smooth_time from 0.04 to about 0.02 or 0.01 on that branch for direct drive.
  - type: paper
    title: OpenStax University Physics Volume 1, section 14.7 Viscosity and Turbulence (Poiseuille's law)
    url: https://openstax.org/books/university-physics-volume-1/pages/14-7-viscosity-and-turbulence
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Q = (p2 - p1) pi r^4 / (8 eta l); supports section 2.
  - type: paper
    title: Colon Quintana (2021), Understanding Melting in Fused Filament Fabrication Process, PhD preliminary report, University of Wisconsin-Madison
    url: https://additive-mfg.me.wisc.edu/wp-content/uploads/sites/950/2022/04/main.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Eq. 3.22-3.23: power-law tube flow Q = (pi R^3 / (s + 3)) (R dP / (2 m L))^s with s = 1/n, which rearranges to the section 3 expression; Eq. 3.25 (Bellini model): feed force F = dP x filament cross-section; Table 5.1: power-law fits n = 0.2847 (ABS) and n = 0.4287 (PLA) from complex-viscosity master curves at a 200 C reference."
  - type: paper
    title: Power-law fluid (Wikipedia) — velocity profile in a circular pipe
    url: https://en.wikipedia.org/wiki/Power-law_fluid
    accessed: "2026-11-26"
    notes: Added 2026-11-26. tau = K (du/dy)^n and u(r) = n/(n+1) (dp/dz / 2K)^(1/n) (R^((n+1)/n) - r^((n+1)/n)); integrating this profile numerically reproduces the section 3 pressure drop.
  - type: paper
    title: Go & Hart (2017), Fast Desktop-Scale Extrusion Additive Manufacturing (arXiv 1709.05918)
    url: https://arxiv.org/pdf/1709.05918
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Quotes 59 N as the maximum force measured for a conventional pinch-wheel extruder and an estimated 30 N extrusion force for a commercial desktop machine (Stratasys Mojo) at its 21 cm3/h infill rate (both attributed to their ref. 9).
  - type: github
    title: Voron 2.4 Octopus Klipper configuration — extruder gear_ratio and rotation_distance
    url: https://raw.githubusercontent.com/VoronDesign/Voron-2/Voron2.4/firmware/klipper_configurations/Octopus/Voron2_Octopus_Config.cfg
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. gear_ratio 50:10 for Stealthburner/Clockwork 2 (50:17 for Clockwork 1), rotation_distance 22.6789511."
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

To prevent infinite impulse spikes at velocity corners, Klipper/Kalico smooths the PA-adjusted position $e_{\text{cmd}}(t)$ (and therefore both $e$ and $\dot{e}$) over `pressure_advance_smooth_time` ($t_s$; default $0.040\ \text{s}$, maximum $0.200\ \text{s}$) using a symmetric triangular weighting kernel:
$$
e_{\text{smooth}}(t) = \frac{1}{(t_s/2)^2}\int_{t - t_s/2}^{t + t_s/2} e_{\text{cmd}}(x)\,\left(\frac{t_s}{2} - |t - x|\right)dx
$$
This is the mainline Klipper and Kalico `main` implementation. Kalico's `bleeding-edge-v2` branch does it differently: it smooths only the filament velocity, with a polynomial window, and leaves the position term unsmoothed; see `references/dynamics/nonlinear-pressure-advance-kalico`.

### 2. Newtonian Capillary Approximation (Hagen–Poiseuille)
For constant apparent viscosity $\mu$ through a cylindrical nozzle orifice of radius $R_n$ and land length $L_n$:
$$
\Delta P = \frac{8\,\mu\,L_n\,\dot{V}}{\pi\,R_n^4}
$$
Notice the extreme **$1/R_n^4$** sensitivity: switching from a $0.4\ \text{mm}$ to a $0.6\ \text{mm}$ nozzle cuts orifice pressure drop by $(0.4/0.6)^4 \approx 5\times$ at the same volumetric flow $\dot{V}$.

### 3. Power-Law Shear-Thinning Polymer Melt (Ostwald–de Waele)
Polymer melts (PLA, ABS, PETG) shear-thin ($\tau = K \dot{\gamma}^n$ with $n \approx 0.25\text{–}0.45$; the one open data set checked gives $n = 0.28$ for ABS and $0.43$ for PLA, no PETG value was sourced):
$$
\Delta P = \frac{2 K L_n}{R_n}\left(\frac{(3n + 1)\,\dot{V}}{\pi n R_n^3}\right)^n
$$

### 4. Extruder Push Force & Required Motor Torque
For $1.75\ \text{mm}$ filament ($A_{\text{fil}} = \pi (0.875\ \text{mm})^2 = 2.405 \times 10^{-6}\ \text{m}^2$):
$$
F_{\text{push}} = \Delta P \cdot A_{\text{fil}} + F_{\text{friction}}, \qquad \tau_{\text{motor}} = \frac{F_{\text{push}}\,r_{\text{gear}}}{G\,\eta}
$$
where $G$ is the extruder gear ratio (e.g., $5:1$ on Clockwork 2 or $7.5:1$ on Orbiter), $r_{\text{gear}}$ is drive-gear pitch radius, and $\eta$ is gearbox efficiency. The Clockwork 2 ratio is the `gear_ratio: 50:10` of the Voron configuration; the Orbiter ratio was not checked against a source. Treating the filament as a piston ($\Delta P \cdot A_{\text{fil}}$) is the Bellini-model assumption; the torque expression is a static gear-train balance.

## Assumptions & Valid Domain

- Linear PA assumes $\Delta P \propto \dot{V}$ (effective constant $k_{\text{PA}}$ over the operating flow band). At very high volumetric flows where shear-thinning ($n < 1$) dominates, optimal $k_{\text{PA}}$ drops slightly with flow rate (motivating Kalico's nonlinear PA modes). Those modes exist on Kalico's `bleeding-edge-v2` branch only, and its documentation attributes the non-linearity to filament buckling and melt-zone behaviour rather than to shear thinning, so the shear-thinning explanation here is an inference.
- Actual maximum volumetric flow is bounded by whichever hits first: **thermal melt limit** (`references/thermal/hotend-lumped-thermal-model`) or **extruder push-force / slip limit**.

## Simulation Notes (`printsim` / `kalico`)

- **Peak extruder demand happens during PA corner spikes**, not steady cruise: at $a = 10000\ \text{mm/s}^2$, $k_{\text{PA}} = 0.04\ \text{s}$, even moderate print speeds briefly demand rapid extruder reversal/acceleration governed by `components/motors/ldo-36sth20-1004ahg` rotor inertia and gear ratio.

## Worked Example

Printing $1.75\ \text{mm}$ filament at $\dot{V} = 20\ \text{mm}^3/\text{s}$ ($\dot{e} = 8.32\ \text{mm/s}$) through a $0.4\ \text{mm}$ nozzle ($R_n = 0.2\ \text{mm}$, $L_n = 0.6\ \text{mm}$) with effective melt viscosity $\mu = 80\ \text{Pa}\cdot\text{s}$ (an assumed illustrative value, not taken from a source):
- $\Delta P \approx \frac{8 \times 80 \times 6\times 10^{-4} \times 2\times 10^{-8}}{\pi \times (2\times 10^{-4})^4} \approx 1.53 \times 10^6\ \text{Pa}$ ($1.53\ \text{MPa}$).
- Axial filament force: $F_{\text{push}} \approx 1.53\times 10^6 \times 2.405\times 10^{-6} \approx 3.7\ \text{N}$ (plus cold-end/heatbreak friction, typically $5\text{–}15\ \text{N}$ total in normal printing, climbing toward $40\text{–}70\ \text{N}$ when pushing cold or near max flow). These force bands are rules of thumb without a cited measurement; Go & Hart (2017) quote an estimated $30\ \text{N}$ for a commercial desktop machine at its $21\ \text{cm}^3/\text{h}$ infill rate and $59\ \text{N}$ as the measured maximum of a conventional pinch-wheel extruder.
