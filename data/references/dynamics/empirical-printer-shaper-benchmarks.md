---
id: references/dynamics/empirical-printer-shaper-benchmarks
schema_version: 1
record_type: reference
domain: dynamics
title: Empirical 3D Printer ADXL345 & Klipper Input-Shaper Community Benchmarks
summary: Curated, source-cited real-world Klipper SHAPER_CALIBRATE and Shake&Tune ADXL345 resonance measurements spanning Voron Trident, Voron 2.4, RatRig V-Core 3.1, VzBot AWD, Monolith AWD, Bedslingers, and Deltas.
tags:
  - benchmark
  - adxl345
  - input-shaping
  - voron
  - voron-0
  - annex
  - monolith
  - vzbot
  - ratrig
  - printsim
verification: measured
used_by:
  - printsim
  - kalico
variables:
  - symbol: "f_X, f_Y"
    unit: Hz
    description: Measured Klipper recommended input-shaper frequency on X and Y axes
  - symbol: "a_{\\max}"
    unit: mm/s^2
    description: Recommended maximum acceleration from Klipper SHAPER_CALIBRATE
constants:
  voron_trident_300_x_mzv_hz: 52.5
  voron_trident_300_y_mzv_hz: 46.0
  voron_24_300_x_mzv_hz: 58.4
  voron_24_300_y_mzv_hz: 48.2
  voron_24_350_x_mzv_hz: 51.0
  voron_24_350_y_mzv_hz: 41.8
  voron_02_x_mzv_hz: 74.0
  voron_02_y_mzv_hz: 75.4
  annex_k3_x_mzv_hz: 88.6
  annex_k3_y_mzv_hz: 96.0
  ratrig_vc31_300_x_mzv_hz: 74.0
  ratrig_vc31_300_y_mzv_hz: 54.0
  vzbot_330_awd_x_zv_hz: 118.0
  vzbot_330_awd_y_mzv_hz: 77.0
  vzbot_330_awd_x_range_lo_hz: 75.6
  vzbot_330_awd_y_range_lo_hz: 47.0
  monolith_v24_awd_x_mzv_hz: 140.8
  monolith_v24_awd_y_mzv_hz: 110.8
  monolith_dderg_300_awd_x_hz: 186.0
  monolith_dderg_300_awd_y_hz: 122.0
  richardjm_v24_250_x_zv_vibrations_pct: 7.5
  richardjm_v24_250_y_zv_vibrations_pct: 5.9
  richardjm_v24_250_y_mzv_vibrations_pct: 0.7
  turtdev_v24_300_x_zv_vibrations_pct: 4.1
  shaketune_damping_reading_ratio: 0.644
  unresolved_upper_mode_freq_ratio: 1.4
  unresolved_upper_mode_height_ratio: 0.15
  fe_secondary_peak_cap_ratio: 0.25
