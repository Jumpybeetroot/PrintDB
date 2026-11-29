---
schema_version: 1
id: references/dynamics/elastomer-loss-factor-frequency-temperature
record_type: reference
domain: dynamics
title: "Elastomer Loss Factor versus Frequency, Temperature and Strain — Sorbothane (Shore 00 30/50/70) and 70 Shore A Polybutadiene"
summary: "Measured elastomer loss factors for mount and foot modelling: Sorbothane tan delta 0.28-0.80 at 5-50 Hz by durometer (manufacturer Data Sheet 101), and a 70 Shore A polybutadiene at 100 Hz from 32 to 93 C (0.27 falling to 0.21) and versus strain amplitude (NASA CR-134939). No measured curve for natural rubber, neoprene, nitrile, butyl or EPDM, and nothing for Sorbothane above 50 Hz or versus temperature."
verification: datasheet
updated: "2026-11-29"
used_by:
  - printsim
tags:
  - damping
  - loss-factor
  - tan-delta
  - elastomer
  - sorbothane
  - rubber
  - isolator
  - frame-feet
  - strain-energy-damping
  - printsim
related_ids:
  - references/dynamics/benchtop-isolator-feet-stiffness
  - references/dynamics/printer-mount-isolation-suspension-recoil
  - references/dynamics/damping-models-rayleigh-modal-conversions
constants:
  sorbothane_30d_tan_delta_5hz_ratio: 0.72
  sorbothane_30d_tan_delta_15hz_ratio: 0.78
  sorbothane_30d_tan_delta_30hz_ratio: 0.80
  sorbothane_30d_tan_delta_50hz_ratio: 0.80
  sorbothane_50d_tan_delta_5hz_ratio: 0.57
  sorbothane_50d_tan_delta_15hz_ratio: 0.62
  sorbothane_50d_tan_delta_30hz_ratio: 0.64
  sorbothane_50d_tan_delta_50hz_ratio: 0.65
  sorbothane_70d_tan_delta_5hz_ratio: 0.28
  sorbothane_70d_tan_delta_15hz_ratio: 0.33
  sorbothane_70d_tan_delta_30hz_ratio: 0.36
  sorbothane_70d_tan_delta_50hz_ratio: 0.37
  sorbothane_30d_glass_transition_c: -20.0
  sorbothane_50d_glass_transition_c: -25.0
  sorbothane_70d_glass_transition_c: -17.0
  polybutadiene_70a_shear_loss_factor_100hz_32c_ratio: 0.267
  polybutadiene_70a_shear_loss_factor_100hz_43c_ratio: 0.254
  polybutadiene_70a_shear_loss_factor_100hz_66c_ratio: 0.257
  polybutadiene_70a_shear_loss_factor_100hz_93c_ratio: 0.212
  polybutadiene_70a_shear_loss_factor_1000hz_32c_ratio: 0.125
  polybutadiene_70a_loss_factor_2pct_strain_min_ratio: 0.21
  polybutadiene_70a_loss_factor_2pct_strain_max_ratio: 0.26
  polybutadiene_70a_shear_loss_factor_10pct_strain_ratio: 0.30
  polybutadiene_70a_shear_loss_factor_0p4pct_strain_graph_ratio: 0.11
variables:
  - symbol: "\\tan\\delta"
    unit: dimensionless
    description: "Material loss factor (G''/G' in shear or E''/E' in compression)"
