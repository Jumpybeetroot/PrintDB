---
id: references/kinematics/arc-segmentation-chordal-error
schema_version: 1
record_type: reference
domain: kinematics
title: Arc (G2/G3) Segmentation, Chordal Error & Junction-Speed Interaction
summary: How Klipper/Kalico gcode_arcs and Marlin split G2/G3 arcs into chords, the chord-error (sagitta) relations between tolerance, segment length and radius, slicer arc-fitting tolerances, and how chord length sets Klipper's junction and centripetal speed limits on curves.
tags:
  - kinematics
  - arcs
  - g2-g3
  - chordal-error
  - junction-deviation
  - arc-fitting
  - printsim
  - kalico
verification: calculated
used_by:
  - printsim
  - kalico
variables:
  - symbol: "R"
    unit: mm
    description: Arc radius
  - symbol: "\\Theta"
    unit: rad
    description: Total angular travel of the arc
  - symbol: "N"
    unit: dimensionless
    description: Number of linear segments the arc is split into
  - symbol: "\\phi"
    unit: rad
    description: Angular step per segment, Theta / N; also the direction change between consecutive chords
  - symbol: "\\ell"
    unit: mm
    description: Chord (segment) length
  - symbol: "e"
    unit: mm
    description: Chordal error (sagitta), maximum gap between chord and true arc
  - symbol: "v_{\\text{scv}}, a"
    unit: mm/s, mm/s^2
    description: Klipper square_corner_velocity and move acceleration
  - symbol: "\\delta_j"
    unit: mm
    description: Klipper junction deviation, v_scv^2 (sqrt(2) - 1) / a
constants:
  klipper_gcode_arcs_default_resolution_mm: 1.0
  klipper_default_square_corner_velocity_mm_per_s: 5.0
  marlin_min_arc_segment_mm: 0.1
  marlin_max_arc_segment_mm: 1.0
  marlin_min_circle_segments: 72
  arcwelder_default_resolution_mm: 0.05
  orcaslicer_default_resolution_mm: 0.01
related_ids:
  - references/kinematics/motion-planning-junction-deviation
  - references/kinematics/corexy-motion
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/fluid_cooling/bead-geometry-volumetric-flow
sources:
  - type: github
    title: Klipper arc support (klippy/extras/gcode_arcs.py) - planArc segment count and point generation
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/gcode_arcs.py
    accessed: "2026-11-26"
    notes: Kalico main klippy/extras/gcode_arcs.py (also fetched) uses the same segment formula and 1 mm default.
  - type: github
    title: Klipper Config Reference - gcode_arcs resolution
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
  - type: github
    title: Klipper toolhead look-ahead (klippy/toolhead.py) - Move.calc_junction, _calc_junction_deviation
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/toolhead.py
    accessed: "2026-11-26"
    notes: Kalico main klippy/toolhead.py calc_junction (also fetched) has the same junction-deviation and centripetal terms.
  - type: github
    title: Marlin G2_G3.cpp - plan_arc segment count rules
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/src/gcode/motion/G2_G3.cpp
    accessed: "2026-11-26"
  - type: github
    title: Marlin Configuration_adv.h - ARC_SUPPORT defaults (MIN/MAX_ARC_SEGMENT_MM, MIN_CIRCLE_SEGMENTS)
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/Configuration_adv.h
    accessed: "2026-11-26"
  - type: github
    title: Marlin planner.cpp - HINTS_CURVE_RADIUS junction speed for arc segments
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/src/module/planner.cpp
    accessed: "2026-11-26"
  - type: slicer
    title: ArcWelderLib readme - resolution (maximum path deviation), firmware compensation options
    url: https://raw.githubusercontent.com/FormerLurker/ArcWelderLib/master/readme.md
    accessed: "2026-11-26"
  - type: slicer
    title: OrcaSlicer PrintConfig.cpp - enable_arc_fitting and resolution option definitions
    url: https://raw.githubusercontent.com/SoftFever/OrcaSlicer/main/src/libslic3r/PrintConfig.cpp
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Printer firmware does not interpolate true circles: a G2/G3 arc is converted to a chain of straight chords which then pass through the normal look-ahead planner. Two things follow. Geometrically, each chord cuts inside the arc by the sagitta. Dynamically, the planner sees a polygon and limits speed at every vertex, so the chord length chosen by the firmware (or by the slicer, when it emits short G1 moves instead of arcs) directly sets how fast a curve can be traversed. The chord-geometry relations are elementary derivations; firmware behaviour is taken from source.