related_ids:
  - components/motors/ldo-42sth48-2004mah-vrn
  - references/dynamics/belt-thermal-tension-corexy-mismatch
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/materials_mechanics/bolted-enclosure-panels-mitc4
  - references/materials_mechanics/newmark-composite-beam-rail
  - assemblies/toolheads/voron-stealthburner-cw2-dragon-hf
  - assemblies/toolheads/ahi-xol-2-sherpa-mini-rapido
  - assemblies/gantries/carbonara-300-cf-x-beam-kit
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
sources:
  - type: measurement
    title: "JeffK, 08:41 cold Trident belt retension, both Shake&Tune v6 graphs"
    url: "https://discord.com/channels/460117602945990666/1547740267950514189/1548005379265531925"
    accessed: "2026-12-04"
  - type: measurement
    title: "JeffK, Trident TMC5160 cold Shake&Tune v6.0.0 graph attachment pair, September 11, 2026"
    url: "https://discord.com/channels/460117602945990666/1547740267950514189/1547986648057516052"
    accessed: "2026-12-04"
  - type: datasheet
    title: PF Makes GT2 Belt Tensiometer manual, p. 5, static force calibration for 6 and 9 mm belts
    url: https://github.com/Diyshift/3D-Printer/blob/main/GT2%20Belt%20Tension%20Meter/Manual/GT2_Tensiometer_Manual.pdf
    accessed: "2026-12-04"
  - type: measurement
    title: Cold Trident 300 resonance test, dial readings and resonance_tester configuration
    url: https://discord.com/channels/460117602945990666/1547740267950514189/1547986648057516052
    accessed: "2026-12-04"
  - type: measurement
    title: Voron Design, Klipper Discourse, RatRig, VzBoT & Monolith Discord SHAPER_CALIBRATE Archive
    url: https://github.com/Jumpybeetroot/printsim/blob/main/docs/community_touchstones.md
    accessed: "2026-11-26"
  - type: measurement
    title: Monolith Discord Empirical Engineering Benchmarks (Hanarius, onewayne, Stas_Robotmaker, Beattune, CloakedWayne, dderg, HVFDesigns)
    url: https://github.com/Jumpybeetroot/printsim/blob/main/docs/monolith_discord_benchmarks.md
    accessed: "2026-11-26"
  - type: measurement
    title: Multi-Server Discord Raw ADXL345 PSD CSV & Shake&Tune Harvest (VORONDesign, ANNEX, Monolith, Klipper, Kalico — 2026-11-26)
    accessed: "2026-11-26"
  - type: github
    title: VzBot 330 / 235 published Klipper [input_shaper] sections (replaces uncited 128 / 82 Hz row, 2026-11-26)
    url: https://github.com/Travis90x/Klipper-configuration/blob/HEAD/config/PRINTER_%26_START_CONFIG_examples/VzBot_330_Mellow_printer.cfg
    accessed: "2026-11-26"
    notes: "Travis90x 330 AWD ZV 118 / MZV 77 (20k accel); techyg/VzBot MZV 107.4 / 76.0; keefo/vzbot MZV 75.6 / 47.0; Lippy1968/Klippervzbot 2hump_ei 74.8 / 3hump_ei 78.8; FlashSavage 2WD ZV 83.8 / 67.8; ckvsoft 2WD MZV 82.4 / 58.2; andersevenrud my-vz235 MZV 110 / 84.8; lukascechovic 235 MZV 149.8 / 85.6."
  - type: github
    title: Klipper klippy/extras/shaper_calibrate.py — find_shaper_max_accel and _get_shaper_smoothing
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/shaper_calibrate.py
    accessed: "2026-11-26"
    notes: Used 2026-11-26 to cross-check the listed max_accel limits (TARGET_SMOOTHING 0.12, scv 5 mm/s, damping ratio 0.1).
  - type: measurement
    title: Monolith Discord thread "Nef's 250 Trident Monolith Rebuild" (zyglotop), Shake&Tune v5.2.1 X/Y graphs
    url: https://discord.com/channels/1227971059764953230/1518536050530582659/1539016361949265930
    accessed: "2026-11-29"
    notes: "Read from the posted graph PNGs. 2026-08-17 post (belts 225 Hz): X MZV 129.4 / Y MZV 87.8. 2026-07-27 post (https://discord.com/channels/1227971059764953230/1518536050530582659/1531448303005335562, belts ~205 Hz, motors below full current): X MZV 127.0 / Y MZV 85.8. Belt width read as 9-10 mm and X rail as Airtac 12 mm from the gantry photo (message 1523754905209405691)."
  - type: github
    title: richardjm/voronpi-klipper-backup Shake&Tune v4.1.0 input-shaper graphs (2024-07-14), legends with every shaper's vibrations
    url: https://github.com/richardjm/voronpi-klipper-backup/blob/c59b03ec/ShakeTune_results/input_shaper/inputshaper_20240714_111434_X.png
    accessed: "2026-11-30"
    notes: "X: ZV 66.8 Hz 7.5 %, MZV 65.8 2.7 %, EI 76.6 1.6 %, 2HUMP_EI 57.0 1.2 %, 3HUMP_EI 52.8 0.9 %; w0 64.9 Hz, zeta 0.044 (Shake&Tune). Y (inputshaper_20240714_111434_Y.png): ZV 49.2 5.9 %, MZV 46.8 0.7 %, EI 56.4 0.0 %; w0 46.4 Hz, zeta 0.051. Klipper's pick MZV / MZV. Transcribed in PrintSim data/touchstones/shaper_benchmarks.yaml (voron_24_250_tap_richardjm)."
  - type: github
    title: MakerBogans/KlipperConfig TurtDev V2-2891 Shake&Tune v2 graphs (2024-01-09)
    url: https://github.com/MakerBogans/KlipperConfig/blob/bdadf8e3/TurtDev/V2-2891/K-ShakeTune_results/inputshaper/resonances_20240109_224312_X.png
    accessed: "2026-11-30"
    notes: "X: ZV 51.4 Hz 4.1 %, MZV 49.6 0.0 %, EI 59.8 0.0 %; w0 52.2 Hz, zeta 0.069 (Shake&Tune). PrintSim row voron_24_300_tap_turtdev."
  - type: github
    title: Klippain Shake&Tune shaketune/helpers/common_func.py (main) — compute_mechanical_parameters
    url: https://raw.githubusercontent.com/Frix-x/klippain-shaketune/main/shaketune/helpers/common_func.py
    accessed: "2026-11-30"
    notes: "half_power = max_power / math.sqrt(2) on the PSD, then zeta = sqrt(0.5 - sqrt(1 / (4 + 4 bw^2 - bw^4))). On a mobility peak this reads 0.64 of the half-power (P_max / 2) damping ratio, checked numerically at zeta 0.04-0.10 (shaketune_damping_reading_ratio)."