sources:
  - type: datasheet
    title: "Sorbothane Inc., Data Sheet 101 Material Properties, effective 8/17/21, page 1"
    url: "https://www.sorbothane.com/wp-content/uploads/101-sorbothane-material-properties.pdf"
    accessed: "2026-11-29"
    notes: "Tangent delta at 5 / 15 / 30 / 50 Hz for Shore 00 durometer 30 / 50 / 70. The tan delta rows state no test method, strain or temperature (the adjacent dynamic-modulus rows cite 10 / 15 / 20 % strain). Glass transition by peak tan delta per ASTM E 1640-13. The sheet says only that damping is reduced at elevated temperature up to 200 F; no value above 50 Hz and no tan delta versus temperature."
  - type: paper
    title: "A. J. Smalley & J. M. Tessarzik, Development of Procedures for Calculating Stiffness and Damping Properties of Elastomers in Engineering Applications, Part III, NASA CR-134939, Mechanical Technology Inc., 1975"
    url: "https://ntrs.nasa.gov/api/citations/19760013185/downloads/19760013185.pdf"
    accessed: "2026-11-29"
    notes: "Polybutadiene Nichols NEX156G, 70 Shore A. Base-excitation resonant-mass method; shear specimen of 8 elements, 3.175 mm thick, 49.55 cm^2. Table X (p.111): G''/G' at 100 Hz computed from the tabulated power-law fits at 32 / 43 / 66 / 93 C (the 43 C row is given as 50 C in the report text and figures; the 93 C row is the weakest, Table IX has an exponent typo). The 1000 Hz value was derived from the same table during the source check. Fig. 115 and pp.176-177: 0.21-0.26 at 0.02 double-amplitude strain for all geometries over 175-1000 Hz at 32 C, 0.30 in shear at 0.1 strain, and about 0.11 in shear at 0.004 strain (graph-read). One of three checkers dissented on the Table X values without stating why; the other two reproduced the digits."
---

## Overview

Feet and isolators contribute damping in proportion to their strain-energy share times the elastomer loss factor, which varies with compound, frequency, temperature and strain. This record holds the measured values that could be verified. Every constant passed a three-vote source check in a deep-research run on 2026-11-29 (the polybutadiene table on a 2-1 vote).

The Sorbothane 50 durometer values at 5, 30 and 50 Hz are also carried in `references/dynamics/benchtop-isolator-feet-stiffness`; the two records agree.

## Measured Values

Sorbothane tan delta (Data Sheet 101; temperature and strain not stated):

| Frequency (Hz) | Shore 00 30 | Shore 00 50 | Shore 00 70 |
|---|---|---|---|
| 5 | 0.72 | 0.57 | 0.28 |
| 15 | 0.78 | 0.62 | 0.33 |
| 30 | 0.80 | 0.64 | 0.36 |
| 50 | 0.80 | 0.65 | 0.37 |

Polybutadiene, 70 Shore A, in shear (NASA CR-134939):

| Loss factor | Frequency | Temperature | Strain (double amplitude) |
|---|---|---|---|
| 0.267 | 100 Hz | 32 C | low |
| 0.254 | 100 Hz | 43 C (50 C in the report text) | low |
| 0.257 | 100 Hz | 66 C | low |
| 0.212 | 100 Hz | 93 C | low |
| 0.125 | 1000 Hz | 32 C | low |
| about 0.11 | 175-1000 Hz | 32 C | 0.4 % (graph-read) |
| 0.21-0.26 | 175-1000 Hz | 32 C | 2 % |
| 0.30 | 175-1000 Hz | 32 C | 10 % |

## Assumptions & Valid Domain

- **Polybutadiene is an analogue.** It is not a common foot compound; it shows how a filled rubber's loss factor changes with temperature and strain, not what neoprene or natural rubber feet do.
- **No verified data** for natural rubber, neoprene, nitrile, butyl or EPDM versus frequency or durometer.
- **Sorbothane limits:** nothing above 50 Hz and nothing versus temperature. Its glass transition is near -20 C, so room temperature is well above the loss peak.
- **Rule of thumb only:** Sorbothane Data Sheet 102, Fig. 2, labels natural rubber (30 Shore A) and neoprene (40 Shore A) with damping ratio 0.05 (loss factor about 0.10). The plot is schematic and internally inconsistent, so the value is not stored as a constant.
- **Rejected:** a 2023 paper reporting loss factor of about 0.023 for natural rubber and neoprene pads at 1500 Hz has an internally inconsistent table and was not checked. Do not use it.

## Simulation Notes (`printsim`)

- Sorbothane loss factor rises only slightly from 5 to 50 Hz, so holding the 50 Hz value to 200 Hz is a mild extrapolation; say so where it is used.
- Strain amplitude matters for filled rubber: the polybutadiene loss factor nearly triples between 0.4 % and 10 % strain.
