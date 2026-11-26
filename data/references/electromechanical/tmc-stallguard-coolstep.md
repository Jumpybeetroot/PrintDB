---
id: references/electromechanical/tmc-stallguard-coolstep
schema_version: 1
record_type: reference
domain: electromechanical
title: Sensorless Load Detection — StallGuard2/StallGuard4, CoolStep and Velocity Windows
summary: Load-angle principle of Trinamic StallGuard, SGT and SGTHRS stall conditions, CoolStep thresholds, TSTEP-based velocity windows as computed by Klipper/Kalico (TCOOLTHRS, TPWMTHRS, THIGH), and the back-EMF limits that make stall detection fail at low and very high speed.
tags:
  - stepper
  - tmc
  - stallguard
  - coolstep
  - sensorless-homing
  - load-angle
  - back-emf
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "SG"
    unit: dimensionless
    description: StallGuard result (SG_RESULT); high at low load, falling as the load angle approaches 90 deg
  - symbol: "SGTHRS"
    unit: dimensionless
    description: StallGuard4 threshold 0..255 (TMC2209); higher is more sensitive
  - symbol: "SGT"
    unit: dimensionless
    description: StallGuard2 signed threshold -64..+63 (TMC2130/TMC5160/TMC2240); lower is more sensitive
  - symbol: "TSTEP"
    unit: clock cycles
    description: Time between two 1/256 microsteps in units of 1/f_CLK
  - symbol: "f_{\\text{CLK}}"
    unit: Hz
    description: Driver clock frequency assumed by the host (12 MHz TMC2209/TMC5160, 12.5 MHz TMC2240, 13.2 MHz TMC2130 in Klipper)
  - symbol: "d_{256}"
    unit: mm
    description: Axis travel per 1/256 microstep, rotation_distance / (256 * full_steps_per_rotation)
  - symbol: "v"
    unit: mm/s
    description: Axis (stepper) velocity
  - symbol: "C_{\\text{BEMF}}"
    unit: V*s/rad
    description: Back-EMF constant per coil (RMS), holding torque / (2 * rated phase current)
  - symbol: "R_{\\text{coil}}"
    unit: ohm
    description: Motor phase resistance
  - symbol: "\\omega"
    unit: rad/s
    description: Mechanical shaft speed
  - symbol: "SEMIN, SEMAX"
    unit: dimensionless
    description: CoolStep 4-bit lower threshold and hysteresis width settings
constants:
  stallguard4_result_max: 510
  stallguard2_result_max: 1023
  sgt_min: -64
  sgt_max: 63
  sgthrs_max: 255
  coolstep_threshold_scale: 32
  tmc2209_fet_measurement_resistance_ohm: 0.34
  tmc2209_min_bemf_drop_v: 0.05
  tstep_hysteresis_fraction: 0.0625
  klipper_sensorless_low_speed_limit_rpm: 10
  full_steps_lost_per_stall: 4
related_ids:
  - references/electromechanical/stepper-torque-bemf
  - references/electromechanical/tmc-chopper-current-regulation
  - references/electromechanical/stepper-microstepping-physics
  - components/motors/ldo-42sth48-2504ac
  - components/boards/btt-ebb36-v1-2
  - components/boards/btt-skr-pico-v1-0
sources:
  - type: datasheet
    title: TMC2209 Datasheet Rev. 1.09 — sections 5.2-5.3 (TSTEP, TCOOLTHRS, SGTHRS), 11 (StallGuard4), 12 (CoolStep)
    url: https://media.githubusercontent.com/media/slimcdk/esphome-custom-components/master/esphome/components/tmc2209/docs/TMC2209_datasheet_rev1.09.pdf
    accessed: "2026-11-26"
    notes: Mirror of the vendor PDF. Stall when SG_RESULT <= 2*SGTHRS; SG_RESULT 0..510 updated every full step; window TCOOLTHRS >= TSTEP > TPWMTHRS; limits in 11.5 and the 0.34 ohm / 0.05 V rule of thumb; SEMIN*32 and (SEMIN+SEMAX+1)*32; TSTEP comparison hysteresis 1/16.
  - type: datasheet
    title: TMC5160 / TMC5160A Datasheet Rev. 1.18 — chapter 13 (StallGuard2) and 14 (CoolStep)
    url: https://raw.githubusercontent.com/janelia-arduino/TMC51X0/main/datasheet/TMC5160A_datasheet_rev1.18.pdf
    accessed: "2026-11-26"
    notes: Mirror of the vendor PDF. SGT -64..+63, SG_RESULT 0..1023 with 0 = highest load, sfilt, measurement error +/-max(1,|SGT|), TCOOLTHRS/THIGH window, best homing at 30-70 % current and 1-5 rev/s, limits in 13.5.
  - type: github
    title: Klipper klippy/extras/tmc.py — TMCtstepHelper, TMCVcoolthrsHelper, TMCVhighHelper, TMCVirtualPinHelper
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/tmc.py
    accessed: "2026-11-26"
    notes: Velocity to TSTEP conversion and the register changes applied at homing-move begin/end.
  - type: github
    title: Klipper docs/TMC_Drivers.md — Sensorless Homing
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/TMC_Drivers.md
    accessed: "2026-11-26"
    notes: Unreliable below about 10 RPM and near supply-limited speed; suggested homing speed of one rotation per two seconds; sensitivity = min + (max - min)/3.