updated: "2026-12-05"
---

## Overview

Real-world ADXL345 / Shake&Tune input-shaper logs serve as ground-truth calibration touchstones for `printsim` and `kalico`. Across CoreXY printers, **X resonance is consistently ~1.4x–1.6x higher than Y resonance** due to toolhead-only mass vs. full X-beam + rail + XY-joint moving mass.

## 1. Standard Community Printer Baselines
| Build | Frame | Drive & Belts | Gantry / Toolhead | Measured X Shaper | Measured Y Shaper |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Stock Voron Trident 300 (Baseline)** | 2020 Trident 300 | 2WD, 6 mm 2GT @ 110 Hz | StealthBurner + CW2, clip-in acrylic | MZV @ **52.5 Hz** (<=8,000) | MZV @ **46.0 Hz** (<=6,200) |
| **Stock Voron Trident 300 (LDO Kit)** | 2020 Trident 300 | 2WD, 6 mm 2GT @ 110 Hz | StealthBurner + CW2, LDO rails | MZV @ **56.0 Hz** (<=9,200) | MZV @ **48.2 Hz** (<=6,800) |
| **Stock Voron 2.4 300 (Flying Gantry)** | 2020 V2.4 300 | 2WD, 6 mm 2GT @ 110 Hz | StealthBurner + CW2, clip-in acrylic | MZV @ **58.4 Hz** (<=10,000) | MZV @ **48.2 Hz** (<=6,800) |
| **Stock Voron 2.4 350 (Flying Gantry)** | 2020 V2.4 350 | 2WD, 6 mm 2GT @ 110 Hz | StealthBurner + CW2, clip-in acrylic | MZV @ **51.0 Hz** (<=7,600) | MZV @ **41.8 Hz** (<=5,100) |
| **Voron 2.4 300 Lightweight Toolhead** | 2020 V2.4 300 | 2WD, 6 mm 2GT @ 110 Hz | XOL 2 (~250 g), clip-in acrylic | MZV @ **66.2 Hz** (<=12,900) | MZV @ **51.4 Hz** (<=7,800) |
| **RatRig V-Core 3.1 300** | 3030 V-Core 300 | 2WD, 9 mm 2GT | EVA 3, 3030 cast corner brackets | MZV @ **74.0 Hz** (<=16,100) | MZV @ **54.0 Hz** (<=8,600) |
| **RatRig V-Core 3.1 400** | 3030 V-Core 400 | 2WD, 9 mm 2GT | EVA 3, enclosed 3030 frame | MZV @ **64.0 Hz** (<=12,000) | MZV @ **46.5 Hz** (<=6,400) |
| **VzBot 330 AWD** (Mellow CNC, Travis90x cfg) | 2040 uprights + 2020 VzBot 330 | AWD 4x LDO 2804AC @ 48 V, 6 mm GT2 | 20x20x1 CF tube + top MGN9H, Vz-Printhead + Goliath | ZV @ **118.0 Hz** | MZV @ **77.0 Hz** |
| **VzBot 330 AWD** (community spread: techyg, keefo, Lippy1968) | 2040 + 2020 VzBot 330 | AWD, 6 mm GT2 | CF tube + MGN9H | MZV @ **75.6–107.4 Hz** | MZV @ **47.0–78.8 Hz** |
| **VzBot 235 AWD** (andersevenrud, lukascechovic) | 2040 + 2020 VzBot 235 | AWD, 6 mm GT2 | CF tube + MGN9H | MZV @ **110.0–149.8 Hz** | MZV @ **84.8–85.6 Hz** |
| **Ender 3 V2 Klipper** | 2020/4020 Bedslinger | 2WD, 6 mm GT2 | Stock gantry + moving Y bed | MZV @ **56.0 Hz** (<=9,200) | EI @ **37.5 Hz** (<=3,400) |
| **Prusa MK4S Input Shaper** | 3030 / Sheet Metal | 2WD, 6 mm GT2 | Nextruder + moving Y bed | MZV @ **54.0 Hz** (<=8,600) | MZV @ **42.0 Hz** (<=5,200) |
| **FLSUN V400 Klipper** | 3-Column Delta | 6–10 mm GT2 | Carbon arms, direct-drive effector | MZV @ **68.0 Hz** (<=13,600) | MZV @ **67.0 Hz** (<=13,200) |
| **Doron Velta** | 2020 3-Tower Delta | 6 mm GT2 | Lightweight carbon arms | MZV @ **88.0 Hz** (<=22,800) | MZV @ **86.0 Hz** (<=21,800) |

