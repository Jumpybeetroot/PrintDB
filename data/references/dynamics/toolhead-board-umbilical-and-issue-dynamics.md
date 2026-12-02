---
id: references/dynamics/toolhead-board-umbilical-and-issue-dynamics
record_type: reference
schema_version: 1
domain: dynamics
title: Toolhead Board PCB Substructure, Umbilical Rubbing Stick-Slip & Shake&Tune Diagnostic Signatures
summary: Coupled PCB/Tap local resonance physics, braided umbilical rubbing Coulomb friction and stick-slip AXES_MAP motion noise, and verified VORONDesign Discord Shake&Tune v6.0.0 case study (raynard Voron 2.4r2 350 LDO Rev D + StealthBurner/CW2/Revo/Tap + Nitehawk-SB).
verification: measured
updated: "2026-12-01"
used_by:
  - printsim
tags:
  - toolhead-board
  - nitehawk-sb
  - adxl345
  - umbilical
  - shaketune
  - voron-24
  - tap
  - diagnostics
  - printsim
related_ids:
  - components/boards/ldo-nitehawk-sb
  - components/boards/ldo-nitehawk-36
  - components/boards/btt-ebb36-v1-2
  - components/boards/btt-ebb42-v1-2
  - components/boards/btt-ebb-sb2209-can-rp2040-v1-0
  - components/sensors/btt-adxl345-v1
  - references/dynamics/empirical-printer-shaper-benchmarks
  - references/dynamics/wobblescope-resonance-belt-vibration-methods
constants:
  raynard_v24_350_x_w0_hz: 46.0
  raynard_v24_350_x_damping_ratio: 0.092
  raynard_v24_350_x_peak2_hz: 126.1
  raynard_v24_350_x_3hump_ei_hz: 94.8
  raynard_v24_350_x_3hump_ei_max_accel_mm_per_s2: 5990.0
  raynard_v24_350_y_w0_hz: 34.1
  raynard_v24_350_y_damping_ratio: 0.094
  raynard_v24_350_y_peak2_hz: 71.2
  raynard_v24_350_y_mzv_hz: 35.0
  raynard_v24_350_y_mzv_max_accel_mm_per_s2: 3500.0
  raynard_v24_350_belts_similarity_pct: 95.8
  raynard_v24_350_axes_map_motion_noise_mm_per_s2: 883.0
  raynard_v24_350_stationary_noise_x_mm_per_s2: 18.9
  raynard_v24_350_stationary_noise_y_mm_per_s2: 19.4
  raynard_v24_350_stationary_noise_z_mm_per_s2: 37.6
  raynard_v24_350_axes_map_err_x_deg: 4.7
  raynard_v24_350_axes_map_err_y_deg: 2.5
  raynard_v24_350_xy_belt_pretension_n: 9.3
variables:
  - symbol: "f_pcb"
    description: Local toolhead board PCB + mount substructure natural frequency
    unit: Hz
  - symbol: "sigma_motion"
    description: Shake&Tune AXES_MAP motion-stroke accelerometer noise RMS
    unit: "mm/s^2"
  - symbol: "F_rub"
    description: Dry Coulomb rubbing friction force between umbilical sheath and frame/X-beam
    unit: N
sources:
  - title: "VORONDesign Discord #voron_resonance_basic_help — raynard Voron 2.4r2 350 LDO Rev D + Tap + Nitehawk-SB Shake&Tune v6.0.0 graphs & umbilical photo"
    type: measurement
    url: "https://discord.com/channels/460117602945990666/1577130716343304192"
    accessed: "2026-12-01"
    notes: "Hardware: V2.4r2 350 LDO Rev D (Leviathan + Nitehawk-SB USB umbilical, PUG at exhaust, Nitinol wire, Galvanic arm; StealthBurner + CW2 + Revo Voron + Tap; SBFI, BZI, pin mod, GE5C, double shear; LDO-42STH48-2504AH(S55) 24V; 6 mm X/Y belts PFMakes v3 = 2.1 [~9.3 N], 9 mm Z belts PFMakes = 2.7; LDO rails). X: w0=46.0 Hz (zeta=0.092), Peak 2=126.1 Hz (pure X), Rec 3HUMP_EI @ 94.8 Hz (5990 mm/s^2, 0.0% vib, 0.102 smooth). Y: w0=34.1 Hz (zeta=0.094), Peak 2=71.2 Hz, Rec MZV @ 35.0 Hz (3500 mm/s^2, 0.1% vib, 0.166 smooth). Belts: 95.8% similarity (alpha ~37 Hz d0.0 Hz, gamma ~50 Hz d1.2 Hz, beta ~126 Hz d0.4 Hz). AXES_MAP: -z,-y,-x (X err 4.7 deg, Y err 2.5 deg), motion noise 883 mm/s^2 (Too high!), stationary noise 18.9/19.4/37.6 mm/s^2. Photo confirms braided USB umbilical looping under Nitehawk-SB and rubbing directly on top of the 2020 X-beam."
---

## 1. Toolhead Board PCB & Tap Local Substructure Mode

When an ADXL345 sits on a two-piece StealthBurner toolhead PCB (e.g., LDO Nitehawk-SB or BTT EBB SB2209 CAN) mounted on printed ABS standoffs high above the X-rail (`z ~ +38 mm`, `y ~ -34 mm`), lateral X excitation couples the PCB mount compliance in series with the Voron Tap vertical MGN9H sliding-rail roll/yaw compliance. This creates a sharp X-only secondary peak around `115–140 Hz` (`126.1 Hz` on `raynard`'s Voron 2.4r2 350; `131 Hz` on `bsmt`'s CNC Tap build) that is visible on the PCB accelerometer PSD and in the CoreXY belt comparison (`beta ~ 126 Hz`), while remaining absent on the Y axis where the PCB is backed by the CW2 extruder body.

Because Klipper / Shake&Tune fits shapers to the accelerometer PSD, a strong `~126 Hz` secondary peak forces `MZV` and `EI` to drop frequency or accept residual vibration, causing Shake&Tune to jump to `3HUMP_EI` (`94.8 Hz`, `5990 mm/s^2`) whose wider notch attenuates both the `~46 Hz` drive peak and the `~126 Hz` PCB/Tap peak. A rigid nozzle-mounted accelerometer (`nozzle_adxl`) eliminates the PCB standoff artifact and tracks true nozzle-tip ringing separately.

## 2. Umbilical Cable Routing & Rubbing Contact Stick-Slip Noise

A braided USB or CAN umbilical that loops down and rubs against the anodized 2020 X-beam, frame panel, or moving gantry belt produces two distinct Shake&Tune signatures:

1. **High motion noise with low stationary noise (`AXES_MAP` vs `MEASURE_AXES_NOISE`):** While stationary, the sensor reads only its normal MEMS floor (`18.9 / 19.4 / 37.6 mm/s^2`). During `AXES_MAP` motion strokes, dry Coulomb stick-slip impulse chatter of the braided sleeve dragging across the 2020 extrusion slot elevates motion noise to `~600–1000 mm/s^2` (`883 mm/s^2`, flagged `Too high!`).
2. **Elevated equivalent Coulomb damping:** Dry contact drag (`~0.35–0.65 N`) adds to rail carriage friction in the drive-mode energy balance, broadening the primary resonance peaks (`zeta ~ 0.09` vs `~0.05–0.06` on clean builds).
