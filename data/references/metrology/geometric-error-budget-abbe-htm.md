---
id: references/metrology/geometric-error-budget-abbe-htm
schema_version: 1
record_type: reference
domain: metrology
title: Geometric Error Budget — 21 Rigid-Body Errors, Homogeneous Transformation Matrices, Abbe & Cosine Error
summary: The six error motions of a linear axis and three squareness errors (21 for a three-axis Cartesian machine), the small-angle homogeneous transformation matrix error model, Abbe (offset times angle) and cosine error, arithmetic versus root-sum-square combination of contributors, and the mapping onto a printer's rail error motions at the nozzle offset, XY skew and belt-pitch scale error.
tags:
  - geometric-error
  - error-budget
  - abbe-error
  - cosine-error
  - htm
  - squareness
  - metrology
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "\\delta_x(x), \\delta_y(x), \\delta_z(x), \\varepsilon_x(x), \\varepsilon_y(x), \\varepsilon_z(x)"
    unit: m, rad
    description: Error motions of the X axis at position x - positioning (scale) error, two straightness errors, roll, pitch and yaw
  - symbol: "S_{XY}, S_{ZX}, S_{YZ}"
    unit: rad
    description: Squareness errors between axis pairs (k_xy, k_xz, k_yz in Klipper skew correction)
  - symbol: "\\mathbf{t} = (t_x, t_y, t_z)"
    unit: m
    description: Offset of the functional point (nozzle tip, probe) from the point where the axis error motions are defined
  - symbol: "\\Delta\\mathbf{p}"
    unit: m
    description: Resulting position error of the functional point
  - symbol: "h, \\theta, e_i"
    unit: m, rad, m
    description: Abbe offset, angular error (or misalignment angle for cosine error), and an individual budget contributor resolved along one direction at the functional point
  - symbol: "T, EA"
    unit: N
    description: Belt span tension and belt tensile stiffness per unit strain
constants:
  error_motions_per_linear_axis_count: 6
  squareness_errors_three_axis_count: 3
  geometric_errors_three_axis_total_count: 21
  abbe_error_1_deg_at_1000_mm_offset_mm: 17.45
  cosine_error_at_1_deg_pct: 0.015
  cosine_error_at_10_deg_pct: 1.5
  klipper_common_belt_pitch_mm: 2
  klipper_example_pulley_teeth_count: 20
  klipper_example_rotation_distance_mm: 40
related_ids:
  - references/kinematics/bed-mesh-skew-twist-compensation
  - references/metrology/ballbar-circular-test-diagnostics
  - references/metrology/measurement-uncertainty-gum-monte-carlo
  - references/metrology/toolchanger-kinematic-coupling-repeatability
  - references/materials_mechanics/hertzian-linear-rail-contact
  - references/materials_mechanics/gantry-beam-deflection
  - components/linear_rails/hiwin-mgn12h
  - assemblies/toolheads/voron-stealthburner-cw2-dragon-hf
  - components/belts/gates-2gt-6mm-ll
  - components/pulleys/generic-2gt-20t-6mm-drive-pulley
