---
id: references/kinematics/gantry-levelling-z-tilt-qgl
schema_version: 1
record_type: reference
domain: kinematics
title: Multi-Point Gantry Levelling - Z Tilt Plane Fit & Quad Gantry Level
summary: The least-squares plane fit behind Klipper/Kalico Z_TILT_ADJUST, the bilinear extrapolation behind QUAD_GANTRY_LEVEL, how per-stepper corrections are derived, and the retry/tolerance convergence logic.
tags:
  - kinematics
  - z-tilt
  - quad-gantry-level
  - least-squares
  - levelling
  - klipper
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "(x_k, y_k, z_k)"
    unit: mm
    description: Probe point k - bed XY of the probe and measured bed height
  - symbol: "c_0, c_1, c_2"
    unit: mm, mm/mm, mm/mm
    description: Fitted plane offset and X/Y slopes, z = c_0 + c_1 x + c_2 y
  - symbol: "(X_m, Y_m)"
    unit: mm
    description: Pivot location of Z stepper m (z_positions) or gantry corner (gantry_corners), in nozzle coordinates
  - symbol: "\\delta_m"
    unit: mm
    description: Height correction applied to Z stepper m
  - symbol: "z'_k"
    unit: mm
    description: QGL gantry-relative probe height, horizontal_move_z - z_k
  - symbol: "e"
    unit: mm
    description: Retry metric, max minus min of the probed heights in one pass
constants:
  default_retries: 0
  max_retries_param: 30
  max_retry_tolerance_param_mm: 1.0
  retry_increase_threshold_mm: 0.0000001
  qgl_default_max_adjust_mm: 4.0
  qgl_default_horizontal_move_z_mm: 5.0
  coordinate_descent_initial_step: 1.0
  coordinate_descent_grow_factor: 1.1
  coordinate_descent_shrink_factor: 0.9
  coordinate_descent_stop_threshold: 0.00001
  coordinate_descent_max_rounds: 10000
related_ids:
  - references/materials_mechanics/gantry-beam-deflection
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - references/kinematics/corexy-motion
  - references/electromechanical/bed-probe-sensor-physics
  - references/kinematics/bed-mesh-skew-twist-compensation
  - references/materials_mechanics/leadscrew-ballscrew-z-axis
sources:
  - type: github
    title: Klipper z_tilt (klippy/extras/z_tilt.py) - ZTilt.probe_finalize, ZAdjustHelper, RetryHelper
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/z_tilt.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper math helpers (klippy/mathutil.py) - solve_linear_equations, gaussian_solve, coordinate_descent
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/mathutil.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper quad_gantry_level (klippy/extras/quad_gantry_level.py)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/quad_gantry_level.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico z_tilt (klippy/extras/z_tilt.py) - coordinate-descent fit, probe-offset handling, increasing_threshold, use_adjustments
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/z_tilt.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico quad_gantry_level (klippy/extras/quad_gantry_level.py)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/quad_gantry_level.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico math helpers (klippy/mathutil.py) - coordinate_descent
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/mathutil.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper Config Reference - z_tilt and quad_gantry_level options
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper kit-voron2-250mm.cfg - gantry_corners and probe points used in the worked example
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/config/kit-voron2-250mm.cfg
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Printers with two or more independently driven Z steppers level mechanically: the bed (or gantry) is probed at several points, a surface is fitted, and each Z stepper is moved by the fitted height at its own pivot. `z_tilt` fits a plane, which three motors can realise exactly. `quad_gantry_level` (QGL) uses four probe points and four motors and solves an exactly determined bilinear surface, so it can also remove gantry twist.

## Governing Equations

### 1. Plane Fit (`Z_TILT_ADJUST`)
For $N \ge 2$ probe results, find $\mathbf{c} = (c_0, c_1, c_2)$ minimising $\sum_k (z_k - c_0 - c_1 x_k - c_2 y_k)^2$. Klipper solves the normal equations directly by Gaussian elimination:
$$
A = \begin{bmatrix} 1 & x_1 & y_1 \\ \vdots & \vdots & \vdots \\ 1 & x_N & y_N \end{bmatrix},\qquad
(A^{\mathsf T} A)\,\mathbf{c} = A^{\mathsf T}\mathbf{z}
$$
(singular systems, e.g. only two probe points, are tolerated: a parameter whose elimination pivot vanishes is set to zero).

### 2. Per-Stepper Correction
Each stepper is corrected by the fitted plane height at its pivot:
$$
\delta_m = c_0 + c_1 X_m + c_2 Y_m
$$
The Z steppers are then re-attached to the motion queue one at a time in order of correction and moved until all pivots coincide, after which the toolhead Z is re-referenced.

### 3. Kalico Variant: Coordinate Descent
Kalico `main` minimises the same squared error iteratively instead of in closed form: each parameter starts with step 1; a trial of $+\Delta$ then $-\Delta$ is accepted if the error falls (step $\times 1.1$), otherwise rejected (step $\times 0.9$); iteration ends when the three steps sum to less than $10^{-5}$ or after 10 000 rounds. It also refers the plane to the nozzle using the probe offsets $(o_x, o_y, o_z)$:
$$
\delta_m = c_1 X_m + c_2 Y_m + \left(c_0 - o_z - c_1 o_x - c_2 o_y\right)
$$

