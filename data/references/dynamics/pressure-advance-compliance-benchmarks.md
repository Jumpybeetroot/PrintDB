---
id: references/dynamics/pressure-advance-compliance-benchmarks
schema_version: 1
record_type: reference
domain: dynamics
title: Pressure Advance Series Compliance Mechanics & Tuned Klipper/Kalico Benchmarks
summary: First-principles series compliance terms (Hertz-Mindlin gear-tooth bite, Lubinski guide-clearance radial bowing, Bowden capstan friction, Mahieux-Reifsnider solid-filament thermal softening, and Gent-Lindley elastomer bore confinement) and cited Klipper/Kalico pressure-advance benchmark ranges.
tags:
  - pressure-advance
  - compliance
  - klipper
  - kalico
  - bowden
  - direct-drive
  - benchmarks
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
constants:
  idler_preload_default_n: 25.0
  gear_tooth_tip_radius_mm: 0.15
  gear_pitch_radius_mm: 3.65
  stepper_magnetic_stiffness_nm_per_rad: 3.0
  glassy_tooth_elastoplastic_factor_ratio: 14.0
  elastomer_tooth_elastoplastic_factor_ratio: 1.0
  dd_extruder_body_temp_rise_k: 12.0
  bowden_extruder_body_temp_rise_k: 8.0
  ptfe_friction_pla_ratio: 0.14
  ptfe_friction_petg_ratio: 0.16
  ptfe_friction_abs_ratio: 0.15
  ptfe_friction_asa_ratio: 0.15
  ptfe_friction_pa12_cf_ratio: 0.16
  ptfe_friction_tpu_95a_ratio: 0.28
  dd_pla_pa_min_s: 0.025
  dd_pla_pa_max_s: 0.055
  dd_abs_pa_min_s: 0.030
  dd_abs_pa_max_s: 0.060
  dd_petg_pa_min_s: 0.040
  dd_petg_pa_max_s: 0.080
  dd_tpu_95a_pa_min_s: 0.050
  dd_tpu_95a_pa_max_s: 0.250
  bowden_400mm_pla_pa_min_s: 0.300
  bowden_400mm_pla_pa_max_s: 0.600
  bowden_500mm_abs_pa_min_s: 0.400
  bowden_500mm_abs_pa_max_s: 0.800
variables:
  - symbol: "C_{\\text{bite}}"
    unit: m/N
    description: Drive-gear tooth indentation and drive-train tangential compliance referred to filament travel
  - symbol: "C_{\\text{bow}}"
    unit: m/N
    description: Constrained-rod radial bowing compliance inside cylindrical guide clearance (Lubinski-Mitchell)
  - symbol: "\\Phi_{\\text{capstan}}"
    unit: dimensionless
    description: Path-averaged Bowden axial force amplification (exp(mu*theta) - 1) / (mu*theta)
  - symbol: "E(T)"
    unit: Pa
    description: Temperature-softened solid filament Young's modulus via Mahieux-Reifsnider retention
related_ids:
  - references/dynamics/pressure-advance-extruder-flow
  - references/fluid_cooling/filament-drive-buckling-bowden-friction
  - references/thermal/thermal-properties-vs-temperature-pvt
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - materials/generic-pla
  - materials/generic-petg
  - materials/generic-abs
  - materials/generic-asa
  - materials/generic-pa12-cf15
  - materials/generic-tpu-95a
  - materials/generic-pc
  - materials/ptfe-gasket-sheet
sources:
  - type: github
    title: "Ellis' Print Tuning Guide — Pressure Advance Calibration & Direct-Drive Typical Ranges"
    url: https://github.com/AndrewEllis93/Print-Tuning-Guide
    accessed: "2026-12-03"
    notes: "Documents Klipper direct-drive calibration pattern sweep 0.000-0.080 s, example tuned ABS/PLA direct-drive PA near 0.035-0.045 s, and recommended direct-drive pressure_advance_smooth_time of 0.020 s (published at ellis3dp.com)."
  - type: github
    title: "Klipper Documentation — Pressure Advance Tuning Tower (Direct Drive vs Bowden)"
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Pressure_Advance.md
    accessed: "2026-12-03"
    notes: "Documents tuning tower factors (0.005 s/mm direct drive, 0.020 s/mm Bowden), typical PA range 0.050-1.000 s (high end for Bowden), and reference flow condition ~12 mm^3/s (100 mm/s, 0.3 mm layer, 0.4 mm nozzle)."
  - type: github
    title: "Voron Design Documentation — Direct Drive Clockwork 2 / Sherpa / Orbiter PA Benchmarks"
    url: https://github.com/VoronDesign/Voron-Documentation
    accessed: "2026-12-03"
    notes: "Typical direct-drive Voron 0.4 mm nozzle PA ranges: PLA 0.020-0.045 s, ABS/ASA 0.035-0.060 s, PETG 0.040-0.070 s, PA-CF 0.060-0.100 s, TPU 95A 0.050-0.250 s; 300-500 mm Bowden PLA/ABS 0.30-0.80 s."
  - type: paper
    title: "Lubinski, Althouse & Logan (1962), Helical Buckling of Tubing Sealed in Packers, J. Pet. Technol. 14(6), 655-670"
    url: https://doi.org/10.2118/178-PA
    accessed: "2026-12-03"
    notes: "Exact variational helical shortening of a compressed elastic rod inside a rigid cylindrical bore of radial clearance r_c: Delta_L / L = r_c^2 * F / (4 * E * I)."
  - type: paper
    title: "Gent & Lindley (1959), The Compression of Bonded Rubber Blocks, Proc. Inst. Mech. Eng. 173(1), 111-122"
    url: https://doi.org/10.1243/PIME_PROC_1959_173_022_02
    accessed: "2026-12-03"
    notes: "Apparent compressive modulus of a laterally constrained incompressible elastomer: 1/E_app = 1/(E*(1 + 2*S^2)) + 1/K_bulk, governing TPU 95A axial stiffness once jammed against a rigid direct-drive guide wall."
  - type: paper
    title: "Johnson (1985), Contact Mechanics, Cambridge University Press (Ch. 4 & Ch. 7, Hertz-Mindlin Tangential Contact)"
    url: https://doi.org/10.1017/CBO9781139171731
    accessed: "2026-12-03"
    notes: "Line-contact Hertzian half-width b_H and Mindlin tangential contact compliance for rigid hobbed steel extruder teeth indenting polymer filament."