sources:
  - type: paper
    title: "Zheng, Zhang, Zhao, Li, Long & Feng (2024), Efficient Method for Identifying Key Errors Based on 21-Geometric-Error Measurement of Three Linear Axes of Machine Tools, Applied Sciences 14(7), 2982 (open access, doi 10.3390/app14072982)"
    url: https://mdpi-res.com/d_attachment/applsci/applsci-14-02982/article_deploy/applsci-14-02982.pdf
    accessed: "2026-11-26"
    notes: "Table 1: the 21 geometric errors of three linear axes - per axis a position error, horizontal and vertical straightness, yaw, pitch and roll (for X: delta_x(X), delta_y(X), delta_z(X), eps_z(X), eps_y(X), eps_x(X)), plus squareness S_XY, S_ZX, S_YZ. Eq. (1): volumetric error of a vertical machining centre as a sum of translational errors and angular errors multiplied by the coordinates y and z, with squareness terms y S_XY and z S_XZ. Table 2: measured squareness on one machine, S_XY = 20.59 arcsec (quoted for scale only)."
  - type: paper
    title: "Bhattacharyya, Schmitz, Payne, Choudhury & Schueller (2022), Introducing engineering undergraduates to CNC machine tool error compensation, Advances in Industrial and Manufacturing Engineering 5, 100089 (open access, doi 10.1016/j.aime.2022.100089)"
    url: https://mtrc.utk.edu/wp-content/uploads/sites/45/2022/07/machine-tool-error-compensation.pdf
    accessed: "2026-11-26"
    notes: "Eq. (9): small-angle rotation matrix, independent of rotation order. Eqs. (19)-(21): error HTM of a slide with entries 1, -eps_z, eps_y, delta_x / eps_z, 1, -eps_x, delta_y / -eps_y, eps_x, 1, delta_z, and the general form with frame offsets O_x, O_y, O_z. Eqs. (22)-(25): tool-side and workpiece-side chains and their difference as the correction. Exercise 1: Abbe error = offset x angle (100 mm x 5.7e-5 rad = about 6 um) alongside a 10 um straightness error. Names eps_y yaw and eps_z pitch for its X slide, the reverse of Zheng et al."
  - type: paper
    title: "Wikipedia — Abbe error"
    url: https://en.wikipedia.org/wiki/Abbe_error
    accessed: "2026-11-26"
    notes: "Abbe (sine) error = Abbe offset times the sine of the angular error, epsilon = h sin(theta); example of 1 degree at 1 m giving over 1.745 cm."
  - type: paper
    title: "Wikipedia — Cosine error"
    url: https://en.wikipedia.org/wiki/Cosine_error
    accessed: "2026-11-26"
    notes: "Cosine error arises from the angle between intended and actual measuring direction and multiplies or divides the true value by the cosine of that angle; about 1.5 % at 10 degrees and 0.015 % at 1 degree."
  - type: paper
    title: "JCGM 100:2008, Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM)"
    url: https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
    accessed: "2026-11-26"
    notes: "Eq. (10): uncorrelated contributions combine as the root sum of squares of c_i u(x_i). Clause 5.2.2 Note 1: with all correlation coefficients equal to +1 the combination reduces to the linear sum. Clause 6.3.1 Note: known significant systematic effects should be corrected rather than absorbed into the uncertainty."
  - type: github
    title: "Kalico docs/Rotation_Distance.md and docs/Skew_Correction.md"
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/docs/Rotation_Distance.md
    accessed: "2026-11-26"
    notes: "Read in a local Kalico checkout. Belt axes: rotation_distance = belt_pitch x number of pulley teeth, e.g. a 2 mm belt on a 20-tooth pulley gives 40; the measure-and-trim method is stated to be not accurate enough for x, y, z axes, which should be configured from the hardware. Skew correction is the software remedy for non-square axes."
updated: "2026-11-26"
---

## Overview

A machine axis never moves in a perfect straight line: it carries a small translation and a small rotation that vary along its travel. Treating every moving body as rigid, a linear axis has six such error motions, and the angles between axes add one squareness error per axis pair, so a three-axis Cartesian machine is described by 21 geometric errors. A homogeneous transformation matrix (HTM) model carries those errors through the kinematic chain to the functional point. The central lesson is the Abbe error: an angular error is harmless at the point where it is measured and grows in proportion to the offset between that point and where the work is done. On a printer the functional point is the nozzle tip, which sits well below and in front of the X carriage.

## Governing Equations

### 1. The 21 Geometric Errors
| Error | X axis | Y axis | Z axis |
| :--- | :--- | :--- | :--- |
| Positioning (scale) | $\delta_x(x)$ | $\delta_y(y)$ | $\delta_z(z)$ |
| Straightness (two per axis) | $\delta_y(x),\ \delta_z(x)$ | $\delta_x(y),\ \delta_z(y)$ | $\delta_x(z),\ \delta_y(z)$ |
| Roll | $\varepsilon_x(x)$ | $\varepsilon_y(y)$ | $\varepsilon_z(z)$ |
| Pitch, yaw | $\varepsilon_y(x),\ \varepsilon_z(x)$ | $\varepsilon_x(y),\ \varepsilon_z(y)$ | $\varepsilon_y(z),\ \varepsilon_x(z)$ |
| Squareness | $S_{XY},\ S_{ZX},\ S_{YZ}$ | | |

