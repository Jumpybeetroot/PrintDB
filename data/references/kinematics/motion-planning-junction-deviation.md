---
id: references/kinematics/motion-planning-junction-deviation
schema_version: 1
record_type: reference
domain: kinematics
title: Motion Planning, Trapezoidal Profiles & Square Corner Velocity
summary: Trapezoidal acceleration time/distance equations, Klipper/Kalico square_corner_velocity and junction deviation cornering speed limits, and lookahead constraints.
tags:
  - kinematics
  - trajectory
  - junction-deviation
  - scv
  - acceleration
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "v_0, v_c, v_1"
    unit: m/s
    description: Move entry, cruise, and exit velocities
  - symbol: "a_{\\max}"
    unit: m/s^2
    description: Maximum commanded toolhead acceleration
  - symbol: "d"
    unit: m
    description: Total Euclidean segment length
  - symbol: "v_{\\text{scv}}"
    unit: m/s
    description: Klipper/Kalico square_corner_velocity (maximum speed allowed through a 90 deg corner)
  - symbol: "\\delta_j"
    unit: m
    description: Equivalent junction deviation radius tolerance derived from square_corner_velocity
  - symbol: "\\theta"
    unit: rad
    description: Interior junction angle between consecutive segments (pi/2 for a 90 deg corner, pi for a straight continuation)
constants:
  default_scv_m_per_s: 0.005
related_ids:
  - references/kinematics/corexy-motion
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/pressure-advance-extruder-flow
  - references/kinematics/arc-segmentation-chordal-error
sources:
  - type: github
    title: Klipper klippy/toolhead.py — Move.calc_junction, _calc_junction_deviation, LookAheadQueue
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/toolhead.py
    accessed: "2026-11-26"
    notes: "junction_deviation = scv^2 * (sqrt(2) - 1) / max_accel; junction_cos_theta = -(r1 . r2); R_jd = sin(theta/2) / (1 - sin(theta/2)); centripetal_v2 = 0.5 * move_d * accel * tan(theta/2); mcr_pseudo_accel = max_accel * (1 - minimum_cruise_ratio), default ratio 0.5."
  - type: github
    title: Kalico klippy/toolhead.py — same junction equations (pseudo-acceleration stored as max_accel_to_decel)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/toolhead.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico Kinematics Documentation — lookahead and cornering overview
    url: https://docs.kalico.gg/Kinematics.html
    accessed: "2026-11-26"
  - type: paper
    title: Improving GRBL Cornering — Circular Arc Junction Deviation Formulation (Sonny Jeon)
    url: https://onehossshay.wordpress.com/2011/09/24/improving_grbl_cornering_algorithm/
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Before motors ever receive step pulses, the firmware lookahead planner (`toolhead.py` in Klipper/Kalico) converts G-code polylines into time-optimal velocity profiles bounded by `max_velocity`, `max_accel`, and cornering limits (`square_corner_velocity`). Modeling this planner accurately in `printsim` is essential for realistic print-time, motor-load, and input-shaper predictions.

## Governing Equations

### 1. Trapezoidal Acceleration Profile (Single Segment)
Distance needed to accelerate from $v_0$ to $v_c$ at constant acceleration $a$:
$$
d_{\text{accel}} = \frac{v_c^2 - v_0^2}{2a}, \qquad t_{\text{accel}} = \frac{v_c - v_0}{a}
$$

If a short segment of length $d$ cannot reach $v_c$ before decelerating to $v_1$, the profile becomes triangular with peak speed:
$$
v_{\text{peak}} = \sqrt{a\,d + \frac{v_0^2 + v_1^2}{2}}
$$

### 2. Klipper / Kalico Junction Deviation from `square_corner_velocity`
Klipper/Kalico models a corner by inscribing a virtual circular arc with chordal deviation $\delta_j$, calibrated so that a $90^\circ$ corner allows exactly $v_{\text{scv}}$. The deviation is computed from the full configured acceleration (`toolhead.py`, `_calc_junction_deviation`):
$$
\delta_j = \frac{v_{\text{scv}}^2}{a_{\max}}\left(\sqrt{2} - 1\right)
$$

