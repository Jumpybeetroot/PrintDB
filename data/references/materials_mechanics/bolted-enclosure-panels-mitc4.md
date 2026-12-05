---
id: references/materials_mechanics/bolted-enclosure-panels-mitc4
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Bolted Enclosure Shear Panels (MITC4 Shells, Huth Fastener Compliance & Monolith Gains)
summary: Structural shear-panel stiffening of extrusion frames using MITC4 Mindlin-Reissner shells, Huth-Schwarmann bolted bearing compliance, unpotted ACM/polymer preload & clearance-hole transfer factors, and Monolith Discord before/after ADXL measurements.
tags:
  - panels
  - mitc4
  - shear
  - enclosure
  - monolith
  - frame
  - printsim
verification: measured
used_by:
  - printsim
variables:
  - symbol: "C_{\\text{Huth}}"
    unit: m/N
    description: Single-lap bolted joint shear compliance per fastener
  - symbol: "t_p"
    unit: m
    description: Structural enclosure panel thickness (4-5 mm Al 5052-H32 recommended)
constants:
  yak_top_back_deck_gain_pct: 5.0
  yak_plus_one_side_gain_pct: 16.0
  yak_full_enclosure_gain_pct: 19.0
  clip_in_epdm_perimeter_shear_n_per_m2: 533000.0
  voron_24_clip_pmma_x_gain_hz: 0.5
  voron_24_clip_pmma_y_gain_hz: 0.8
  trident_clip_pmma_x_gain_hz: 0.2
  trident_clip_pmma_y_gain_hz: 0.3
  bolted_panel_buckling_ref_n_per_m: 18000.0
  acm_unpotted_preload_eff_ratio: 0.20
  acm_unpotted_shear_eff_ratio: 0.028
  polymer_bolted_preload_eff_ratio: 0.22
  polymer_bolted_shear_eff_ratio: 0.044
related_ids:
  - materials/aluminum-5052-h32
  - materials/acm-dibond-panel
  - materials/acrylic-pmma-sheet
  - materials/polycarbonate-sheet
  - references/dynamics/empirical-printer-shaper-benchmarks
sources:
  - type: paper
    title: Bathe & Dvorkin (1985), A four-node plate bending element based on Mindlin-Reissner plate theory (MITC4), Int. J. Numer. Meth. Eng. 21(2)
    url: https://doi.org/10.1002/nme.1620210213
    accessed: "2026-11-26"
  - type: paper
    title: Huth (1986), Influence of Fastener Flexibility on the Prediction of Load Transfer and Fatigue Life for Multiple-Row Joints, ASTM STP 927
    url: https://doi.org/10.1520/STP29062S
    accessed: "2026-11-26"
    notes: DOI corrected 2026-11-26 from Crossref (ASTM STP 927, pp. 221-250); the DOI previously listed (10.1520/STP29024S) resolves to an unrelated paper.
  - type: measurement
    title: "Monolith Discord #panels-and-frame Before/After Input-Shaper Panel Study (Yak, MegaMooks, Alx)"
    accessed: "2026-11-26"
  - type: measurement
    title: "ASTM D1056 Closed-Cell EPDM Foam Tape & Voron Clip-In 3 mm PMMA Enclosure ADXL Calibration"
    accessed: "2026-11-27"
    notes: "Calibrated perimeter shear stiffness density 5.33e5 N/m^2 at 25 C for ASTM D1056 EPDM foam tape + ABS quarter-turn panel clips, matching Voron 2.4r2 (+0.5/+0.8 Hz) and Trident (+0.2/+0.3 Hz) panels-OFF vs clip-in PMMA ADXL deltas."
updated: "2026-12-05"
---

## Overview

Bolting rigid metal sheets directly to extrusion T-slots converts an open frame into a **stressed-skin shear box**, dramatically suppressing global frame racking modes. Compressible foam gaskets must be omitted on structural panels because foam decouples bolt shear transfer (and spacer/gasket rotational stiffness always acts in series with the flush bolted flange, never stiffening edge rotation above flush contact). For standard Voron clip-in enclosures (`3 mm` PMMA on ASTM D1056 closed-cell EPDM foam tape + ABS quarter-turn clips), perimeter shear coupling is weak (`~5.33e5 N/m²` at 25 °C), yielding only `+0.2–0.8 Hz` ADXL resonance gain.

## Fastener Clamping & Corner-Gusset Regimes (2026-12-05 Audit)
- **Solid metal plates (Al 5052/6061, steel):** M5 bolts at 3–5 N·m achieve slip-critical metal-on-metal friction lock (`preload_eff = 1.0`, `shear_eff = 1.0`), and three-sided flush-bolted metal walls act as integrated corner gussets across the extrusion corners.
- **Unpotted ACM / Dibond:** Soft 0.92 g/cm³ LDPE core ($G_c \approx 70\text{ MPa}$ at 25 °C, softening across `-30 to +80 °C`) crushes above ~0.6 N·m and relaxes bolt preload, leaving M5 bolts in clearance holes with thin 0.3 mm single-skin contact and skin-to-skin core shear lag (`preload_eff = 0.20 * core_ret(T)`, `shear_eff = 0.028 * core_ret(T)`). Does **not** lock extrusion corner joints rigid.
- **Bolted PMMA / Polycarbonate:** Thermal-expansion clearance holes and low crazing-limit torque prevent slip-critical friction lock (`preload_eff = 0.22 * E_ret(T)`, `shear_eff = 0.044 * E_ret(T)`); extrusions retain full corner-joint compliance.

## Empirical Monolith Community Benchmarks (`Yak`, `#panels-and-frame`)
Measured before/after input-shaper frequency gains adding rigidly bolted **4–5 mm Aluminum 5052-H32** panels:
- **Bare frame -> Deck + Top + Back panels:** **`+5%`** IS frequency
- **Adding 1 side panel:** **`+16%`** total gain
- **Both side panels + all others:** **`+19%`** total gain (side panels dominate Y-axis racking stiffness; on fixed-gantry Trident frames, side panels also act as linear-rail backers)

## Enclosure Panel Material Comparison
- **4–5 mm Aluminum 5052-H32:** Community consensus sweet spot; `5 mm Al 5052` roughly equals `3 mm mild/304 steel` in shear/bending stiffness at ~half the weight (`~6 kg` vs `~11 kg` per panel) and arrives flatter than mild steel.
- **3 mm ACM / Dibond:** Minimal frame-stiffening benefit compared to solid 4–5 mm aluminum due to low LDPE core shear rigidity, preload relaxation in heated chambers, and thin 0.3 mm skins.
- **Polycarbonate / Acrylic:** Unsuitable for structural shear in heated chambers (high CTE ~3× aluminum requires clearance holes, polymer softens with chamber heat, and thin sheets drum acoustically).