$3 \times 6 + 3 = 21$. Roll is always the rotation about the direction of travel; which of the other two is called pitch and which yaw depends on the machine layout and differs between the two cited papers.

### 2. Error HTM of One Axis
For small angles the rotation matrix is independent of rotation order, and the actual pose of an X slide is the nominal translation times
$$
\mathbf{E}(x) = \begin{bmatrix} 1 & -\varepsilon_z & \varepsilon_y & \delta_x \\ \varepsilon_z & 1 & -\varepsilon_x & \delta_y \\ -\varepsilon_y & \varepsilon_x & 1 & \delta_z \\ 0 & 0 & 0 & 1 \end{bmatrix}
$$
with all six entries functions of $x$.

### 3. Error at an Offset Point (Abbe Error in Vector Form)
Applying $\mathbf{E}$ to a point at offset $\mathbf{t}$ from the slide reference and subtracting the nominal position gives
$$
\Delta\mathbf{p} = \boldsymbol{\delta} + \boldsymbol{\varepsilon} \times \mathbf{t}
\;=\;
\begin{bmatrix} \delta_x - \varepsilon_z t_y + \varepsilon_y t_z \\ \delta_y + \varepsilon_z t_x - \varepsilon_x t_z \\ \delta_z - \varepsilon_y t_x + \varepsilon_x t_y \end{bmatrix}
$$
The scalar form is the Abbe error $\epsilon = h\sin\theta \approx h\,\theta$ for offset $h$ and angular error $\theta$.

### 4. Kinematic Chain
For a serial chain the pose of the tool is the product of the axis HTMs, $\mathbf{T} = \mathbf{T}_1\mathbf{T}_2\cdots\mathbf{T}_n$, and the position error is the difference between the tool-side and workpiece-side chains. To first order the products of errors vanish and the contributions add:
$$
\Delta\mathbf{p} \approx \sum_i \left[\boldsymbol{\delta}_i + \boldsymbol{\varepsilon}_i \times \mathbf{r}_i\right] + \text{squareness terms}
$$
where $\mathbf{r}_i$ runs from the reference point of axis $i$ to the functional point and therefore includes the travel of every axis stacked on top of it. A squareness error $S_{XY}$ contributes $\Delta x = S_{XY}\,y$ (sign by convention).

### 5. Cosine Error
A length measured along a line inclined at $\theta$ to the intended direction is multiplied or divided by $\cos\theta$, a relative error of $1 - \cos\theta \approx \theta^2/2$. It is second order in the angle, whereas Abbe error is first order.

### 6. Combining Contributors
For contributors $e_i$ resolved along one direction at the functional point:
$$
E_{\text{sum}} = \sum_i |e_i|, \qquad E_{\text{rss}} = \sqrt{\sum_i e_i^2}, \qquad E_{\text{rss}} \le E_{\text{sum}} \le \sqrt{N}\,E_{\text{rss}}
$$
The root-sum-square is the law of propagation of uncertainty for uncorrelated contributors; the arithmetic sum is its limit when every pair is fully correlated ($r = +1$). Errors that are known in sign and magnitude are neither: they add algebraically and should be corrected (skew correction, mesh, rotation distance) rather than budgeted.

### 7. Mapping onto a Printer
- **Rail error motions at the nozzle:** with $\mathbf{t}$ the nozzle offset from the X carriage, section 3 gives the nozzle error directly. Rail pitch and yaw move the nozzle along X through $t_z$ and $t_y$; rail roll moves it along Y through $t_z$ and along Z through $t_y$. The same roll at a probe offset from the nozzle is what axis-twist compensation corrects.
- **XY skew:** $\Delta x = k_{xy}\,y$, removed in firmware by the shear of `references/kinematics/bed-mesh-skew-twist-compensation`.
- **Belt-pitch scale error:** a belt axis travels `rotation_distance` = belt pitch × pulley teeth per motor revolution, so a pitch error is a positioning error $\delta_x(x) = \varepsilon_x\,x$ growing linearly with travel. Since the pulley meters a fixed number of teeth, the pitch of the belt under tension sets the scale, and to first order (derivation) $d\varepsilon_x/dT = 1/EA$.

