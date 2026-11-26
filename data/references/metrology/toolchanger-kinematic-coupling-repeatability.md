---
id: references/metrology/toolchanger-kinematic-coupling-repeatability
schema_version: 1
record_type: reference
domain: metrology
title: Toolchanger & Dock Kinematic Couplings — Maxwell and Kelvin Exact Constraint, Hertzian Ball-Vee Contact, Preload, Repeatability & Tool Offsets
summary: The six-contact exact-constraint condition and Maxwell (three-vee) and Kelvin (tetrahedron-vee-flat) layouts, contact forces, Hertzian stress and stiffness at a ball-vee contact, the preload needed to keep all six contacts loaded, what limits seating repeatability, and the treatment of toolchanger and IDEX nozzle offsets as a rigid offset.
tags:
  - toolchanger
  - kinematic-coupling
  - maxwell-coupling
  - kelvin-coupling
  - hertzian
  - preload
  - repeatability
  - idex
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "F_p, \\beta, N"
    unit: N, rad, N
    description: Preload on each ball along the coupling normal, angle between each contact force and the coupling plane (45 deg in a 90 deg vee), and normal force at one ball-flank contact
  - symbol: "R, E^*"
    unit: m, Pa
    description: Ball radius and contact modulus, 1/E* = (1 - nu_1^2)/E_1 + (1 - nu_2^2)/E_2
  - symbol: "a, \\delta_n, p_0"
    unit: m, m, Pa
    description: Hertz contact radius, normal approach and peak contact pressure
  - symbol: "k_n, k_z, k_{xy}"
    unit: N/m
    description: Normal stiffness of one contact, and coupling stiffness along and across the coupling normal
  - symbol: "R_c, h, \\mu"
    unit: m, m, dimensionless
    description: Radius of the circle through the three ball centres, distance of an applied lateral force from the coupling plane, and coefficient of friction at the contacts
  - symbol: "\\mathbf{o}_i"
    unit: m
    description: Rigid offset of the nozzle of tool i from the carriage reference
constants:
  exact_constraint_contact_count: 6
  standard_contact_force_angle_deg: 45
  hertz_metal_allowable_pressure_to_tensile_ratio: 1.5
  hertz_deflection_force_exponent_ratio: 0.6667
  slocum_example_contact_pressure_mpa: 1300
  slocum_example_modulus_mpa: 193000
  slocum_25mm_ball_in_vee_max_load_n: 229
  slocum_25mm_ball_in_vee_deflection_um: 4.7
  three_two_one_fixture_repeatability_min_um: 3
  three_two_one_fixture_repeatability_max_um: 5
  steel_ball_steel_groove_worn_repeatability_um: 10
  silicon_nitride_ball_steel_groove_repeatability_um: 0.05
related_ids:
  - components/bed_mounts/generic-kinematic-3pt-maxwell
  - components/bed_mounts/chaoticlab-cnc-kelvin-magnetic
  - components/bed_mounts/ratrig-spherical-3pt-kinematic
  - references/materials_mechanics/hertzian-linear-rail-contact
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - references/metrology/geometric-error-budget-abbe-htm
  - references/metrology/measurement-uncertainty-gum-monte-carlo
  - references/electromechanical/bed-probe-sensor-physics
  - materials/hardened-tool-steel
  - assemblies/toolheads/voron-stealthburner-cw2-dragon-hf
