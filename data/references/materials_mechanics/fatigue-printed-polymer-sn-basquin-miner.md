---
id: references/materials_mechanics/fatigue-printed-polymer-sn-basquin-miner
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Fatigue Life of Printed Polymer Parts — S–N Curve & Basquin Law, Goodman Mean-Stress Correction, Miner Damage Sum, Notches, and FFF-Specific Caveats
summary: Stress-life (Wohler) curve in Basquin power-law form, Goodman / Gerber / Soderberg mean-stress corrections and why they are non-conservative for printed PLA, Miner's linear damage rule, stress concentration and the critical-distance treatment of notches, cyclic self-heating versus frequency, and the measured S-N constants and unifying design curve for FFF PLA.
tags:
  - fatigue
  - sn-curve
  - basquin
  - goodman
  - miner
  - fff
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\sigma_a, \\sigma_m, \\sigma_{\\max}"
    unit: Pa
    description: Stress amplitude, mean stress and maximum stress of the cycle; R = sigma_min / sigma_max is the load ratio and sigma_UTS the printed tensile strength in the loading direction
  - symbol: "N_f"
    unit: cycles
    description: Number of cycles to failure
  - symbol: "k, b"
    unit: dimensionless
    description: Negative inverse slope of the S-N line (Wohler exponent) and Basquin exponent b = -1/k
  - symbol: "\\sigma_A, N_{\\text{Ref}}"
    unit: "Pa, cycles"
    description: Endurance-limit stress extrapolated to the reference life (2e6 cycles here)
  - symbol: "K_t"
    unit: dimensionless
    description: Elastic stress concentration factor, peak stress over nominal stress
  - symbol: "L_M"
    unit: m
    description: Critical distance of the Theory of Critical Distances in the medium-cycle regime
constants:
  fff_pla_design_wohler_exponent_ratio: 5.5
  fff_pla_design_endurance_to_uts_ratio: 0.1
  fff_pla_design_reference_life_count: 2000000
  fff_pla_0deg_uts_mpa: 42.6
  fff_pla_0deg_endurance_amplitude_r_minus1_mpa: 10.4
  fff_pla_0deg_wohler_exponent_r_minus1_ratio: 7.7
  fff_pla_0deg_endurance_amplitude_r0_mpa: 6.1
  fff_pla_30deg_endurance_amplitude_r_minus1_mpa: 4.5
  fff_pla_30deg_wohler_exponent_r_minus1_ratio: 4.3
  fff_pla_test_frequency_hz: 10
  fff_pla_notch_critical_distance_coeff_mm: 16.4
  fff_pla_notch_critical_distance_exponent_ratio: -0.242
related_ids:
  - references/materials_mechanics/fff-orthotropic-laminate-infill
  - references/materials_mechanics/polymer-creep-findley-burgers-tts
  - references/materials_mechanics/part-warping-residual-stress-bed-adhesion
  - references/materials_mechanics/short-fiber-composites-halpin-tsai-orientation
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - materials/generic-pla
  - materials/generic-pa12-cf15
  - materials/polycarbonate-sheet
