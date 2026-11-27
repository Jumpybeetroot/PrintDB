---
id: references/materials_mechanics/leadscrew-ballscrew-z-axis
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Lead Screw & Ball Screw Mechanics for Z Axes (Torque, Self-Locking, Whirl, Buckling, Lead Error)
summary: Raising and lowering torque with thread friction, efficiency and self-locking of trapezoidal screws, ball-screw drive and back-drive torque, critical whirl speed and column buckling versus end fixity, axial stiffness chain, and lead error and periodic error mapped to layer-height banding.
tags:
  - leadscrew
  - ballscrew
  - z-axis
  - self-locking
  - critical-speed
  - buckling
  - z-banding
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "F"
    unit: N
    description: Axial load on the nut (bed or gantry weight share plus inertial load)
  - symbol: "l, p"
    unit: m
    description: Lead (axial travel per revolution) and thread pitch (lead = starts x pitch)
  - symbol: "d_m, d_r"
    unit: m
    description: Mean thread diameter and root (minor) diameter of the screw
  - symbol: "\\lambda"
    unit: rad
    description: Lead angle, tan(lambda) = l / (pi d_m)
  - symbol: "\\mu, \\alpha"
    unit: "dimensionless, rad"
    description: Thread friction coefficient and thread flank half-angle
  - symbol: "\\eta"
    unit: dimensionless
    description: Forward efficiency (ideal torque / actual raising torque)
  - symbol: "L"
    unit: m
    description: Unsupported screw length between supports, or between loaded nut and thrust bearing
  - symbol: "n_{cr}, P_{cr}"
    unit: "rev/min, N"
    description: First whirl (critical) speed and Euler column buckling load
  - symbol: "e_p"
    unit: m
    description: Amplitude of once-per-revolution periodic lead (or wobble) error
constants:
  rbs_critical_speed_fixity_fixed_free_ratio: 0.36
  rbs_critical_speed_fixity_simple_simple_ratio: 1.0
  rbs_critical_speed_fixity_fixed_simple_ratio: 1.47
  rbs_critical_speed_fixity_fixed_fixed_ratio: 2.23
  rbs_column_fixity_fixed_free_ratio: 0.25
  rbs_column_fixity_simple_simple_ratio: 1.0
  rbs_column_fixity_fixed_simple_ratio: 2.0
  rbs_column_fixity_fixed_fixed_ratio: 4.0
  rbs_recommended_speed_and_load_derating_ratio: 0.8
  rbs_ball_screw_efficiency_ratio: 0.9
  rbs_standard_ball_screw_lead_error_in_per_ft: 0.007
  trident_z_mount_cms_abs_n_per_mm: 3820.0
  v24_z_drive_cms_abs_n_per_mm: 12670.0
  trident_6n_tap_deflection_um: 3.05
  v24_6n_tap_deflection_um: 9.78
  sfu1204_6n_tap_deflection_um: 2.18
  vzbot_tr8x8_brass_6n_tap_deflection_um: 4.08
  rbs_premium_ball_screw_lead_error_in_per_ft: 0.003
  igus_lead_screw_pitch_accuracy_mm_per_300mm: 0.1
  steel_bronze_oiled_thread_friction_min_ratio: 0.1
  steel_bronze_oiled_thread_friction_max_ratio: 0.16
  delrin_unfilled_on_steel_dry_static_friction_ratio: 0.2
  delrin_unfilled_on_steel_dry_dynamic_friction_ratio: 0.35
  delrin_500cl_on_steel_dry_static_friction_ratio: 0.1
  delrin_af_on_steel_dry_static_friction_ratio: 0.08
related_ids:
  - components/z_drives/generic-tr8x4-pom
  - components/z_drives/generic-tr8x8-pom
  - components/z_drives/generic-tr8x8-brass
  - components/z_drives/hiwin-sfu1204-bk10
  - components/z_drives/hiwin-sfu1605-fk12
  - components/z_drives/miragec-tr8x4-wobblex
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - references/electromechanical/stepper-torque-bemf
  - references/kinematics/gantry-levelling-z-tilt-qgl
  - references/materials_mechanics/rolling-element-life-load-rating
