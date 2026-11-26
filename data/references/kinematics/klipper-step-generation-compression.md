---
id: references/kinematics/klipper-step-generation-compression
schema_version: 1
record_type: reference
domain: kinematics
title: Klipper/Kalico Step Generation - Iterative Solver, Step Compression & Step-Rate Limits
summary: How Klipper/Kalico turn planned moves into step times (itersolve secant/bisection root finding), compress them into interval/count/add queue_step schedules within a 25 us tolerance, and what microstepping and rotation_distance imply for step rate against MCU benchmarks.
tags:
  - kinematics
  - step-generation
  - itersolve
  - stepcompress
  - microstepping
  - klipper
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "\\Delta_s"
    unit: mm
    description: Step distance, rotation_distance / (full_steps_per_rotation * microsteps * gear_ratio)
  - symbol: "p(t)"
    unit: mm
    description: Ideal stepper position along a move, kinematics applied to the Cartesian trapezoid position
  - symbol: "f_{\\text{mcu}}"
    unit: Hz
    description: MCU scheduling clock frequency (ticks per second)
  - symbol: "I, C, A"
    unit: ticks, steps, ticks/step
    description: queue_step interval (uint32), count (uint16) and add (int16) parameters
  - symbol: "c_k"
    unit: ticks
    description: Scheduled time of the k-th step of a queue_step command, relative to the previous command's last step
  - symbol: "\\varepsilon_k"
    unit: ticks
    description: Allowed early-timing error of step k
  - symbol: "f_{\\text{step}}"
    unit: Hz
    description: Step rate of one stepper, v_stepper / Delta_s
constants:
  max_stepcompress_error_s: 0.000025
  itersolve_seek_time_reset_s: 0.0001
  step_dir_step_filter_time_s: 0.00075
  queue_step_max_count: 65535
  queue_step_add_min: -32768
  queue_step_add_max: 32767
  stepcompress_quadratic_dev: 11
  default_full_steps_per_rotation: 200
  default_step_pulse_duration_s: 0.000002
  tmc_uart_spi_step_pulse_duration_s: 0.0000001
  benchmark_avr_16mhz_3_steppers_steps_per_s: 99000
  benchmark_stm32g0b1_3_steppers_steps_per_s: 790000
  benchmark_stm32f103_3_steppers_steps_per_s: 818000
  benchmark_rp2040_3_steppers_steps_per_s: 2571000
  benchmark_stm32f446_3_steppers_steps_per_s: 2634000
  benchmark_stm32h723_3_steppers_steps_per_s: 8619000
related_ids:
  - references/kinematics/motion-planning-junction-deviation
  - references/kinematics/corexy-motion
  - references/electromechanical/stepper-torque-bemf
  - references/electromechanical/stepper-microstepping-physics
  - references/electromechanical/tmc-chopper-current-regulation
  - references/kinematics/linear-delta-kinematics
sources:
  - type: github
    title: Klipper iterative solver (klippy/chelper/itersolve.c)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/chelper/itersolve.c
    accessed: "2026-11-26"
    notes: Kalico main klippy/chelper/itersolve.c was fetched and is byte-identical.
  - type: github
    title: Klipper step compression (klippy/chelper/stepcompress.c) - minmax_point, compress_bisect_add, QUADRATIC_DEV, SDS_FILTER_TIME
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/chelper/stepcompress.c
    accessed: "2026-11-26"
    notes: Kalico main klippy/chelper/stepcompress.c was fetched and is byte-identical.
  - type: github
    title: Klipper host stepper setup (klippy/stepper.py) - MAX_STEPCOMPRESS_ERROR, parse_step_distance, step pulse handling
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/stepper.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper MCU Commands - queue_step, set_next_step_dir, move queue
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/MCU_Commands.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper Kinematics documentation - Generating steps
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Kinematics.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper Features - Step Benchmarks table
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Features.md
    accessed: "2026-11-26"
    notes: Source of the benchmark_* constants (total steps per second with 3 steppers active).
  - type: github
    title: Klipper Benchmarks - step rate benchmark method, per-MCU tick counts, RP2040 12 MHz scheduling timer
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Benchmarks.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper Config Reference - stepper rotation_distance, microsteps, step_pulse_duration defaults
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
  - type: github
    title: Kalico bleeding-edge-v2 docs/Bleeding_Edge.md - high precision stepping (interval/add/add2 with shift)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/docs/Bleeding_Edge.md
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Klipper and Kalico compute every step time on the host. After look-ahead, each move is a trapezoid with known start time, direction and velocities. For each stepper an iterative solver finds the times at which the ideal stepper position crosses successive step boundaries; a compressor then encodes runs of step times as short `queue_step` commands that the microcontroller replays with integer arithmetic. Timing fidelity is therefore set by the compression tolerance, and maximum speed by the MCU's sustainable step rate.

