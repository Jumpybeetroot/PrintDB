---
id: references/kinematics/s-curve-jerk-limited-profiles
schema_version: 1
record_type: reference
domain: kinematics
title: Jerk-Limited S-Curve (7-Segment) Motion Profiles vs. Trapezoids
summary: Segment durations and closed forms for constant-jerk 7-segment profiles, their reduced 4/5/6-phase cases, Marlin's quintic-Bezier S-curve and constant-jolt generators, and the residual-vibration spectrum compared with constant-acceleration trapezoids as used by Klipper/Kalico.
tags:
  - kinematics
  - trajectory
  - s-curve
  - jerk
  - vibration
  - marlin
  - printsim
  - kalico
verification: calculated
used_by:
  - printsim
  - kalico
variables:
  - symbol: "s"
    unit: mm
    description: Move length (rest-to-rest unless stated)
  - symbol: "v, a, j"
    unit: mm/s, mm/s^2, mm/s^3
    description: Peak velocity, acceleration and jerk actually reached in the move
  - symbol: "T_j, T_a, T_v"
    unit: s
    description: Durations of one constant-jerk segment, one constant-acceleration segment, and the constant-velocity segment
  - symbol: "T_r"
    unit: s
    description: Trapezoid-equivalent ramp time for a velocity change, T_r = delta_v / a
  - symbol: "\\tau"
    unit: dimensionless
    description: Normalised time within a Marlin Bezier ramp, tau = t / T_r in [0, 1]
  - symbol: "f_n, \\omega_n"
    unit: Hz, rad/s
    description: Undamped natural frequency of the excited structural mode, omega_n = 2 pi f_n
constants:
  marlin_s_curve_bezier_coeff_tau5: 6
  marlin_s_curve_bezier_coeff_tau4: -15
  marlin_s_curve_bezier_coeff_tau3: 10
related_ids:
  - references/kinematics/motion-planning-junction-deviation
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/input-shapers-multi-hump-smooth-extruder-sync
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
sources:
  - type: paper
    title: A New Perspective on Double-S Curve Motions of Higher Order and Optimal Motion Planning (R. Zoellner, arXiv 2511.12615v2)
    url: https://arxiv.org/html/2511.12615v2
    accessed: "2026-11-26"
    notes: Source of T = s/v + v/a + a/j for symmetric rest-to-rest jerk-controlled motion, valid for 4, 5, 6 or 7 phases when v, a are the values actually reached.
  - type: paper
    title: Optimal Trajectories for Vibration Reduction Based on Exponential Filters (L. Biagiotti, C. Melchiorri, L. Moriello, IEEE Trans. Control Systems Technology 24(2), 2016) - accepted manuscript
    url: https://cris.unibo.it/retrieve/e1dcb339-7c79-7715-e053-1705fe0a6cc9/PP_Optimal%20Trajectories%20for%20Vibration.pdf
    accessed: "2026-11-26"
    notes: Sec. II, eqs. (2)-(3) - third-order trajectory as a step through three moving-average filters with T1 = h/v_max, T2 = v_max/a_max, T3 = k*2*pi/omega_n; statement that constant-jerk cancellation is exact only for undamped modes.
  - type: github
    title: Marlin stepper.cpp - S_CURVE_ACCELERATION quintic Bezier velocity curve derivation and evaluation
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/src/module/stepper.cpp
    accessed: "2026-11-26"
  - type: github
    title: Marlin planner.cpp - acceleration_time / deceleration_time for S-curve blocks
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/src/module/planner.cpp
    accessed: "2026-11-26"
  - type: github
    title: Marlin Configuration.h - S_CURVE_ACCELERATION and S_CURVE_FACTOR options
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/Configuration.h
    accessed: "2026-11-26"
  - type: github
    title: Marlin Configuration_adv.h - FTM_TRAJECTORY_TYPE (TRAPEZOIDAL, POLY5, POLY6, CONSTANT_JOLT)
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/Configuration_adv.h
    accessed: "2026-11-26"
  - type: github
    title: Marlin ft_motion/trajectory_constant_jolt.h - 7-phase constant-jolt generator and per-phase closed forms
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/src/module/ft_motion/trajectory_constant_jolt.h
    accessed: "2026-11-26"
  - type: github
    title: TinyG wiki - Jerk Controlled Motion Explained (worked numbers for a 6th-order ramp)
    url: https://github.com/synthetos/TinyG/wiki/Jerk-Controlled-Motion-Explained
    accessed: "2026-11-26"
    notes: Page referenced by Marlin's S_CURVE_ACCELERATION comment; its example (average 366 mm/s^2, peak 685 mm/s^2) matches the 15/8 peak factor derived below.
  - type: github
    title: Klipper Kinematics documentation - constant acceleration trapezoid generator
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Kinematics.md
    accessed: "2026-11-26"
    notes: Kalico docs/Kinematics.md (main branch, also fetched) is the same text with the project name changed.
  - type: github
    title: Kalico bleeding-edge-v2 docs/Bleeding_Edge.md - smooth input shapers
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/docs/Bleeding_Edge.md
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