sources:
  - type: paper
    title: "Slocum (2010), Kinematic couplings: A review of design principles and applications, Int. J. Machine Tools and Manufacture 50(4), 310-327 (author manuscript, MIT open access, hdl 1721.1/69013)"
    url: https://web.mit.edu/course/2/2.70/Reading%20Materials/Kinematic%20coupling%20review%20article.pdf
    accessed: "2026-11-26"
    notes: "Six contact points for six degrees of freedom; Kelvin coupling (sphere in tetrahedron, sphere in vee, sphere on flat) with instant centre at the tetrahedron, and Maxwell three-vee coupling; Maxwell's stability criterion; contact forces at 45 deg to the coupling plane and groove normals bisecting the coupling triangle; Hertz proportionalities (stress as force^(1/3), deflection as force^(2/3)); preload as a main repeatability parameter, magnets for light loads; friction and deformation at the contacts as the keys to repeatability; 3-2-1 fixturing 3-5 um; steel ball in steel groove sub-micron when new, about 10 um after several hundred cycles with fretting; silicon nitride on steel 50 nm; load cases at 1.3 GPa contact pressure and 193 GPa modulus, including a 25 mm half-sphere in a vee (229 N, 4.7 um, 0.488 mm contact diameter)."
  - type: paper
    title: "Slocum (1994), Precision Machine Design lecture notes, Topic 12 — Point and line contact between surfaces and kinematic coupling design"
    url: "https://web.mit.edu/course/2/2.70/Lecture%20Materials/Documents/Week%2006/PMD%20Topic%2012%20Hertz%20contact%20&%20Kin%20c.pdf"
    accessed: "2026-11-26"
    notes: "Equivalent modulus and radius, contact pressure q = 3F / (2 pi c d), allowable Hertz pressure for metals of 1.5 times the allowable tensile stress, worked probe example (3 mm steel ball, 1 N, 110 GPa equivalent modulus: about 0.3 um deflection, and a 10 % force change altering it by about 6 %), Mindlin tangential compliance of a contact, repeatability tied to surface finish and preload repeatability, the six contacts of a kinematic coupling engaging virtually simultaneously, and the small-angle HTM of coupling error motions."
  - type: paper
    title: "Wikipedia — Contact mechanics (Hertzian contact between a sphere and a half-space)"
    url: https://en.wikipedia.org/wiki/Contact_mechanics
    accessed: "2026-11-26"
    notes: "a^3 = 3 F R / (4 E*), d = a^2 / R = (9 F^2 / (16 E*^2 R))^(1/3), p_0 = 3 F / (2 pi a^2) = (1/pi) (6 F E*^2 / R^2)^(1/3), F = (4/3) E* R^(1/2) d^(3/2), and the definition of E*."
  - type: paper
    title: "Wikipedia — Kinematic coupling"
    url: https://en.wikipedia.org/wiki/Kinematic_coupling
    accessed: "2026-11-26"
    notes: "Contact counts 3 + 2 + 1 (Kelvin) and 2 + 2 + 2 (Maxwell); symmetry of the Maxwell form lets the curved surfaces expand or contract together in the grooves; the Kelvin form suffers contact-stress problems under high load."
  - type: github
    title: "Kalico docs/Config_Reference.md ([dual_carriage]), docs/G-Codes.md (SET_GCODE_OFFSET) and config/sample-idex.cfg"
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/docs/Config_Reference.md
    accessed: "2026-11-26"
    notes: "Read in a local Kalico checkout. A dual carriage is a second carriage on the same axis with its own endstop and position_endstop, selected with SET_DUAL_CARRIAGE and usually paired with ACTIVATE_EXTRUDER; SET_GCODE_OFFSET applies a positional offset to later moves and is described as commonly used to set nozzle XY offsets when switching extruders; the sample IDEX configuration sets the offset inside the T0 and T1 macros."
updated: "2026-11-26"
---

## Overview

A toolchanger dock, a removable tool plate or a bed that is lifted off for service must return to the same position every time it is seated. Exact-constraint (kinematic) couplings achieve this by touching at exactly six points, one per rigid-body degree of freedom, so that the seated position is set by geometry and not by clamping distortion. The kinematic bed mounts in `components/bed_mounts/` use the same layouts to let a heated plate expand freely; that thermal role is covered in `references/materials_mechanics/heated-bed-plate-thermal-warp`. This reference covers what a toolchanger needs in addition: contact stress, stiffness, how much preload keeps the coupling seated, what limits repeatability, and how the residual nozzle position is handled as a calibrated rigid offset.

## Governing Equations

### 1. Six-Contact Constraint
A rigid body has six degrees of freedom and each point contact removes one, so a coupling is exactly constrained with six contacts whose normals are independent:
- **Maxwell:** three balls in three vees, $2 + 2 + 2$ contacts. The symmetric form expands about the coupling centroid.
- **Kelvin:** ball in a tetrahedral socket, ball in a vee aimed at the socket, ball on a flat, $3 + 2 + 1$ contacts. The body pivots and expands about the socket. Practical versions, such as the cone-groove-flat mount of `components/bed_mounts/chaoticlab-cnc-kelvin-magnetic`, replace the tetrahedron with a cone.

Maxwell's criterion: with any one contact removed, the motion left free must be as nearly as possible along the normal of the removed contact. For three vees this is met when the planes containing each pair of contact forces form a triangle; the usual design aims each groove so that its normal plane bisects the corresponding angle of the triangle of ball centres.

### 2. Contact Forces in a Vee
A ball pressed into a vee by $F_p$ along the coupling normal, with a lateral force $F_y$ across the groove, loads the two flanks with $N_{1,2} = F_p/(2\sin\beta) \mp F_y/(2\cos\beta)$ (statics). For $\beta = 45^\circ$ and no lateral load, $N = F_p/\sqrt{2}$. Along the groove the ball is held only by friction; the other two grooves supply that constraint.

