---
id: references/dynamics/monolith-awd-scaling-and-m0-benchmarks
schema_version: 1
record_type: reference
domain: dynamics
title: Monolith AWD vs 2WD Resonance Scaling, Fixed-vs-Flying Gantry Parity & Monolith Zero M0 Benchmarks
summary: Empirical Monolith3D dynamics findings documenting >90% AWD vs 2WD resonance/acceleration scaling on stiff 300 mm frames, fixed 2040 vs flying 2020 + 2 mm SS backer + double SLM Z-joint 750 g parity, and 54k-63k mm/s^2 MZV benchmarks on Monolith Zero (M0).
tags:
  - dynamics
  - awd
  - corexy
  - input-shaping
  - gantry
  - benchmark
  - monolith
  - monolith-zero
verification: measured
used_by:
  - printsim
variables:
  - symbol: "\\eta_{\\text{AWD}}"
    unit: ratio
    description: Achieved AWD-to-2WD belt stiffness / resonance scaling efficiency relative to the ideal 2x belt-span shortening limit
  - symbol: "m_{Y,\\text{eff}}"
    unit: g
    description: Total moving Y-axis gantry + toolhead mass
  - symbol: "a_{\\text{MZV}}"
    unit: mm/s^2
    description: Klipper SHAPER_CALIBRATE recommended maximum acceleration for MZV input shaper
constants:
  awd_scaling_efficiency_min_pct: 90.0
  monolith_300_gantry_parity_mass_g: 750.0
  flying_y_ss_backer_thickness_mm: 2.0
  m0_moving_mass_min_g: 500.0
  m0_moving_mass_max_g: 600.0
  m0_mzv_accel_min_mm_per_s2: 54000.0
  m0_mzv_accel_max_mm_per_s2: 63000.0
related_ids:
  - references/dynamics/empirical-printer-shaper-benchmarks
  - references/dynamics/belt-stiffness-resonance
  - assemblies/printers/monolith-zero-m0-awd
  - assemblies/gantries/ldo-monolith-cnc-awd-300-moving-y-gantry
  - assemblies/gantries/ldo-monolith-milled-z-joints-v2
  - assemblies/gantries/monolith-sheet-metal-v2-awd-300
  - components/profiles/misumi-hfs5-2040
  - components/profiles/misumi-hfs5-2020
sources:
  - type: measurement
    title: Monolith3D Dynamics & Gantry Architecture Benchmarks (195 Dev Updates)
    url: https://monolith3d.xyz
    accessed: "2026-11-26"
    notes: ">90% AWD vs 2WD scaling achieved on stiff 300 mm testbed; fixed 2040 Y-extrusions vs flying 2020 Y-extrusions + 2 mm stainless steel backer + double SLM Z-joints reach dynamic parity at ~750 g moving mass; Monolith Zero M0 (1515 AWD, 6 mm belts, 500-600 g moving mass) benchmarks at 54,000-63,000 mm/s^2 MZV."
updated: "2026-11-26"
---

## 1. AWD vs 2WD Scaling Efficiency (>90% on Stiff 300 mm Frames)

In an ideal CoreXY drive with rigid frame corners, adding rear/front AWD drive motors halves the effective unsupported belt length on each loop (doubling belt axial spring stiffness $k_{\text{belt}} \propto 1/L_{\text{eff}}$), raising the theoretical belt-dominated natural frequency by $\sqrt{2} \approx 1.414\times$ and MZV recommended acceleration ($a_{\text{MZV}} \propto f^2$) by up to **$2.0\times$** at matched belt tension.

On flexible frames or compliant printed mounts, parasitic structural compliance in series with the belts degrades this gain dramatically. On Monolith3D's stiff 300 mm testbed (rigid double-shear metal motor/idler mounts and reinforced frame corners), measured AWD vs 2WD upgrades consistently realized **>90% of theoretical AWD scaling efficiency** ($\eta_{\text{AWD}} > 0.90$), demonstrating that structural corner/joint stiffness — not belt elasticity alone — dictates whether an AWD upgrade delivers its full frequency gain.

## 2. Fixed 2040 Y-Extrusions vs Flying 2020 + Backer + Double SLM Z-Joints (750 g Parity)

A long-standing debate between fixed-gantry (Trident-style) and flying-gantry (Voron V2.4-style) CoreXY builds is whether a flying 2020 frame can match fixed 2040 Y-extrusions under aggressive AWD loads. Monolith3D comparative testing demonstrated dynamic **parity at ~750 g total moving Y-axis mass** (`assemblies/gantries/ldo-monolith-cnc-awd-300-moving-y-gantry`) when the flying gantry upgrades three key stiffness bottlenecks:

1. **2.0 mm Stainless Steel Backers** bolted opposite the Y-rails on the flying `2020` extrusions (`components/profiles/misumi-hfs5-2020`), raising composite $EI$ and suppressing bimetallic thermal bow.
2. **Double SLM Metal Z-Joints** (or CNC-milled `assemblies/gantries/ldo-monolith-milled-z-joints-v2`), eliminating corner racking and rotational backlash at the four flying-gantry Z-belt attachment points.
3. **Lightweight X-Beam & Belt-Coplanar Toolhead** keeping moving Y mass at ~750 g so the flying gantry's resonant modes remain cleanly above the belt drive band.

## 3. Monolith Zero (M0) 1515 AWD Compact Benchmarks

The compact **Monolith Zero (M0)** (`assemblies/printers/monolith-zero-m0-awd`) proves how dramatic short-span belt lengths and low moving mass are under CoreXY scaling ($f_n \propto \sqrt{EA / (m L)}$):

| Parameter | Monolith Zero (M0) AWD Value |
| :--- | :--- |
| **Frame Profile** | `1515` Aluminum T-Slot (`components/profiles/makerbeam-1515-extrusion`) |
| **Drive & Belts** | AWD (4x `LDO-42STH48-2504AH-S80`), `6 mm` Gates 2GT |
| **Moving Y-Axis Mass ($m_{Y,\text{eff}}$)** | **500 – 600 g** |
| **Measured MZV Recommended Accel ($a_{\text{MZV}}$)** | **54,000 – 63,000 mm/s²** ($f_{\text{MZV}} \approx 135\text{–}146\text{ Hz}$) |

Even with modest 6 mm timing belts, short span lengths and a 500–600 g moving mass enable 54k–63k mm/s² MZV input-shaper ceilings — outperforming far heavier 300 mm 9–10 mm builds.
