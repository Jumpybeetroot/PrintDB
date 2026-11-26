---
id: references/materials_mechanics/thermal-expansion-mixed-material-frame
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Thermal Expansion & Dimensional Drift of a Mixed-Material Printer (Frame Growth, Belt Tension, Z Offset)
summary: Linear expansion of aluminium frames, steel rails, carbon-fibre tubes and printed parts with chamber temperature, constraint force between mismatched bolted members, belt tension change, the structural-loop sum for nozzle-to-bed gap drift, and the Klipper z_thermal_adjust compensation law.
tags:
  - thermal-expansion
  - cte
  - chamber
  - frame
  - belt-tension
  - z-offset
  - first-layer
  - printsim
  - kalico
verification: calculated
used_by:
  - printsim
  - kalico
variables:
  - symbol: "\\alpha_i"
    unit: 1/K
    description: Linear coefficient of thermal expansion of member i (material field cte_um_per_mk x 1e-6)
  - symbol: "L_i"
    unit: m
    description: Length of member i along the direction of interest
  - symbol: "\\Delta T_i"
    unit: K
    description: Temperature rise of member i above the temperature at which the machine was assembled, tensioned or homed
  - symbol: "E_i A_i"
    unit: N
    description: Axial rigidity of member i (belt tensile_stiffness_n_per_strain for belts)
  - symbol: "\\Delta T_{\\text{belt}}"
    unit: N
    description: Change in belt span tension caused by temperature
  - symbol: "\\Delta g"
    unit: m
    description: Change in nozzle-to-bed gap (positive = gap opens)
  - symbol: "s_i"
    unit: dimensionless
    description: Loop sign of member i, +1 if its growth opens the gap and -1 if it closes it
  - symbol: "c_T"
    unit: mm/K
    description: Klipper z_thermal_adjust temp_coeff
constants:
  stratasys_asa_mean_cte_um_per_mk: 69.38
  klipper_z_thermal_adjust_default_temp_coeff_mm_per_k: 0.0
  klipper_z_thermal_adjust_default_smooth_time_s: 2.0
related_ids:
  - references/materials_mechanics/gantry-beam-deflection
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - references/dynamics/belt-stiffness-resonance
  - materials/aluminum-6063-t5
  - materials/hardened-tool-steel
  - materials/carbon-fiber-pultruded-3k
  - materials/generic-abs
  - materials/generic-asa
  - components/profiles/misumi-hfs5-2020
  - components/profiles/profile-mgn12-rail
  - components/belts/gates-2gt-6mm-ll
  - references/kinematics/bed-mesh-skew-twist-compensation
  - references/materials_mechanics/timing-belt-drive-statics
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - references/thermal/enclosure-chamber-heat-balance
sources:
  - type: paper
    title: Brown, Morrow, Durbin & Baca (2008), Guideline for Bolted Joint Design and Analysis Version 1.0, Sandia Report SAND2008-0371 (section 7, Thermal Loads)
    url: https://www.osti.gov/servlets/purl/929124
    accessed: "2026-11-26"
    notes: Eq. 29-30 unconstrained thermal growth dL = alpha L dT and split into unconstrained plus constrained extension for members joined in parallel.
  - type: paper
    title: Chambers (1995), Preloaded Joint Analysis Methodology for Space Flight Systems, NASA Technical Memorandum 106943
    url: https://ntrs.nasa.gov/api/citations/19960012183/downloads/19960012183.pdf
    accessed: "2026-11-26"
    notes: "Eq. 6-10: force generated between two parallel elastic members of different expansion coefficient, P_th = [k_b k_j/(k_b + k_j)] L dT (alpha_j - alpha_b); the same two-spring result is used here for rail-on-extrusion and belt-on-frame."
  - type: github
    title: Klipper firmware, klippy/extras/z_thermal_adjust.py
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/z_thermal_adjust.py
    accessed: "2026-11-26"
    notes: "calc_adjust: delta_t = smoothed_temp - ref_temperature; adjust = -1 * temp_coeff * delta_t, clamped by max_z_adjustment, applied only when it changes by more than one Z step and while Z is below z_adjust_off_above; reference temperature captured when Z is homed; smooth_time default 2 s, temp_coeff default 0."
  - type: datasheet
    title: Stratasys FDM ASA Material Data Sheet (Table 4, physical properties)
    url: https://pocc.techpark.uconn.edu/wp-content/uploads/sites/2880/2020/10/MDS_FDM_ASA_0920a.pdf
    accessed: "2026-11-26"
    notes: Mean CTE of printed ASA 69.38 um/(m C) by ASTM E831 over -50 to 90 C.
