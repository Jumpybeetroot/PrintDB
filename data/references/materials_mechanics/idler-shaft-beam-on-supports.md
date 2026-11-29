---
id: references/materials_mechanics/idler-shaft-beam-on-supports
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Idler & Drive Shaft Radial Stiffness — Beam on Real Supports, Measured Kit Geometry
summary: Radial stiffness of CoreXY idler bolts, live shafts, standoffs and motor shafts at the belt line, from an Euler-Bernoulli beam on bracket-bore elastic foundations (Vesic), screwed-end clamps and Palmgren/Harris ball-bearing springs with internal clearance, using shaft geometry measured from the Voron 2.4r2, Monolith x LDO, Siboor/GKD CNC and VzBot Vz330 STEP files.
tags:
  - idler
  - bearing
  - shaft
  - euler-bernoulli
  - winkler
  - corexy
  - printsim
verification: cad_estimate
used_by:
  - printsim
variables:
  - symbol: "EI"
    unit: N*m^2
    description: Shaft bending stiffness (E = 205 GPa alloy steel, 113.8 GPa Ti-6Al-4V); threaded sections use the ISO 898-1 stress diameter (d2 + d3) / 2
  - symbol: "k_f"
    unit: N/m^2
    description: Bore-wall foundation modulus per unit length, Vesic (1961) 0.65 (E_s d^4 / EI)^(1/12) E_s / (1 - nu_s^2)
  - symbol: "K_n"
    unit: N/mm^1.5
    description: Ball contact constant from Palmgren delta = 0.00044 Q^(2/3) / D^(1/3) (mm, N)
  - symbol: "c_r"
    unit: um
    description: Radial gap = half the ISO 5753 diametral internal clearance plus thermal housing-fit gap
  - symbol: "F"
    unit: N
    description: Belt wrap resultant 2 T sin(wrap / 2) applied at the belt-plane centre
constants:
  m5_stress_diameter_mm: 4.249
  m4_stress_diameter_mm: 3.343
  steel_modulus_gpa: 205.0
  titanium_g5_modulus_gpa: 113.8
  palmgren_constant_mm_n: 0.00044
  bearing_5mm_ball_count_assumed: 8
  bearing_5mm_ball_diameter_mm_assumed: 2.0
  disc_spring_preload_factor_assumed: 1.8
  nema17_front_bearing_inset_mm_assumed: 0.5
  nema17_bearing_span_mm_assumed: 37.0
  v24_xy_toothed_clear_span_mm: 10.4
  v24_xy_smooth_clear_span_mm: 10.0
  v24_front_idler_clear_span_mm: 10.0
  v24_ab_double_clear_span_mm: 20.0
  v24_ab_single_clear_span_mm: 10.0
  v24_motor_overhang_lower_plane_mm: 10.5
  v24_motor_overhang_upper_plane_mm: 20.5
  monolith_live_shaft_bearing_span_mm: 32.5
  monolith_live_shaft_belt_offset_from_near_bearing_mm: 9.5
  monolith_standoff_clear_span_mm: 27.0
  monolith_motor_outboard_span_mm: 33.6
  gkd_post_clear_span_mm: 26.0
  gkd_post_seat_depth_mm: 3.0
  gkd_motor_outboard_span_mm: 42.5
  vzbot_front_idler_clear_span_mm: 8.5
  vzbot_xy_idler_clear_span_mm: 8.6
related_ids:
  - references/materials_mechanics/rolling-element-life-load-rating
  - references/materials_mechanics/bearing-press-fit-cte-thermal-loss
  - references/materials_mechanics/timing-belt-drive-statics
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - references/dynamics/belt-stiffness-resonance
  - assemblies/gantries/voron-stock-abs-xy-joints-pair
  - assemblies/gantries/ldo-monolith-cnc-6061-xy-joints-pair