updated: "2026-11-26"
---

## Overview

StallGuard estimates mechanical load from the electrical side of the motor. A synchronous stepper delivers torque by letting the rotor lag the stator field; that load angle shifts the phase between coil current and back-EMF, which the driver measures once per full step. The reading is high for an unloaded motor and falls roughly linearly towards a motor-specific minimum as the load angle reaches 90°, the pull-out point. **StallGuard2** (TMC2130, TMC5160, TMC2240) works in spreadCycle; **StallGuard4** (TMC2209, TMC2240) works in stealthChop. Both need back-EMF, so both are blind at standstill and at very low speed.

## Governing Equations

### 1. Load Angle and Pull-Out
With the static torque–angle curve of `references/electromechanical/stepper-microstepping-physics`, the electrical load angle $\delta_e$ for load torque $T_L$ at holding torque $T_H$ is
$$
\sin\delta_e = \frac{T_L}{T_H}, \qquad \text{stall when } \delta_e > 90^\circ
$$
A stall always loses a multiple of four full steps (one electrical period).

### 2. Stall Conditions
$$
\text{StallGuard4 (TMC2209):}\quad SG \le 2\,SGTHRS, \qquad SG \in [0, 510],\ SGTHRS \in [0, 255]
$$
$$
\text{StallGuard2:}\quad SG = 0, \qquad SG \in [0, 1023],\ SGT \in [-64, +63]
$$
`SGT` shifts the StallGuard2 reading itself so that it reaches zero at maximum load (higher `SGT` = less sensitive); `SGTHRS` is a comparison level applied to an unshifted reading (higher = more sensitive). The StallGuard2 measurement error can be as low as $\pm\max(1, |SGT|)$. The datasheet starting point for StallGuard4 is $SGTHRS = \tfrac{1}{2}SG_{\min}$, with $SG_{\min}$ the lowest reading just before stall.

### 3. Velocity Windows from TSTEP
$$
TSTEP = \frac{f_{\text{CLK}}\,d_{256}}{v} \quad\Longleftrightarrow\quad v = \frac{f_{\text{CLK}}\,d_{256}}{TSTEP}
$$
StallGuard4 output and CoolStep are enabled while $TCOOLTHRS \ge TSTEP > TPWMTHRS$; StallGuard2 between `TCOOLTHRS` (lower velocity) and `THIGH` (upper velocity). Klipper converts `coolstep_threshold`, `stealthchop_threshold` and `high_velocity_threshold` (mm/s) with
$$
T_{xxx} = \left\lfloor \frac{f_{\text{CLK}}\,d_{256}}{v_{\text{thr}}} + 0.5 \right\rfloor \quad\text{clamped to } [0, 2^{20} - 1]
$$
Each driver comparison uses a hysteresis of 1/16: the second compare value is $T_{xxx}\cdot 15/16 - 1$.

### 4. Low-Speed Limit
The measurable signal is back-EMF, $e_{\text{RMS}} = C_{\text{BEMF}}\,\omega$. The TMC2209 rule of thumb requires at least 50 mV of it across the driver FETs:
$$
\frac{C_{\text{BEMF}}\,\omega}{R_{\text{coil}} + 0.34\ \Omega}\cdot 0.34\ \Omega > 0.05\ \text{V}
\quad\Longrightarrow\quad
\omega_{\min} = \frac{0.05\ \text{V}}{C_{\text{BEMF}}}\cdot\frac{R_{\text{coil}} + 0.34\ \Omega}{0.34\ \Omega}
$$
Below roughly one revolution per second (for many motors) the datasheets describe the reading as unstable and dependent on temperature and production spread; Klipper quotes 10 RPM as the point below which stalls cannot be detected.

