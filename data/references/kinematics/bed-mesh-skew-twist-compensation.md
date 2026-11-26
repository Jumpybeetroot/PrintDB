---
id: references/kinematics/bed-mesh-skew-twist-compensation
schema_version: 1
record_type: reference
domain: kinematics
title: Bed Mesh Interpolation, Fade, Skew Correction & Axis Twist Compensation
summary: Klipper/Kalico geometric compensation math - Lagrange and cardinal-spline (bicubic) mesh up-sampling, bilinear runtime lookup, Z fade, move splitting, the XY/XZ/YZ skew factor from diagonal measurements, and probe axis-twist correction.
tags:
  - kinematics
  - bed-mesh
  - interpolation
  - skew-correction
  - axis-twist
  - klipper
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "z_{ij}"
    unit: mm
    description: Probed bed height at grid node (i, j), relative to the zero reference
  - symbol: "n_p, n_{pps}"
    unit: dimensionless
    description: Probe count along an axis (probe_count) and interpolated points per segment (mesh_pps)
  - symbol: "c"
    unit: dimensionless
    description: Cardinal spline tension (bicubic_tension)
  - symbol: "t"
    unit: dimensionless
    description: Normalised position within a mesh cell or spline segment, 0 to 1
  - symbol: "f(z)"
    unit: dimensionless
    description: Fade factor applied to the mesh adjustment at gcode height z
  - symbol: "z_t"
    unit: mm
    description: Fade target (fade_target), the offset the adjustment converges to above fade_end
  - symbol: "AC, BD, AD"
    unit: mm
    description: Measured diagonals and one side of the printed skew calibration parallelogram ABCD
  - symbol: "k_{xy}, k_{xz}, k_{yz}"
    unit: dimensionless
    description: Skew factors (tangent of the deviation from 90 deg) for each plane
constants:
  default_mesh_pps: 2
  default_bicubic_tension: 0.2
  lagrange_max_probe_count: 6
  bicubic_min_probe_count: 4
  default_fade_start_mm: 1.0
  default_fade_end_mm: 0.0
  recommended_fade_end_mm: 10.0
  default_split_delta_z_mm: 0.025
  default_move_check_distance_mm: 5.0
related_ids:
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - references/materials_mechanics/gantry-beam-deflection
  - references/kinematics/corexy-motion
  - references/kinematics/gantry-levelling-z-tilt-qgl
  - references/electromechanical/bed-probe-sensor-physics
  - references/thermal/heated-bed-thermal-model
  - references/materials_mechanics/thermal-expansion-mixed-material-frame
sources:
  - type: github
    title: Klipper bed mesh (klippy/extras/bed_mesh.py) - ZMesh sampling, calc_z, fade, MoveSplitter
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/bed_mesh.py
    accessed: "2026-11-26"
    notes: Kalico main klippy/extras/bed_mesh.py (also fetched) has the same _cardinal_spline, get_z_factor and defaults.
  - type: github
    title: Klipper Bed Mesh documentation - mesh interpolation options
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Bed_Mesh.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper Config Reference - bed_mesh fade, split, mesh_pps, algorithm defaults
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper skew correction (klippy/extras/skew_correction.py) - calc_skew_factor, calc_skew, calc_unskew
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/skew_correction.py
    accessed: "2026-11-26"
    notes: Port of Marlin's skew correction per the file header. Kalico's copy (also fetched) uses identical formulas.
  - type: github
    title: Klipper Skew Correction documentation - AC/BD/AD measurement and SET_SKEW example
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Skew_Correction.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper axis twist compensation (klippy/extras/axis_twist_compensation.py)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/axis_twist_compensation.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico axis twist compensation (klippy/extras/axis_twist_compensation.py) - 2D reference-minus-target map
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/axis_twist_compensation.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico Axis Twist Compensation documentation
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/docs/Axis_Twist_Compensation.md
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Klipper/Kalico correct geometric imperfections in software by transforming commanded positions before kinematics. `bed_mesh` adds a position-dependent Z offset from a probed height map, `skew_correction` applies a shear to cancel non-orthogonal axes, and `axis_twist_compensation` corrects the probe readings themselves when a twisted rail makes the probe and nozzle disagree. All three are purely kinematic maps; none model the structural cause.

## Governing Equations

### 1. Mesh Grid Up-Sampling
A probed $n_p \times n_p'$ grid is up-sampled once, at build time, to
$$
n_{\text{mesh}} = (n_p - 1)\,n_{pps} + n_p
$$
nodes per axis (default `mesh_pps` 2: a 5-point axis becomes 13 nodes). Interpolation is separable: first along X on the probed rows, then along Y on every column.

### 2. Lagrange Interpolation (`algorithm: lagrange`, default)
One polynomial of degree $n_p - 1$ through all probed points on the axis:
$$
z(x) = \sum_{i=0}^{n_p - 1} z_i \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}
$$
Rejected for more than 6 probe points per axis because the global polynomial oscillates.

### 3. "Bicubic" = Cardinal Hermite Spline (`algorithm: bicubic`)
Per segment between $p_1$ and $p_2$ with neighbours $p_0, p_3$ and tension $c$ (default 0.2):
$$
z(t) = (2t^3 - 3t^2 + 1)\,p_1 + (-2t^3 + 3t^2)\,p_2 + (t^3 - 2t^2 + t)\,m_1 + (t^3 - t^2)\,m_2
$$
$$
m_1 = c\,(p_2 - p_0),\qquad m_2 = c\,(p_3 - p_1)
$$
At the first and last segment the missing neighbour is replaced by the end point ($p_0 = p_1$ or $p_3 = p_2$). $c = 0.5$ would be a Catmull-Rom spline; the default 0.2 gives flatter tangents. Requires at least 4 probe points per axis (otherwise Lagrange is forced; 3 points on one axis with more than 6 on the other is an error).

