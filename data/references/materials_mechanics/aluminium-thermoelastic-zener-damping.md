---
schema_version: 1
id: references/materials_mechanics/aluminium-thermoelastic-zener-damping
record_type: reference
domain: materials_mechanics
title: "Aluminium Flexural Material Damping — Measured Loss Factors (6061-T6, 2024-T4) and the Zener Thermoelastic Model"
summary: "Measured flexural loss factors of aluminium beams in vacuum at 15-1500 Hz (NASA TM-104626 for 6061-T6, NASA TN D-2893 for 2024-T4) and the Zener thermoelastic formula that reproduces them. Loss factor peaks near 0.0023 at a frequency proportional to 1/thickness^2, so it must be computed per member from wall thickness and frequency and applied to bending strain energy only."
verification: datasheet
updated: "2026-11-29"
used_by:
  - printsim
tags:
  - damping
  - loss-factor
  - thermoelastic-damping
  - zener
  - aluminium
  - 6061-t6
  - strain-energy-damping
  - printsim
related_ids:
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/materials_mechanics/aluminium-extrusion-frame-stiffness
  - references/materials_mechanics/gantry-beam-deflection
  - references/materials_mechanics/extrusion-cavity-fillings-composite-damping
constants:
  al6061_t6_flexural_loss_factor_124p7hz_ratio: 0.00149
  al6061_t6_flexural_loss_factor_343p8hz_ratio: 0.000595
  al6061_t6_flexural_loss_factor_673p5hz_ratio: 0.000310
  al6061_t6_specimen_thickness_mm: 1.592
  al6061_t6_test_temperature_c: 22.0
  al6061_t6_zener_peak_loss_factor_ratio: 0.00227
  al6061_t6_zener_peak_frequency_1p59mm_hz: 40.0
  al2024_t4_2p54mm_loss_factor_15p18hz_min_ratio: 0.00264
  al2024_t4_2p54mm_loss_factor_15p18hz_max_ratio: 0.00301
  al2024_t4_2p54mm_loss_factor_30p30hz_min_ratio: 0.00181
  al2024_t4_2p54mm_loss_factor_30p30hz_max_ratio: 0.00203
  al2024_t4_2p54mm_loss_factor_71p60hz_min_ratio: 0.000928
  al2024_t4_2p54mm_loss_factor_71p60hz_max_ratio: 0.000964
  al2024_t4_2p54mm_loss_factor_153p2hz_min_ratio: 0.000502
  al2024_t4_2p54mm_loss_factor_153p2hz_max_ratio: 0.000517
  al2024_t4_2p54mm_loss_factor_306p5hz_min_ratio: 0.000236
  al2024_t4_2p54mm_loss_factor_306p5hz_max_ratio: 0.000242
  al2024_t4_2p54mm_loss_factor_716p2hz_min_ratio: 0.000114
  al2024_t4_2p54mm_loss_factor_716p2hz_max_ratio: 0.000117
  al2024_t4_2p54mm_loss_factor_1572hz_min_ratio: 0.0000445
  al2024_t4_2p54mm_loss_factor_1572hz_max_ratio: 0.0000485
  al2024_t4_5p08mm_loss_factor_76p26hz_min_ratio: 0.000233
  al2024_t4_5p08mm_loss_factor_76p26hz_max_ratio: 0.000290
  al2024_t4_1p27mm_loss_factor_314p8hz_min_ratio: 0.000807
  al2024_t4_1p27mm_loss_factor_314p8hz_max_ratio: 0.000830
  al2024_t4_test_temperature_c: 21.0
  al_alloy_transverse_loss_factor_floor_ratio: 0.00003
  al_alloy_longitudinal_torsional_loss_factor_min_ratio: 0.0001
  al_alloy_longitudinal_torsional_loss_factor_max_ratio: 0.001
