---
id: references/kinematics/linear-delta-kinematics
schema_version: 1
record_type: reference
domain: kinematics
title: Linear Delta Kinematics, Jacobian & Edge-of-Bed Carriage Amplification
summary: Inverse/forward position, velocity Jacobian and carriage acceleration for linear (rail) delta printers, plus the Klipper/Kalico build-radius and slow-zone limits derived from the tower-to-XY movement ratio.
tags:
  - delta
  - kinematics
  - jacobian
  - trilateration
  - klipper
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "x, y, z"
    unit: mm
    description: Effector (nozzle) Cartesian position; origin on the tower axis of symmetry at bed level
  - symbol: "x_i, y_i"
    unit: mm
    description: XY location of tower i (i = a, b, c), x_i = R cos(alpha_i), y_i = R sin(alpha_i)
  - symbol: "R"
    unit: mm
    description: Klipper delta_radius, horizontal distance spanned by an arm when the effector is centred
  - symbol: "L_i"
    unit: mm
    description: Diagonal arm length of tower i (Klipper arm_length)
  - symbol: "h_i"
    unit: mm
    description: Carriage height of tower i (the stepper coordinate)
  - symbol: "d_i, s_i"
    unit: mm
    description: Horizontal and vertical projections of arm i, d_i^2 + s_i^2 = L_i^2
  - symbol: "\\rho_i"
    unit: dimensionless
    description: Tower-to-XY movement ratio d_i / s_i = tan(arm angle from vertical)
constants:
  klipper_default_tower_angle_a_deg: 210.0
  klipper_default_tower_angle_b_deg: 330.0
  klipper_default_tower_angle_c_deg: 90.0
  klipper_slow_ratio: 3.0
  klipper_slow_zone_speed_accel_factor: 0.5
  klipper_very_slow_zone_speed_accel_factor: 0.25
  klipper_max_radius_ratio: 12.0
  reprap_practical_min_arm_angle_from_horizontal_deg: 20.0
related_ids:
  - references/kinematics/corexy-motion
  - references/kinematics/motion-planning-junction-deviation
  - references/electromechanical/stepper-torque-bemf
  - references/kinematics/klipper-step-generation-compression
sources:
  - type: github
    title: Klipper delta kinematics (klippy/kinematics/delta.py) - tower layout, SLOW_RATIO, ratio_to_xy, radius/height limits
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/kinematics/delta.py
    accessed: "2026-11-26"
    notes: Kalico klippy/kinematics/delta.py (also fetched) differs only in formatting/imports for the equations used here.
  - type: github
    title: Klipper delta step generation (klippy/chelper/kin_delta.c) - delta_stepper_calc_position
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/chelper/kin_delta.c
    accessed: "2026-11-26"
  - type: github
    title: Klipper math helpers (klippy/mathutil.py) - trilateration used for delta forward kinematics
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/mathutil.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper Kinematics documentation - Delta Robots, stepper motor acceleration limits
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Kinematics.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper example delta configuration (config/example-delta.cfg) - geometry used in the worked example
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/config/example-delta.cfg
    accessed: "2026-11-26"
  - type: paper
    title: The Delta Parallel Robot - Kinematics Solutions (R. L. Williams II, Ohio University, 2016), prismatic-input sections
    url: https://people.ohio.edu/williams/html/PDF/DeltaKin.pdf
    accessed: "2026-11-26"
    notes: Published derivation - per-leg line/sphere intersection for inverse position, three-sphere intersection for forward position, differentiated constraints for velocity. Equation text could only be partially extracted from the PDF, so the formulas below are written from the Klipper source and re-derived.
  - type: paper
    title: RepRap wiki - Delta geometry (minimum arm angle and carriage speed multiplier table)
    url: https://reprap.org/wiki/Delta_geometry
    accessed: "2026-11-26"
    notes: Community wiki. Source of the 20 deg practical minimum arm angle; its speed-multiplier table (2.75 at 20 deg, 3.73 at 15 deg) equals cot(angle from horizontal).
updated: "2026-11-26"
---

## Overview