### 4. Runtime Lookup
The up-sampled table is evaluated by bilinear interpolation, with indices and $t$ clamped so positions outside the mesh take the nearest edge value:
$$
z_m(x, y) = (1 - t_y)\big[(1 - t_x) z_{00} + t_x z_{10}\big] + t_y\big[(1 - t_x) z_{01} + t_x z_{11}\big]
$$

### 5. Fade and Move Splitting
$$
f(z) = \begin{cases} 1 & z < z_{\text{start}} \\ \dfrac{z_{\text{end}} - z}{z_{\text{end}} - z_{\text{start}}} & z_{\text{start}} \le z < z_{\text{end}} \\ 0 & z \ge z_{\text{end}} \end{cases}
\qquad
z_{\text{cmd}} = z + f(z)\,\big(z_m(x, y) - z_t\big) + z_t
$$
Fade is disabled unless `fade_end > fade_start` (defaults 1.0 and 0.0, i.e. disabled; the config reference recommends `fade_end: 10`). $z_t$ defaults to the mesh mean rounded to 0.01 mm. Enabling fade is rejected if $z_{\text{end}} - z_{\text{start}} \le \max|z_m|$. A move is sampled every `move_check_distance` (5 mm) and split wherever the adjustment has changed by at least `split_delta_z` (0.025 mm) since the last split.

### 6. Skew Factor from Diagonals
For a printed parallelogram ABCD, the parallelogram law gives the unmeasured side and the corner angle:
$$
AB = \tfrac12\sqrt{2AC^2 + 2BD^2 - 4AD^2},\qquad
\cos\angle DAB = \frac{AC^2 - AB^2 - AD^2}{2\,AB\,AD} = \frac{AC^2 - BD^2}{4\,AB\,AD}
$$
$$
k = \tan\!\left(\tfrac{\pi}{2} - \angle DAB\right)
$$

### 7. Skew Transform
Commanded positions are sheared before motion, and reported positions un-sheared:
$$
x' = x - k_{xy}\,y - (k_{xz} - k_{xy}k_{yz})\,z,\qquad y' = y - k_{yz}\,z,\qquad z' = z
$$
$$
x = x' + k_{xy}\,y' + k_{xz}\,z',\qquad y = y' + k_{yz}\,z'
$$
(the second pair is the exact inverse of the first).

### 8. Axis Twist Compensation
- **Klipper:** calibration records $o_i = z_{\text{probe},i} - z_{\text{nozzle},i}$ at evenly spaced points along X (optionally Y), stores $\bar{o} - o_i$, and at run time adds the linearly interpolated value at the probe's bed X (and Y) to every probe result. The segment index is clamped but $t$ is not, so values extrapolate linearly beyond the calibrated span.
- **Kalico:** stores a full 2D map of (reference measurement minus target-probe measurement), mean-removed, built with the same `ZMesh` up-sampling as (1)-(4), and evaluated at the probe position; the per-axis `AXIS`/`SAMPLE_COUNT` calibration is no longer accepted.

## Assumptions & Valid Domain

- The mesh assumes a static bed shape at the probing temperature; thermal bow changes with temperature (`references/materials_mechanics/heated-bed-plate-thermal-warp`).
- Skew correction models pure shear between axes; it does not correct scale error, bowed rails or racking that varies with position.
- Without fade the mesh offset is applied at all heights, reproducing the bed shape on the top surface; with fade, layers between `fade_start` and `fade_end` are scaled in Z by up to $(z_m - z_t)/(z_{\text{end}} - z_{\text{start}})$.
- Lagrange and cardinal up-sampling both pass exactly through the probed points; they differ only between them.

## Simulation Notes (`printsim` / `kalico`)

- Apply transforms in firmware order on the commanded point: skew first, then mesh Z evaluated at the skewed XY (`skew_correction` installs itself in front of the existing move transform); pre-compute the up-sampled table rather than evaluating splines per move, as the firmware does.
- Z motion induced by the mesh is piecewise linear with knots at most every 5 mm of travel (default), so mesh-induced Z speed on a move of XY speed $v$ is about $v\,\partial z_m/\partial s$.

## Worked Example

- **Skew:** the documentation example `SET_SKEW XY=140.4,142.8,99.8` gives $AB = 100.459$ mm, $\cos\angle DAB = -0.016948$ ($\angle DAB = 90.971^\circ$), $k_{xy} = -0.016951$ ($-0.971^\circ$). The point $(100, 100, 0)$ is commanded at $x' = 100 - (-0.016951)(100) = 101.695$ mm.
- **Cardinal vs. Lagrange:** a probed row $z = (0.10, 0.02, -0.05, 0.01, 0.12)$ mm at 40 mm pitch, `mesh_pps: 2`, gives 13 nodes. The two interpolated nodes between the second and third probes are $(-0.0024, -0.0338)$ mm with the cardinal spline at $c = 0.2$, $(-0.0145, -0.0393)$ mm with the 5-point Lagrange polynomial, and $(-0.0033, -0.0267)$ mm by linear interpolation. In the first segment the Lagrange value one third of the way along is $0.0879$ mm against $0.0791$ mm (cardinal) and $0.0733$ mm (linear), showing the end-segment overshoot of the global polynomial.
- **Fade:** `fade_start: 1`, `fade_end: 10`, $z_t = 0.03$ mm, local mesh value $0.12$ mm: adjustment is $0.12$ mm up to $z = 1$, $0.5 \times 0.09 + 0.03 = 0.075$ mm at $z = 5.5$, and $0.03$ mm from $z = 10$.