### 3. Hertzian Contact at a Flank
A vee flank is flat, so each contact is a sphere on a plane:
$$
a = \left(\frac{3NR}{4E^*}\right)^{1/3}, \qquad \delta_n = \frac{a^2}{R} = \left(\frac{9N^2}{16E^{*2}R}\right)^{1/3}, \qquad p_0 = \frac{3N}{2\pi a^2} = \frac{1}{\pi}\left(\frac{6NE^{*2}}{R^2}\right)^{1/3}
$$
$$
k_n = \frac{dN}{d\delta_n} = 2E^*a = \left(6E^{*2}RN\right)^{1/3}
$$
Stress rises as $N^{1/3}$ and deflection as $N^{2/3}$. For metals the allowable peak pressure is about $1.5$ times the allowable tensile stress, and at a fixed allowable pressure the load capacity of a contact scales with the square of the ball radius, $N_{\max} = (\pi p_{0,\text{allow}})^3 R^2/(6E^{*2})$. Conforming seats (gothic arch, "canoe ball") raise capacity by enlarging the effective radius; see `references/materials_mechanics/hertzian-linear-rail-contact` for conformity.

### 4. Coupling Stiffness about the Preload (Derivation)
Summing $k_n\,\mathbf{n}\mathbf{n}^{\mathsf T}$ over the six contacts of three vees at $120^\circ$, with all contacts loaded and no slip, gives $k_z = 6k_n\sin^2\beta$ and $k_{xy} = 3k_n\cos^2\beta$ ($3k_n$ and $1.5k_n$ at $45^\circ$). Because $k_n \propto N^{1/3}$, stiffness is set by preload: eight times the preload doubles it.

### 5. Preload Requirement (Derivation)
All six contacts must stay in compression. For an equilateral coupling with total preload $3F_p$ at the centroid:
$$
F_L < \tfrac32 F_p\cot\beta \quad\text{(in-plane force at the coupling plane: a flank unloads)}, \qquad
M < \tfrac32 F_p R_c \quad\text{(moment about an edge: a ball lifts)}
$$
A lateral force at distance $h$ from the coupling plane, such as a nozzle load, is limited by ball lift-off to $F_L < 3F_pR_c/(2h)$, which is the governing limit when $h > R_c\tan\beta$. The two limits are evaluated separately here; preload itself is bounded above by $N_{\max}$.

### 6. Repeatability Drivers
- **Preload repeatability:** $\delta_n \propto N^{2/3}$, so $d\delta_n/\delta_n = \tfrac23\,dN/N$; a latch or magnet that seats with a different force each time moves the tool by that fraction of the contact deflection.
- **Friction:** a contact that stops short of its frictionless seat is held there by friction. The tangential displacement of one body at incipient slip of a circular Hertz contact (Mindlin) is $\delta_{t,\max} = 3\mu N(2 - \nu)(1 + \nu)/(8aE)$, which is used here as the scale of friction-locked seating error per contact (interpretation). Low friction and hard surfaces reduce it.
- **Surface finish and wear:** repeatability of a worn-in coupling approaches the surface finish of the grooves; steel on steel frets under repeated high-stress cycling.

### 7. Tool Offset as a Rigid Offset
Each tool carries its nozzle at a fixed offset from the coupling, $\mathbf{p}_i = \mathbf{p}_c + \mathbf{o}_i$, and the controller shifts the commanded position by $\mathbf{o}_i - \mathbf{o}_{\text{ref}}$ when tool $i$ is active. What calibration cannot remove is the seating scatter, which reaches the nozzle through the offset as $\Delta\mathbf{p}_{\text{nozzle}} = \boldsymbol{\delta}_c + \boldsymbol{\varepsilon}_c \times \mathbf{t}$ (`references/metrology/geometric-error-budget-abbe-htm`). A seating error $\rho$ at one ball tilts the tool by $\rho/(1.5R_c)$ and moves a nozzle at height $h$ by $\rho\,h/(1.5R_c)$ (derivation), so a compact coupling under a long tool amplifies its own scatter. An IDEX machine has no coupling: the second carriage homes to its own endstop on the shared axis, so the offset along that axis is an endstop calibration and the other two components are fixed offsets.

## Assumptions & Valid Domain