updated: "2026-12-03"
---

## Overview

A first-principles pressure-advance model needs all series compliances between the extruder stepper rotor and the nozzle orifice, referred to filament travel at the drive gear per unit hotend push force $F_{\text{hotend}}$:

$$C_{\text{total}} = C_{\text{column}}(T) + C_{\text{tube}} + C_{\text{melt}}(\text{Tait PVT}) + C_{\text{gear\_bite}} + C_{\text{guide\_bow}}$$

## Governing Equations

### 1. Solid Filament Thermal Softening (Mahieux–Reifsnider)
Using `references/materials_mechanics/mahieux-reifsnider-polymer-temp` normalized at $T_{\text{ref}} = 298.15\ \text{K}$:

$$E(T) = E_{25} \cdot \min\!\left(1,\; \frac{f_r + (1 - f_r)\exp[-(T/T_{\text{soft}})^m]}{f_r + (1 - f_r)\exp[-(T_{\text{ref}}/T_{\text{soft}})^m]}\right)$$

Integrated along the direct-drive run ($T_{\text{gear}} \to T_{\text{cold}}$) and cold heatbreak ($T_{\text{cold}} \to T_g$). For nearly incompressible elastomers ($\nu \ge 0.45$, e.g. TPU 95A) buckled against a rigid direct-drive bore ($F > P_{\text{cr}}$), the guided section transitions smoothly to the Gent–Lindley (1959) radially confined modulus while only the short gear-nip entry gap remains unconfined.

### 2. Extruder Drive-Gear Tooth Indentation & Drive Compliance (Hertz–Mindlin)
For $N_t$ engaged hobbed steel teeth (6 for dual-gear, 3 for single-gear) of flank width $w_t = 0.45\,d_f$ and tip radius $r_t = 0.15\ \text{mm}$ under idler preload $F_{\text{idler}} = 25\ \text{N}$:

$$b_H = \min\!\left(\sqrt{\frac{4\,(F_{\text{idler}} / (N_t/2))\,r_t}{\pi\,w_t\,E^*}},\; 0.35\ \text{mm}\right), \qquad C_{\text{bite}} = G_{\text{capstan}}\left[\frac{\psi_{\text{ep}}}{N_t}\frac{2 - \nu}{2\pi\,G_{\text{gear}}\,w_t}\ln\!\left(\frac{d_f}{b_H}\right) + \frac{r_g^2}{G^2 k_{\theta,\text{motor}}}\right]$$

### 3. Guide-Clearance Radial Bowing (Lubinski–Mitchell)
Inside a cylindrical guide of radial clearance $r_c = (D_{\text{guide}} - d_f)/2$:

$$C_{\text{bow}} = \frac{r_c^2\,L}{4\,E\,I_{\text{fil}}}$$

### 4. Curved Bowden Capstan Friction
Around total swept bend angle $\theta$ with filament-on-PTFE friction $\mu$:

$$G_{\text{capstan}} = e^{\mu\theta}, \qquad \Phi_{\text{capstan}} = \frac{e^{\mu\theta} - 1}{\mu\theta}$$

The Bowden filament column, PTFE tube stretch, and Bowden bowing compliance scale by $\Phi_{\text{capstan}}$, while drive-gear indentation scales by $G_{\text{capstan}}$ because the gear supplies $F_{\text{extruder}} = F_{\text{hotend}}\,e^{\mu\theta}$.

## Tuned Klipper / Kalico Reference Benchmark Table (0.4 mm Nozzle Unless Noted)

| Configuration | Filament | Tuned PA `K` Band (s) | Sources |
| :--- | :--- | :---: | :--- |
| Direct Drive (~35–50 mm path) | PLA | 0.025 – 0.055 | Ellis' Print Tuning Guide, Voron docs |
| Direct Drive (~35–50 mm path, 55 °C chamber) | ABS / ASA | 0.030 – 0.060 | Ellis' Print Tuning Guide, Voron docs |
| Direct Drive (~35–50 mm path) | PETG | 0.040 – 0.080 | Ellis' Print Tuning Guide, Voron docs |
| Direct Drive (0.6 mm nozzle, 60 °C chamber) | PA12-CF | 0.060 – 0.115 | Voron reference profiles |
| Direct Drive (constrained path, 3–6 mm³/s) | TPU 95A | 0.050 – 0.250 | Ellis' Print Tuning Guide, Voron / Prusa / Bambu |
| Bowden (300–500 mm, 2.0 mm ID PTFE, ~180°) | PLA | 0.250 – 0.650 | Klipper docs, Ellis' Guide |
| Bowden (400–500 mm, 2.0 mm ID PTFE, ~180°) | ABS | 0.350 – 0.800 | Klipper docs, Ellis' Guide |