updated: "2026-11-26"
---

## Overview

A printer that is squared, tensioned and probed at room temperature and then run with a 50–70 °C chamber changes size by tenths of a millimetre, and its aluminium, steel, carbon-fibre and polymer members do not change by the same amount. The consequences are (a) bowing of bolted dissimilar members, covered in `references/materials_mechanics/gantry-beam-deflection` (bimetallic rail-on-beam) and `references/materials_mechanics/heated-bed-plate-thermal-warp` (bed), and not repeated here; (b) axial constraint forces and slip at bolted interfaces; (c) belt tension that depends on temperature; and (d) drift of the nozzle-to-bed gap during warm-up. This reference gives the bookkeeping for (b)–(d). Expansion coefficients are taken from the PrintDB material records (`cte_um_per_mk`): 6063 aluminium 23.4, hardened steel 11.5, pultruded carbon fibre 0.5 (axial), ABS 90, ASA 88 (Stratasys measured 69.4 for printed ASA), all in µm/(m·K).

## Governing Equations

### 1. Free Growth
$$
\Delta L_i = \alpha_i\,L_i\,\Delta T_i
$$

### 2. Mismatch and Constraint Force Between Two Joined Members
Two parallel members of equal length joined at their ends without slip must share one length. The free mismatch $(\alpha_1 - \alpha_2)L\,\Delta T$ is absorbed elastically by an axial force (derived; same form as the bolt/flange thermal load in NASA TM-106943):
$$
F_{\text{th}} = \frac{(\alpha_1 - \alpha_2)\,\Delta T}{\dfrac{1}{E_1A_1} + \dfrac{1}{E_2A_2}}
$$
(tension in the low-expansion member on heating). When the members are offset from each other this force also produces the bow given in the gantry-beam reference. If the summed friction capacity of the fasteners between the mid-point and an end is below $F_{\text{th}}$, the interface slips instead, and may not slip back on cooling.

### 3. Belt Tension Change
A belt of axial rigidity $EA$ and expansion coefficient $\alpha_b$ runs on a path whose length is set by the structure. With $\bar\alpha_f = \sum_j \alpha_j L_j / \sum_j L_j$ the length-weighted expansion coefficient of the members that define the belt path (frame extrusions for Y runs, the X beam for X runs), and the structure much stiffer than the belt:
$$
\Delta T_{\text{belt}} = EA\,(\bar\alpha_f - \alpha_b)\,\Delta T
$$
independent of belt length. The pluck frequency used for tensioning then shifts as $f \propto \sqrt{T}$.

### 4. Nozzle-to-Bed Gap: Structural Loop Sum
Trace the closed path from the nozzle tip through hotend, toolhead, gantry, frame, Z drive and bed back to the bed surface. Each member contributes
$$
\Delta g = \sum_i s_i\,\alpha_i\,L_i\,\Delta T_i
$$
A loop made of one material at one uniform temperature only scales ($\Delta g = \alpha\,g\,\Delta T \approx 0$). Drift comes from the differences: members of different $\alpha$ on the two sides of the loop, and members that warm at different rates (bed and hotend in minutes, frame extrusions in tens of minutes to hours).