## Assumptions & Valid Domain

- Rigid bodies and small angles: products of errors are dropped. Load- or acceleration-dependent deflection is not a geometric error and belongs to the compliance models (`references/materials_mechanics/gantry-beam-deflection`, `references/materials_mechanics/hertzian-linear-rail-contact`). The error functions depend on one axis position only; a gantry that racks differently depending on where the toolhead sits violates this.
- The belt-tension sensitivity is a first-order estimate. The tension at which the belt maker defines nominal pitch was not confirmed, so only the change of scale with tension is given, not an absolute scale error. The belt record also notes that its $EA$ is a low-strain secant value and that belt response is non-linear.
- A practice of reporting the mean of the arithmetic and root-sum-square totals is often attributed to machine-design textbooks; it was not confirmed in an opened source and is not used here.
- No rail straightness or angular accuracy figures are tabulated: PrintDB rail records carry none, and the angular inputs in the worked example are unit inputs, not measurements.

## Simulation Notes (`printsim` / `kalico`)

- Represent each axis by six error functions and compose them with the HTM chain, or to first order by the sum in section 4; evaluate at the nozzle tip, not at the carriage. Firmware compensates a subset only: skew correction removes the three squareness terms, bed mesh the Z error over XY, axis-twist compensation the probe-offset Abbe term. Straightness, pitch and yaw errors acting through the nozzle offset in X and Y have no firmware correction.
- Kalico's documentation advises setting `rotation_distance` for belt axes from pitch and tooth count and states that measure-and-trim is not accurate enough for X, Y and Z; a measured scale error therefore points at belt pitch, tension or the measurement itself (cosine error, part shrinkage) rather than at a number to trim. The circular test separates squareness from scale mismatch by the orientation of the ellipse (`references/metrology/ballbar-circular-test-diagnostics`).

## Worked Example

`assemblies/toolheads/voron-stealthburner-cw2-dragon-hf` records the Dragon HF nozzle at $\mathbf{t} = (0, -34, -60)$ mm from the centre of its `components/linear_rails/hiwin-mgn12h` carriage.
- **Abbe terms** for a unit angular error of 100 µrad (20.6 arcsec; for scale, Zheng et al. measured a 20.59 arcsec XY squareness on a machining centre): rail roll $\varepsilon_x$ gives $\Delta y = +6.0$ µm and $\Delta z = -3.4$ µm; pitch $\varepsilon_y$ gives $\Delta x = -6.0$ µm; yaw $\varepsilon_z$ gives $\Delta x = +3.4$ µm. **Squareness** of 100 µrad at $y = 300$ mm: $\Delta x = 30$ µm.
- **Belt scale:** `components/belts/gates-2gt-6mm-ll` has $EA = 16900$ N, so $1/EA = 59.2$ ppm per newton of span tension — 17.8 µm over 300 mm of travel per newton. Its 2.0 mm pitch on the 20-tooth `components/pulleys/generic-2gt-20t-6mm-drive-pulley` gives the nominal 40 mm `rotation_distance`. The Gates general static tension quoted in the belt record, 44.5 N, corresponds to 0.26 % strain from slack.
- **Budget** in X at $(300, 300)$ mm from the four terms 6.0, 3.4, 30 and 17.8 µm (1 N of tension change): arithmetic sum 57.2 µm, root-sum-square 35.5 µm.
- **Cosine error:** a caliper inclined $2^\circ$ on a 100 mm part reads $100/\cos 2^\circ$, 61 µm long (0.061 %) — larger than any Abbe term above, so the measurement set-up belongs in the budget.
- **Check against the cited exercise:** a 250 mm steel cantilever ($25 \times 50$ mm section, $E = 210$ GPa) under 100 N has end slope $PL^2/2EI = 5.7 \times 10^{-5}$ rad and deflection 9.5 µm; at a 100 mm offset the Abbe error is 5.7 µm.
