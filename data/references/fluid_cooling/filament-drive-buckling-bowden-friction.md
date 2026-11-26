---
id: references/fluid_cooling/filament-drive-buckling-bowden-friction
schema_version: 1
record_type: reference
domain: fluid_cooling
title: Filament Drive Mechanics — Grip Limit, Column Buckling of Unsupported Filament & Bowden Tube Friction/Backlash
summary: Shear-limited drive-gear traction, Euler buckling of the filament column between drive gear and heat break for rigid and flexible filament, capstan friction amplification in a curved Bowden tube, and clearance plus elastic backlash that set retraction length.
tags:
  - extruder
  - filament
  - buckling
  - bowden
  - friction
  - retraction
  - tpu
  - printsim
  - kalico
verification: calculated
used_by:
  - printsim
  - kalico
variables:
  - symbol: "F_{\\text{push}}"
    unit: N
    description: Axial filament force demanded by the hotend (defined in pressure-advance-extruder-flow)
  - symbol: "F_{\\text{grip}}"
    unit: N
    description: Maximum axial force the drive gear can transmit before the filament surface shears (grinding)
  - symbol: "\\tau_s, A_t"
    unit: "Pa, m^2"
    description: Filament shear strength and tooth-engaged traction area
  - symbol: "E, I"
    unit: "Pa, m^4"
    description: Filament Young's modulus and second moment of area pi*d_f^4/64
  - symbol: "L_u, K"
    unit: "m, dimensionless"
    description: Unsupported filament length and column effective-length factor
  - symbol: "\\mu, \\varphi"
    unit: "dimensionless, rad"
    description: Filament-to-tube friction coefficient and total swept bend angle of the Bowden path
  - symbol: "c"
    unit: m
    description: Diametral clearance between Bowden tube bore and filament
constants:
  column_k_pinned_pinned_ratio: 1.0
  column_k_fixed_fixed_ratio: 0.5
  column_k_fixed_pinned_ratio: 0.699
  column_k_fixed_free_ratio: 2.0
  pinch_wheel_max_force_reported_n: 59
related_ids:
  - references/dynamics/pressure-advance-extruder-flow
  - references/thermal/polymer-extrusion-rheology-graetz
  - materials/generic-pla
  - materials/generic-tpu-95a
  - components/extruders/voron-clockwork-2
  - references/thermal/heat-break-heatsink-conduction-fin
  - references/electromechanical/stepper-microstepping-physics
sources:
  - type: paper
    title: Euler's critical load (Wikipedia)
    url: https://en.wikipedia.org/wiki/Euler%27s_critical_load
    accessed: "2026-11-26"
    notes: P_cr = pi^2 E I/(K L)^2, model assumptions, and the validity condition that the critical stress stays below yield.
  - type: paper
    title: Buckling (Wikipedia) — column effective length factors
    url: https://en.wikipedia.org/wiki/Buckling
    accessed: "2026-11-26"
    notes: K = 1.0 pinned-pinned, 0.50 fixed-fixed, about 0.699 fixed-pinned, 2.0 fixed-free.
  - type: paper
    title: Capstan equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Capstan_equation
    accessed: "2026-11-26"
    notes: T_load = T_hold * exp(mu*phi); gain independent of bend radius; tabulated factors.
  - type: paper
    title: Go & Hart (2017), Fast Desktop-Scale Extrusion Additive Manufacturing (arXiv 1709.05918)
    url: https://arxiv.org/abs/1709.05918
    accessed: "2026-11-26"
    notes: Section 2.1 — pinch-wheel force capability is limited by the depth of the grooves the drive wheel imprints, which sets the traction area; traction is lost when the required force exceeds the polymer shear strength over that area; 59 N quoted as the measured maximum of a conventional pinch-wheel extruder (their ref. 9); ABS tensile strength 37 MPa used in their thread-shear estimate.
updated: "2026-11-26"
---

## Overview

`references/dynamics/pressure-advance-extruder-flow` defines the push force $F_{\text{push}}$ the hotend demands and the motor torque needed to supply it. Three mechanical limits sit between the motor and the melt and are not covered there: the drive gear can strip the filament surface, the unsupported filament can buckle sideways, and in a Bowden layout tube friction and slack absorb force and motion. With flexible filament or long Bowden paths these limits can bind well before motor torque does. Except where a source is cited, the relations below are first-principles derivations and have not been validated against filament measurements.

## Governing Equations

### 1. Drive-Gear Grip Limit (Grinding)
A toothed drive wheel transmits force through the notches it presses into the filament. Traction is lost when the axial force exceeds the filament's shear strength over the engaged area:
$$
F_{\text{grip}} = \tau_s\,A_t, \qquad \text{requirement:}\quad F_{\text{push}} + F_{\text{friction}} < F_{\text{grip}}
$$
$A_t$ grows with tooth penetration depth (idler preload), tooth count in contact, and dual-gear drive. Once exceeded, the teeth mill a flat into the filament, $A_t$ collapses, and feeding stops.

### 2. Euler Buckling of the Unsupported Column
For a solid round filament, $I = \pi d_f^4/64$, and an unsupported length $L_u$ between the drive-gear nip and the next guide:
$$
P_{cr} = \frac{\pi^2 E I}{(K L_u)^2} = \frac{\pi^3 E\,d_f^4}{64\,(K L_u)^2}, \qquad
L_{cr}(F) = \frac{\pi}{K}\sqrt{\frac{E I}{F}}
$$
$K = 1$ for pinned ends (conservative for a filament leaving a gear nip), $0.699$ fixed–pinned, $0.5$ fixed–fixed. Buckling load scales as $d_f^4$: 2.85 mm filament carries $(2.85/1.75)^4 = 7.0$ times the load of 1.75 mm at equal modulus and gap.