## Governing Equations

### 1. Klipper / Kalico `gcode_arcs` Segmentation
For angular travel $\Theta$ and optional helical travel $\Delta h$ along the third axis:
$$
L = \sqrt{(R\,\Theta)^2 + \Delta h^2},\qquad
N = \max\!\left(1,\ \left\lfloor \frac{L}{\texttt{resolution}} \right\rfloor\right),\qquad
\phi = \frac{\Theta}{N}
$$
Segment end points lie on the true circle (inscribed polygon), the last one snapped to the commanded target; `resolution` defaults to 1 mm. Arcs shorter than `resolution` become a single line. Only I/J/K centre form in absolute mode is accepted (no `R` form).

### 2. Chord Length and Chordal Error
$$
\ell = 2R\sin\frac{\phi}{2},\qquad
e = R\left(1 - \cos\frac{\phi}{2}\right) = R - \sqrt{R^2 - \frac{\ell^2}{4}} \approx \frac{\ell^2}{8R}
$$
Inverse relations for a target tolerance $e$:
$$
\ell = 2\sqrt{2Re - e^2},\qquad N_{360^\circ} = \frac{\pi}{\arccos(1 - e/R)}
$$
The mean inward deviation along a chord is $\tfrac23 e$ and the polygon perimeter is $2NR\sin(\pi/N)$, i.e. short of $2\pi R$ by a factor $\approx 1 - \pi^2/(6N^2)$.

### 3. Other Segmentation Rules
- **Marlin** (`ARC_SUPPORT` defaults): nominal segment length `MAX_ARC_SEGMENT_MM` 1.0 mm, with at least `MIN_CIRCLE_SEGMENTS` 72 per full circle pro rata ($\phi \le 5^\circ$, so $e \le R(1 - \cos 2.5^\circ) = 9.5\times10^{-4} R$), unless that would make segments shorter than `MIN_ARC_SEGMENT_MM` 0.1 mm, in which case the 0.1 mm floor wins (below $R \approx 1.15$ mm).
- **ArcWelder** (G1 to G2/G3 post-processor): default `resolution` 0.05 mm, documented as a path deviation of $\pm 0.025$ mm.
- **OrcaSlicer**: arcs on walls and surfaces are fitted within the `resolution` setting (default 0.01 mm); its option text recommends disabling arc fitting for Klipper because Klipper splits arcs back into line segments.

### 4. Klipper Junction Limits on a Chord Chain
For consecutive moves whose directions differ by $\phi$, Klipper's `calc_junction` applies (in addition to the usual look-ahead limits) two bounds, written here in terms of $\phi$ (its internal half-angle is $\theta/2 = \pi/2 - \phi/2$):
$$
v_{\text{jd}}^2 = a\,\delta_j\,\frac{\cos(\phi/2)}{1 - \cos(\phi/2)},\qquad \delta_j = \frac{v_{\text{scv}}^2(\sqrt2 - 1)}{a}
$$
$$
v_{\text{cent}}^2 = \tfrac12\,\ell\,a\,\cot\frac{\phi}{2}\quad\text{(evaluated for both adjacent moves)}
$$
For equal chords on a circle, substituting $\ell = 2R\sin(\phi/2)$ gives the exact centripetal limit of the underlying arc:
$$
v_{\text{cent}}^2 = a\,R\,\cos\frac{\phi}{2} \;\to\; aR
$$
and for small $\phi \approx \ell/R$ the junction-deviation bound becomes
$$
v_{\text{jd}} \approx \sqrt{8(\sqrt2 - 1)}\;v_{\text{scv}}\,\frac{R}{\ell} = 1.820\,v_{\text{scv}}\,\frac{R}{\ell}
$$
The two are equal at the crossover chord length
$$
\ell^* = 1.820\,v_{\text{scv}}\sqrt{\frac{R}{a}}
$$
Chords longer than $\ell^*$ are limited by junction deviation (slower than the arc physically requires); chords shorter than $\ell^*$ are limited by $\sqrt{aR}$.

