---
id: references/materials_mechanics/timing-belt-drive-statics
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Timing Belt Drive Statics & Selection (Pitch Diameter, Span Tensions, Ratcheting, Idler Limits)
summary: Pitch diameter from tooth count, effective versus static tension, tight and slack span forces, shaft load, teeth-in-mesh derating, the static tension needed to avoid tooth jump, and minimum sprocket and idler sizes for 2 mm pitch GT belts from the Gates design manual.
tags:
  - belt
  - gt2
  - belt-tension
  - ratcheting
  - teeth-in-mesh
  - idler
  - pulley
  - corexy
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "p, N"
    unit: "m, dimensionless"
    description: Belt pitch and number of sprocket grooves
  - symbol: "d_p"
    unit: m
    description: Sprocket pitch diameter
  - symbol: "Q"
    unit: N*m
    description: Torque at the driving sprocket (peak motor torque for ratcheting checks)
  - symbol: "T_e"
    unit: N
    description: Effective (transmitted) tension, tight-side minus slack-side tension
  - symbol: "T_T, T_S"
    unit: N
    description: Tight-side and slack-side span tensions under load
  - symbol: "T_{st}"
    unit: N
    description: Static (installation) tension per span
  - symbol: "\\theta"
    unit: rad
    description: Belt wrap angle on a sprocket or idler
  - symbol: "z_m"
    unit: dimensionless
    description: Whole number of belt teeth in mesh on the smaller sprocket
constants:
  gates_static_tension_torque_coeff_ratio: 1.21
  gates_tight_side_coeff_ratio: 2.286
  gates_slack_side_coeff_ratio: 0.285
  gates_design_tension_ratio: 8.0
  gates_min_teeth_in_mesh_ratio: 6.0
  gates_torque_derate_per_missing_tooth_pct: 20.0
  gates_min_wrap_angle_deg: 60.0
  gates_2mgt_4mm_min_static_tension_n: 6.2
  gates_2mgt_6mm_min_static_tension_n: 9.3
  gates_2mgt_9mm_min_static_tension_n: 14.2
  gates_2mgt_12mm_min_static_tension_n: 18.7
  gates_2mgt_4mm_general_static_tension_n: 26.7
  gates_2mgt_6mm_general_static_tension_n: 44.5
  gates_2mgt_9mm_general_static_tension_n: 75.6
  gates_2mgt_12mm_general_static_tension_n: 106.8
  gates_registration_tension_multiplier_min_ratio: 1.5
  gates_registration_tension_multiplier_max_ratio: 2.0
  gates_2mgt_min_inside_idler_grooves_ratio: 12.0
  gates_2mgt_min_backside_idler_od_mm: 12.7
  gates_2mgt_min_inside_flat_idler_od_mm: 25.4
  gates_backside_idler_vs_min_sprocket_ratio: 1.3
  gates_used_belt_retension_min_ratio: 0.7
  gates_used_belt_retension_max_ratio: 0.8
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/kinematics/corexy-motion
  - references/electromechanical/stepper-torque-bemf
  - components/belts/gates-2gt-6mm-ll
  - components/belts/gates-2gt-9mm-ll
  - components/belts/gates-2gt-12mm-ll
  - components/pulleys/generic-2gt-20t-6mm-drive-pulley
  - components/pulleys/generic-2gt-20t-6mm-smooth-idler
  - components/pulleys/generic-2gt-20t-6mm-toothed-idler
  - references/materials_mechanics/rolling-element-life-load-rating
  - references/materials_mechanics/polymer-creep-findley-burgers-tts
  - references/materials_mechanics/thermal-expansion-mixed-material-frame
