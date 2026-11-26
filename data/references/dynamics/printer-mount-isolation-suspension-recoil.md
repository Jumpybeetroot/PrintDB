---
id: references/dynamics/printer-mount-isolation-suspension-recoil
schema_version: 1
record_type: reference
domain: dynamics
title: Printer Mount Dynamics — Isolator Feet, Frame Recoil & Suspension From Lines
summary: Rigid-body mount modes of a printer on elastomer feet or hung from lines, mount damping ratios, two-body frame recoil (reduced mass), pendulum/bounce formulas, and working-load stiffness of suspension lines.
tags:
  - mounting
  - feet
  - isolation
  - suspension
  - pendulum
  - recoil
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "f_n"
    unit: Hz
    description: Mount natural frequency from static deflection, f_n = 15.76 / sqrt(delta_mm), with delta divided by the dynamic/static stiffness ratio for rubber
  - symbol: "L"
    unit: m
    description: Free suspension line length (overhead anchor to frame attachment)
  - symbol: "EA"
    unit: N
    description: Working-load secant axial stiffness of one line (force per unit strain)
  - symbol: "T"
    unit: N
    description: Static tension per line, T = M g / n for n near-vertical lines
  - symbol: "m, M_f"
    unit: kg
    description: Moving (toolhead or gantry) mass and frame mass excluding the moving mass
constants:
  damping_ratio_natural_rubber: 0.05
  damping_ratio_neoprene: 0.05
  damping_ratio_felt_cork: 0.06
  damping_ratio_butyl: 0.12
  damping_ratio_silicone_hi_damp: 0.15
  sorbothane_50_duro_tan_delta_15hz: 0.62
  rubber_dynamic_to_static_ratio_60_duro: 1.3
  paracord_550_break_strength_n: 2447
  paracord_550_min_elongation_at_break_pct: 30
  paracord_550_working_ea_n: 4000
  uhmwpe_braid_ea_per_break_strength: 29
  uhmwpe_braid_200lb_working_ea_n: 26000
  wire_rope_7x7_stainless_modulus_gpa: 57.3
  wire_rope_1_5mm_ea_n: 101000
  shock_cord_quarter_inch_ea_n: 85
  shock_cord_quarter_inch_break_strength_n: 534
  nylon_mono_100lb_working_ea_n: 1700
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
sources:
  - type: datasheet
    title: Barry Controls — Isolator Selection Guide (Table 1 damping ratios; coupled sway/rocking modes)
    url: https://wp.optics.arizona.edu/optomech/wp-content/uploads/sites/53/2016/08/Barry-isolators-selection-guide.pdf
    accessed: "2026-11-26"
    notes: "C/Cc: steel spring 0.005, natural rubber 0.05, neoprene 0.05, felt/cork 0.06, butyl 0.12, silicone Hi-Damp 0.15, friction-damped spring 0.33. Worked example: K_h/K_v = 0.6 with a 24 Hz vertical mode gives coupled modes at 16.9 and 40.8 Hz."
  - type: datasheet
    title: Mason UK AB104 — natural frequency from static deflection and rubber dynamic/static ratio
    url: https://www.mason-uk.co.uk/wp-content/uploads/2017/09/ab104v2.pdf
    accessed: "2026-11-26"
    notes: "f_n = 15.76 / sqrt(delta_mm); good 60-durometer natural rubber ~1.3 dynamic/static, poor ~1.7."
  - type: datasheet
    title: Sorbothane Data Sheet 101 (2021) — material properties by durometer
    url: https://www.sorbothane.com/wp-content/uploads/101-sorbothane-material-properties.pdf
    accessed: "2026-11-26"
    notes: "tan delta at 5/15/30/50 Hz: 30 duro 0.72/0.78/0.80/0.80, 50 duro 0.57/0.62/0.64/0.65, 70 duro 0.28/0.33/0.36/0.37; dynamic modulus at 5 Hz 0.25/0.53/1.28 MPa."
  - type: paper
    title: University of Manchester, Structural Concepts — pendulum systems on parallel and inclined lines
    url: https://www.sites.se.manchester.ac.uk/structural-concepts/?p=554
    accessed: "2026-11-26"
    notes: "Parallel lines: measured 0.778 Hz vs 0.774 Hz predicted at L = 0.415 m, independent of mass and centre-of-gravity height. Inclined lines couple sway to rotation and raise the frequency."
  - type: datasheet
    title: Samson Rope AmSteel-Blue (12-strand HMPE) elastic elongation
    url: https://www.samsonrope.com/amsteel--blue
    accessed: "2026-11-26"
    notes: "Elastic elongation 0.46 / 0.70 / 0.96 % at 10 / 20 / 30 % of break strength, i.e. secant EA ~ 29 x break strength. Read from a search summary of the product page."
  - type: github
    title: RepRapFirmware HangprinterKinematics.cpp — DefaultSpringKPerUnitLength
    url: https://raw.githubusercontent.com/Duet3D/RepRapFirmware/3.5-dev/src/Movement/Kinematics/HangprinterKinematics.cpp
    accessed: "2026-11-26"
    notes: "Default 20000 N per unit strain; comment gives 20000-100000 N for 1.1 mm Garda UHMWPE line."
  - type: datasheet
    title: S3i wire rope technical data — modulus and stretch
    url: https://www.s3i.co.uk/wire-rope-technical.php
    accessed: "2026-11-26"
    notes: "E = 57.3 GPa (7x7) and 47.5 GPa (7x19) on nominal area pi D^2 / 4. Another distributor table gives 25-40 % higher on metallic area."
  - type: product_page
    title: MIL-C-5040H Type III paracord summary (Paracord Planet)
    url: https://www.paracordplanet.com/blog/paracord-strength-sizes-and-types
    accessed: "2026-11-26"
    notes: "Minimum break 550 lbf (2447 N), minimum elongation 30 %. No working-load load-elongation curve was found; working EA 4000 N is an estimate (about half the 8.2 kN secant at break)."
  - type: product_page
    title: MIL-C-5651 shock cord table (MilSpecMonkey)
    url: https://www.milspecmonkey.com/customize/elasticscord
    accessed: "2026-11-26"
    notes: "Type I 1/4 in: 120 lbf break, 10-18 lbf at 75 % elongation (secant EA 60-107 N). Secondary table."
  - type: measurement
    title: T. Sanladerer (2022), Wobbly 3D printer makes for better parts — Ender-3 V2 on elastic tie-downs vs feet
    url: https://toms3d.org/2022/05/30/wobbly-3d-printer-makes-for-better-parts/
    accessed: "2026-11-26"
    notes: "Hanging the printer gave prints identical to stock feet; compliant damped feet rang down fastest. No frequencies reported."
  - type: measurement
    title: CNC Kitchen — Reduce your 3D printing noise with a concrete paver
    url: https://www.cnckitchen.com/blog/reduce-your-3d-printing-noise-with-a-concrete-paver
    accessed: "2026-11-26"
    notes: "Prusa MK2 at 1 m: 67.7 dB(A) bare table, 59.6 felt, 57.5 printed spring feet, 56.5 paver on felt, 55.9 paver on soft foam."