sources:
  - type: paper
    title: Ezeh & Susmel (2019), Fatigue strength of additively manufactured polylactide (PLA) - effect of raster angle and non-zero mean stresses, Int. J. Fatigue 126, 319-326 (accepted manuscript, CC BY-NC-ND)
    url: https://eprints.whiterose.ac.uk/146276/1/3D-printed%20PLA_plain%20Fatigue_IJFatigue.pdf
    accessed: "2026-11-26"
    notes: "Ultimaker 2 Extended+, 0.4 mm nozzle, 0.1 mm layers, 100 percent infill, 240 C nozzle, flat dog-bones 6 mm wide and 3 or 5 mm thick, axial sinusoidal load at 10 Hz, R = -1, -0.5, 0, 0.3, run-out 2e6 cycles. Table 1 Wohler constants (k, endurance amplitude at 2e6, scatter) and UTS per manufacturing angle; Goodman, Gerber, Dietman and elliptical relations (Eq. 1-4) all under-estimate the damage of mean stress in FFF PLA; maximum stress collapses all load ratios and angles into one band (scatter ratio about 2.9); unifying design curve k = 5.5, sigma_max = 0.1 UTS at 2e6 cycles for survival probability above 90 percent; failure by filament cracking plus de-bonding between filaments and between layers. DOI 10.1016/j.ijfatigue.2019.05.014."
  - type: paper
    title: Ezeh & Susmel (2020), On the notch fatigue strength of additively manufactured polylactide (PLA), Int. J. Fatigue 136, 105583 (accepted manuscript, CC BY-NC-ND)
    url: https://eprints.whiterose.ac.uk/158161/1/PLA_Notch_Fatigue_Accpeted%20Manuscript_LS.pdf
    accessed: "2026-11-26"
    notes: "Notched FFF PLA under R = -1 and R = 0; sharper notches lower fatigue strength; raster angle negligible also with notches; Theory of Critical Distances with L_M(N_f) = 16.4 N_f^-0.242 mm (Eq. 6) used with the k = 5.5, 0.1 UTS design curve; printed sharp notch root radius 0.15 +/- 0.05 mm; fatigue behaviour expected to be highly temperature sensitive. DOI 10.1016/j.ijfatigue.2020.105583."
  - type: paper
    title: Shanmugam et al. (2021), Fatigue behaviour of FDM-3D printed polymers, polymeric composites and architected cellular materials, Int. J. Fatigue 143, 106007 (open access)
    url: https://iris.uniroma1.it/retrieve/dadf45bb-effb-4c4b-a837-ecf51dcf5008/Shanmugam_Fatigue-behavior-FDM-3D_2021.pdf
    accessed: "2026-11-26"
    notes: Review - moulded polymers out-perform FDM prints in fatigue; voids, poor interlayer adhesion and sharp corners act as stress raisers; at high cycle frequency polymers soften or melt (thermal failure); strong dependence on temperature and load frequency; +45/-45 rasters reported to give the longest life in PLA and ABS; printed polyamide failed from micro-delamination at layer interfaces and higher porosity (13 percent) shortened life; fatigue data for fibre-filled FDM composites are scarce.
  - type: paper
    title: Wikipedia, Fatigue (material) / Goodman relation / Stress concentration
    url: https://en.wikipedia.org/wiki/Fatigue_(material)
    accessed: "2026-11-26"
    notes: "S-N (Wohler) curve; Basquin log-log relation in the form (delta eps_e)/2 = (sigma_f'/E)(2 N_f)^b, multiplied through by E here; Miner rule sum(n_i/N_i) = C with C taken as 1 for design and its limitations (no sequence effect, no scatter). Goodman line sigma_m/sigma_b + sigma_a/sigma_w = 1/n, Gerber parabola and Soderberg line with yield strength in place of ultimate, Soderberg the most and Gerber the least conservative (https://en.wikipedia.org/wiki/Goodman_relation). K_t defined as peak over nominal stress, K_t = 3 for a circular hole in an infinite plate, fatigue cracks start at concentrations even in ductile materials (https://en.wikipedia.org/wiki/Stress_concentration)."
updated: "2026-11-26"
---

## Overview

Printed parts in a printer see millions of small load cycles: belt-tension ripple at every direction change, toolhead inertia on carriage mounts, fan vibration on shrouds. Static strength says nothing about whether such a part cracks after a year. The stress-life method does, with three ingredients: an S–N line for the material as printed, a rule for cycles that are not fully reversed, and a rule for mixing stress levels. For FFF polymers each ingredient needs adjusting: the S–N line is steep and must come from printed specimens, the usual mean-stress corrections err on the unsafe side, and frequency matters because the material heats itself. Ply stiffness and static strength anisotropy are in `references/materials_mechanics/fff-orthotropic-laminate-infill`; sustained (non-cyclic) loads are in `references/materials_mechanics/polymer-creep-findley-burgers-tts`.

## Governing Equations

### 1. Cycle Description and S–N Curve (Basquin form)
$$
\sigma_a = \frac{\sigma_{\max} - \sigma_{\min}}{2}, \qquad \sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2}, \qquad R = \frac{\sigma_{\min}}{\sigma_{\max}}, \qquad \sigma_{\max} = \frac{2\,\sigma_a}{1 - R}
$$
$$
\sigma_a = \sigma_f'\,(2N_f)^{b} \quad\Longleftrightarrow\quad N_f = N_{\text{Ref}}\left(\frac{\sigma_A}{\sigma_a}\right)^{k}, \qquad k = -\frac{1}{b}
$$
A straight line on log–log axes, anchored either by the fatigue strength coefficient $\sigma_f'$ or by the endurance stress $\sigma_A$ at a reference life. Life is very sensitive to stress: a factor $x$ in stress changes life by $x^{k}$.