sources:
  - type: paper
    title: Wikipedia, Leadscrew (torque, efficiency, self-locking and friction tables after Shigley)
    url: https://en.wikipedia.org/wiki/Leadscrew
    accessed: "2026-11-26"
    notes: Raising/lowering torque for square and angled threads, efficiency, self-locking condition, critical-speed form N = C d_r 1e7 / L^2, 80 percent rule, thread friction table (steel on bronze with machine oil 0.10-0.16). Equations re-derived here and checked against the NASA RP-1228 nut-factor form.
  - type: datasheet
    title: Rockford Ball Screw, How to Size a Ball Screw (engineering guide)
    url: https://cdn.automationdirect.com/static/manuals/rbs/ballscrewcalculations.pdf
    accessed: "2026-11-26"
    notes: "p. 5 critical speed C_s = F_e*4.76e6*D_min*S_L*F_s / L^2 (in/min) with fixity 0.36/1.00/1.47/2.23; column load P_c = F_e*14.03e6*D_min^4*F_s / L^2 (lb) with fixity 0.25/1/2/4; 80 percent safety factor; p. 2 lead error 0.007 in/ft standard and 0.003 in/ft premium; p. 3 and 6 efficiency about 90 percent and back-drive torque."
  - type: product_page
    title: igus, Lead screw technology FAQ / formulary (dryspin and trapezoidal lead screws)
    url: https://www.igus.co.uk/info/lead-screw-technology-faq
    accessed: "2026-11-26"
    notes: Pitch accuracy 0.1 mm per 300 mm, DIN 103 tolerance class 7e, drive torque formula M = F P / (2000 pi eta), self-locking stated to depend on pitch and coefficient of friction.
  - type: datasheet
    title: DuPont, Delrin acetal resin Design Guide - Module III (Table 9, Coefficient of Friction)
    url: https://www-eng.lbl.gov/~shuman/NEXT/CURRENT_DESIGN/TP/MATERIALS/delrin_props.pdf
    archive_url: https://web.archive.org/web/20240708204924/https://www-eng.lbl.gov/~shuman/NEXT/CURRENT_DESIGN/TP/MATERIALS/delrin_props.pdf
    sha256: 5c84b5c06f319cbb9cebf54c527b37261561b36404ea7f129055d6937ba90d12
    accessed: "2026-11-26"
    notes: "Printed p. 37, Table 9: Delrin on steel, thrust washer test, nonlubricated, 23 C, 2.1 MPa, 3 m/min. University-hosted copy; the live URL returned 404 on the access date, so it was read from the archived copy."
updated: "2026-11-26"
---

## Overview

Z axes driven by trapezoidal lead screws (TR8×2/×4/×8) or ball screws (SFU1204/1605) differ from belted Z in four ways that matter to simulation: friction torque and whether the bed holds position with motors off, the speed and compressive load limits of a slender rotating screw, the axial stiffness of the screw–nut–bearing chain, and geometric lead errors that print directly into layer heights.

## Governing Equations

### 1. Raising / Lowering Torque (sliding-contact screw)
For lead angle $\lambda$ and flank half-angle $\alpha$ ($15^\circ$ metric trapezoidal, $14.5^\circ$ ACME, $0^\circ$ square):
$$
T_{\text{raise}} = \frac{F d_m}{2}\,\frac{\mu\sec\alpha + \tan\lambda}{1 - \mu\sec\alpha\tan\lambda}, \qquad
T_{\text{lower}} = \frac{F d_m}{2}\,\frac{\mu\sec\alpha - \tan\lambda}{1 + \mu\sec\alpha\tan\lambda}
$$
Add $T_c = F\mu_c d_c/2$ if the thrust face is a plain collar rather than a rolling bearing.

### 2. Efficiency and Self-Locking
$$
\eta = \frac{F\,l}{2\pi\,T_{\text{raise}}} = \frac{\cos\alpha - \mu\tan\lambda}{\cos\alpha + \mu\cot\lambda}, \qquad \text{self-locking} \iff \mu\sec\alpha > \tan\lambda
$$
$T_{\text{lower}} < 0$ means the load back-drives the screw and a holding torque $|T_{\text{lower}}|$ is required.