A linear delta moves three carriages on vertical rails; each carriage is tied to the effector by a fixed-length arm pair, so the effector stays level and only translates. The stepper coordinate is the carriage height. The map from Cartesian space to carriage heights is nonlinear, and its Jacobian grows without bound as an arm approaches horizontal, which is why delta firmware slows moves near the edge of the build radius.

## Governing Equations

### 1. Tower Layout
Klipper places towers a, b, c at angles $\alpha = 210^\circ, 330^\circ, 90^\circ$ (per-tower `angle` overrides) on a circle of radius $R$ (`delta_radius`):
$$
(x_i, y_i) = (R\cos\alpha_i,\; R\sin\alpha_i)
$$

### 2. Inverse Position (Cartesian to carriage height)
Each arm is the hypotenuse of a right triangle (this is exactly `delta_stepper_calc_position`):
$$
h_i = z + s_i, \qquad s_i = \sqrt{L_i^2 - d_i^2}, \qquad d_i^2 = (x_i - x)^2 + (y_i - y)^2
$$

### 3. Forward Position (trilateration)
The effector is the lower intersection of three spheres centred at $\mathbf{c}_i = (x_i, y_i, h_i)$ with radii $L_i$. With $D = \lVert\mathbf{c}_2 - \mathbf{c}_1\rVert$, $\hat{e}_x = (\mathbf{c}_2 - \mathbf{c}_1)/D$, $p = \hat{e}_x\cdot(\mathbf{c}_3 - \mathbf{c}_1)$, $\hat{e}_y \parallel (\mathbf{c}_3 - \mathbf{c}_1) - p\,\hat{e}_x$, $q = \hat{e}_y\cdot(\mathbf{c}_3 - \mathbf{c}_1)$, $\hat{e}_z = \hat{e}_x \times \hat{e}_y$:
$$
u = \frac{L_1^2 - L_2^2 + D^2}{2D}, \quad
w = \frac{L_1^2 - L_3^2 - u^2 + (u - p)^2 + q^2}{2q}, \quad
n = -\sqrt{L_1^2 - u^2 - w^2}
$$
$$
(x, y, z) = \mathbf{c}_1 + u\,\hat{e}_x + w\,\hat{e}_y + n\,\hat{e}_z
$$