sources:
  - type: cad
    title: VoronDesign Voron 2.4r2 assembly STEP (Voron_2.4r2_Assembly.step)
    url: https://github.com/VoronDesign/Voron-2
    accessed: "2026-11-29"
    notes: "Local copy cad_sources/voron_24/extracted. XCAF traversal with instance locations; each M5 bolt intersected with a tube of r + 0.8 mm. XY Joint - Left: M5x40 SHCS (3) toothed GT2 20T Gates idler 67.91-77.91, printed bores 48.91-67.71 / 78.11-93.91; M5x40 SHCS (4) F695 pair 78.91-86.91, bores 48.91-77.91 / 87.91-93.91. Front Idler B: F695 pair 69-77, bores 55.5-68 / 78-100.4, nut at the tip. B Drive: M5x30 BHCS (2) F695 pairs 69-77 and 79-87, bores 63-68 / 88-93; M5x30 BHCS (3) pair 69-77, bores 63-68 / 78-93. NEMA17 Black: body face 63, shaft to 86.9, no outboard bearing; GT2 20T 6mm pulleys B 68.3-84.3, A 71.7-87.7."
  - type: cad
    title: Monolith Gantry x LDO Onshape STEP exports (xy_left, rear_left, front_left)
    url: https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits
    accessed: "2026-11-29"
    notes: "Local copy cad_sources/monolith_onshape. XY left: LDO 5 mm shaft -17.75..18.25 on F695 -18.25..-14.25 and 14.25..18.25, toothed core flanges 1.25..12.25 (belt 6.75), M5 disc springs at -0.8 and 13.75; smooth idler F695 / 695 W5 / F695 at -13.5..-0.5 on a custom M3x30 5 mm OD standoff -14.5..15.5 in VC9-JLB / VC9-JLA. Rear left: live shaft bearings at +/-16, belt -6.5; stepper shaft S45R, stator face 16.5, outboard F695 -18.6..-14.6, belt 1..12. Front left: belt -12..-1. LDO batch notes: live-shaft bearings retained with Loctite 641, axial preload unchanged. Disc spring force not given in BOM or manual."
  - type: cad
    title: GKD / Siboor Voron-Trident CNC Gantry v1 STEP
    accessed: "2026-11-29"
    notes: "Local copy cad_sources/siboor/gkd_cnc (part names in Chinese, decoded from STEP \\X2\\ escapes). 非标轴承柱 / 非标惰轮柱 posts -16..16 seated in 7 mm plates (faces -20..-13, 13..20), M3 screw + washer each end; bearing stacks 轴承-F695ZZ / 695ZZ / F695ZZ (4 mm each) at -13..-1 and 1..13; 惰轮2GT-9-20T 13 mm toothed idler; 4248电机-45出轴 face at -20, outboard F695ZZ in AB电机盖 at 20..24; 同步轮2GT-9-20T pulleys -13.15..6.85 / -6.85..13.15. Local file name 'Voron-Trident-CNC-Gantry v1.stp' (vendor kit download); no public URL recorded."
  - type: cad
    title: VzBoT3D VzBoT-Vz330 full-printer STEP (Vz-330_WEB v2.step)
    url: https://github.com/VzBoT3D/VzBoT-Vz330
    accessed: "2026-11-29"
    notes: "Local copy cad_sources/vzbot/Vz-330_v1.2.zip. Front idlers: 20mm shoulder bolt (5 mm shoulder, M4 thread into captive nut), toothed idler 36-44.5 / 45.5-54 with two 5x8x2.8 bearings (AWD idler components), bores 30-36 / 44.54-60 and 30-45.4 / 54-60. XY joints: M5_ 30mm Titanium Socket Head Screw, lock nut 28-33.1, bores 31-36 / 44.6-59 and 31-45.4 / 54-59. Motor-mount pulley axes could not be resolved from the CAD (motor shaft modelled inside one motor solid); VzBot rear idlers and motor shafts keep the assumed legacy model."
  - type: paper
    title: Vesic, A. B. (1961) Bending of beams resting on isotropic elastic solid, J. Eng. Mech. Div. ASCE 87(EM2), 35-53
    accessed: "2026-11-29"
    notes: "Foundation modulus 0.65 (E_s B^4 / E_b I_b)^(1/12) E_s / (1 - nu_s^2) as reproduced in foundation-engineering texts; primary paper not opened in this session. Used one-sided (a bolt in a clearance hole bears on the loaded side only). Semi-infinite beam check: Hetenyi (1946) y = 2 P beta / k_f."
  - type: paper
    title: Harris, T. A. & Kotzalas, M. N., Rolling Bearing Analysis, 5th ed., Vol. 1, Ch. 7 (radial load distribution with clearance)
    accessed: "2026-11-29"
    notes: "Load distribution delta_psi = delta_r cos psi - P_d / 2, Q = K_n delta^1.5, F_r = sum Q cos psi; Stribeck's Q_max = 5 F_r / Z is its nominal-clearance approximation. Not opened in this session; the formulation is the standard one and reduces to the closed form checked in printsim tests/test_drive_train_stiffness_laws.py at zero clearance."
  - type: paper
    title: ISO 898-1 stress area and ISO 724 basic thread dimensions; ISO 4762 / ISO 7380 / ISO 7379 fastener geometry
    accessed: "2026-11-29"
    notes: "A_s = (pi/4) ((d2 + d3) / 2)^2 with d2 = d - 0.649519 P, d3 = d - 1.226869 P: M5x0.8 gives 14.2 mm^2 (4.249 mm). ISO 4762 M5 thread length b = 22 mm for L > 25 mm; head dk 8.5 x k 5. ISO 7380 M5 button head fully threaded, dk 9.5."