### 3. Ball Screw Drive and Back-Drive Torque
$$
T_{\text{drive}} = \frac{F\,l}{2\pi\,\eta}, \qquad T_{\text{back}} = \frac{F\,l\,\eta}{2\pi}, \qquad \eta \approx 0.9
$$
Ball screws are never self-locking; the bed drops when the motors are de-energised unless a brake or counterbalance is fitted.

### 4. Critical (Whirl) Speed
First bending natural frequency of the screw as a uniform steel shaft of root diameter $d_r$ (derived from Euler–Bernoulli beam vibration; simple–simple reference case):
$$
n_{cr} = F_e\,\frac{60\,\pi}{2 L^2}\sqrt{\frac{E I}{\rho A}} = F_e\,\frac{15\,\pi\,d_r}{2 L^2}\sqrt{\frac{E}{\rho}}\quad[\text{rev/min}]
$$
Vendor form in inches: $n_{cr} = F_e\cdot 4.76\times10^{6}\,d_r/L^2$ with $F_e = 0.36$ (fixed–free), $1.00$ (simple–simple), $1.47$ (fixed–simple), $2.23$ (fixed–fixed). Run at no more than 80 % of $n_{cr}$.

### 5. Column Buckling
$$
P_{cr} = F_e\,\frac{\pi^2 E I}{L^2}, \qquad I = \frac{\pi d_r^4}{64}, \qquad F_e = 0.25,\ 1,\ 2,\ 4
$$
for the same four end conditions (vendor form $P_{cr} = F_e\cdot14.03\times10^{6}\,d_r^4/L^2$ in lb and inches). Applies only when the loaded length is in compression; limit to 80 %.

### 6. Axial Stiffness Chain
$$
\frac{1}{k_z} = \frac{L_x}{A_r E} + \frac{1}{k_{\text{nut}}} + \frac{1}{k_{\text{thrust}}}
$$
with $L_x$ the screw length between thrust bearing and nut (single fixed end), $A_r$ = `root_area_mm2`, and the nut and thrust-bearing terms from `nut_stiffness_n_per_um` and `thrust_stiffness_n_per_um` on the z-drive record.

### 7. Lead Error and Layer Banding (derived)
A cumulative lead error $\epsilon_l$ (mm/mm) scales every Z move: $\Delta z = \epsilon_l\,z$. A once-per-revolution periodic error of amplitude $e_p$ gives $z_{\text{err}}(z) = e_p\sin(2\pi z/l)$, so with layer height $h$ successive layers differ in thickness by up to
$$
\Delta h_{\max} = 2\,e_p\,\sin\!\left(\frac{\pi h}{l}\right)
$$
and the pattern repeats every $l/h$ layers. A laterally wobbling screw that drags the bed or gantry sideways produces the same spatial period $l$ in X/Y wall position.

## Assumptions & Valid Domain

- Mean diameter of a metric trapezoidal thread is taken as $d_m = d - p/2$ and the flank half-angle as $15^\circ$ (standard thread geometry, not read from an opened standard).
- Polymer-nut friction depends strongly on grade and lubrication. DuPont's Delrin design guide (Table 9, unlubricated thrust-washer test on steel at 23 °C, 2.1 MPa, 3 m/min) gives static / dynamic coefficients of 0.20 / 0.35 for unfilled Delrin 100/500/900, 0.10 / 0.20 for the chemically lubricated 500CL grade and 0.08 / 0.14 for PTFE-filled Delrin AF; the cited thread table gives 0.10–0.16 for oiled steel on bronze. No value was found for a greased POM nut or for iglidur, so treat $\mu$ as a calibration parameter there. Self-locking near the threshold is unreliable under vibration.
- Whirl and buckling use the root diameter and ignore the nut's guiding effect and any axial tension; fixity factors assume ideal bearing supports. The vendor fixity values for fixed–simple and fixed–fixed (1.47, 2.23) are slightly below the exact beam ratios (1.56, 2.27).
- Backlash (`backlash_um`) is taken up by gravity on a Z axis as long as downward acceleration stays below $g$; it reappears on fast Z-hop reversals of very light gantries.

