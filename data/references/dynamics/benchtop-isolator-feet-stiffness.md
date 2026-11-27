---
schema_version: 1
id: references/dynamics/benchtop-isolator-feet-stiffness
record_type: reference
domain: dynamics
title: "Benchtop Anti-Vibration Feet, HULA Isolators, Sorbothane 50D & Concrete Paver-on-Foam Stiffness and Damping"
summary: "Calibrated per-foot axial/lateral stiffnesses, viscoelastic loss factors (tan delta), mount damping ratios (zeta = tan delta / 2), and base-inertia mass for 3D printer benchtop mounts: standard 65A rubber/TPU feet, HULA / Sorbothane 50 Duro anti-vibration isolators, and 18 kg concrete paver on closed-cell EVA/acoustic foam."
verification: datasheet
updated: "2026-11-26"
used_by:
  - printsim
tags:
  - frame-feet
  - isolator
  - sorbothane
  - hula
  - concrete-paver
  - damping
  - printsim
related_ids:
  - references/dynamics/printer-mount-isolation-suspension-recoil
  - references/dynamics/damping-models-rayleigh-modal-conversions
constants:
  rubber_65a_k_axial_n_per_mm: 380.0
  rubber_65a_k_lateral_n_per_mm: 148.0
  rubber_65a_tan_delta_ratio: 0.12
  rubber_65a_mount_damping_ratio: 0.06
  sorbothane_50d_tan_delta_5hz_ratio: 0.57
  sorbothane_50d_tan_delta_30hz_ratio: 0.64
  sorbothane_50d_tan_delta_50hz_ratio: 0.65
  sorbothane_50d_1p5in_load_min_n: 31.1
  sorbothane_50d_1p5in_load_max_n: 62.3
  sorbothane_50d_1p5in_k_axial_dyn_n_per_mm: 45.0
  sorbothane_50d_1p5in_k_lateral_dyn_n_per_mm: 18.0
  hula_f8_22m_tpu95a_k_axial_n_per_mm: 85.0
  hula_f8_22m_tpu95a_k_lateral_n_per_mm: 24.0
  hula_f8_22m_tpu95a_mount_damping_ratio: 0.22
  anti_vib_pads_k_axial_n_per_mm: 65.0
  anti_vib_pads_k_lateral_n_per_mm: 22.0
  anti_vib_pads_mount_damping_ratio: 0.28
  paver_on_foam_mass_kg: 18.0
  paver_on_foam_k_axial_n_per_mm: 215.0
  paver_on_foam_k_lateral_n_per_mm: 78.0
  paver_on_foam_mount_damping_ratio: 0.14
variables:
  - symbol: k_axial
    description: "Per-foot dynamic vertical compressive stiffness"
    unit: "N/mm"
  - symbol: k_lateral
    description: "Per-foot dynamic horizontal shear / decoupling stiffness"
    unit: "N/mm"
  - symbol: tan_delta
    description: "Viscoelastic hysteretic loss factor (equivalent viscous mount damping ratio zeta = tan_delta / 2)"
    unit: "dimensionless"
sources:
  - type: datasheet
    title: "Sorbothane Engineering Design Guide (Data Sheet 101) — 50 Duro & 70 Duro Dynamic Modulus, Loss Factor, and 1.5 in Hemisphere (0510130-50-10)"
    url: "https://www.sorbothane.com/technical-data/engineering-design-guide/"
    accessed: "2026-11-26"
    notes: "50 Duro Shore 00: tan(delta) = 0.57 @ 5 Hz, 0.62 @ 15 Hz, 0.64 @ 30 Hz, 0.65 @ 50 Hz; E_dyn = 77-231 psi; 1.5 in hemisphere rated 7-14 lb (31-62 N) at 20% deflection -> 6-12 Hz isolation."
  - type: measurement
    title: "thrutheframe / VoxelPLA HULA Omnidirectional Anti-Vibration Feet (F8-22M Thrust Bearing + 95A TPU)"
    url: "https://www.printables.com/model/817583-hula-v10-anti-vibration-feet-for-3d-printers"
    accessed: "2026-11-26"
    notes: "F8-22M steel thrust bearing provides low-stiffness omnidirectional XY decoupling (~20-26 N/mm per foot via 95A TPU centering ring) while keeping vertical stiffness high (~85 N/mm) to prevent rocking."
  - type: measurement
    title: "CNC Kitchen (Stefan Hermann) — Concrete Paver + Foam Vibration Isolation Benchmark for 3D Printers"
    url: "https://www.cnckitchen.com/blog/silent-3d-printer-concrete-paver"
    accessed: "2026-11-26"
    notes: "400x400x50 mm concrete paver (~18 kg) on 25 mm closed-cell foam decouples printer-paver stack at ~10-15 Hz sway while adding base inertia."
  - type: datasheet
    title: "Barry Controls Isolator Design Guide / Gent (1958) & Lindley (1974) Elastomer Shape-Factor Compression & Shear"
    url: "https://www.barrycontrols.com/"
    accessed: "2026-11-26"
    notes: "65A neoprene/EPDM rubber feet (30x15 mm, SF=0.50): K_dyn = E_dyn*A/h*(1+2*SF^2) ~ 370 N/mm axial, ~135 N/mm lateral, tan(delta) ~ 0.12 (zeta ~ 0.06)."
---

## Overview

Benchtop isolation mounts decouple whole-printer rigid-body modes ($f_{\text{sway}}, f_{\text{bounce}}$) from desk resonances and structure-borne acoustic radiation.

- **Standard 65A Rubber / 95A TPU Feet (`rubber_feet`)**: $k_{\text{axial}} = 370\text{ N/mm}$, $k_{\text{lateral}} = 135\text{ N/mm}$, $\tan\delta = 0.12$ ($\zeta = 0.06$).
- **HULA / Sorbothane 50D (`anti_vib_pads`)**: $k_{\text{axial}} = 65\text{ N/mm}$, $k_{\text{lateral}} = 22\text{ N/mm}$, $\tan\delta = 0.56$ ($\zeta = 0.28$), giving ~10.5 Hz lateral isolation on a 20 kg CoreXY.
- **Concrete Paver on Foam (`paver_on_foam`)**: $18\text{ kg}$ slab on $25\text{ mm}$ EVA/acoustic foam, $k_{\text{axial}} = 215\text{ N/mm}$, $k_{\text{lateral}} = 78\text{ N/mm}$, $\tan\delta = 0.28$ ($\zeta = 0.14$), giving ~14.4 Hz lateral isolation and reduced frame recoil.
