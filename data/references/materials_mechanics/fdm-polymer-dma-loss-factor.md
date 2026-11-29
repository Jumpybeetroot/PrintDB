---
schema_version: 1
id: references/materials_mechanics/fdm-polymer-dma-loss-factor
record_type: reference
domain: materials_mechanics
title: "FDM-Printed Polymer Loss Factor — Measured DMA tan delta of PLA, PETG, ASA, ABS, PA and HIPS at 1-3 Hz"
summary: "Measured DMA tan delta of FDM-printed specimens at 20-40 C: about 0.03 for PLA and ASA, 0.02 for PETG, 0.055-0.065 for ABS and 0.05-0.075 for unreinforced PA at 3 Hz (Struz et al. 2024), with a conflicting 0.0114-0.0120 for ABS at 1 Hz (He, Ning & Khan 2023) and cantilever damping ratios versus infill. No measured value at 20-200 Hz, none tabulated at 50-70 C, and none for carbon-fibre grades."
verification: datasheet
updated: "2026-11-29"
used_by:
  - printsim
tags:
  - damping
  - loss-factor
  - tan-delta
  - dma
  - fdm
  - pla
  - petg
  - abs
  - asa
  - strain-energy-damping
  - printsim
related_ids:
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/materials_mechanics/fff-orthotropic-laminate-infill
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - references/materials_mechanics/short-fiber-composites-halpin-tsai-orientation
constants:
  pla_fdm_tan_delta_3hz_20_40c_ratio: 0.03
  petg_fdm_tan_delta_3hz_20_40c_ratio: 0.02
  asa_fdm_tan_delta_3hz_20_40c_ratio: 0.03
  abs_fdm_tan_delta_3hz_20_40c_min_ratio: 0.055
  abs_fdm_tan_delta_3hz_20_40c_max_ratio: 0.065
  pa_fdm_tan_delta_3hz_20_40c_min_ratio: 0.05
  pa_fdm_tan_delta_3hz_20_40c_max_ratio: 0.075
  hips_fdm_tan_delta_3hz_20_40c_min_ratio: 0.05
  hips_fdm_tan_delta_3hz_20_40c_max_ratio: 0.08
  pla_fdm_tan_delta_plateau_limit_c: 40.0
  petg_fdm_tan_delta_plateau_limit_c: 45.0
  asa_fdm_tan_delta_plateau_limit_c: 60.0
  abs_fdm_tan_delta_plateau_limit_c: 40.0
  pa_fdm_tan_delta_plateau_limit_c: 40.0
  pla_fdm_tg_tan_delta_peak_3hz_c: 64.3
  petg_fdm_tg_tan_delta_peak_1hz_min_c: 76.0
  petg_fdm_tg_tan_delta_peak_1hz_max_c: 79.0
  abs_fdm_tan_delta_1hz_min_ratio: 0.0114
  abs_fdm_tan_delta_1hz_max_ratio: 0.0120
  abs_fdm_cantilever_damping_ratio_100pct_infill_ratio: 0.0157
  abs_fdm_cantilever_damping_ratio_80pct_infill_ratio: 0.0202
  abs_fdm_cantilever_damping_ratio_60pct_infill_ratio: 0.0230
  abs_fdm_cantilever_damping_ratio_40pct_infill_ratio: 0.0252
variables:
  - symbol: "\\tan\\delta"
    unit: dimensionless
    description: "Material loss factor, ratio of loss modulus to storage modulus (E''/E')"
  - symbol: "\\zeta"
    unit: dimensionless
    description: "Structural damping ratio of the whole cantilever, including clamp and air losses"