## Simulation Notes (`printsim` / `kalico`)

- Motor torque budget: $T_{\text{raise}}$ (or $T_{\text{drive}}$) plus rotor and screw inertia torque; compare with the pull-out curve from `references/electromechanical/stepper-torque-bemf`.
- Position resolution is $l/(200\cdot\text{microsteps})$ per microstep for a 1.8° motor; choosing layer heights that are whole multiples of the full-step travel $l/200$ avoids microstep-position error stacking.
- Model Z compliance under nozzle or probe load with section 6 in series with the bed mounts in `references/materials_mechanics/heated-bed-plate-thermal-warp`.

## Worked Example

`components/z_drives/generic-tr8x4-pom` (TR8, pitch 2 mm, 2 starts, $l = 4\ \text{mm}$, $d_m = 7\ \text{mm}$, $A_r = 23.8\ \text{mm}^2 \Rightarrow d_r = 5.50\ \text{mm}$), one of three screws carrying $F = 1.5\ \text{kg}\times9.81 = 14.7\ \text{N}$:
- $\tan\lambda = 4/(\pi\times7) = 0.182$ ($\lambda = 10.3^\circ$). Self-locking needs $\mu > \tan\lambda\cos15^\circ = 0.176$; a single-start TR8×2 needs only $\mu > 0.088$, a TR8×8 needs $\mu > 0.351$. Against DuPont's static values, a dry unfilled-acetal nut on TR8×4 (0.20) holds with about 14 % margin, while a lubricated or PTFE-filled nut (0.10 / 0.08) back-drives; TR8×8 back-drives with every listed grade.
- $\mu = 0.10$: $T_{\text{raise}} = 15.0\ \text{mN·m}$, $\eta = 0.63$, $T_{\text{lower}} = -4.0\ \text{mN·m}$ (back-drives). $\mu = 0.20$: $T_{\text{raise}} = 20.8\ \text{mN·m}$, $\eta = 0.45$, $T_{\text{lower}} = +1.3\ \text{mN·m}$ (holds).
- SFU1204 at the same load: $T_{\text{drive}} = 14.7\times0.004/(2\pi\times0.9) = 10.4\ \text{mN·m}$, $T_{\text{back}} = 8.4\ \text{mN·m}$.
- Whirl, $L = 0.40\ \text{m}$, steel ($E = 200\ \text{GPa}$, $\rho = 7850\ \text{kg/m}^3$): simple–simple $n_{cr} = 4090\ \text{rev/min}$ (vendor formula: 4160); fixed–free $1470\ \text{rev/min}$, i.e. $0.8\times1470/60\times4\ \text{mm} = 79\ \text{mm/s}$ of Z feed.
- Buckling, $I = 4.51\times10^{-11}\ \text{m}^4$: $\pi^2EI/L^2 = 556\ \text{N}$; fixed–free $139\ \text{N}$ (111 N at 80 %), nine times the static load.
- Stiffness with $k_{\text{nut}} = 11$, $k_{\text{thrust}} = 18\ \text{N/µm}$ and the nut 200 mm from the bearing ($A_rE/L_x = 23.8\ \text{N/µm}$): $k_z = 5.3\ \text{N/µm}$, so the 14.7 N load compresses the chain by $2.8\ \text{µm}$.
- Lead accuracy 0.1 mm per 300 mm gives up to $83\ \text{µm}$ over 250 mm of Z (0.033 %). A periodic error $e_p$ at $h = 0.2\ \text{mm}$ produces $\Delta h_{\max} = 2e_p\sin(\pi\times0.2/4) = 0.31\,e_p$ repeating every 20 layers; on a TR8×8 it is $0.16\,e_p$ every 40 layers. Full-step travel is $20\ \text{µm}$ ($l = 4$) or $40\ \text{µm}$ ($l = 8$).