The parenthesised acceleration limits are reproduced as recorded in the source archive. For the MZV rows they agree, to rounding, with the `max_accel` suggestion that Klipper's `shaper_calibrate.py` computes from shaper type and frequency alone (smoothing target 0.12 at `square_corner_velocity` 5 mm/s, about $2.95\,f^2$ for MZV). Three rows do not: the same formula gives about 63,900 mm/s² for ZV @ 128.0 Hz (listed 40,000), about 78,600 mm/s² for ZV @ 142.0 Hz (listed 48,000), and about 2,600 mm/s² for EI @ 37.5 Hz (listed 3,400). Treat those three as reported build limits of unknown derivation rather than Klipper-computed suggestions; see `references/dynamics/klipper-resonance-measurement-shaper-autotune` for the formula.

## 2. Monolith Discord High-Stiffness & AWD Builds
| Build | Frame | Drive & Belts | Gantry / Panels | Measured X Shaper | Measured Y Shaper |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hanarius (VT 250)** | 2020 Trident 250 | 2WD, 6 mm | Printed Monolith | MZV @ **86.8 Hz** (<=22,000) | MZV @ **56.8 Hz** (<=9,400) |
| **onewayne (Doomish)** | 4040+2020 Trident | 2WD/AWD, 9 mm | 4 mm Al + PIR panels | MZV @ **100.4 Hz** (29,700) | MZV @ **67.6 Hz** (13,500) |
| **Stas_Robotmaker (HM350)** | 3030 350 | 2WD, 9 mm @ 190 Hz | Laser-cut gantry | MZV (~27,000) | `smooth_zv` (~9,000) |
| **Beattune** | Stiff CoreXY | AWD, 9–10 mm (217–285 Hz) | Kalico >150 Hz scan | Raw **~136 Hz** (46,000) | Raw **~83 Hz** |
| **CloakedWayne (300mm)** | Stiff 300mm | AWD, 10 mm | Monolith testbed | MZV @ **175 Hz** | ZV @ **115 Hz** |
| **dderg (VT 300 AWD)** | 4040 Trident 300 | AWD, 12 mm, 48V 5160Plus | K3Z SLM milled gantry | `smooth_mzv` @ **186 Hz** (50,000) | `smooth_zv` @ **122 Hz** (50,000) |
| **HVFDesigns (2020 -> Carbonara)** | Siboor CoreXY | 2WD/AWD | 2020 -> Carbonara X-beam | MZV **85.8 -> 89.4 Hz** (w0 84.2->88.8) | MZV **62.2 -> 65.0 Hz** (w0 61.2->65.8, zeta 0.044->0.063) |
| **CloakedWayne (Monolith V2.4 Flying)** | V2.4 Flying Gantry | AWD, 9 mm 2GT | Monolith 9 mm AWD | MZV @ **140.8 Hz** (<=66,100) / ZV @ 169.3 Hz (<=97,500) | MZV @ **110.8 Hz** (<=36,100) / ZV @ 106.0 Hz (<=44,500) |
| **Nef (`zyglotop`, Trident 250 AWD)** | 2020 Trident 250 | AWD, 9–10 mm (photo) @ 225 Hz pluck, Excit3d Max 48 V @ 3.0 A | Sheet-metal AWD XY-joints, 2020 X-beam + Airtac 12 mm rail, Sphinx + CHC XL + CNC Sherpa, ADXL on Beacon | MZV @ **129.4 Hz** (49,110, w0 127.2 Hz, `zeta=0.078`); earlier at ~205 Hz: MZV @ 127.0 Hz (w0 130.4 Hz) | MZV @ **87.8 Hz** (22,480, w0 85.3 Hz, `zeta=0.031`, 2nd peak 125.5 Hz); earlier: MZV @ 85.8 Hz (w0 83.7 Hz) |