variables:
  - symbol: "\\eta"
    unit: dimensionless
    description: "Flexural loss factor (eta = 1/Q = 2*zeta at resonance)"
  - symbol: "\\Delta"
    unit: dimensionless
    description: "Thermoelastic relaxation strength, alpha^2 E T / (rho c_p); peak loss factor is Delta/2"
  - symbol: "h"
    unit: m
    description: "Thickness of the member in the bending direction"
  - symbol: "f_Z"
    unit: Hz
    description: "Zener (peak-loss) frequency, pi k / (2 rho c_p h^2)"
  - symbol: "\\alpha"
    unit: 1/K
    description: "Linear thermal expansion coefficient"
  - symbol: "k"
    unit: W/(m*K)
    description: "Thermal conductivity"
sources:
  - type: paper
    title: "H. Leidecker, Elastic Moduli and Damping of Vibrational Modes of Aluminum/Silicon Carbide Composite Beams, NASA TM-104626, Goddard SFC, March 1996"
    url: "https://ntrs.nasa.gov/api/citations/19960015944/downloads/19960015944.pdf"
    accessed: "2026-11-28"
    notes: "Table 3.4 (p.13): 6061-T6 CONTROL beam, 254.05 x 12.72 x 1.592 mm, free-free on threads at nodal lines, 22 +/- 2 C, strain <= 1e-3, driven-resonance bandwidth cross-checked by free decay (agree 3-10 %), vacuum better than 1e-6 torr; loss factor g = 1/Q = 14.9e-4, 5.95e-4, 3.10e-4 at 124.7, 343.8, 673.5 Hz. Table 4.1: Zener peak 0.00227 +/- 3 % at 40 Hz +/- 15 % computed from measured thermal properties. Chapter 1 p.2: about 3e-5 transverse and 1e-4 to 1e-3 longitudinal/torsional for unspecified aluminium alloys, stated in passing without conditions. Appendix C: Zener formula."
  - type: paper
    title: "N. Granick and J. E. Stern, Material Damping of Aluminum by a Resonant-Dwell Technique, NASA TN D-2893, Goddard SFC, August 1965"
    url: "https://ntrs.nasa.gov/api/citations/19650021096/downloads/19650021096.pdf"
    accessed: "2026-11-28"
    notes: "Table 4 'Beam Damping Measurements in Vacuum' (p.19): 2024-T4 double-cantilever reeds machined from one bar, 70 F, 0.2 torr, root stress 4,500-19,400 psi (31-134 MPa), column 'Damping Coefficient g_s x 10^4' with g_s = 1/Q. Figures 14-15 compare with Zener. In air the apparent damping was up to about 10x the material value. Scanned PDF with no text layer."
  - type: paper
    title: "E. F. Crawley and M. C. van Schoor, Material Damping in Aluminum and Metal Matrix Composites, J. Composite Materials 21, June 1987"
    url: "https://ntrs.nasa.gov/citations/19870062523"
    accessed: "2026-11-28"
    notes: "Abstract only: 2024-T3 and 6061-T4 beams measured by free decay in free fall in vacuum followed the Zener model at very low stress and rose above it at higher stress below the relaxation frequency. No numeric values taken."
---

## Overview

Flexural "material" damping of aluminium in the 15-1500 Hz band is thermoelastic (Zener) damping: bending puts one face in compression and the other in tension, the faces change temperature in opposite directions, and heat flowing across the thickness dissipates energy. It is therefore a property of the member (thickness and frequency), not a material constant. The measured values below were taken in vacuum on thin solid strips and agree with the Zener formula.

All constants in this record were read from the cited NASA reports and passed a three-vote source check in a deep-research run on 2026-11-28. None is for 6063-T5 extrusion, and none is at 50-70 C.

## Governing Equations

$$
\eta(f) = \Delta\,\frac{f/f_Z}{1 + (f/f_Z)^2}, \qquad \Delta = \frac{\alpha^2 E\,T}{\rho\,c_p}, \qquad f_Z = \frac{\pi\,k}{2\,\rho\,c_p\,h^2}
$$