updated: "2026-11-26"
---

## Overview

A printer on compliant feet, or hung from lines, has six whole-printer rigid-body modes. Far above
them the frame behaves as a free body: it recoils against the moving mass, which raises the drive
resonance slightly, and the mount modes show on a toolhead accelerometer without moving the nozzle
relative to the bed.

## Governing Equations

### 1. Mount natural frequency and transmissibility
$$
f_n = \frac{15.76}{\sqrt{\delta_{\text{mm}} / r_{\text{dyn}}}}\ \text{Hz}, \qquad T_{\max} \approx \frac{1}{2\zeta}
$$
Isolation begins above $\sqrt{2}\, f_n$.

### 2. Two-body recoil and reduced mass
$$
x_{\text{frame}} = -\frac{m}{m + M_f}\, x_{\text{rel}}, \qquad
f = f_{\text{fixed}} \sqrt{1 + \frac{m}{M_f}}
$$

### 3. Body hung from $n$ near-vertical lines
$$
f_{\text{sway}} = \frac{1}{2\pi}\sqrt{\frac{g}{L}}, \qquad
f_{\text{bounce}} = \frac{1}{2\pi}\sqrt{\frac{n\,EA}{L\,M}}, \qquad
f_{\text{yaw}} = f_{\text{sway}}\,\frac{b}{k_z}
$$
with lateral geometric stiffness $T/L$ per line, attachment radius $b$ and yaw radius of gyration
$k_z$. Sway is independent of mass.

## Gaps

No load-deflection data was found for common printer feet (Voron EPDM feet, HULA, felt), no loss
factors for nylon, HMPE or wire rope, and no accelerometer graph of a suspended printer.