### 5. Marlin Arc Junctions
When built with the `HINTS_CURVE_RADIUS` conditional, Marlin's planner bypasses the angle-based formula for arc segments and uses $v_{\max}^2 = a_{\text{junction}}\,R$ directly from the known arc radius, so its arc speed does not depend on segment length.

## Assumptions & Valid Domain

- Planar circular arcs with uniform segmentation; for helical arcs Klipper counts segments on the 3D path length but (2) applies to the planar projection.
- (4) assumes all chords share one acceleration and that neither `max_velocity`, the per-move $v^2 \le v_j^2 + 2a\ell$ ramps, nor `minimum_cruise_ratio` bind first.
- Slicer-side tolerances describe the fit of an arc to the slicer's own polyline, which already approximates the model; errors add.
- Input shaping smooths the commanded polygon further; the chordal error here is the commanded-path error only.

## Simulation Notes (`printsim` / `kalico`)

- Expand G2/G3 with rule (1) before planning; planning on the ideal arc overestimates Klipper's cornering speed whenever $\ell > \ell^*$.
- With the default 1 mm resolution $\ell^* < 1$ mm for all $R < 121$ mm at $v_{\text{scv}} = 5$ mm/s, $a = 10\,000$ mm/s² (from $\ell^* = 1.820 \times 5\sqrt{R/a}$), so default-resolution arcs are junction-deviation limited across typical print radii; reducing `resolution` towards $\ell^*$ restores the $\sqrt{aR}$ limit at the cost of more moves.
- Short G1 segments from a slicer behave identically: the same $R/\ell$ scaling explains why coarse curve tessellation slows Klipper on curved walls.

## Worked Example

Quarter circle, $R = 10$ mm ($L = 15.708$ mm), $v_{\text{scv}} = 5$ mm/s, $a = 10\,000$ mm/s² ($\delta_j = 1.036\times10^{-3}$ mm), $\sqrt{aR} = 316.2$ mm/s:

| `resolution` (mm) | $N$ | $\phi$ (deg) | $\ell$ (mm) | $e$ (um) | $v_{\text{jd}}$ (mm/s) | $v_{\text{cent}}$ (mm/s) | governing |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1.0 | 15 | 6.000 | 1.0467 | 13.7 | 86.9 | 316.0 | junction deviation |
| 0.5 | 31 | 2.903 | 0.5067 | 3.21 | 179.6 | 316.2 | junction deviation |
| 0.1 | 157 | 0.573 | 0.1001 | 0.125 | 909.7 | 316.2 | centripetal |

- Crossover: $\ell^* = 1.820 \times 5 \times \sqrt{10 / 10\,000} = 0.288$ mm.
- At 1 mm resolution the small-angle estimate gives $1.820 \times 5 \times 10 / 1.0467 = 87.0$ mm/s against the exact 86.9 mm/s; the mid-segment peak allowed by acceleration alone is $\sqrt{86.9^2 + 10\,000 \times 1.0467} = 134$ mm/s.
- Tolerance view: holding $e = 0.025$ mm at $R = 10$ mm needs $\ell \le 1.413$ mm (44.4 segments per circle); $e = 0.01$ mm needs $\ell \le 0.894$ mm (70.2 segments). Marlin's 72-segment minimum gives $\ell = 0.872$ mm and $e = 9.5$ um at this radius.
