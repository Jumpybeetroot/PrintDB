---
id: references/fluid_cooling/bead-geometry-volumetric-flow
schema_version: 1
record_type: reference
domain: fluid_cooling
title: Slicer Bead Cross-Section, Line Spacing & Volumetric Flow Bookkeeping (E-axis, rotation_distance, Max Print Speed)
summary: The rounded-rectangle extrusion cross-section and line spacing implemented in Slic3r/PrusaSlicer/OrcaSlicer Flow.cpp, bridge threads, conversion from path length to E-axis filament length, Klipper rotation_distance and cross-section limits, and the volumetric-flow to print-speed conversion.
tags:
  - extrusion
  - slicer
  - volumetric-flow
  - line-width
  - rotation-distance
  - extruder
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "w, h"
    unit: mm
    description: Extrusion (line) width and layer height
  - symbol: "A_{\\text{bead}}"
    unit: mm^2
    description: Bead cross-sectional area, equal to deposited volume per mm of toolhead travel (mm3_per_mm)
  - symbol: "s"
    unit: mm
    description: Centreline spacing between adjacent parallel lines
  - symbol: "d_f, A_f"
    unit: "mm, mm^2"
    description: Filament diameter and filament cross-sectional area pi*d_f^2/4
  - symbol: "d_n"
    unit: mm
    description: Nozzle orifice diameter
  - symbol: "e"
    unit: mm/mm
    description: Filament length fed per mm of toolhead travel
  - symbol: "\\dot{V}"
    unit: mm^3/s
    description: Volumetric extrusion rate
  - symbol: "v"
    unit: mm/s
    description: Toolhead speed along the extrusion path
constants:
  bridge_extra_spacing_mm: 0.05
  auto_extrusion_width_nozzle_multiple_ratio: 1.125
  klipper_default_max_extrude_cross_section_nozzle_sq_multiple_ratio: 4.0
  rounded_end_area_deficit_factor_ratio: 0.2146
related_ids:
  - references/dynamics/pressure-advance-extruder-flow
  - references/thermal/polymer-extrusion-rheology-graetz
  - references/thermal/hotend-lumped-thermal-model
  - components/extruders/voron-clockwork-2
  - references/kinematics/arc-segmentation-chordal-error
  - references/thermal/road-cooling-interlayer-healing
sources:
  - type: slicer
    title: OrcaSlicer src/libslic3r/Flow.cpp and Flow.hpp (main branch)
    url: https://raw.githubusercontent.com/SoftFever/OrcaSlicer/main/src/libslic3r/Flow.cpp
    accessed: "2026-11-26"
    notes: Flow::mm3_per_mm() = h*(w - h*(1 - 0.25*PI)) for normal extrusions and w^2*0.25*PI for bridges; rounded_rectangle_extrusion_spacing = w - h*(1 - 0.25*PI); bridge_extrusion_spacing = dmr + BRIDGE_EXTRA_SPACING (0.05, Flow.hpp); auto_extrusion_width = 1.125*nozzle (1.0*nozzle for support and top solid infill).
  - type: slicer
    title: PrusaSlicer src/libslic3r/Flow.cpp (tag version_2.9.2)
    url: https://raw.githubusercontent.com/prusa3d/PrusaSlicer/version_2.9.2/src/libslic3r/Flow.cpp
    accessed: "2026-11-26"
    notes: Identical rounded_rectangle_extrusion_spacing and mm3_per_mm expressions; BRIDGE_EXTRA_SPACING 0.05 in Flow.hpp.
  - type: slicer
    title: Slic3r xs/src/libslic3r/Flow.cpp and Flow.hpp (master)
    url: https://raw.githubusercontent.com/slic3r/Slic3r/master/xs/src/libslic3r/Flow.cpp
    accessed: "2026-11-26"
    notes: Original form mm3_per_mm = w*h + h^2/4*(PI - 4); spacing = w - OVERLAP_FACTOR*h*(1 - PI/4) with OVERLAP_FACTOR = 1.0; legacy auto width from matching nozzle exit speed to feed rate.
  - type: slicer
    title: OrcaSlicer src/libslic3r/Extruder.hpp / Extruder.cpp and GCode.cpp (main branch)
    url: https://raw.githubusercontent.com/SoftFever/OrcaSlicer/main/src/libslic3r/Extruder.hpp
    accessed: "2026-11-26"
    notes: filament_crossection = d^2*0.25*PI; e_per_mm3 = filament_flow_ratio / filament_crossection; e_per_mm = mm3_per_mm * e_per_mm3. GCode.cpp caps speed = min(speed, max_volumetric_speed / mm3_per_mm).
  - type: github
    title: Klipper docs — Rotation distance
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Rotation_Distance.md
    accessed: "2026-11-26"
    notes: rotation_distance = full_steps_per_rotation * microsteps / steps_per_mm; extruder initial estimate = hob diameter * 3.14; calibration by measured/requested extrude distance; gear_ratio handling.
  - type: github
    title: Klipper klippy/kinematics/extruder.py
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/kinematics/extruder.py
    accessed: "2026-11-26"
    notes: filament_area = pi*(d/2)^2; default max_extrude_cross_section = 4 * nozzle_diameter^2; moves exceeding max_extrude_ratio = max_cross_section / filament_area are rejected.