## 3. Raw ADXL345 CSV Calibrated Sweeps & Extended Community Benchmarks (Nov 2026 Discord Harvest)

Calibrated directly from verbatim Klipper `resonances_*.csv` PSD files (via `printsim.fea.adxl_calibration`) alongside Shake&Tune / Klipper multi-server logs harvested from `VORONDesign`, `ANNEX Engineering`, `Monolith`, `Klipper`, and `Kalico`:

| Build (Source) | Architecture / Frame | Drive & Belts | Gantry / Toolhead | Measured X Shaper (Peak / Damping) | Measured Y Shaper (Peak / Damping) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Annex K3 (`MathematicalPotato`, raw CSV)** | Crossed-Gantry K3 | Dual-axis crossed belts | Symmetric crossed gantry | **MZV @ 88.6 Hz** (<=23,100, peak 91.5 Hz, `zeta=0.020`) / EI @ 116.2 Hz (<=25,100) | **ZV @ 92.6 Hz** (<=33,400) / **MZV @ 96.0 Hz** (<=27,200, peak 91.5 Hz, `zeta=0.048`) |
| **Formbot Voron Trident R2 + Tap (`AchillesUltimate`, raw CSV)** | 2020 Trident R2 | 2WD, 6 mm 2GT | Voron Tap carriage (strong 51.8 Hz Z-coupling on Y sweep) | **3HUMP_EI @ 91.5 Hz** (<=6,100) / MZV @ 51.1 Hz (<=7,700, peak 50.3 Hz, `zeta=0.122`) | **MZV @ 36.6 Hz** (<=4,000, peak 36.1 Hz, `zeta=0.098`, Tap `psd_z` peak 1.22e6 @ 51.8 Hz) |
| **Voron 2.4 250 CNC XOL (`TechnocraticBlight`)** | 2020 V2.4 250 | 2WD, 6 mm 2GT | Vitalii CNC carriage & XY joints, Fysetc LW gantry, HIWIN MGN12H, LDO 2504AH | **MZV @ 87.6 Hz** (`zeta=0.095`) | **MZV @ 59.8 Hz** (`zeta=0.062`) |
| **Voron 2.4 300 CNC XOL / A4T (`yami_sam`)** | 2020 V2.4 300 (Formbot) | 2WD, 6 mm Gates, BFI | CNC XOL carriage + A4T + WW-BMG + TZ-V6 2.0 + NH-36 + Beacon RevH | **EI @ 102.2 Hz** (~19,000) | **EI @ 54.4 Hz** (~5,500) |
| **Voron Trident 300 Cold vs Hot Tension (`jeff.k`, LIS2DW)** | 2020 Trident 300 | 2WD, 6 mm 2GT, LDO 2004MAH | EBB36 Gen2 LIS2DW; belt tension 1.4 (26 °C cold) -> 2.2 (hot) PFMakes | Cold: **MZV @ 55.4 Hz** (9,000) -> Hot: **MZV @ 61.4–64.0 Hz** (11,050–11,990) | Cold: **MZV @ 34.4 Hz** (3,470) -> Hot: **MZV @ 40.8–42.2 Hz** (4,860–5,090) |
| **Voron 2.4 350 Tap (`Pfuggs`)** | 2020 V2.4 350 (Formbot) | 2WD, 6 mm 2GT | Voron Tap + G2E + Revo + SB2209 | **MZV @ 44.8 Hz** (<=5,870, `zeta=0.055`) | **MZV @ 31.0 Hz** (<=2,820, `zeta=0.071`) |
| **Voron Trident 350 (`vakulenko.il`)** | 2020 Trident 350 | 2WD, 6 mm @ 110 Hz | Standard CoreXY gantry | **MZV @ 59.4 Hz** (`zeta=0.058`) | **ZV @ 39.2 Hz** (`zeta=0.066`) |
| **Voron Trident 300 Cartographer (`Crowdedlight`)** | 2020 Trident 300 | 2WD, 6 mm 2GT | Cartographer probe | **MZV @ 58.6 Hz** (`zeta=0.058`) | **MZV @ 44.2 Hz** (`zeta=0.078`) |
| **Voron Trident 380 AWD (`Nick Bivins`)** | Trident 380 | AWD, 180 Hz belts | CPAP toolhead | **EI @ 118.2–118.8 Hz** (`zeta=0.028–0.029`) | **EI @ 76.4 Hz** (`zeta=0.018`) |
| **Voron 0.2 (`Gabriel Mermer`)** | 1515 CoreXY 120 mm | 2WD, 6 mm 2GT | Mini StealthBurner / V0.2 gantry | **MZV @ 74.0 Hz** (`zeta=0.042`) | **MZV @ 75.4 Hz** (`zeta=0.071`) |
| **RatRig V-Core 3.1 200 (`Fruitz`)** | 3030 V-Core 200 | 2WD, 9 mm 2GT | Short-span 3030 gantry | **EI @ 124.6 Hz** (`zeta=0.029`) | **EI @ 99.8 Hz** (`zeta=0.122`) |

