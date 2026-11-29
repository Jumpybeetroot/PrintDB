---
schema_version: 1
id: references/materials_mechanics/cfrp-laminate-flexural-loss-factor
record_type: reference
domain: materials_mechanics
title: "Carbon Fibre/Epoxy Flexural Loss Factor — Measured Unidirectional AS4/3501-6 Laminate Beams at 15-420 Hz"
summary: "Measured flexural loss factor of unidirectional AS4/3501-6 carbon/epoxy beams at 65 % fibre volume (Crane & Gillespie, DTRC SME-89-59): 0.0017-0.0028 along the fibres at 48-326 Hz and 0.0032-0.0118 across the fibres at 15-422 Hz, falling with frequency. Measured in air on clamped beams, so an upper bound on material damping. No data for pultruded rod, roll-wrapped tube, torsion or 50-70 C."
verification: datasheet
updated: "2026-11-29"
used_by:
  - printsim
tags:
  - damping
  - loss-factor
  - carbon-fiber
  - cfrp
  - composite
  - strain-energy-damping
  - printsim
related_ids:
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/materials_mechanics/gantry-beam-deflection
  - materials/carbon-fiber-3k-twill-tube
constants:
  cfrp_ud_fibre_volume_fraction_pct: 65.0
  cfrp_ud_specimen_thickness_mm: 2.5
  cfrp_ud_0deg_loss_factor_48p5hz_min_ratio: 0.00182
  cfrp_ud_0deg_loss_factor_48p5hz_max_ratio: 0.00223
  cfrp_ud_0deg_loss_factor_60p5hz_min_ratio: 0.00170
  cfrp_ud_0deg_loss_factor_60p5hz_max_ratio: 0.00231
  cfrp_ud_0deg_loss_factor_100p3hz_min_ratio: 0.00180
  cfrp_ud_0deg_loss_factor_100p3hz_max_ratio: 0.00221
  cfrp_ud_0deg_loss_factor_209hz_min_ratio: 0.00197
  cfrp_ud_0deg_loss_factor_209hz_max_ratio: 0.00283
  cfrp_ud_0deg_loss_factor_246hz_min_ratio: 0.00178
  cfrp_ud_0deg_loss_factor_246hz_max_ratio: 0.00222
  cfrp_ud_0deg_loss_factor_326hz_min_ratio: 0.00212
  cfrp_ud_0deg_loss_factor_326hz_max_ratio: 0.00249
  cfrp_ud_90deg_loss_factor_15hz_min_ratio: 0.0100
  cfrp_ud_90deg_loss_factor_15hz_max_ratio: 0.0110
  cfrp_ud_90deg_loss_factor_25hz_min_ratio: 0.0098
  cfrp_ud_90deg_loss_factor_25hz_max_ratio: 0.0118
  cfrp_ud_90deg_loss_factor_45hz_min_ratio: 0.0082
  cfrp_ud_90deg_loss_factor_45hz_max_ratio: 0.0095
  cfrp_ud_90deg_loss_factor_100hz_min_ratio: 0.0050
  cfrp_ud_90deg_loss_factor_100hz_max_ratio: 0.0063
  cfrp_ud_90deg_loss_factor_180hz_min_ratio: 0.0041
  cfrp_ud_90deg_loss_factor_180hz_max_ratio: 0.0045
  cfrp_ud_90deg_loss_factor_267hz_min_ratio: 0.0035
  cfrp_ud_90deg_loss_factor_267hz_max_ratio: 0.0039
  cfrp_ud_90deg_loss_factor_422hz_min_ratio: 0.0032
  cfrp_ud_90deg_loss_factor_422hz_max_ratio: 0.0035
variables:
  - symbol: "\\eta"
    unit: dimensionless
    description: "Flexural loss factor from half-power bandwidth (eta = 2*zeta at resonance)"
  - symbol: "V_f"
    unit: dimensionless
    description: "Fibre volume fraction"
sources:
  - type: paper
    title: "R. M. Crane and J. W. Gillespie Jr., Damping Loss Factor Determination of Glass and Graphite Fiber Composites, David Taylor Research Center report DTRC SME-89-59 (DTIC ADA214535), September 1989"
    url: "https://apps.dtic.mil/sti/pdfs/ADA214535.pdf"
    archive_url: "https://archive.org/stream/DTIC_ADA214535/DTIC_ADA214535_djvu.txt"
    accessed: "2026-11-29"
    notes: "Tables A-3 ([0]20) and A-4 ([90]20). Cantilever beam, impulse hammer, half-power bandwidth; 20 plies, about 2.5 mm thick, 25 mm wide; fibre volume fraction 65 % stated for the in-house 20-ply panels. Each frequency is a different beam length. Temperature, strain amplitude and air/vacuum not stated (laboratory ambient, in air). Digits were read from the archive.org OCR text because the DTIC PDF returned HTTP 403; one table row was unreadable and is omitted. The 90-degree 45 Hz row covers beams at 44-47 Hz."
---

## Overview

Carbon/epoxy damping is matrix-dominated, so it depends strongly on fibre direction: low when the fibres carry the bending strain and several times higher when the matrix does. The values here are for flat unidirectional laminate beams, the closest verified analogue found for pultruded rod (fibres along the axis) and one bound for wrapped tube. They passed a three-vote source check in a deep-research run on 2026-11-29.

## Measured Values

| Layup | Frequency (Hz) | Loss factor (x1e-4) | Source |
|---|---|---|---|
| [0]20 | 48.5 | 18.2-22.3 | Table A-3 |
| [0]20 | 60.5 | 17.0-23.1 | same |
| [0]20 | 100.3 | 18.0-22.1 | same |
| [0]20 | 209 | 19.7-28.3 | same |
| [0]20 | 246 | 17.8-22.2 | same |
| [0]20 | 326 | 21.2-24.9 | same |
| [90]20 | 15 | 100-110 | Table A-4 |
| [90]20 | 25 | 98-118 | same |
| [90]20 | 44-47 | 82-95 | same |
| [90]20 | 100 | 50-63 | same |
| [90]20 | 180 | 41-45 | same |
| [90]20 | 267 | 35-39 | same |
| [90]20 | 422 | 32-35 | same |

## Assumptions & Valid Domain

- **Upper bound:** measured in air with a clamped root, so air and clamp losses are included. The authors warn that the low-frequency rise at 90 degrees may be partly an artefact of long beams.
- **Not a tube:** no verified data for pultruded rod, roll-wrapped or woven tube, off-axis plies, or torsion. A 0/90 woven tube lies between the two layups here, but where is not established.
- **Temperature and amplitude:** not stated in the source; nothing at 50-70 C.
- Unread lead: Adams & Bacon, J. Composite Materials 7 (1973), holds flexural and torsional damping versus fibre angle but is paywalled; only its abstract was read.

## Simulation Notes (`printsim`)

- For a pultruded carbon rod or tube in bending, the 0-degree range (about 0.002) is the best available estimate and is an upper bound.
- `materials/carbon-fiber-3k-twill-tube` carries a legacy `damping_ratio` synced from the PrintSim catalog; this record does not change it.
