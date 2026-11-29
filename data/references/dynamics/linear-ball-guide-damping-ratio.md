---
schema_version: 1
id: references/dynamics/linear-ball-guide-damping-ratio
record_type: reference
domain: dynamics
title: "Linear Ball Guide Damping Ratio — Measured Dry and Oil-Lubricated Values versus Preload and Contact Area (Imai & Noguchi 2021)"
summary: "Measured carriage-on-rail damping ratio of recirculating-ball linear guides from impulse tests (Imai & Noguchi, J. JSPE 87(8), 2021): dry 0.3-1.55 % following zeta = 2.49 x (Hertz contact area / load), oil up to about 5 % following an added viscosity term, and lower damping at higher preload on a size 25 production guide. No grease condition and no miniature 7-15 mm guide was tested."
verification: datasheet
updated: "2026-11-29"
used_by:
  - printsim
tags:
  - damping
  - linear-rail
  - linear-guide
  - preload
  - lubrication
  - hertz-contact
  - strain-energy-damping
  - printsim
related_ids:
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/materials_mechanics/hertzian-linear-rail-contact
  - references/materials_mechanics/rail-grade-clearance-and-ball-sharing
  - references/dynamics/friction-stribeck-lugre-stick-slip
constants:
  ball_guide_dry_damping_coeff_alpha_mpa: 2.49
  ball_guide_dry_damping_ratio_min_ratio: 0.003
  ball_guide_dry_damping_ratio_max_ratio: 0.0155
  ball_guide_dry_fit_contact_area_per_load_min_mm2_per_n: 0.0012
  ball_guide_dry_fit_contact_area_per_load_max_mm2_per_n: 0.0062
  ball_guide_oil_beta_prefactor_ratio: 0.0166
  ball_guide_oil_beta_viscosity_exponent_ratio: 1.763
  ball_guide_test_temperature_c: 25.0
  ball_guide_damping_ratio_dry_graph_ratio: 0.014
  ball_guide_damping_ratio_vg68_graph_ratio: 0.019
  ball_guide_damping_ratio_vg100_graph_ratio: 0.023
  ball_guide_damping_ratio_vg150_graph_ratio: 0.032
  ball_guide_damping_ratio_vg220_graph_ratio: 0.051
  ball_guide_graph_contact_area_per_load_mm2_per_n: 0.0055
  size25_preload_light_ball_oversize_um: 0.95
  size25_preload_medium_ball_oversize_um: 3.18
  size25_preload_heavy_ball_oversize_um: 4.92
  size25_pitch_dry_light_preload_min_ratio: 0.007
  size25_pitch_dry_light_preload_max_ratio: 0.011
  size25_pitch_dry_medium_preload_ratio: 0.0065
  size25_pitch_dry_heavy_preload_ratio: 0.0055
  size25_pitch_vg100_light_preload_min_ratio: 0.010
  size25_pitch_vg100_light_preload_max_ratio: 0.018
  size25_pitch_vg100_medium_preload_min_ratio: 0.0085
  size25_pitch_vg100_medium_preload_max_ratio: 0.010
  size25_pitch_vg100_heavy_preload_ratio: 0.007
  size25_pitch_vg220_light_preload_min_ratio: 0.019
  size25_pitch_vg220_light_preload_max_ratio: 0.040
  size25_pitch_vg220_medium_preload_min_ratio: 0.016
  size25_pitch_vg220_medium_preload_max_ratio: 0.019
  size25_pitch_vg220_heavy_preload_min_ratio: 0.012
  size25_pitch_vg220_heavy_preload_max_ratio: 0.015
  size25_pitch_mode_frequency_min_hz: 90.0
  size25_pitch_mode_frequency_max_hz: 480.0
  size25_vertical_dry_light_preload_min_ratio: 0.007
  size25_vertical_dry_light_preload_max_ratio: 0.011
  size25_vertical_dry_heavy_preload_ratio: 0.005
variables:
  - symbol: "\\zeta"
    unit: dimensionless
    description: "Modal damping ratio of the carriage on the rail, from half-power bandwidth of the impulse FRF"
  - symbol: "S"
    unit: mm^2
    description: "Total Hertz contact-ellipse area summed over all loaded balls"
  - symbol: "F"
    unit: N
    description: "Normal load on the guide (external load plus preload)"
  - symbol: "\\alpha"
    unit: N/mm^2
    description: "Dry damping coefficient in zeta = alpha * S/F (stored with the canonical MPa suffix; 1 MPa = 1 N/mm^2)"
  - symbol: "Z"
    unit: cSt
    description: "Kinematic viscosity of the oil at the oil temperature"