### 2. Mean-Stress Correction
Classical lines relating the allowable amplitude to its fully reversed value $\sigma_{A,R=-1}$:
$$
\text{Goodman:}\ \ \sigma_A = \sigma_{A,R=-1}\left(1 - \frac{\sigma_m}{\sigma_{UTS}}\right), \qquad \text{Gerber:}\ \ \sigma_A = \sigma_{A,R=-1}\left[1 - \left(\frac{\sigma_m}{\sigma_{UTS}}\right)^2\right]
$$
(Soderberg: yield strength in place of $\sigma_{UTS}$). For FFF PLA the Goodman and Gerber lines, and the Dietman and elliptical variants tested with them, under-estimate the damage done by a tensile mean stress. The measured data collapse instead when the S–N line is written in the maximum stress of the cycle:
$$
N_f = N_{\text{Ref}}\left(\frac{\sigma_{\max,A}}{\sigma_{\max}}\right)^{k}
$$

### 3. Miner's Linear Damage Rule
$$
D = \sum_i \frac{n_i}{N_{f,i}}, \qquad \text{failure at } D = C \ (C = 1 \text{ for design})
$$
with $n_i$ cycles applied at a level whose constant-amplitude life is $N_{f,i}$.

### 4. Notches
$$
K_t = \frac{\sigma_{\text{peak}}}{\sigma_{\text{nom}}}
$$
($K_t = 3$ at a circular hole in a wide plate.) Using $K_t\sigma_{\text{nom}}$ in section 1 is the conservative bound. For printed PLA the measured notch effect is described by the point method of the Theory of Critical Distances: take the linear-elastic stress at a distance $L_M/2$ ahead of the notch root, with
$$
L_M(N_f) = 16.4\,N_f^{-0.242}\ \text{mm}
$$
and enter the plain-material curve with that stress. Stress gradients much shorter than $L_M$ are averaged out.

