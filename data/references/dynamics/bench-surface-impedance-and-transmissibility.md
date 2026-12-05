---
schema_version: 1
record_type: reference
id: references/dynamics/bench-surface-impedance-and-transmissibility
domain: dynamics
title: "Workbench & Table Support Impedance, Dynamic Elastomer Stiffening & Structure-Borne Noise Transmissibility"
summary: "Per-corner effective support stiffness, effective tabletop mass, structural/radiation loss factors, and acoustic radiation gain for 3D printer bench surfaces (rigid, concrete/granite, heavy workbench, residential wood desk, lightweight hollow-core table), plus 2-DOF viscoelastic force transmissibility and CNC Kitchen Prusa MK2 noise attenuation benchmarks."
verification: calculated
updated: "2026-12-05"
used_by:
  - printsim
tags:
  - bench
  - workbench
  - table
  - impedance
  - transmissibility
  - noise
  - cnc-kitchen
  - isolation
  - printsim
related_ids:
  - references/dynamics/benchtop-isolator-feet-stiffness
  - references/dynamics/printer-mount-isolation-suspension-recoil
variables:
  - symbol: k_bench_axial
    unit: N/mm
    description: Per-corner vertical support stiffness of bench surface and leg structure
  - symbol: k_bench_lateral
    unit: N/mm
    description: Per-corner horizontal sway stiffness of bench frame and tabletop
  - symbol: m_bench
    unit: kg
    description: Effective participating mass of bench tabletop and upper structure
  - symbol: eta_bench
    unit: dimensionless
    description: Hysteretic structural and acoustic radiation loss factor of bench
  - symbol: T_F
    unit: dimensionless
    description: Complex viscoelastic force transmissibility from printer chassis into bench support
constants:
  concrete_granite_k_axial_n_per_mm: 5000.0
  concrete_granite_k_lateral_n_per_mm: 2500.0
  concrete_granite_mass_kg: 150.0
  concrete_granite_loss_factor_ratio: 0.04
  concrete_granite_radiation_gain_db: -12.0
  heavy_workbench_k_axial_n_per_mm: 800.0
  heavy_workbench_k_lateral_n_per_mm: 280.0
  heavy_workbench_mass_kg: 45.0
  heavy_workbench_loss_factor_ratio: 0.08
  heavy_workbench_radiation_gain_db: -4.0
  wood_desk_k_axial_n_per_mm: 280.0
  wood_desk_k_lateral_n_per_mm: 85.0
  wood_desk_mass_kg: 18.0
  wood_desk_loss_factor_ratio: 0.10
  wood_desk_radiation_gain_db: 0.0
  light_table_k_axial_n_per_mm: 95.0
  light_table_k_lateral_n_per_mm: 24.0
  light_table_mass_kg: 5.0
  light_table_loss_factor_ratio: 0.09
  light_table_radiation_gain_db: 4.5
  cnc_kitchen_mk2_bare_table_spl_dba: 67.7
  cnc_kitchen_mk2_felt_pads_spl_dba: 59.6
  cnc_kitchen_mk2_printed_spring_feet_spl_dba: 57.5
  cnc_kitchen_mk2_paver_on_felt_spl_dba: 56.5
  cnc_kitchen_mk2_paver_on_foam_spl_dba: 55.9
  cnc_kitchen_mk2_airborne_floor_spl_dba: 55.0
  sorbothane_50d_tan_delta_15hz_ratio: 0.62
  sorbothane_50d_dyn_stiffening_exponent: 0.12
  rubber_65a_dyn_stiffening_exponent: 0.05
  hula_tpu95a_dyn_stiffening_exponent: 0.04
sources:
  - title: "CNC Kitchen (Stefan Hermann) — Reduce your 3D printing noise with a concrete paver (Prusa MK2 at 1 m SPL benchmark)"
    type: measurement
    url: "https://www.cnckitchen.com/blog/reduce-your-3d-printing-noise-with-a-concrete-paver"
    accessed: "2026-12-05"
    notes: "Measured at 1 m on wooden desk: 67.7 dB(A) bare table, 59.6 dB(A) felt pads (-8.1 dB), 57.5 dB(A) printed spring feet (-10.2 dB), 56.5 dB(A) paver on felt (-11.2 dB), 55.9 dB(A) paver on soft foam (-11.8 dB); airborne floor ~55.0 dB(A)."
  - title: "Sorbothane Engineering Design Guide (Data Sheet 101) — Viscoelastic Dynamic Modulus & Loss Factor vs Frequency"
    type: datasheet
    url: "https://www.sorbothane.com/wp-content/uploads/101-sorbothane-material-properties.pdf"
    accessed: "2026-12-05"
    notes: "50 Duro tan(delta) = 0.57 (5 Hz), 0.62 (15 Hz), 0.64 (30 Hz), 0.65 (50 Hz); dynamic modulus increases monotonically with frequency (~(f/f_ref)^0.12 over 5-50 Hz)."
  - title: "Snowdon, J. C. (1968) — Vibration and Shock in Damped Mechanical Systems (Two-Stage Viscoelastic Transmissibility)"
    type: paper
    url: "https://doi.org/10.1121/1.1911254"
    accessed: "2026-12-05"
    notes: "Standard 2-DOF complex-stiffness foundation impedance and structure-borne transmissibility formulation."
---

## Overview

A benchtop 3D printer sits on a finite-impedance table or workbench whose lateral sway stiffness,
participating tabletop mass, and panel sounding-board radiation determine both low-frequency
chassis rocking and structure-borne room noise.

## 2-DOF Viscoelastic Mount + Bench Transmissibility

For a printer chassis of mass $M_p$ on $n$ isolators of total complex dynamic stiffness
$k_f^*(f) = n k_f(f)\,[1 + i\,\eta_f(f)]$ resting on a bench of effective mass $M_b$ and total
support stiffness $k_b^* = n k_b\,(1 + i\,\eta_b)$:

$$
\Delta(\omega) = (k_f^* - \omega^2 M_p)(k_f^* + k_b^* - \omega^2 M_b) - (k_f^*)^2
$$

- **Rigid-floor force transmissibility** ($k_b \to \infty$):
  $T_F(\omega) = \left|\frac{k_f^*}{k_f^* - \omega^2 M_p}\right|$
- **Benchtop vibration ratio relative to bare bolted mounting**:
  $\frac{|X_b(\omega)|}{|X_{b,\text{bare}}(\omega)|} = \left|\frac{k_f^*\,[k_b^* - \omega^2 (M_p + M_b)]}{\Delta(\omega)}\right|$
- **Total 1 m room noise delta vs bare wood desk** combines bench radiation gain, structure-borne
  attenuation over the 40–160 Hz acoustic band, and an incoherent airborne noise floor (~55 dB(A)
  on CNC Kitchen's Prusa MK2 benchmark, matching `67.7 -> 59.6 -> 57.5 -> 56.5 -> 55.9 dB(A)`).