### 4. Velocity Jacobian
Differentiating (2):
$$
\dot{h}_i = \frac{(x_i - x)\,\dot{x} + (y_i - y)\,\dot{y}}{s_i} + \dot{z}
\quad\Rightarrow\quad
J_i = \begin{bmatrix} \dfrac{x_i - x}{s_i} & \dfrac{y_i - y}{s_i} & 1 \end{bmatrix}
$$
For a horizontal move at speed $v$ the worst case (motion along the arm's horizontal projection) is
$$
\frac{|\dot{h}_i|}{v}\bigg|_{\max} = \rho_i = \frac{d_i}{s_i} = \tan\psi_i
$$
where $\psi_i$ is the arm angle from vertical (equivalently $\cot$ of the angle from horizontal).

### 5. Carriage Acceleration
Differentiating again (own derivation, checked numerically) with horizontal velocity $\mathbf{v}$, acceleration $\mathbf{a}$ and $\mathbf{d}_i = (x_i - x,\, y_i - y)$:
$$
\ddot{h}_i = \frac{\mathbf{d}_i\cdot\mathbf{a}}{s_i} \;-\; \frac{s_i^2\lVert\mathbf{v}\rVert^2 + (\mathbf{d}_i\cdot\mathbf{v})^2}{s_i^3} \;+\; \ddot{z}
$$
The second term is present even at constant Cartesian speed; for motion along $\mathbf{d}_i$ it reduces to $-v^2 L_i^2 / s_i^3$.

### 6. Klipper / Kalico Edge Limits
The toolhead radius at which a tower's ratio reaches $\rho$ (toolhead diametrically opposite that tower, so $d = R + r$) is, with $\Delta_s$ the step distance and $L_{\min}$ the shortest arm:
$$
r(\rho) = \rho\sqrt{\frac{L_{\min}^2}{\rho^2 + 1} - \left(\tfrac{\Delta_s}{2}\right)^2} + \tfrac{\Delta_s}{2} - R \;\approx\; \frac{\rho\,L_{\min}}{\sqrt{\rho^2 + 1}} - R
$$
- $r > r(3)$: move velocity and acceleration limited to $0.5\times$ `max_velocity` / `max_accel`.
- $r > r(6)$: limited to $0.25\times$.
- Maximum radius: $\min(\texttt{print\_radius},\; L_{\min} - R,\; r(12))$.
- Above $z_{\text{lim}} = \min_i(h_{i,\text{endstop}} - L_i)$ the allowed radius tapers: $r \le R - \sqrt{L_{\min}^2 - (L_{\min} - (z - z_{\text{lim}}))^2}$.

Because the factors are $1/2$ at $\rho \le 6$ and $1/4$ at $\rho \le 12$, the first-order carriage velocity and the $\mathbf{d}\cdot\mathbf{a}/s$ acceleration term never exceed $3\times$ the configured limits, which is the ceiling the Klipper kinematics document states.

## Assumptions & Valid Domain

- Rigid arms, ideal parallelograms (effector never tilts), towers vertical and parallel; effector/carriage joint offsets are folded into $R$ (`delta_radius = smooth_rod_offset - effector_offset - carriage_offset` in the Klipper config reference).
- Requires $d_i < L_i$ for all towers; $s_i \to 0$ (arm horizontal) is a singularity of the Jacobian.
- The Klipper slow zones bound only the linear Jacobian term; the velocity-squared term of (5) is not explicitly limited.
- `DELTA_CALIBRATE` fits `radius`, two tower angles and three endstops (plus three arm lengths in extended mode) by coordinate descent; geometry errors in those parameters appear as position-dependent Z and dimensional error, not modelled here.
- The RepRap wiki's 20 deg minimum arm angle from horizontal ($\rho = 2.75$) is a community rule of thumb, not a firmware limit.

## Simulation Notes (`printsim` / `kalico`)

- Step generation needs no closed-form inverse of time: the iterative solver evaluates (2) along each move and root-finds the step times.
- For motor torque checks use per-tower $\dot{h}_i$ and $\ddot{h}_i$ from (4)-(5), not the Cartesian values; at $\rho > 1$ a carriage moves faster than the nozzle.
- The Klipper documentation argues that high carriage acceleration at large $\rho$ is tolerable because the effective effector mass seen by that carriage is reduced; by virtual work the carriage forces are $\mathbf{F}_h = J^{-\mathsf{T}}\mathbf{F}_{xyz}$.

## Worked Example

Geometry from Klipper's `example-delta.cfg`: $L = 333.0$ mm, $R = 174.75$ mm, `rotation_distance` 40 mm at 16 microsteps ($\Delta_s = 0.0125$ mm), `max_velocity` 300 mm/s, `max_accel` 3000 mm/s². Towers: A $(-151.338, -87.375)$, B $(151.338, -87.375)$, C $(0, 174.75)$ mm.

- Centre: $s = \sqrt{333^2 - 174.75^2} = 283.463$ mm, $\rho = 174.75 / 283.463 = 0.616$ (arm $31.65^\circ$ from vertical).
- At $(100, 0, 10)$: $h = (210.210,\ 327.205,\ 275.239)$ mm; trilateration of those heights returns $(100, 0, 10)$.
- Tower A there: $d = 266.092$, $s = 200.210$ mm, $\rho = 1.329$ ($53.0^\circ$ from vertical), $J_A = [-1.2554,\ -0.4364,\ 1]$.
- A $+X$ move at 300 mm/s gives carriage velocities $(-376.6,\ +48.5,\ -113.1)$ mm/s; at 3000 mm/s² tower A sees $-3766$ mm/s² from the linear term plus $-1158$ mm/s² from the velocity-squared term.
- Slow zones: $r(3) = 141.17$ mm, $r(6) = 153.73$ mm, maximum radius $\min(174.75,\ 158.25,\ r(12) = 157.11) = 157.11$ mm.