### 5. Firmware Compensation (Klipper `z_thermal_adjust`)
Klipper applies a Z correction proportional to the change of one frame temperature sensor since homing:
$$
z_{\text{adj}} = -\,c_T\,(T_{\text{smooth}} - T_{\text{ref}})
$$
with $T_{\text{ref}}$ latched when Z is homed, $T_{\text{smooth}}$ a first-order smoothed reading (`smooth_time`, default 2 s), the result clamped to `max_z_adjustment` and frozen above `z_adjust_off_above`. A positive `temp_coeff` lowers commanded Z as the frame warms. Matching the model, $c_T = \partial g/\partial T_{\text{frame}} = \sum_i s_i\alpha_iL_i$ over the members that follow the sensor temperature.

## Assumptions & Valid Domain

- Linear expansion with constant $\alpha$; polymers are noticeably nonlinear approaching $T_g$, and printed parts are anisotropic (bead direction vs. Z).
- Section 2 assumes no slip and neglects fastener shear compliance; real rail joints lie between "fully locked" and "free", see `references/materials_mechanics/newmark-composite-beam-rail` for the interface stiffness.
- Section 3 needs the belt's own $\alpha_b$, which is not published in the opened belt manual; $\alpha_b = 0$ gives an upper bound on the tension rise for an aluminium structure. Temperature-driven change of the belt's modulus and creep of printed tensioner mounts act on top of this.
- Section 5 is a single-sensor, single-coefficient model: it cannot represent members that lag the sensor, so it compensates the frame term only.
- This file is a derivation from first principles plus material data already in PrintDB; it contains no new measured drift data, hence `verification: calculated`.

## Simulation Notes (`printsim` / `kalico`)

- Give every structural member a temperature state (at minimum: chamber air, frame, bed, toolhead) and evaluate sections 1–4 each step of a warm-up simulation; report $\Delta g(t)$ against first-layer height.
- Use section 3 to convert a cold-set belt tension to its hot value before computing belt stiffness and resonance.
- Suggested starting value for `temp_coeff` is $\alpha_{\text{frame}}H$ for the vertical frame members of height $H$ between the Z reference and the gantry, then trim against a measured warm-up drift.

## Worked Example

Chamber soak $\Delta T = 40\ \text{K}$ (e.g. 22 → 62 °C), uniform:
- Free growth of 350 mm members: aluminium $23.4\times10^{-6}\times0.35\times40 = 328\ \text{µm}$, steel rail $161\ \text{µm}$, carbon-fibre tube $7\ \text{µm}$; a 50 mm printed ABS part grows $180\ \text{µm}$ (139 µm with the measured ASA value).
- Rail on extrusion: mismatch $(23.4 - 11.5)\times10^{-6}\times0.35\times40 = 167\ \text{µm}$ over the length, or $11.9\ \text{µm}$ per 25 mm bolt pitch. Fully locked, an MGN12 rail ($A = 82.8\ \text{mm}^2$, $E = 205\ \text{GPa}$) on a 2020 extrusion ($A = 183\ \text{mm}^2$, $E = 68.9\ \text{GPa}$) carries $F_{\text{th}} = 4.76\times10^{-4}/(5.89\times10^{-8} + 7.93\times10^{-8}) = 3.4\ \text{kN}$ (42 MPa tension in the rail, 19 MPa compression in the extrusion), to be shared in friction by the screws on each half of the rail.
- Belt: `components/belts/gates-2gt-6mm-ll` ($EA = 16900\ \text{N}$) on an all-aluminium path, $\alpha_b = 0$ bound: $\Delta T_{\text{belt}} = 16900\times23.4\times10^{-6}\times40 = +15.8\ \text{N}$, a third of a 44.5 N installation tension, raising the pluck frequency by 16 %. On a path that is 60 % aluminium and 40 % carbon-fibre beam: $+9.6\ \text{N}$.
- Gap: with the bed carried on steel lead screws and the gantry on aluminium columns, 300 mm of mismatched height warming by 25 K opens the loop by $(23.4 - 11.5)\times10^{-6}\times0.3\times25 = 89\ \text{µm}$, nearly half a 0.2 mm first layer.
- `z_thermal_adjust`: 500 mm aluminium Z extrusions give $c_T = 23.4\times10^{-6}\times500 = 0.0117\ \text{mm/K}$; a 15 K frame rise after homing commands $z_{\text{adj}} = -0.176\ \text{mm}$.