The peak loss factor is $\Delta/2$ at $f = f_Z$ (Granick & Stern Eq. 3; Leidecker Appendix C). $T$ is absolute temperature.

## Measured Values

| Alloy, thickness | Frequency (Hz) | Loss factor | Conditions | Source |
|---|---|---|---|---|
| 6061-T6, 1.592 mm | 124.7 | 14.9e-4 | 22 C, vacuum, strain <= 1e-3 | TM-104626 Table 3.4 |
| 6061-T6, 1.592 mm | 343.8 | 5.95e-4 | same | same |
| 6061-T6, 1.592 mm | 673.5 | 3.10e-4 | same | same |
| 2024-T4, 2.54 mm | 15.18 | 26.4-30.1e-4 | 21 C, vacuum, root stress 31-134 MPa | TN D-2893 Table 4 |
| 2024-T4, 2.54 mm | 30.30 | 18.1-20.3e-4 | same | same |
| 2024-T4, 2.54 mm | 71.60 | 9.28-9.64e-4 | same | same |
| 2024-T4, 2.54 mm | 153.2 | 5.02-5.17e-4 | same | same |
| 2024-T4, 2.54 mm | 306.5 | 2.36-2.42e-4 | same | same |
| 2024-T4, 2.54 mm | 716.2 | 1.14-1.17e-4 | same | same |
| 2024-T4, 2.54 mm | 1572 | 0.445-0.485e-4 | same | same |
| 2024-T4, 5.08 mm | 76.26 | 2.33-2.90e-4 | same | same |
| 2024-T4, 1.27 mm | 314.8 | 8.07-8.30e-4 | same | same |

## Assumptions & Valid Domain

- Applies to bending strain energy only. Thermoelastic loss is negligible for axial, membrane and torsional strain; the only figure for those is the order-of-magnitude statement in TM-104626 Chapter 1 (about 1e-4 to 1e-3, no conditions given).
- Low-amplitude floor. Crawley & van Schoor report damping above the Zener value at moderate stress below the relaxation frequency, and TN D-2893 shows a rise above about 138 MPa.
- Vacuum data. Air and clamp losses add to this; TN D-2893 measured up to about 10x the material value in air.
- No direct measurement on a hollow 6063-T5 extrusion was found. Which thickness governs a frame mode (local wall or overall section depth) is not established by these sources.
- No measured value at 50-70 C was found; the formula scales $\Delta$ with absolute temperature.

## Simulation Notes (`printsim`)

- Do not enter one aluminium loss factor for the whole frame. Compute $\eta$ per member from its bending thickness and the mode frequency, and weight by that member's bending strain-energy share.
- Away from the peak the loss factor falls to 1e-4 or below, so in most printer modes aluminium material damping is small beside joints, polymer parts and belts.

## Worked Example

Recomputed in Python with nominal handbook constants for 6061-T6 (E = 68.9 GPa, alpha = 23.6e-6 /K, rho = 2700 kg/m^3, c_p = 896 J/(kg K), k = 167 W/(m K), T = 295 K). These constants are not taken from the cited reports.

- $\Delta = 0.00468$, peak $\eta = 0.00234$ (TM-104626: 0.00227 +/- 3 %).
- $f_Z$ at h = 1.592 mm: 42.8 Hz (TM-104626: 40 Hz +/- 15 %).
- Predicted $\eta$ at 124.7 / 343.8 / 673.5 Hz: 14.4e-4 / 5.74e-4 / 2.96e-4, against measured 14.9e-4 / 5.95e-4 / 3.10e-4.
- With nominal 6063-T5 constants (k = 209 W/(m K), c_p = 900 J/(kg K)) the same formula gives $f_Z$ = 34 Hz for a 2 mm wall and 60 Hz for a 1.5 mm wall. This is a calculation, not a measurement.
