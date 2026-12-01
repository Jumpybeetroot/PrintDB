---
id: references/dynamics/ancf-belt-sheave-contact-crosscheck
schema_version: 1
record_type: reference
domain: dynamics
title: ANCF Beam Models of Belts on Sheaves (Exudyn) and the PrintSim Span-Flapping Cross-Check
summary: "Ntarladima, Pieber & Gerstmayr (2023) model belts and ropes as 2D ANCF beams under large deformation in contact with sheaves (penalty spring-damper normal contact, bristle friction compatible with implicit time integration), implemented in the open-source Exudyn multibody code. PrintSim uses an Exudyn ANCF cable as an independent check of its belt-span flapping model: a pinned, pretensioned 6 mm GT2 span kicked at mid-span rings within 0.11 % of the sine-shape model's first frequency at 9 and 40 N on 182 and 390 mm spans (2026-11-30)."
tags:
  - belt
  - ancf
  - exudyn
  - multibody
  - contact
  - friction
  - cross-check
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "T"
    unit: N
    description: Belt tension applied at the free end of the test span
  - symbol: "l"
    unit: m
    description: Span length of the test span (pinned at one end, held sideways and free to slide axially at the other)
  - symbol: "f_1"
    unit: Hz
    description: First sideways (flapping) frequency of the span
constants:
  crosscheck_max_difference_pct: 0.11
  crosscheck_short_span_mm: 182
  crosscheck_long_span_mm: 390
  crosscheck_low_tension_n: 9
  crosscheck_high_tension_n: 40
  crosscheck_cable_elements_count: 24
  gt2_6mm_182mm_9n_printsim_f1_hz: 90.48
  gt2_6mm_182mm_9n_exudyn_f1_hz: 90.58
  gt2_6mm_390mm_40n_printsim_f1_hz: 89.0
  gt2_6mm_390mm_40n_exudyn_f1_hz: 89.09
related_ids:
  - references/dynamics/axially-moving-belt-span-flapping
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/time-integration-newmark-hht-generalized-alpha
  - components/belts/gates-2gt-6mm-ll
sources:
  - type: paper
    title: "Ntarladima, Pieber & Gerstmayr (2023), A model for contact and friction between beams under large deformation and sheaves, Nonlinear Dynamics 111(22), 20643-20660 (doi 10.1007/s11071-023-08973-y)"
    url: https://doi.org/10.1007/s11071-023-08973-y
    accessed: "2026-11-30"
    notes: "Bibliographic details and abstract from Crossref (api.crossref.org/works/10.1007/s11071-023-08973-y), read 2026-11-30; the full text was not opened. Abstract: contact between sheaves and flexible axially moving beams; a 2D ANCF beam element with improved selective reduced integration for elastic and viscous forces; normal contact by a penalty spring-damper, contact detection with element-fitted bounding boxes and linear segments; tangential contact by a bristle friction model made compatible with implicit time integration; a belt-drive example converges and agrees with analytical solutions."
  - type: github
    title: "Exudyn (Johannes Gerstmayr, University of Innsbruck), flexible multibody dynamics code with ANCF cable elements, belt-drive and reeving-system examples (PyPI exudyn 1.14.6)"
    url: https://github.com/jgerstmayr/EXUDYN
    accessed: "2026-11-30"
    notes: "Version 1.14.6 installed from PyPI for the cross-check only (not a PrintSim dependency). Elements used: ObjectANCFCable2D via exudyn.beams.GenerateStraightLineANCFCable2D (flagged deprecated in 1.14.6 but working), MarkerNodePosition, Force, SensorNode; static solve for the pretension, then generalized-alpha dynamics (spectral radius 0.98, step 2e-5 s). The package also ships ALE cable elements and ObjectContactFrictionCircleCable2D for belts wrapping pulleys, which this check does not use."
  - type: github
    title: "PrintSim scripts/crosscheck_belt_sim_exudyn.py and tests/test_belt_drive_sim_exudyn.py"
    url: https://github.com/Jumpybeetroot/PrintSim/blob/main/scripts/crosscheck_belt_sim_exudyn.py
    accessed: "2026-11-30"
    notes: "Span: 6 mm GT2 as PrintSim models it at 9 N (mu 8.3 g/m, EA 22,511 N, EI 1.15e-5 N*m^2), 24 ANCF elements, pinned at x = 0, held sideways and pulled by T at x = l, kicked by 0.02 T at mid-span for 1 ms. Mid-span ringing read by a Hann-windowed, zero-padded FFT. Results (PrintSim / Exudyn, Hz): 9 N 182 mm 90.48 / 90.58; 9 N 390 mm 42.22 / 42.22; 40 N 182 mm 190.73 / 190.79; 40 N 390 mm 89.00 / 89.09."
updated: "2026-11-30"
---

## What the paper models

Ntarladima, Pieber & Gerstmayr (2023) treat a belt or rope as a two-dimensional beam under large deformation:
- **Beam element.** It uses the absolute nodal coordinate formulation (ANCF), with selective reduced integration for elastic and damping forces.
- **Sheave contact.** Contact between the beam and each sheave is computed segment by segment. A penalty spring-damper gives the normal force, and a bristle friction model gives the tangential force.
- **Where it runs.** The method is implemented in Exudyn. Its belt-drive examples include `beltDriveALE.py`, `beltDriveReevingSystem.py` and `beltDrivesComparison.py`.

## The PrintSim cross-check

PrintSim's belt drive simulator gives each free span sine shapes (`references/dynamics/axially-moving-belt-span-flapping`). As an independent check, the same span is built in Exudyn as a geometrically nonlinear ANCF cable:
1. pinned at one end;
2. held sideways but free to slide along the span at the other end, where the belt tension is applied;
3. solved statically for the pretension;
4. kicked at mid-span and left to ring.

| Tension (N) | Span (mm) | PrintSim f₁ (Hz) | Exudyn f₁ (Hz) | Difference |
| :---: | :---: | :---: | :---: | :---: |
| 9 | 182 | 90.48 | 90.58 | −0.11 % |
| 9 | 390 | 42.22 | 42.22 | 0.00 % |
| 40 | 182 | 190.73 | 190.79 | −0.03 % |
| 40 | 390 | 89.00 | 89.09 | −0.10 % |

The Exudyn cable carries its own geometric stiffness from large-deformation kinematics, axial stretch and bending, so the agreement checks the string-plus-bending shapes, not just the formula.

## Limits

- **Stationary span only.** The check uses a span at rest between fixed ends. It does not exercise belt speed, pulley wraps or friction, which the paper's contact model and Exudyn's ALE elements cover.
- **What it doesn't validate.** It says nothing about PrintSim's per-span tension model or its drive dynamics. Those are checked against closed forms in PrintSim's `tests/test_belt_drive_sim.py`.
- **Deprecated helper.** `GenerateStraightLineANCFCable2D` is flagged deprecated in Exudyn 1.14.6. A later Exudyn may need `GenerateBeamElementsAlongLine` instead.