updated: "2026-11-26"
---

## Overview

Every flow quantity a simulator needs — volumetric rate, filament feed velocity, extruder step rate, the speed at which a hotend's flow limit is reached — follows from one geometric assumption made in the slicer: the shape of the deposited bead. Slic3r and the descendants whose source was read for this file (PrusaSlicer, OrcaSlicer) use a rectangle with semicircular ends.

## Governing Equations

### 1. Bead Cross-Section (Rounded Rectangle)
A bead of width $w$ and height $h$ is a rectangle of width $w - h$ capped by two semicircles of radius $h/2$:
$$
A_{\text{bead}} = (w - h)\,h + \pi\left(\frac{h}{2}\right)^2 = h\left[w - h\left(1 - \frac{\pi}{4}\right)\right] \approx h\,(w - 0.2146\,h)
$$
This is `Flow::mm3_per_mm()`: cubic millimetres deposited per millimetre of travel. It requires $w \ge h$.

### 2. Line Spacing
Adjacent lines are placed so that the rounded ends overlap just enough for the total deposited area to fill the layer exactly:
$$
s = w - h\left(1 - \frac{\pi}{4}\right), \qquad A_{\text{bead}} = s\,h
$$
so the overlap between neighbouring beads is $w - s = 0.2146\,h$. (Slic3r writes the same expression with an `OVERLAP_FACTOR` of 1.0.)

### 3. Bridges
Unsupported bridge threads are modelled as circular with diameter $d_b$ and a small air gap:
$$
A_{\text{bridge}} = \frac{\pi d_b^2}{4}, \qquad s_{\text{bridge}} = d_b + 0.05\ \text{mm}
$$

### 4. Path Length to Filament Length (E Axis)
With filament area $A_f = \pi d_f^2/4$ and the filament flow ratio $k_{\text{flow}}$:
$$
e = \frac{k_{\text{flow}}\,A_{\text{bead}}}{A_f}, \qquad \Delta E = e\,\Delta L_{\text{path}}
$$

### 5. Volumetric Flow and Speed Limit
$$
\dot{V} = A_{\text{bead}}\,v, \qquad v_{\max} = \frac{\dot{V}_{\max}}{A_{\text{bead}}}, \qquad \dot{e} = \frac{\dot{V}}{A_f}
$$
The slicer applies $v_{\max}$ as a cap on the requested feature speed (the filament maximum volumetric speed setting).