### 4. Quad Gantry Level
With gantry-relative heights $z'_k = z_{\text{hm}} - z_k$ and probe order 0 front-left, 1 rear-left, 2 rear-right, 3 front-right:
1. Fit lines in X through probes (0, 3) and through probes (1, 2).
2. Evaluate both lines at the two gantry-corner X values $X_{\min}, X_{\max}$.
3. At each of those X values fit a line in Y between the front and rear results (using the Y of probes 0 and 1) and evaluate it at $Y_{\min}, Y_{\max}$.

This is exactly the bilinear surface through the four probes evaluated at the four gantry corners:
$$
z'(x, y) = b_0 + b_1 x + b_2 y + b_3 x y,\qquad H_m = z'(X_m, Y_m)
$$
$$
\delta_m = \bar{H} - H_m,\qquad \bar{H} = \tfrac14\sum_m H_m
$$
The command aborts if $\max_m \delta_m$ exceeds `max_adjust` (default 4 mm).

### 5. Retry and Convergence Logic (`RetryHelper`)
After each pass, with `retries` $> 0$:
$$
e = \operatorname{round}\big(\max_k z_k - \min_k z_k,\ 6\big)
$$
- $e \le$ `retry_tolerance`: done.
- $e$ exceeds the previous pass's value by more than $10^{-7}$ mm: an "increasing" counter is incremented (decremented otherwise); when it exceeds 1 the command aborts (QGL adds the hint that Z motor numbering may be wrong).
- Otherwise probe again, up to `retries` passes (`RETRIES` at most 30, `RETRY_TOLERANCE` at most 1.0 mm), then fail with "Too many retries".

Kalico makes the $10^{-7}$ threshold configurable (`increasing_threshold`) and can evaluate the tolerance on the computed adjustments instead of the probed heights (`use_adjustments`).

### 6. Extrapolation Gain (derived)
Because pivots lie outside the probed span, probe noise is amplified. For a line through two probes separated by $\ell_p$, evaluated at pivots separated by $\ell_m$ and centred on the same point, a height error $\sigma$ on one probe changes the pivot-height difference by
$$
\sigma\,\frac{\ell_m}{\ell_p}
$$
With more probe points than motors the fit residual does not vanish, so $e$ has a floor set by bed non-planarity; `retry_tolerance` below that floor can never be met.

## Assumptions & Valid Domain

- Pivots are ideal points at the configured `z_positions` / `gantry_corners`; errors in those coordinates make each pass under- or over-correct, which is what the retry loop absorbs.
- `z_tilt` assumes a rigid planar bed or gantry; QGL assumes the gantry can take a bilinear (twisted) shape and that probes 0/3 share one Y and probes 1/2 another.
- The smallest realisable correction is one Z step; the Klipper config reference notes this as the practical resolution of `retry_tolerance`.
- Kalico also ships `z_tilt_ng` (calibration and autodetection of pivot positions); its algorithms were not analysed here.

## Simulation Notes (`printsim` / `kalico`)

- Model a levelling pass as: sample the true surface at the probe points plus probe noise, fit per (1) or (4), apply $\delta_m$ at the true pivots, repeat until (5) terminates.
- Klipper's closed-form fit and Kalico's coordinate descent agree to about $10^{-5}$ mm in the example below, so one implementation suffices unless reproducing logs digit for digit.

## Worked Example

**Z tilt.** Probes at $(30,30), (270,30), (270,270), (30,270)$ mm reading $0.250, -0.110, 0.050, 0.330$ mm (illustrative values). $A^{\mathsf T}A = \begin{bmatrix} 4 & 600 & 600 \\ 600 & 147600 & 90000 \\ 600 & 90000 & 147600 \end{bmatrix}$, $A^{\mathsf T}\mathbf{z} = (0.52,\ 1.2,\ 106.8)$, giving $c_0 = 0.2550$ mm, $c_1 = -1.3333\times10^{-3}$, $c_2 = 5.000\times10^{-4}$. Residuals are $\pm 0.020$ mm (a twist the plane cannot absorb), so the best achievable probed range is $0.040$ mm against an initial $0.440$ mm. For pivots at $(-50, 18), (150, 348), (350, 18)$ mm the corrections are $0.3307,\ 0.2290,\ -0.2027$ mm. A port of the coordinate-descent routine stops after 203 rounds with corrections $0.33067,\ 0.22901,\ -0.20267$ mm, within $10^{-5}$ mm of the closed-form result.

**QGL.** Geometry from Klipper's `kit-voron2-250mm.cfg`: `gantry_corners` $(-55, -7)$ and $(305, 320)$; probes at $(25, 0), (25, 200), (225, 200), (225, 0)$; `horizontal_move_z` 6. Illustrative readings $z_k = 0.35, -0.20, 0.05, 0.10$ mm give $z'_k = 5.65, 6.20, 5.95, 5.90$. Front line slope $+0.00125$, rear line slope $-0.00125$ mm/mm; corner heights $H = (5.5238,\ 6.7500,\ 5.7600,\ 6.0053)$ mm, $\bar{H} = 6.0098$, corrections $\delta = (+0.4860,\ -0.7403,\ +0.2498,\ +0.0045)$ mm. Solving the bilinear form directly reproduces the same four corner heights. Extrapolation gains here are $360/200 = 1.8$ in X and $327/200 = 1.64$ in Y.