A trapezoidal velocity profile switches acceleration instantaneously (infinite jerk). A jerk-limited "S-curve" ramps acceleration at a bounded rate $j$, giving up to seven segments with jerk $[+j, 0, -j, 0, -j, 0, +j]$. This document gives the segment timing, the reduced cases, what Marlin actually implements under the name "S-curve", and the frequency-domain reason an S-curve excites resonances less. Klipper and Kalico (main branch) plan constant-acceleration trapezoids only and have no jerk parameter; vibration control is delegated to input shaping (`references/dynamics/input-shaping-zv-mzv-ei`).

## Governing Equations

### 1. Per-Segment Closed Forms
Within a segment of constant jerk $j_k$ starting from $(p_0, v_0, a_0)$ (the same expressions Marlin's constant-jolt generator uses):
$$
a(t) = a_0 + j_k t,\qquad v(t) = v_0 + a_0 t + \tfrac{1}{2} j_k t^2,\qquad p(t) = p_0 + v_0 t + \tfrac{1}{2} a_0 t^2 + \tfrac{1}{6} j_k t^3
$$

### 2. Full 7-Segment Rest-to-Rest Move
When both limits are reached ($v \ge a^2/j$ and $s \ge v\,(v/a + a/j)$):
$$
T_j = \frac{a}{j},\qquad T_a = \frac{v}{a} - \frac{a}{j},\qquad T_v = \frac{s}{v} - \frac{v}{a} - \frac{a}{j}
$$
$$
T = 4T_j + 2T_a + T_v = \frac{s}{v} + \frac{v}{a} + \frac{a}{j}
$$
One ramp from $v_0$ to $v_1$ takes $\Delta v/a + a/j$ and covers $\tfrac{1}{2}(v_0 + v_1)(\Delta v/a + a/j)$ (the ramp is symmetric about its midpoint). Compared with a trapezoid at the same $v, a$ the move is longer by exactly $a/j$ and each ramp needs $\tfrac{1}{2}(v_0 + v_1)\,a/j$ more distance.

### 3. Reduced Cases (derived from the same phase equations)
- **Acceleration limit not reached** ($v_{\max}\, j < a_{\max}^2$, 5 phases): $T_j = \sqrt{v/j}$, $T_a = 0$, peak acceleration $\sqrt{v j}$.
- **Velocity limit not reached, acceleration reached** (6 phases): peak velocity solves $v^2/a + v a/j = s$:
$$
v_{\text{peak}} = \tfrac{1}{2}\left(-\frac{a^2}{j} + \sqrt{\frac{a^4}{j^2} + 4 a s}\right),\qquad \text{valid when } s \ge \frac{2a^3}{j^2}
$$
- **Neither reached** (4 phases, $s < 2a^3/j^2$ and $v_{\text{peak}} < v_{\max}$): $s = 2 j T_j^3$, so
$$
T_j = \left(\frac{s}{2j}\right)^{1/3},\qquad v_{\text{peak}} = j T_j^2,\qquad a_{\text{peak}} = j T_j,\qquad T = 4T_j
$$
In every case $T = s/v + v/a + a/j$ holds with the peak values actually attained.

### 4. Marlin `S_CURVE_ACCELERATION` (Quintic Bezier Velocity)
Marlin does not bound jerk explicitly. It keeps the trapezoid planner's ramp duration $T_r = |v_f - v_i|/a$ and replaces the linear velocity ramp by a fifth-degree Bezier with control points $P_0 = P_1 = P_2 = v_i$, $P_3 = P_4 = P_5 = v_f$:
$$
V(\tau) = v_i + (v_f - v_i)\left(6\tau^5 - 15\tau^4 + 10\tau^3\right),\qquad \tau = t/T_r
$$
Consequences (own derivation from this polynomial):
$$
a_{\text{peak}} = \frac{15}{8}\,a \;\; (\tau = \tfrac12),\qquad
j_{\text{peak}} = \frac{10}{\sqrt{3}}\,\frac{a^2}{|v_f - v_i|} \;\; \left(\tau = \tfrac{3 \mp \sqrt{3}}{6}\right),\qquad
\int_0^{T_r} V\,dt = \tfrac12 (v_i + v_f)\,T_r
$$
Ramp time and distance equal the trapezoid's, so block timing is unchanged, but peak acceleration is $1.875\times$ the configured value and peak jerk scales inversely with the velocity change. An optional `S_CURVE_FACTOR` selects a cubic variant with non-zero end acceleration. Marlin's separate Fixed-Time Motion system offers `FTM_TRAJECTORY_TYPE` values `TRAPEZOIDAL`, `POLY5`, `POLY6` and `CONSTANT_JOLT`; the last is a true 7-phase constant-jerk planner of the form in (1)-(3).

### 5. Residual Vibration Spectrum
For an undamped mode $\omega_n$ the residual amplitude after a velocity change $\Delta v$ is $|\hat{a}(\omega_n)|/\omega_n$, where $\hat{a}$ is the Fourier transform of the commanded acceleration pulse. With $\operatorname{sinc}(x) = \sin x / x$:
$$
\text{step: } \frac{\Delta v}{\omega_n},\qquad
\text{trapezoid: } \frac{\Delta v}{\omega_n}\left|\operatorname{sinc}\frac{\omega_n T_r}{2}\right|,\qquad
\text{S-curve: } \frac{\Delta v}{\omega_n}\left|\operatorname{sinc}\frac{\omega_n T_r}{2}\,\operatorname{sinc}\frac{\omega_n T_j}{2}\right|
$$
(the S-curve acceleration pulse is a rectangle of width $T_r$ convolved with a unit-area rectangle of width $T_j$; total ramp time $T_r + T_j$). The jerk limit therefore multiplies the trapezoid's excitation by $|\operatorname{sinc}(\pi f_n T_j)|$, with exact nulls at
$$
T_j = \frac{k}{f_n} = k\,\frac{2\pi}{\omega_n},\qquad k = 1, 2, \dots
$$
which is the Biagiotti-Melchiorri-Moriello condition $T_3 = k\,2\pi/\omega_n$. For a damped mode they use $T_3 = k\,2\pi/(\omega_n\sqrt{1 - \zeta^2})$ and note cancellation is then only partial.

## Assumptions & Valid Domain

- Sections 2-3 assume zero boundary velocity and acceleration and symmetric limits; chained moves with non-zero junction speed need the general per-segment forms in (1).
- Section 5 assumes a single linear undamped mode and an isolated velocity change; real moves superpose the ramps at both ends with a phase set by $T_v$.
- An S-curve is equivalent to passing the trapezoid's acceleration through a moving-average filter of length $T_j$; it is a weaker, untuned relative of an input shaper and lengthens every ramp by $T_j$.

## Simulation Notes (`printsim` / `kalico`)

- Klipper/Kalico main: model moves as trapezoids. Kalico's `bleeding-edge-v2` branch documents "smooth input shapers" as giving an acceleration profile akin to S-curve acceleration but with fixed timing; that is a shaper convolution, not a jerk-limited planner.
- Marlin `S_CURVE_ACCELERATION`: use (4) with the trapezoid block times; do not model it as a constant-jerk profile.
- When comparing firmware, quote the peak acceleration actually commanded: $a$ (trapezoid, 7-segment) versus $1.875a$ (Marlin quintic).

## Worked Example

Rest-to-rest $s = 20$ mm, $v = 300$ mm/s, $a = 10\,000$ mm/s², and an illustrative $j = 500\,000$ mm/s³:
- $T_j = 20$ ms, $T_a = 30 - 20 = 10$ ms, each ramp covers $150 \times 0.050 = 7.5$ mm (trapezoid: 4.5 mm), $T_v = 5/300 = 16.67$ ms.
- $T = 20/300 + 0.030 + 0.020 = 116.7$ ms versus $96.7$ ms for the trapezoid. Integrating the seven segments gives positions $0.667, 2.167, 7.5, 12.5, 17.833, 19.333, 20.0$ mm at the segment boundaries.
- Shortening to $s = 5$ mm ($< 2a^3/j^2 = 8$ mm): 4-phase case, $T_j = 17.10$ ms, $v_{\text{peak}} = 146.2$ mm/s, $a_{\text{peak}} = 8550$ mm/s², $T = 68.4$ ms.
- Residual amplitude of one $0 \to 300$ mm/s ramp on a 50 Hz mode ($T_r = 30$ ms): step $0.955$ mm, trapezoid $0.203$ mm, S-curve with $T_j = 10$ ms $0.129$ mm ($\times 0.637$), S-curve with $T_j = 20$ ms $= 1/f_n$: zero. Marlin's quintic over the same 30 ms gives $0.124\,\Delta v/\omega_n = 0.118$ mm at 50 Hz but $0.54\,\Delta v/\omega_n$ at 30 Hz, worse there than the trapezoid's $0.109\,\Delta v/\omega_n$ because the trapezoid has a spectral null at $1/T_r = 33.3$ Hz.