sources:
  - type: datasheet
    title: Gates Light Power & Precision Drive Design Manual (PowerGrip GT3 / HTD / Timing), Synchronous Belt Drives - Engineering and Useful Formulas sections
    url: https://www.maxiparts.com.au/Documents/Supplier/Gates/light-power-and-precision-manual.pdf
    accessed: "2026-11-26"
    notes: "p. 65 Formula 1 T_st = 1.21 Q/d + M S^2, Table 7 minimum T_st (2MGT 1.4/2.1/3.2/4.2 lb for 4/6/9/12 mm), Table 8 general T_st (6/10/17/24 lb), registration x1.5-2.0, used belt 0.7-0.8; p. 68 idler placement, 6 teeth / 60 deg rule and Table 9 idler sizes; p. 70 Formulas 5-6 tight/slack tensions at 8:1; p. 104 teeth-in-mesh formula and factors; 2MGT sprocket table (20 grooves = 0.501 in pitch diameter). Distributor-hosted copy; lb converted at 4.448 N/lb."
updated: "2026-11-26"
---

## Overview

`references/dynamics/belt-stiffness-resonance` treats the belt as a spring; this reference covers the statics that decide whether the drive works at all: how much tension each span carries for a given motor torque, how much installation tension is needed so the slack span never unloads and the teeth do not jump (ratchet), what the belt does to shafts and idler bearings, and how small pulleys and idlers may be. All vendor numbers are from the Gates Light Power & Precision manual for 2 mm pitch PowerGrip GT (2MGT) belts.

## Governing Equations

### 1. Pitch Diameter and Belt Speed
$$
d_p = \frac{p\,N}{\pi}, \qquad v = \frac{\pi\,d_p\,n}{60}
$$
(20 grooves at 2 mm pitch: 12.73 mm, matching the 0.501 in catalogue value; 16 grooves: 10.19 mm.)

### 2. Effective Tension
$$
T_e = T_T - T_S = \frac{2Q}{d_p}
$$

### 3. Static Tension, Tight and Slack Spans
For a linear-elastic belt on fixed centres the mean of the two span tensions stays at the installed value (derived): $T_T = T_{st} + T_e/2$, $T_S = T_{st} - T_e/2$. The slack span goes fully slack when $T_e = 2T_{st}$. Gates' design rule keeps the tension ratio $T_T/T_S$ near 8:1 at the design torque:
$$
T_{st} = 1.21\,\frac{Q}{d_p} + M S^2, \qquad T_T = 2.286\,\frac{Q}{d_p}, \qquad T_S = 0.285\,\frac{Q}{d_p}
$$
The first term is unit-consistent (N with $Q$ in N·m and $d_p$ in m) and equals $0.605\,T_e$. The second is the centrifugal term in the manual's units ($T_{st}$ in lb, $S$ = belt speed in ft/min ÷ 1000, $M = 0.026 / 0.039 / 0.059 / 0.078$ for 4 / 6 / 9 / 12 mm 2MGT); it is negligible at printer belt speeds.

### 4. Minimum and General Installation Tensions (2MGT, per span)

| Width | Minimum $T_{st}$ (mesh only) | General $T_{st}$ | Registration drives (×1.5–2.0) |
| :---: | :---: | :---: | :---: |
| 4 mm | 6.2 N | 26.7 N | 40–53 N |
| 6 mm | 9.3 N | 44.5 N | 67–89 N |
| 9 mm | 14.2 N | 75.6 N | 113–151 N |
| 12 mm | 18.7 N | 106.8 N | 160–214 N |

If Formula 1 gives less than the minimum, use the minimum. Re-tension a used belt to 0.7–0.8 of the new-belt value.

### 5. Teeth in Mesh and Ratcheting
$$
z_m = \left\lfloor \frac{\theta}{2\pi}\,N \right\rfloor
$$
The torque rating assumes $z_m \ge 6$; multiply it by 0.8, 0.6, 0.4 for 5, 4, 3 teeth and redesign below that. Every loaded sprocket should also have at least 60° of wrap. Gates gives no closed-form tooth-jump torque: ratcheting is prevented by installation tension per section 3, sufficient mesh, and rigid mounting, so the practical ratcheting limit of an installed drive is the inverse of Formula 1 (derived):
$$
Q_{\text{ratchet}} \approx \frac{T_{st}\,d_p}{1.21}
$$

