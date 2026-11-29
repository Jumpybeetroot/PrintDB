---
id: references/kinematics/klipper-resonance-test-motion
schema_version: 1
record_type: reference
domain: kinematics
title: Klipper Resonance Test Motion (TEST_RESONANCES Velocity Profile)
summary: The vibration test of Klipper / Kalico resonance_tester.py moves the toolhead in a triangle-wave velocity of constant peak accel_per_hz / 4 at every frequency, reversing through zero twice per period; this is the operating point at which drive stiffness enters a measured input-shaper frequency.
tags:
  - klipper
  - kalico
  - input-shaper
  - resonance-test
  - stepper
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "a_{hz}"
    unit: mm/s^2/Hz
    description: accel_per_hz config value (default 75)
  - symbol: "f"
    unit: Hz
    description: Instantaneous test frequency of the sweep
  - symbol: "t_{seg}"
    unit: s
    description: Segment duration 0.25 / f
  - symbol: "v_{pk}"
    unit: mm/s
    description: Peak toolhead speed during the test
constants:
  default_accel_per_hz_mm_s2_per_hz: 75.0
  default_hz_per_sec: 1.0
  peak_speed_mm_s_at_default: 18.75
  segment_fraction_of_period: 0.25
related_ids:
  - references/dynamics/stepper-electromagnetic-spring-midband-resonance
  - references/electromechanical/stepper-torque-bemf
  - references/kinematics/corexy-motion
sources:
  - type: github
    title: Klipper3d/klipper klippy/extras/resonance_tester.py (VibrationPulseTestGenerator.gen_test, ResonanceTestExecutor.run_test)
    url: https://github.com/Klipper3d/klipper/blob/master/klippy/extras/resonance_tester.py
    accessed: "2026-11-29"
    notes: "Read from the Kalico fork checkout (commit 6aad0444, 2026-11-24), which carries the same generator: t_seg = 0.25 / freq; accel = accel_per_hz * freq; +accel for t_seg then -accel for t_seg, sign alternating each period; freq += 2 t_seg hz_per_sec. run_test integrates v += accel * dt to set the velocity limit. Defaults accel_per_hz = 75, hz_per_sec = 1. Kalico's sweeping_period defaults to 0 (no slow sweep superposed)."
updated: "2026-11-29"
---

## Velocity Profile

Each half period of the vibration test is two segments of length $t_{seg} = 1/(4f)$ at accelerations $+a$ and $-a$ with $a = a_{hz} f$ (the sign alternates each period). Starting from rest the velocity therefore rises to
$$
v_{pk} = a\,t_{seg} = a_{hz} f \cdot \frac{1}{4f} = \frac{a_{hz}}{4}
$$
returns to zero, and swings to $-v_{pk}$ in the next period. The peak speed does not depend on frequency; with the default $a_{hz} = 75$ it is 18.75 mm/s, the mean absolute speed is $v_{pk}/2$ and the displacement amplitude is $a_{hz}/(16 f)$ mm.

## Use in PrintSim

- On a CoreXY X or Y test each motor turns at the toolhead speed ($A = X + Y$, $B = X - Y$), so a 20T 2GT pulley runs at most about 28 rpm: far below any stepper driver's corner speed. The chopper therefore holds the set phase current and the motor's electromagnetic spring is the standstill value $k_\theta = N_r h(I_{run})$ (`references/dynamics/stepper-electromagnetic-spring-midband-resonance`).
- `printsim.kinematics.solvers.resonance_test_peak_speed_mm_s()` returns $a_{hz}/4$; `compute_drive_stiffness_details_n_per_m(test_speed_mm_s=...)` accepts another test speed.
- If a slow sweep is superposed (upstream `sweeping_period` / `sweeping_accel`), the motor speed is higher; it remains below the corner speed for the catalog motors at 24 V, but the input is exposed so the condition can be changed.