## Governing Equations

### 1. Step Distance and Step Rate
$$
\Delta_s = \frac{\texttt{rotation\_distance}}{N_{\text{full}} \cdot \texttt{microsteps} \cdot \texttt{gear\_ratio}},\qquad f_{\text{step}} = \frac{|v_{\text{stepper}}|}{\Delta_s}
$$
$N_{\text{full}}$ defaults to 200 (1.8 deg motor); $v_{\text{stepper}}$ is the stepper-space velocity (for CoreXY up to $\sqrt{2}$ times the toolhead speed).

### 2. Ideal Position Along a Move
Within one constant-acceleration segment starting at $v_0$, the distance travelled is $d(t) = (v_0 + \tfrac12 a t)\,t$; the Cartesian point is the start position plus $d(t)$ times the unit direction, and $p(t)$ is the kinematics function of that point (identity for Cartesian, $x \pm y$ for CoreXY, the square-root expression for delta).

### 3. Iterative Solver (`itersolve_gen_steps_range`)
With the last commanded position $p_c$ and direction $\sigma = \pm 1$, the next step time $t^*$ solves
$$
p(t^*) = p_c + \sigma\,\tfrac{\Delta_s}{2}
$$
i.e. a step is issued when the ideal position passes the half-way point to the next step, after which $p_c \leftarrow p_c + \sigma\Delta_s$. The root is found by the secant method
$$
t_{n+1} = \frac{t_{n-1}\,g_n - t_n\,g_{n-1}}{g_n - g_{n-1}},\qquad g = p(t) - \text{target}
$$
guarded by a bracket $[t_{\text{low}}, t_{\text{high}}]$: a guess outside the bracket is replaced by bisection once the target has been bracketed, otherwise the search window is doubled. The initial window is 100 us; after each step it is 1.5 times the previous step interval. Iteration stops when $|g| \le 10^{-9}$ mm or the bracket is narrower than $10^{-9}$ s. A position more than one full step behind the target signals a direction reversal.

### 4. `queue_step` Schedule
The MCU executes `queue_step interval=I count=C add=A` as: next step at the previous step time plus the current interval, then `interval += add`. Step $k$ ($1 \le k \le C$) therefore occurs at
$$
c_k = k\,I + A\,\frac{k(k-1)}{2}
$$
ticks after the last step of the previous command: exact for constant velocity ($A = 0$) and a quadratic approximation otherwise. For constant acceleration the true step interval is $\Delta_s / v$ and changes by about
$$
A \approx -\frac{a\,\Delta_s^2\,f_{\text{mcu}}}{v^3}\quad\text{ticks per step}
$$
(own derivation from $dv = a\,\Delta_s / v$ per step), so $|A|$ falls rapidly as speed rises.

### 5. Compression Tolerance (`minmax_point`)
Each compressed step time must satisfy
$$
c_k^{\text{true}} - \varepsilon_k \;\le\; c_k \;\le\; c_k^{\text{true}},\qquad
\varepsilon_k = \min\!\left(25\ \mu\text{s}\cdot f_{\text{mcu}},\; \frac{c_k^{\text{true}} - c_{k-1}^{\text{true}}}{2}\right)
$$
Steps may be issued early by up to 25 us or half the local step interval, whichever is smaller, and never late. `compress_bisect_add` bisects over `add`, keeping for each candidate the longest run of steps that fits these windows, and prefers `add = 0` when it covers nearly as many steps. Above $f_{\text{step}} = 20$ kHz the half-interval term governs, so the permitted error there is up to 50 % of the local step period.