- Section 3 is frictionless Hertz theory for a sphere on a flat with elastic, smooth, homogeneous bodies; plastic, printed or coated seats, and balls bonded into compliant holders, will be softer than $k_n$ suggests and the mount, not the contact, then sets stiffness.
- Sections 4 and 5 are this file's derivations for an ideal equilateral three-vee coupling linearised about the preload. The cited review recommends $45^\circ$ contact forces for balanced stiffness; the expressions here give $k_z = 2k_{xy}$ at $45^\circ$, and the difference was not resolved.
- A closed-form estimate of friction-limited non-repeatability from ball and groove geometry is attributed to Hale; that source was not opened, and the Mindlin displacement in section 6 is a substitute scale, not that result.
- Repeatability figures quoted from the review are for ground, hardened or ceramic machine-tool couplings. No repeatability figure for any printer toolchanger was found in an opened source, and none is given.
- The bed-mount records' stiffness values are calculated or CAD estimates; nothing here verifies them.

## Simulation Notes (`printsim` / `kalico`)

- Model a docked tool as rigid to the carriage through a $6 \times 6$ stiffness assembled from $k_n\,\mathbf{n}\mathbf{n}^{\mathsf T}$ at the six contacts, evaluated at the actual preload; check sections 3 and 5 for overstress and for contact loss under the peak inertial and nozzle loads before trusting the linear model.
- Represent tool-change error as a random rigid-body pose per pick-up, $(\boldsymbol{\delta}_c, \boldsymbol{\varepsilon}_c)$, applied at the coupling and propagated to the nozzle with the cross product; a constant part is absorbed by the calibrated offset and only the scatter remains.
- Kalico applies nozzle offsets with `SET_GCODE_OFFSET`, typically inside the tool-select macros, and handles IDEX with `[dual_carriage]` and `SET_DUAL_CARRIAGE`. A Z offset between tools interacts with probing in the same way as a probe offset (`references/electromechanical/bed-probe-sensor-physics`).

## Worked Example

**Check against the cited review** (25 mm half-sphere in a vee, 1.3 GPa, $E = 193$ GPa; Poisson's ratio is not stated there, 0.29 assumed): $E^* = 105.4$ GPa, $N_{\max} = 159.8$ N per flank, load along the normal $\sqrt2\,N = 226$ N against 229 N listed; contact diameter $2a = 0.485$ mm against 0.488 mm; $\delta_n = 4.70$ µm against the listed 4.7 µm "vertical deflection" (resolving $\delta_n$ along the coupling normal would give 6.6 µm; the source does not say which is meant).

**Steel toolchanger coupling** using `materials/hardened-tool-steel` ($E = 210000$ MPa, $\nu = 0.29$, yield 900 MPa), so $E^* = 114.6$ GPa and an allowable peak pressure of $1.5 \times 900 = 1350$ MPa. Assumed geometry: 8 mm balls ($R = 4$ mm) in $90^\circ$ vees on an $R_c = 25$ mm circle, $F_p = 20$ N per ball.
- $N = 20/\sqrt2 = 14.1$ N; $a = 71.8$ µm; $\delta_n = 1.29$ µm; $p_0 = 1310$ MPa — already 97 % of the allowable. The limit is $N_{\max} = 15.5$ N, i.e. 21.9 N per ball and 65.7 N in total. Scaling the review's 229 N by $(8/25)^2$ gives 23.4 N per ball, consistent.
- $k_n = 16.5$ N/µm, so $k_z = 49.4$ N/µm and $k_{xy} = 24.7$ N/µm.
- A 10 % variation in seating force changes $\delta_n$ by 6.6 %, 0.085 µm per contact. Friction scale with an assumed $\mu = 0.1$: $\delta_{t,\max} = 0.078$ µm per body.
- Nozzle load: `assemblies/toolheads/voron-stealthburner-cw2-dragon-hf` places the nozzle 60 mm below its carriage reference, so with $h = 60$ mm a ball lifts at $F_L = 3 \times 20 \times 25/(2 \times 60) = 12.5$ N, well before a flank unloads in plane (30 N). The tool's own weight is $0.444 \times 9.81 = 4.4$ N. A seating tilt of 100 µrad moves that nozzle by 6.0 µm.

**Bed-mount comparison:** `components/bed_mounts/generic-kinematic-3pt-maxwell` lists `axial_stiffness_n_per_mm: 32000`. For the same assumed 8 mm steel balls at $45^\circ$, $k_z = 3k_n = 32$ N/µm needs $N = 3.85$ N per flank, i.e. 16.3 N total preload — the weight of a 1.66 kg bed — at $p_0 = 849$ MPa. The record's value is therefore of the order a gravity-preloaded ball-vee mount can deliver, and it would fall as the cube root of the load on a lighter plate.