sources:
  - type: paper
    title: "Struz et al., Wear and Dynamic Mechanical Analysis (DMA) of Samples Produced via Fused Deposition Modelling (FDM) 3D Printing Method, Polymers 16(21):3018, 2024, doi:10.3390/polym16213018"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11548368/"
    accessed: "2026-11-28"
    notes: "Table 9 (values over 20-40 C), Table 6 (test conditions), Tables 1-2 (print parameters), Table 11 (PLA Tg 64.3 C), Section 3.2 and Conclusions (temperature up to which tan delta stays roughly constant), Figures 16-21 (curves). DMA three-point bending, Mettler-Toledo DMA/SDTA861e, 3 Hz, 2 C/min from 23 C, maximum force amplitude 40 N, strain not reported. Specimens: Prusa i3 MK3S, 100 % infill, 0.3 mm layers, 0.4 mm nozzle, raster +/-45 deg alternating by layer. PA grade not named. Tabulated E''/E' reproduces every tan delta value."
  - type: paper
    title: "He, Ning & Khan, Effect of 3D Printing Process Parameters on Damping Characteristic of Cantilever Beams Fabricated Using Material Extrusion, Polymers 15(2):257, 2023, doi:10.3390/polym15020257"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC9863848/"
    accessed: "2026-11-28"
    notes: "Table 4: DMA loss factor 0.0114-0.0120 (TA Q800, 1 Hz, 1 mm displacement, clamped both ends, temperature not stated). Table 2: first-bending-mode damping ratio by logarithmic decrement over 5 cycles, 0.0157 / 0.0202 / 0.0230 / 0.0252 at 100 / 80 / 60 / 40 % infill (marginal means, n = 54 each; modal frequency not reported). Ultimaker ABS, Ultimaker 2+, 0.06 mm layers, 2 mm thick beams."
  - type: paper
    title: "Subbarao, Srinivasa Reddy, Inturi & Indra Reddy, Dynamic Mechanical Analysis of 3D Printed PETG Material, IOP Conf. Ser.: Mater. Sci. Eng. 1057 (2021) 012031"
    url: "https://doi.org/10.1088/1757-899X/1057/1/012031"
    accessed: "2026-11-28"
    notes: "Fig. 9: Tg from tan delta peak at 1 Hz is 79 / 76 / 76 C for 0.17 / 0.23 / 0.3 mm layers; FFF PETG, 100 % infill, 25-130 C, 1-10 Hz. No numeric tan delta given. Low-rigour proceedings paper with internal inconsistencies."
---

## Overview

Damping of printed polymer parts enters a strain-energy model as the material loss factor $\tan\delta$ weighted by each part's strain-energy share. The only measured values located for FDM-printed specimens are at 1-3 Hz and 20-40 C. Every constant in this record passed a three-vote source check in a deep-research run on 2026-11-28.

## Measured Values

| Material | tan delta | Frequency | Temperature | Roughly constant up to | Source |
|---|---|---|---|---|---|
| PLA | about 0.03 | 3 Hz | 20-40 C | about 40 C | Struz et al., Table 9 |
| PETG | about 0.02 | 3 Hz | 20-40 C | about 45 C | same |
| ASA | about 0.03 | 3 Hz | 20-40 C | about 60 C | same |
| ABS | 0.055-0.065 | 3 Hz | 20-40 C | about 40 C | same |
| PA (unreinforced, grade not named) | 0.05-0.075 | 3 Hz | 20-40 C | about 40 C | same |
| HIPS | 0.05-0.08 | 3 Hz | 20-40 C | about 60 C | same |
| ABS | 0.0114-0.0120 | 1 Hz | not stated | not tested | He, Ning & Khan, Table 4 |

Structural damping ratio of printed ABS cantilevers (includes clamp and air losses): 0.0157 at 100 % infill, 0.0202 at 80 %, 0.0230 at 60 %, 0.0252 at 40 % (He, Ning & Khan, Table 2).

## Assumptions & Valid Domain

- **Frequency:** nothing was measured at 20-200 Hz. Using these values in that band is an extrapolation.
- **Temperature:** no value is tabulated at 50-70 C. PLA and PETG approach their glass transition there (PLA tan delta peak 64.3 C at 3 Hz, PETG 76-79 C at 1 Hz), so tan delta rises steeply and the 20-40 C values do not apply.
- **ABS conflict:** the two ABS values differ by about a factor of five. Neither source reports strain and one does not report temperature, so the difference is unresolved; treat them as bounds.
- **Infill:** a proposed claim that ABS tan delta is independent of infill was rejected in the source check (ANOVA p-values 0.063-0.221, close to the threshold). Do not assume it.
- **Carbon-fibre grades:** no verified value for PA6-CF, PET-CF, PPA-CF or PPS-CF. The only PA12-CF statement found (Siebert, Tcharkhtchi & Vanaei, Proc. TU Sofia 76(3)) gives a damping ratio of 0.03-0.18 over 30-150 C and 1-15 Hz with no table and no print settings, and is too weak to store as a constant.
- Unchecked leads, not stored as constants: printed PETG with 20 vol% short carbon fibre, mean tan delta 0.0082-0.0098 over 1-100 Hz at room temperature (Polymers 16(23):3336, Fig. 16, two specimens per direction); printed PPA-CF15 fitted master curve at 80-120 C (Polymers 18(12):1422, Table 4).

## Simulation Notes (`printsim`)

- Use the 20-40 C values only for parts that stay below the listed plateau temperature. For enclosure parts at 50-70 C there is no measured basis yet.
- The structural damping ratios are whole-beam values and must not be entered as material loss factors.