updated: "2026-11-29"
---

## Model

The belt wrap resultant $F = 2T\sin(\theta/2)$ is applied at the belt-plane centre read from CAD. The shaft (bolt, ground dowel, standoff or motor shaft) is a two-node Hermite Euler-Bernoulli beam meshed at 0.5 mm. Supports:

| Support | Physical case | Model |
|---|---|---|
| bore | bolt through a printed or machined bracket hole | Winkler foundation $k_f$ (Vesic) over the measured bore length |
| clamp | standoff / post end face screwed onto a bracket face | fixed slope and position |
| bearing | live shaft or motor shaft in a seated ball bearing | radial spring, free rotation |

Load paths: a live pulley loads the shaft directly; a toothed idler is a rigid hub on two internal bearings; a plain bearing stack shares the belt load by belt overlap with each ring. Bearings are linearised at the reaction they carry (Palmgren contact, Harris distribution with $c_r$).

Closed-form checks (printsim `tests/test_drive_train_stiffness_laws.py`): simply supported $3EIL/(a^2b^2)$, cantilever $3EI/L^3$, fixed-fixed $3EIL^3/(a^3b^3)$, semi-infinite Winkler beam $k_f/(2\beta)$, zero-clearance bearing closed form, all within 0.5 %.

## Results at 18 N belt load (N/um, ABS / 6061 bracket)

| Stack | Total | Shaft + supports | Bearings |
|---|---|---|---|
| Voron XY toothed (ABS) | 10.2 | 16.4 | 26.8 |
| Voron A/B double, lower plane (ABS) | 5.4 | 6.8 | 26.8 |
| Voron motor, upper plane (cantilever 20.5 mm) | 1.7 | 2.2 | 6.9 |
| Monolith live shaft XY | 8.4 | 12.8 | 24.5 |
| Monolith standoff idler | 24.9 | 121 | 31.4 |
| GKD smooth post | 24.4 | 85.6 | 34.1 |
| GKD motor, upper plane (outboard F695) | 6.0 | 8.7 | 19.3 |
| VzBot XY Ti bolt, lower (6061) | 22.2 | 128 | 26.8 |

## Assumptions (not readable from CAD or kit documents)

- Ball count and size of 5 mm bearings: 8 x 2.0 mm (legacy value), all kits.
- Toothed idler internal bearings: two, centred 2.5 mm in from each idler face (Voron Gates idler, GKD idler).
- NEMA 17: front bearing centre 0.5 mm inside the body face, rear bearing 37 mm behind, rotor rigid between.
- Screwed standoff / post ends treated as fixed; posts 5 mm over the span; standoff bore 2.5 mm.
- Disc-spring preloaded live shafts (Monolith): clearance closed; extra stiffening kept at the legacy x1.8 because the spring force is not documented.
- Voron Front Idler A and A-drive single idler bore lengths from part bounding boxes / mirrored from the B side.
- Right-hand parts use the left-hand plane assignment.
- VzBot rear idlers and motor shafts, and the procedural geometry, keep the legacy lumped model.