### 6. Shaft and Bearing Load
Vector sum of the two span tensions. For wrap angle $\theta$ with equal tensions $T$: $F = 2T\sin(\theta/2)$. For a two-sprocket drive under load: $F \approx T_T + T_S = 2T_{st}$ at 180° wrap.

### 7. Minimum Sprocket and Idler Sizes (2MGT)
- Smallest inside (toothed) idler or sprocket: 12 grooves.
- Flat idler on the belt back: outside diameter ≥ 0.50 in (12.7 mm); in general ≥ 1.3 × the minimum inside sprocket size.
- Flat idler on the tooth side: outside diameter equal to the pitch diameter of a 40-groove sprocket (1.00 in, 25.4 mm), and should be tested for noise and wear.
- Prefer idlers on the slack span; spring-loaded idlers are not recommended on drives that reverse.

### 8. Elastic Stretch at Installation
$\Delta L = T_{st}\,L/(EA)$ with $EA$ = `tensile_stiffness_n_per_strain`; this is the take-up travel a tensioner must provide and the length a creeping mount can give back before tension is lost.

## Assumptions & Valid Domain

- Formula 1 and the 8:1 ratio are vendor design practice for rubber/fibreglass PowerGrip GT3 belts on two-sprocket drives; CoreXY paths with many idlers follow the same span statics but each motor reacts against the other, so apply section 3 per belt with the torque of its own motor.
- Table values are for genuine Gates belts; generic and polyurethane belts may need different tension.
- Stepper drives reverse constantly, so tight and slack spans swap: both spans must be sized for $T_T$.
- Belt tension limits for fatigue life (`max_working_tension_n`) are a separate check not covered by the formulas above.

## Simulation Notes (`printsim` / `kalico`)

- Flag a ratcheting risk when peak motor torque exceeds $T_{st}\,d_p/1.21$, and a slack-span event when it exceeds $T_{st}\,d_p$.
- Feed $2T_{st}\sin(\theta/2)$ into idler bearing static checks and into printed idler-mount creep estimates.
- A 20-tooth-equivalent smooth idler (12 mm body) running on the belt back is just under the 12.7 mm vendor minimum, and far under the 25.4 mm minimum if used on the tooth side; toothed idlers avoid the tooth-side limit.

## Worked Example

A stepper with $Q = 0.45\ \text{N·m}$ peak torque on a 20-tooth 2GT pulley ($d_p = 12.73\ \text{mm}$):
- $T_e = 2\times0.45/0.01273 = 70.7\ \text{N}$.
- Formula 1: $T_{st} = 1.21\times0.45/0.01273 = 42.8\ \text{N}$ (9.6 lb), essentially the 44.5 N general value for a 6 mm belt.
- Formulas 5–6: $T_T = 80.8\ \text{N}$, $T_S = 10.1\ \text{N}$ (ratio 8.0). From the installed-tension balance with $T_{st} = 42.8\ \text{N}$: $T_T = 78.1\ \text{N}$, $T_S = 7.4\ \text{N}$.
- Ratcheting-free torque at the general tensions: 0.47 N·m (6 mm), 0.80 N·m (9 mm), 1.12 N·m (12 mm) on a 20-tooth pulley.
- Teeth in mesh: 180° wrap on 20 teeth gives 10 (16 teeth: 8); a 90° wrap gives 5 on 20 teeth (derate to 0.8) and 4 on 16 teeth (0.6).
- Stretch of a 1.4 m `components/belts/gates-2gt-6mm-ll` loop ($EA = 16900\ \text{N}$) at 44.5 N: $44.5\times1.4/16900 = 3.7\ \text{mm}$ (0.26 % strain).
- Shaft load at a 180° idler: $2\times44.5 = 89\ \text{N}$; at a 90° corner: $63\ \text{N}$.