### Controlled A/B Gantry Mass & Measurement Notes (`komikaze`, Monolith Trident Testbed)
- **Lightweight X-axis vs 2020 + rail + backer (~180 g moving-Y delta, 9 mm belts):** Reducing X-beam assembly mass by ~180 g increased Y MZV recommended acceleration from **12,630 -> 14,540 mm/s^2** (+15.1%).
- **Mass redistribution on 10 mm belts:** Moving mass off the toolhead into the XY joints (`368 g` toolhead -> `185 g` toolhead + `182 g` XY joints, constant total Y mass) shifted MZV accel only slightly (**14,470 -> 14,810 mm/s^2**), confirming Y resonance is governed primarily by total moving Y mass while X resonance tracks toolhead-only mass.
- **Damping-ratio estimator bias:** Shake&Tune estimates damping ratio from the `peak / sqrt(2)` (-3 dB amplitude) half-power width on PSD plots, whereas stock Klipper uses `peak / 2` (-3 dB power); compare `zeta` values across tools accordingly.

## 4. Content Above the Main Resonance on Measured Graphs (PrintSim PSD calibration, 2026-11-30; hardware-derived refinement, 2026-12-05)

PrintSim's simulated graph was one clean peak on most machines, so ZV left about 0.5 % and Klipper's pre-2025-11 rule kept ZV where the real machines got MZV (15 of 34 axes agreed). Measured graphs carry more. "Bare peak" below is one mobility peak at the graph's own peak and half-power damping (a Shake&Tune damping ratio divided by 0.644, `shaketune_damping_reading_ratio`), fitted with Klipper's legacy rule.

| Measured graph | ZV leaves | Bare peak leaves | Content the bare peak lacks |
| :--- | ---: | ---: | :--- |
| richardjm V2.4 250 Y (Shake&Tune v4.1.0) | 5.9 % (MZV 0.7, EI 0) | 1.5 % | a peak at 1.30–1.35x, 18–35 % tall (his X mode is at 1.40x) |
| richardjm V2.4 250 X | 7.5 % | 0.9 % | 1.4–1.6x, 25–35 % |
| TurtDev V2.4 300 X (Shake&Tune v2) | 4.1 % | 3.0 % | mostly width |
| Achilles Trident R2 + Tap Y (raw CSV) | 13.1 % | 5.7 % | +75 % at 1.37x, in `psd_z` (toolhead pitch on the Tap carriage) |
| Achilles Trident R2 + Tap X (raw CSV) | 6.3 % | 4.9 % | +6 % at 1.6x, in `psd_y` |
| Annex K3 X (raw CSV) | 1.06 % | 0.68 % | +14 % at 1.07x (heavy upper skirt) |
| Annex K3 Y (raw CSV) | 0.63 % | 0.55 % | nothing above about 3 % |

