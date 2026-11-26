---
id: references/dynamics/belt-thermal-tension-corexy-mismatch
schema_version: 1
record_type: reference
domain: dynamics
title: Belt Tension Rise in a Heated Chamber & CoreXY A/B Belt Mismatch Coupling
summary: CTE-mismatch tension rise of a cold-tensioned belt on a hot aluminium frame (checked against a Voron 2.4 pluck measurement), and the 2-DOF X/Y coupling of a CoreXY whose A and B belt loops differ in stiffness.
tags:
  - belt
  - tension
  - thermal
  - corexy
  - input-shaper
  - printsim
verification: community_reported
used_by:
  - printsim
variables:
  - symbol: "\\Delta T"
    unit: N
    description: Belt tension change between the tension-setting temperature and chamber temperature
  - symbol: "\\alpha_{\\text{frame}}, \\alpha_{\\text{cord}}"
    unit: 1/K
    description: Linear thermal expansion of the frame material and of the belt tension member
  - symbol: "k_A, k_B"
    unit: N/m
    description: Effective stiffness of the CoreXY A and B belt loops
constants:
  cord_cte_e_glass_1_per_k: 5.0e-6
  cord_cte_aramid_1_per_k: -2.0e-6
  cord_cte_steel_1_per_k: 11.5e-6
  voron24_pluck_hz_cold_21c: 100
  voron24_pluck_hz_hot_over_50c: 145
  voron24_tension_cold_n: 7.6
  voron24_tension_hot_n: 15.9
  gates_2gt_unit_mass_g_per_m_per_mm: 1.4
  gates_2gt_ea_lb_per_in_per_in_width: 18000
  gates_narrow_width_derate_under_quarter_inch: 0.82
  gates_narrow_width_derate_quarter_to_half_inch: 0.90
  voron_ab_belt_pluck_hz_150mm: 110
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/kinematics/corexy-motion
sources:
  - type: measurement
    title: Voron forum — Belt tension vs temperature (Voron 2.4 A/B belts)
    url: https://forum.vorondesign.com/threads/belt-tension-vs-temperature.419
    accessed: "2026-11-26"
    notes: "A/B belts read about 100 Hz (1.7 lb) at 21 C and about 145 Hz (about 3.5 lb) above 50 C chamber on a 150 mm span. Single community report."
  - type: datasheet
    title: Gates / SDP-SI Belt Tensile Properties table
    url: https://fab.cba.mit.edu/classes/865.21/topics/mechanical_design/reference/BeltTensileProperties.pdf
    accessed: "2026-11-26"
    notes: "2M GT2 neoprene/fiberglass 18,000 lb/in per inch width on a unit-strain basis; reduce 10 % for 1/4-1/2 in widths and 18 % below 1/4 in, giving EA of about 15.5 kN (6 mm) and 25.5 kN (9 mm)."
  - type: datasheet
    title: Gates Sonic Tension Meter 550C Manual (EMEA)
    url: https://www.gates.com/content/dam/documents-library/operating-manuals/sonic-tension-meter-manual-emea.pdf
    accessed: "2026-11-26"
    notes: "T = 4 S^2 M W f^2 x 1e-9; PowerGrip GT3 2MGT unit mass 1.4 g/m per mm width."
  - type: github
    title: Voron documentation — Secondary printer tuning (belt tension)
    url: https://docs.vorondesign.com/tuning/secondary_printer_tuning.html
    accessed: "2026-11-26"
    notes: "A/B belts about 110 Hz on a 150 mm span, roughly 2 lb."
  - type: paper
    title: Wang et al. (2018), Nominal Stiffness of GT-2 Rubber-Fiberglass Timing Belts, Robotics 7(4), 75
    url: https://www.mdpi.com/2218-6581/7/4/75
    accessed: "2026-11-26"
    notes: "No constant-stiffness region; tangent modulus roughly doubles between zero strain and 0.5 %. Printer pretensions sit in that toe."
  - type: github
    title: Klippain Shake&Tune — belts comparison documentation
    url: https://raw.githubusercontent.com/Frix-x/klippain-shaketune/main/docs/macros/compare_belts_responses.md
    accessed: "2026-11-26"
    notes: "A and B responses should overlap; one or two paired peaks are normal. Tightening moves a peak up and to the right with a slight frequency change."
  - type: measurement
    title: "CloakedWayne, Monolith Discord #updates — AWD vs 2WD and stepper-current input-shaper comparisons on one 300 mm testbed (2025)"
    url: https://discord.com/channels/1227971059764953230/1333846047071539324/1417063598223786015
    accessed: "2026-11-26"
    notes: "Controlled same-machine tests, 10 mm Gates EPDM belts at about 20 lbf (89 N), LDO 42STH48-2504AH at 36 V, Beacon, room temperature. AWD at 2.5 A (2025-07-10): X ZV 178.6 Hz, Y ZV 114.4 Hz. 2WD the same day: X ZV 129.0 Hz, Y ZV 83.2 Hz (frequency ratio 1.38 on both axes, i.e. the belt path is twice as compliant in 2WD). Stepper-current sweep in AWD, Y ZV: 97.4 / 104.0 / 107.6 / 110.4 / 111.6 Hz at 1.0 / 1.5 / 2.0 / 2.5 / 2.8 A; 1/f^2 is linear in 1/I, motor share about 19 % at 2.5 A. Values read from the posted Klipper graphs."
updated: "2026-11-26"
---

## Overview

Two belt effects that shape an input-shaper graph and are not captured by a single constant
stiffness: tension changes with chamber temperature, and unequal A/B loops couple X and Y.

## Governing Equations

### 1. CTE-mismatch tension rise
$$
\Delta T = EA_{\text{static}}\,(\alpha_{\text{frame}} - \alpha_{\text{cord}})\,(T_{\text{chamber}} - T_{\text{set}})
$$
For 6 mm 2GT fiberglass on aluminium ($\Delta\alpha \approx 18.6$ ppm/K), 7.6 N at 21 °C becomes about
15 N at 53 °C, against about 15.9 N measured.

### 2. CoreXY A/B coupling
With the motors holding, belt A stretches by $x + y$ and belt B by $x - y$:
$$
K = \begin{bmatrix} k_A + k_B & k_A - k_B \\ k_A - k_B & k_A + k_B \end{bmatrix}, \qquad M = \operatorname{diag}(m_x, m_y)
$$
In the perimeter CoreXY routing the two branches of each belt are about equal at bed centre (each about the frame half-perimeter), so a 2WD layout has half the belt stiffness of an AWD layout with four short branches. Matched loops leave X and Y uncoupled. With a constant $EA$, a tension difference alone does not
change stiffness; the loops differ through the low-tension toe and path length.

## Gaps

No controlled tension sweep with published accelerometer data was found, and no measured damping
for GT2 or polyurethane timing belts.