### 5. High-Speed Limit
Detection degrades once the full sinusoidal current can no longer be driven, i.e. where peak back-EMF reaches the supply (same condition as the corner region of `references/electromechanical/stepper-torque-bemf`):
$$
\sqrt{2}\,C_{\text{BEMF}}\,\omega_{\max} \approx V_M
$$

### 6. CoolStep Current Control
$$
SG < 32\,SEMIN \Rightarrow \text{raise } CS \text{ by } \{1, 2, 4, 8\}; \qquad SG \ge 32\,(SEMIN + SEMAX + 1) \Rightarrow \text{lower } CS \text{ by 1 per } \{32, 8, 2, 1\} \text{ readings}
$$
$CS$ moves between `IRUN` and $\tfrac12$ or $\tfrac14$ of `IRUN` (`seimin`). Copper loss follows $I^2$, so half current is a quarter of the power. Suggested start: $SEMIN = 1 + SGTHRS/16$.

## Assumptions & Valid Domain

- $SG$ depends on motor type, current, supply voltage, velocity and coil temperature (resistance); a threshold is valid only near the speed and current it was tuned at. The datasheets ask for verification over roughly 75–150 % (StallGuard4) or 80–120 % (StallGuard2) of the tuned velocity.
- StallGuard2 guidance: best results at 30–70 % of nominal motor current and 1–5 rev/s; small motors with high detent torque need higher speeds.
- Readings near mechanical resonance are unstable. A stall in stealthChop can produce a short over-current before detection.
- The scalar thresholds are empirical: no closed-form map from $SG$ to torque is published, so `printsim` cannot predict an `SGT`/`SGTHRS` value, only the usable speed window.

## Simulation Notes (`printsim` / `kalico`)

- At `homing_move_begin` Klipper forces the mode each StallGuard variant needs: TMC2208/2209-class drivers get `en_spreadcycle = 0` and `TPWMTHRS = 0` (stealthChop at all speeds); StallGuard2 drivers get `en_pwm_mode = 0` (spreadCycle); a TMC2240 with non-zero `sg4_thrs` gets stealthChop. It also sets `TCOOLTHRS = 0xFFFFF` when unset and `THIGH = 0`, then restores every field at `homing_move_end`.
- Klipper's suggested homing speed is one motor revolution per two seconds, `rotation_distance / 2` mm/s (30 RPM), and its tuning rule is `minimum_sensitivity + (maximum_sensitivity − minimum_sensitivity)/3`.
- Check the planned homing speed against $\omega_{\min}$ of §4; if it is lower, model sensorless homing as unreliable rather than as an ideal endstop.
- Do not enable CoolStep during StallGuard homing: the datasheet warns that current increments cause spurious stall detection.

## Worked Example

`components/motors/ldo-42sth48-2504ac` ($\tau_{\text{hold}} = 0.55\ \text{N}\cdot\text{m}$ at 2.5 A, $R = 1.2\ \Omega$) on a TMC2209, 24 V, 40 mm `rotation_distance`:
- $C_{\text{BEMF}} = 0.55/(2 \times 2.5) = 0.11\ \text{V}\cdot\text{s/rad}$.
- $\omega_{\min} = (0.05/0.11) \times (1.54/0.34) = 2.06\ \text{rad/s} = 19.7\ \text{RPM}$, i.e. $13.1\ \text{mm/s}$. Klipper's default suggestion of 20 mm/s (30 RPM) clears it with a margin of 1.5×.
- $\omega_{\max} \approx 24/(\sqrt{2} \times 0.11) = 154\ \text{rad/s}$ (1473 RPM, 982 mm/s): far above any homing speed, so only the low-speed limit matters here.
- $d_{256} = 40/51200 = 7.8125\times10^{-4}\ \text{mm}$. Homing at 20 mm/s gives $TSTEP = 12\times10^{6} \times 7.8125\times10^{-4}/20 = 468.75$; a `coolstep_threshold: 20` is stored as $TCOOLTHRS = 469$, with second compare value $469 \times 15/16 - 1 = 438.7$ (21.4 mm/s).
- If the lowest reading before stall at that speed is $SG_{\min} = 120$, start with $SGTHRS = 60$ (stall flagged at $SG \le 120$) and, for CoolStep, $SEMIN = 1 + 60/16 \approx 4$: current rises below $SG = 128$ and falls again above $SG = 160$ with $SEMAX = 0$.