For consecutive unit direction vectors $\hat{u}_1, \hat{u}_2$ the interior junction angle $\theta$ satisfies $\cos\theta = -\hat{u}_1\cdot\hat{u}_2$ ($\theta = \pi$ for a straight continuation, $\pi/2$ for a square corner), so
$$
\sin\frac{\theta}{2} = \sqrt{\frac{1 + \hat{u}_1\cdot\hat{u}_2}{2}}, \qquad \cos\frac{\theta}{2} = \sqrt{\frac{1 - \hat{u}_1\cdot\hat{u}_2}{2}}
$$
and the junction-deviation speed limit is
$$
v_{\text{jd}} = \sqrt{\frac{a\,\delta_j\,\sin(\theta/2)}{1 - \sin(\theta/2)}}
$$
evaluated with each adjacent move's acceleration $a$ (normally $a_{\max}$). At $\theta = \pi/2$ this returns $v_{\text{scv}}$; as $\theta \to \pi$ it is unbounded.

A second bound keeps the virtual arc from touching either move beyond its midpoint. For each of the two adjacent moves, of length $d$:
$$
v_{\text{cent}} = \sqrt{\tfrac{1}{2}\,d\,a\,\tan(\theta/2)}
$$
The junction speed is the minimum of $v_{\text{jd}}$ and $v_{\text{cent}}$ for both moves, both moves' cruise speeds, and the speed reachable from the previous junction ($v^2 \le v_{\text{prev}}^2 + 2 a d_{\text{prev}}$). On finely tessellated curves $v_{\text{cent}}$ or the small-angle limit of $v_{\text{jd}}$ governs, not the 90° value (see `references/kinematics/arc-segmentation-chordal-error`).

`minimum_cruise_ratio` (default 0.5; it replaced `max_accel_to_decel`) does not enter $\delta_j$. It is a separate lookahead constraint: a second pass run with the pseudo-acceleration $a_{\max}(1 - \text{mcr})$ caps the peak speed of short accelerate-then-decelerate moves.

### 3. Bidirectional Lookahead Pass
Across a queue of $N$ segments, feasible junction speeds $v_i$ satisfy both backward braking and forward acceleration constraints:
$$
v_i \le \sqrt{v_{i+1}^2 + 2 a_{\max} d_i} \quad (\text{backward pass}), \qquad v_{i+1} \le \sqrt{v_i^2 + 2 a_{\max} d_i} \quad (\text{forward pass})
$$

## Assumptions & Valid Domain

- Classical trapezoidal profiles have infinite instantaneous jerk at acceleration transitions; real hardware excitation is smoothed by input shaping (`references/dynamics/input-shaping-zv-mzv-ei`) or Kalico's optional S-curve / smooth-shaper kinematics.
- On dense curved meshes (tiny $0.1\text{–}0.5\ \text{mm}$ chord segments), junction velocity and lookahead buffer length often cap speed far below nominal `max_velocity`.

## Simulation Notes (`printsim` / `kalico`)

- In `printsim`, chaining this lookahead planner → CoreXY Jacobian (`references/kinematics/corexy-motion`) → input shaper convolution → stepper corner-speed torque check (`references/electromechanical/stepper-torque-bemf`) produces a complete physics-accurate virtual print run.

## Worked Example

For a $20\ \text{mm}$ straight move starting and ending at $v_{\text{scv}} = 5\ \text{mm/s}$ ($0.005\ \text{m/s}$) with $a_{\max} = 10\ \text{m/s}^2$ ($10000\ \text{mm/s}^2$) and commanded cruise $v_c = 0.30\ \text{m/s}$ ($300\ \text{mm/s}$):
- Acceleration + deceleration distance to reach $0.30\ \text{m/s}$ is $2 \times \frac{0.30^2 - 0.005^2}{2 \times 10} = 9.0\ \text{mm} < 20\ \text{mm}$, so the toolhead reaches full $300\ \text{mm/s}$ cruise for $11.0\ \text{mm}$ and completes the move in $t = 2(0.0295) + 0.0367 = 95.7\ \text{ms}$.
- If $a_{\max}$ drops to $3\ \text{m/s}^2$, $v_{\text{peak}} = \sqrt{3 \times 0.02 + 0.005^2} = 0.245\ \text{m/s}$ — the move becomes triangular and never hits $300\ \text{mm/s}$.