### 5. Cyclic Self-Heating (derived)
For a sinusoidal stress of amplitude $\sigma_a$ on a linear viscoelastic material with storage modulus $E'$ and loss factor $\tan\delta$, the work dissipated per cycle and unit volume is $\pi\sigma_a^2\tan\delta/E'$ (integral of $\sigma\,d\varepsilon$, small $\tan\delta$), so the heating rate and the adiabatic temperature rise are
$$
\dot q = \frac{\pi f\,\sigma_a^2\,\tan\delta}{E'}, \qquad \frac{dT}{dt} = \frac{\dot q}{\rho\,c_p}
$$
Heating is linear in frequency and quadratic in stress, and it increases further as $E'$ falls with temperature; reviews report softening or melting (thermal failure) of polymers cycled at high frequency.

## Published Parameters (FFF PLA, 100 % infill, printed flat, 10 Hz)

| Manufacturing angle | Load ratio | $k$ | $\sigma_A$ at $2\times10^6$ (amplitude) | $\sigma_{UTS}$ |
| :--- | :--- | :--- | :--- | :--- |
| 0° | −1 | 7.7 | 10.4 MPa | 42.6 MPa |
| 0° | 0 | 7.4 | 6.1 MPa | 42.6 MPa |
| 30° | −1 | 4.3 | 4.5 MPa | 40.9 MPa |
| Design curve (survival > 90 %) | any, as $\sigma_{\max}$ | 5.5 | $0.1\,\sigma_{UTS}$ | — |

No S–N constants for printed ABS, ASA, PC or fibre-filled filaments were confirmed in an opened source.

## Assumptions & Valid Domain

- The design curve is for PLA printed flat at 100 % infill and tested axially in the plane of the layers. It does not cover loading across layer interfaces (Z direction), where de-bonding between layers is the weak link, nor sparse infill.
- Layer interfaces, inter-road voids and porosity act as built-in notches; printed polymers fall below moulded ones, and porosity shortens life. Raster angle shifts the curves, but for flat-printed PLA the effect is small enough to neglect for design, and ±45° rasters are reported as the longest-lived layup for PLA and ABS.
- S–N data are frequency-specific. Section 5 with a loss factor from a vibration damping ratio ($\tan\delta \approx 2\zeta$, valid at resonance) is an order-of-magnitude estimate; the published curve was measured at 10 Hz in room air and should not be applied to much higher frequencies or to parts in a heated chamber without a temperature check.
- Miner's rule ignores load sequence and scatter; printed-part scatter is wide (stress scatter ratios between 90 % and 10 % survival of 1.2–2.2 per test series).
- A fatigue-notch-factor formulation (notch sensitivity $q$) was not confirmed in an opened source and is not given; the critical-distance relation is calibrated for PLA only. Residual stress from printing (`references/materials_mechanics/part-warping-residual-stress-bed-adhesion`) and sustained preload add to $\sigma_{\max}$.

## Simulation Notes (`printsim` / `kalico`)

- For each printed load path, take the stress history from the motion plan, count cycles by level, convert each to $\sigma_{\max}$ and accumulate $D$ with sections 1–3 using the 0.1 $\sigma_{UTS}$, $k = 5.5$ curve unless a material-specific curve exists.
- Use the strength in the actual loading direction (road, transverse or interlayer value from the laminate reference) as $\sigma_{UTS}$; the interlayer value governs screw bosses and clamp ears printed upright.

## Worked Example

**Design curve.** PLA printed along the load with $\sigma_{UTS} = 50.23\ \text{MPa}$ (0° value stored in `references/materials_mechanics/fff-orthotropic-laminate-infill`): $\sigma_{\max,A} = 5.02\ \text{MPa}$ at $2\times10^6$ cycles. At $\sigma_{\max} = 7.5\ \text{MPa}$: $N_f = 2\times10^6 \times (5.023/7.5)^{5.5} = 2.2\times10^5$; at 10 MPa: $4.5\times10^4$; at 15 MPa: $4.9\times10^3$. A 10 % stress increase costs a factor $1.1^{5.5} = 1.69$ in life. Applying the same normalised curve to the 90° strength from that reference ($22.49\ \text{MPa}$; an extrapolation beyond the tested angles), 10 MPa lasts only about 550 cycles.

**Miner.** $2\times10^4$ cycles at 10 MPa plus $10^5$ cycles at 7.5 MPa: $D = 0.44 + 0.45 = 0.89$, just inside the limit.

**Mean stress.** Source data at 0°: $\sigma_{A,R=-1} = 10.4\ \text{MPa}$, $\sigma_{UTS} = 42.6\ \text{MPa}$. Goodman at $R = 0$ ($\sigma_m = \sigma_a$) predicts $\sigma_A = 10.4/(1 + 10.4/42.6) = 8.4\ \text{MPa}$; measured $6.1\ \text{MPa}$, so Goodman is 37 % unsafe (40 % at $R = 0.3$: 7.2 predicted, 5.1 measured). In maximum stress the same four series are $10.4$, $13.5$, $12.2$ and $14.6\ \text{MPa}$ for $R = -1$, $-0.5$, $0$, $0.3$.

**Notch.** $L_M = 1.77\ \text{mm}$ at $10^4$ cycles and $0.49\ \text{mm}$ at $2\times10^6$: the stress is read 0.9 mm and 0.25 mm from the notch root respectively, of the order of the 0.4 mm nozzle (road) width used in the source.

**Self-heating.** `materials/generic-pa12-cf15` ($E = 6200\ \text{MPa}$, damping ratio 0.038 so $\tan\delta \approx 0.076$, $\rho = 1180\ \text{kg/m}^3$, $c_p = 1500\ \text{J/(kg·K)}$) at $\sigma_a = 10\ \text{MPa}$: $\dot q = \pi f \times 10^{14} \times 0.076/6.2\times10^{9} = 3850 f\ \text{W/m}^3$, i.e. an adiabatic $0.13\ \text{K/min}$ at 1 Hz, $1.3\ \text{K/min}$ at 10 Hz and $13\ \text{K/min}$ at 100 Hz. For `materials/polycarbonate-sheet` ($E = 2350\ \text{MPa}$, damping ratio 0.045, $\rho = 1200$, $c_p = 1200$) the same stress gives $5.0\ \text{K/min}$ at 10 Hz.