### 6. Step+Dir+Step Filter and Queue Limits
A step followed by a direction reversal and another step within 750 us (`SDS_FILTER_TIME`) is dropped. One command covers at most 65 535 steps; `add` is a signed 16-bit value; a step more than $3\cdot 2^{28}$ ticks after the previous one is sent as its own command.

## Assumptions & Valid Domain

- Source read on 2026-11-26: Klipper `master`; Kalico `main` has byte-identical `itersolve.c` and `stepcompress.c`. Kalico's `bleeding-edge-v2` branch documents a different, higher-order protocol, $c_k = (kI + A\,k(k-1)/2 + A_2\,k(k-1)(k-2)/6) \gg \text{shift}$, with a quoted error of about $\pm 1.5\,\%$ of a step and a 20-40 % lower maximum step rate; that code was not read here.
- The Features table reports total steps per second summed over active steppers in a synthetic test; the Benchmarks document states these rates are not achievable in day-to-day use.
- Default `step_pulse_duration` is 2 us (100 ns for TMC drivers in UART/SPI mode), which bounds the usable step rate on drivers needing long pulses independently of MCU speed.
- Input shaping and pressure advance change $p(t)$ (convolution / smoothed advance) but not the solver or compressor.

## Simulation Notes (`printsim` / `kalico`)

- To reproduce firmware step timing, quantise $p(t)$ at half-step crossings, then apply the early-only tolerance of (5); a simulator that places steps at exact times is slightly optimistic about velocity ripple.
- The stepper position lags the ideal by up to $\Delta_s/2$ in space plus up to $\varepsilon_k$ in time; at speed $v$ the timing term is a position error of up to $v\,\varepsilon_k \le \Delta_s/2$.
- Step-rate budget: divide the 3-stepper benchmark by 3 for a per-stepper ceiling, then derate; compare with $f_{\text{step}}$ from (1) at maximum stepper-space speed.

## Worked Example

20-tooth GT2 pulley (`rotation_distance: 40`), 1.8 deg motor, 16 microsteps: $\Delta_s = 40/3200 = 0.0125$ mm (80 steps/mm).

- Step rate at a 500 mm/s CoreXY diagonal (belt speed 707 mm/s): $56.6$ kHz. With 0.9 deg motors and 64 microsteps (640 steps/mm) the one moving motor runs at $452.5$ kHz, and a pure-X move at 500 mm/s runs both motors at $320$ kHz ($640$ kHz total): $78\,\%$ of the STM32F103's $818$ kHz three-stepper benchmark total and $25\,\%$ of an RP2040's $2571$ kHz, before any derating.
- Tolerance: at 80 steps/mm and 500 mm/s the interval is 25 us, so $\varepsilon = 12.5$ us; at 640 steps/mm it is 1.56 us.
- Compression of an acceleration ramp, using a Python port of `compress_bisect_add` on a 12 MHz tick clock (the RP2040 scheduling timer per the Benchmarks document; $25$ us $= 300$ ticks): $0 \to 300$ mm/s at $10\,000$ mm/s² is 4.5 mm $= 360$ steps at half-step crossings $t_k = \sqrt{2(k - \tfrac12)\Delta_s / a}$. The 360 step times compress into 9 `queue_step` commands, starting `(I=13220, C=3, A=-3220)`, `(5212, 6, -413)`, `(3106, 12, -102)` and ending `(602, 110, -1)`; the largest timing error is the full 300 ticks (25 us). The following 11 mm cruise at 300 mm/s (24 kHz, 500 ticks/step) is a single command `(500, 880, 0)`.
- Estimate (4) at $v = 100$ mm/s: $A \approx -10^4 \times 0.0125^2 \times 12\times10^6 / 100^3 = -18.75$ ticks/step on a 1500-tick interval.