Initially (2026-11-30), PrintSim drew a flat unresolved mode at `unresolved_upper_mode_freq_ratio` (1.4x) with height `unresolved_upper_mode_height_ratio` (0.15) on every machine while capping FE secondary modes at `fe_secondary_peak_cap_ratio` (0.25). On 2026-12-05, `unresolved_upper_mode_height_ratio` became the quadrature ceiling of `unresolved_upper_mode_height(assembly)` in `fea/modal.py` — combining multi-piece toolhead shroud/seam compliance, sliding-rail Tap probe chatter, printed/single-shear gantry brackets, flying-gantry Z-belt suspension (`belted_quad_z`), and asymmetric 2WD drive loops in quadrature (deducting FE-resolved upper modes in quadrature via `effective_unresolved_upper_mode_height`), while adding exact 3-axis (`psd_xyz`) FE toolhead Z-pitch readout (`cx_*`/`cy_*`/`cz_*`). Rigid metal CNC/SLM monoblock fixed-gantry AWD builds with rigid static probes now drop cleanly to `0.0` (recovering ZV on CloakedWayne AWD Y, CloakedWayne 2.8 A Y, OneWayne X/Y, and VzBot Travis90x X; 65-machine overall MAPE 6.84 %, Tier 1 6.32 %, sweeps 35/35, `klipper_pre_2025_10` 31/44 = 70.5 %, `own_rule` 73/116). Details: PrintSim `docs/physics/02_modal_adjoint_shaper.md` §4.6.

## Interpreting PF Makes tension readings

The meter reports deflection on its own dial scale. For a 2.1 reading, the manual gives 11.12 N for EPDM and 13.34 N for neoprene. At 2.2 it gives 13.34 N for EPDM. Interpolating the adjacent neoprene entries gives 14.455 N. An unstated compound introduces a range even for a calibrated meter. The published force table covers 8.90–29.40 N. The Trident owner's cold reading of 1.4 and the Tridentbert reading near 4 lie outside that table. Preserve the readings and one-sided limits. The cold Trident config specifies a pulse-only test at 100 mm/s²/Hz and a probe position of (155,155,20) mm. The chamber temperature at the time of the hot shaper run is uncertain.

### Cold Trident 300 graph and config reconciliation

The original TMC5160 064005 plots label dominant X/Y peaks 56.3/34.4 Hz, MZV 54.8/34.2 Hz, and damping 0.069/0.076. Their MZV smoothing column is 0.068/0.175. The TMC2209 repeat has the same peaks, MZV 55.4/34.4 Hz, and damping 0.077/0.080, with smoothing 0.067/0.173 (https://discord.com/channels/460117602945990666/1547740267950514189/1547986917558329534). Both posted configs use smoothing as damping. The axis-map plot gives x,-z,y with machine Z extrapolated. The motor config names the LDO-42STH48-2004MAH on A and B (https://discord.com/channels/460117602945990666/1547740267950514189/1547788284082786404).

### Same-morning Trident belt adjustment

At 07:23 before the belt adjustment the reported X/Y MZV settings were 55.4/34.4 Hz. The original graphs show peaks at 56.3/34.4 Hz and damping 0.077/0.080. At 08:41 after both belts were set to PF Makes dial 2.0 at a roughly 150 mm span, MZV settings were 63.6/41.4 Hz, spectral peaks 62.6/40.7 Hz, and damping 0.065/0.068. Chamber temperature changed from about 26 to 27 °C. The prior dial 1.4 had been checked at a different carriage position and lies below the published force table. The PF Makes table gives 11.12 N for neoprene at 2.0 and 10.01 N by interpolation for EPDM. The belt compound and exact initial force are unknown. [07:23 plots](https://discord.com/channels/460117602945990666/1547740267950514189/1547986917558329534) · [08:41 plots and gauge span](https://discord.com/channels/460117602945990666/1547740267950514189/1548005379265531925)