sources:
  - type: paper
    title: "Imai (THK) & Noguchi (Tokyo University of Science), J. Japan Society for Precision Engineering 87(8):704-709, 2021, doi:10.2493/jjspe.87.704 - paper on a damping model for linear motion ball guides (in Japanese; exact title not captured)"
    url: "https://www.jstage.jst.go.jp/article/jjspe/87/8/87_704/_article/-char/en"
    accessed: "2026-11-29"
    notes: "Impact hammer, half-power method, 25 C, carriage stationary, no seals. Model rig: 2-row guide, groove radius 2.889 mm, 90 deg contact, ball diameter 3.572-5.556 mm, 4-20 balls per row, dead-weight load 181-644 N, resonance about 450-540 Hz, 600 conditions x 8 repeats. Eq. 1 / Fig. 7: dry zeta = alpha * S/F, alpha about 2.49, giving 0.3-1.55 % over S/F = 1.2e-3 to 6.2e-3 mm^2/N. Eq. 2-5 / Figs. 10-11: oil adds beta * (S/F)^2 with beta = 0.0166 * Z^1.763 (Z about 170 / 240 / 385 / 580 cSt at 25 C for ISO VG68 / 100 / 150 / 220). Fig. 8 (graph-read, S/F = 5.5e-3 mm^2/N): about 1.4 / 1.9 / 2.3 / 3.2 / 5.1 % for dry / VG68 / VG100 / VG150 / VG220. Production guide: four-direction equal-load, size 25, preload by oversize balls +0.95 / +3.18 / +4.92 um; Fig. 13 (vertical mode, 371-1136 Hz) and Fig. 15 (pitching mode, 90-480 Hz), graph-read to about 0.1-0.15 percentage points. The authors' Introduction gives a general range of about 0.2-5 % for production guides. The authors call the model empirical."
---

## Overview

A recirculating-ball carriage on its rail is a lightly damped spring. The one study found with numbers measured the damping ratio from impulse tests and related it to the Hertz contact: more contact area per unit load gives more damping, oil adds a viscosity-dependent term, and raising preload lowers the damping ratio.

Every constant here passed a three-vote source check in a deep-research run on 2026-11-29. Constants ending `_graph_ratio` and all size 25 values were read from figures.

## Governing Equations

$$
\zeta_{dry} = \alpha\,\frac{S}{F}, \quad \alpha \approx 2.49\ \text{N/mm}^2; \qquad \zeta_{oil} = \alpha\,\frac{S}{F} + \beta\left(\frac{S}{F}\right)^2, \quad \beta = 0.0166\,Z^{1.763}
$$

$\zeta$ is a fraction, $S/F$ is in mm^2/N and $Z$ is in cSt. The unit convention for $\alpha$ is inferred from the figures and was confirmed numerically (2.49 x 5.5e-3 = 0.0137, matching the dry point in Fig. 8).

## Measured Values

Size 25 production guide, pitching mode, 90-480 Hz, 25 C (Fig. 15, graph-read). Arrows show the change as the loaded mass rises from about 10 to 70 kg.

| Preload (ball oversize) | Dry | VG100 oil | VG220 oil |
|---|---|---|---|
| Light (+0.95 um) | 1.1 -> 0.7 % | 1.8 -> 1.0 % | 4.0 -> 1.9 % |
| Medium (+3.18 um) | about 0.65 % | 0.85-1.0 % | 1.6-1.9 % |
| Heavy (+4.92 um) | about 0.55 % | about 0.7 % | 1.2-1.5 % |

Vertical mode, dry (Fig. 13): 1.1 -> 0.7 % at light preload (771 -> 371 Hz) and about 0.5 % at heavy preload (1136 -> 488 Hz). Points near 500-600 Hz read low because of coupling with a test-base mode.

## Assumptions & Valid Domain

- **No grease:** only dry and oil-lubricated contacts were tested. The oil law has not been tested for grease.
- **No miniature guides:** the product is size 25 and the rig uses 3.6-5.6 mm balls. Scaling to 7-15 mm rails through $S/F$ is an extrapolation.
- **No seals, stationary carriage:** end-seal friction and motion are excluded.
- **Frequency:** only the pitching mode (90-480 Hz) overlaps a printer's band; the rest is 370-1140 Hz.
- **Temperature:** 25 C only. The oil term should fall at 50 C as viscosity drops; that follows from the model and was not measured.
- **Single group:** all values come from one study, and the model is an empirical fit.
- Qualitative support from abstracts only: Sakai & Tanaka, Tribology International 144:106124 (2020), report that the lubricant effect on damping differs by vibration mode.

## Simulation Notes (`printsim`)

- For a dry or lightly oiled rail, a carriage damping ratio of 0.5-1.5 % is supported; higher preload sits at the low end.
- To estimate a miniature guide, compute $S/F$ from the Hertz contact in `references/materials_mechanics/hertzian-linear-rail-contact` and apply the dry law, labelling the result as extrapolated.