### 6. Firmware Side — Klipper `rotation_distance`
`rotation_distance` is the filament length moved per full rotation of the driven shaft:
$$
\text{rotation\_distance} = \frac{\text{full\_steps\_per\_rotation} \times \text{microsteps}}{\text{steps\_per\_mm}} \approx \pi\,d_{\text{hob}}
$$
With a `gear_ratio` $G$ the motor turns $G$ times per shaft rotation, so microsteps per mm of filament are $\text{full\_steps} \times \text{microsteps} \times G / \text{rotation\_distance}$. Calibration rescales by $\text{actual}/\text{requested}$ extruded length. Klipper also rejects extrusion moves whose implied cross-section exceeds `max_extrude_cross_section`, default $4\,d_n^2$.

## Assumptions & Valid Domain

- The rounded rectangle is a bookkeeping model, not a measurement of the solidified bead: real beads are squashed asymmetrically by the nozzle face and the previous layer, and die swell or under-extrusion change the true shape. Volume conservation is what the model guarantees, not edge geometry.
- $k_{\text{flow}}$ covers only the per-filament ratio. OrcaSlicer multiplies further per-feature flow ratios (top surface, bridge, wall, overhang) into the same volume term before the speed cap is applied.
- The automatic width $1.125\,d_n$ is a default for an unset width in the current code; legacy Slic3r instead derived width from matching nozzle exit speed to feed rate, so old profiles differ.
- `rotation_distance` from hob diameter is an initial estimate: effective drive radius depends on how deeply the teeth bite into the filament, so the measure-and-trim calibration governs.

## Simulation Notes (`printsim` / `kalico`)

- Feed `printsim` with $A_{\text{bead}}$, not $w\,h$: the plain rectangle overstates volume by $0.2146\,h/(w - 0.2146\,h)$, about 10 percent at common width-to-height ratios.
- $\dot{e} = \dot{V}/A_f$ is the $\dot{e}$ of `references/dynamics/pressure-advance-extruder-flow`; $\dot{V}$ is the load term in `references/thermal/hotend-lumped-thermal-model`.
- Volumetric flow at fixed speed changes with every width or layer-height change (first layer, variable layer height, thick infill), so flow-limited speed must be evaluated per feature, not per print.

## Worked Example

$w = 0.45\ \text{mm}$, $h = 0.20\ \text{mm}$, $d_f = 1.75\ \text{mm}$, $k_{\text{flow}} = 1$, hotend limit $\dot{V}_{\max} = 24\ \text{mm}^3/\text{s}$, `components/extruders/voron-clockwork-2` (`rotation_distance` 22.6789511, gear ratio 50:10, 200 full steps, 16 microsteps):
- $A_{\text{bead}} = 0.20\,(0.45 - 0.2146 \times 0.20) = 0.0814\ \text{mm}^2$; spacing $s = 0.4071\ \text{mm}$; the rectangle $w h = 0.090\ \text{mm}^2$ would overstate by 10.5 percent.
- $A_f = \pi \times 1.75^2/4 = 2.4053\ \text{mm}^2$; $e = 0.0814/2.4053 = 0.03385\ \text{mm}$ of filament per mm of travel.
- $v_{\max} = 24/0.0814 = 295\ \text{mm/s}$; filament feed $\dot{e} = 24/2.4053 = 9.98\ \text{mm/s}$.
- Microsteps per mm of filament: $200 \times 16 \times 5/22.6789511 = 705.5$, so the extruder driver runs at $705.5 \times 9.98 \approx 7040$ microsteps/s; $\pi d_{\text{hob}} = 22.68$ implies an effective hob diameter of $7.22\ \text{mm}$.
- Klipper check for a 0.4 mm nozzle: $4 \times 0.4^2 = 0.64\ \text{mm}^2 \gg 0.0814\ \text{mm}^2$, so the move is accepted. A bridge thread of $d_b = 0.4\ \text{mm}$ carries $0.1257\ \text{mm}^2$.