### 3. Validity Bound of the Euler Result
The Euler load only applies while the column stays elastic:
$$
\sigma_{cr} = \frac{P_{cr}}{A_f} < \sigma_y
$$
For short gaps in rigid filament this fails; the filament then yields or the grip limit of Section 1 is reached first.

### 4. Bowden Tube Friction (Capstan Form)
For a flexible member dragged around a total swept angle $\varphi$ with friction coefficient $\mu$, the force at the driving end exceeds the force delivered at the far end by
$$
F_{\text{extruder}} = F_{\text{hotend}}\,e^{\mu\varphi}
$$
independent of bend radius. The same factor attenuates retraction force in the reverse direction, so the relation between extruder force and hotend force is hysteretic: on reversal the extruder force must swing through the band $F_{\text{hotend}}\,e^{\pm\mu\varphi}$ before the far end moves.

### 5. Clearance and Elastic Backlash (derived)
Under push the filament rides the outside of each bend and under pull the inside; with diametral clearance $c = d_{\text{tube}} - d_f$ the path length differs by
$$
\Delta L_{\text{slack}} = \varphi\,c
$$
The filament column of length $L_B$ also compresses elastically:
$$
\Delta L_{\text{el}} = \frac{F\,L_B}{E\,A_f}
$$
A retraction must take up $\Delta L_{\text{slack}} + \Delta L_{\text{el}}$ at the extruder before any motion reaches the melt. The elastic term is the filament-compression part of the compliance that pressure advance compensates.

## Assumptions & Valid Domain

- Section 1 is a qualitative limit model from Go & Hart; $\tau_s$ and $A_t$ for a given gear and filament are not tabulated here, and warm filament near the drive (heat creep, heated chambers) lowers $\tau_s$.
- Euler buckling assumes a perfectly straight, centrally loaded, elastic column. Filament carries spool curvature and gear-induced eccentricity, so real collapse occurs below $P_{cr}$. Inside a close-fitting guide the filament cannot deflect freely; the free-column result then no longer applies and wall contact (extra friction) takes its place.
- The modulus must be the filament's value at the drive-zone temperature and for the specific grade; the worked example uses the single room-temperature values stored in the material records.
- The capstan equation is derived for a member in tension; applying it to a pushed filament ignores bending stiffness and the tendency of a compressed filament to press on the tube wall even in straight runs. Treat it as a lower estimate of push-side friction. No filament-on-PTFE friction coefficient was sourced; $\mu$ is an input.

## Simulation Notes (`printsim` / `kalico`)

- Evaluate all three limits against the peak $F_{\text{push}}$, which occurs during pressure-advance acceleration spikes, not steady extrusion.
- For flexible filament the binding constraint is $L_u$: use the measured gap between gear nip and the first constraining bore from the extruder CAD, not the nominal filament-path length.
- Model Bowden retraction as a dead-band of width $\Delta L_{\text{slack}}$ in series with a spring of stiffness $E A_f/L_B$ and a Coulomb element scaled by $e^{\mu\varphi}$; this is consistent in direction with the longer retraction distances and larger pressure-advance constants quoted for Bowden machines in the pressure-advance file.

## Worked Example

1.75 mm filament: $A_f = 2.405\ \text{mm}^2$, $I = \pi \times 1.75^4/64 = 0.4604\ \text{mm}^4$. Moduli from `materials/generic-pla` (3500 MPa) and `materials/generic-tpu-95a` (26 MPa); pinned ends ($K = 1$).
- PLA: $EI = 1611\ \text{N·mm}^2$. At $L_u = 10\ \text{mm}$, $P_{cr} = \pi^2 \times 1611/100 = 159\ \text{N}$, but $\sigma_{cr} = 66\ \text{MPa}$ exceeds, for comparison, the $37\ \text{MPa}$ tensile strength Go & Hart quote for ABS, so by Section 3 the Euler value is not attainable and elastic buckling is not the governing limit at this gap. At $L_u = 20\ \text{mm}$, $P_{cr} = 39.8\ \text{N}$. A $60\ \text{N}$ push tolerates up to $L_{cr} = \pi\sqrt{1611/60} = 16.3\ \text{mm}$ of free filament.
- TPU 95A: $EI = 11.97\ \text{N·mm}^2$. $P_{cr} = 1.18\ \text{N}$ at $10\ \text{mm}$, $4.7\ \text{N}$ at $5\ \text{mm}$, $13.1\ \text{N}$ at $3\ \text{mm}$. A $10\ \text{N}$ push needs $L_u < \pi\sqrt{11.97/10} = 3.4\ \text{mm}$ — the reason flexible filament requires a fully constrained path right up to the gear nip.
- Grip: the reported $59\ \text{N}$ pinch-wheel limit corresponds to $A_t = 59/37 = 1.6\ \text{mm}^2$ if $\tau_s$ were as high as the $37\ \text{MPa}$ ABS tensile strength; since shear strength is lower, the real engaged area is larger.
- Bowden, $\varphi = \pi$ (180° of total bend): friction factor $e^{\mu\pi} = 1.37$, $1.87$, $2.57$ for $\mu = 0.1$, $0.2$, $0.3$. Slack with a 1.9 mm bore: $\pi \times 0.15 = 0.47\ \text{mm}$; with a 2.0 mm bore: $0.79\ \text{mm}$. Elastic compression of $500\ \text{mm}$ of PLA at $20\ \text{N}$: $20 \times 500/(3500 \times 2.405) = 1.19\ \text{mm}$; the same column in TPU 95A would compress $160\ \text{mm}$, which is why soft filament is not printable through a long Bowden path.
