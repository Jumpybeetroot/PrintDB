---
id: references/dynamics/wobblescope-resonance-belt-vibration-methods
record_type: reference
schema_version: 1
domain: dynamics
title: Wobblescope Multi-Accelerometer Resonance, Damping, Belt-Imbalance & Cruise-Windowed Vibration Methods
summary: Signal-processing methods, damping-ratio estimator fixes (0.5 half-power level, valley stopping, doubled Welch window for slow sweeps), shaper damping caps, Rethonance/Performance selection profiles, CoreXY belt level-imbalance scoring, and cruise-only VFA vibration profiling implemented in mjonuschat/wobblescope (compared against Klippain Shake&Tune commit 354ee4b).
verification: datasheet
updated: "2026-12-01"
used_by:
  - printsim
tags:
  - wobblescope
  - shaper-calibrate
  - shaketune
  - damping
  - belt-comparison
  - vibrations-profile
  - multi-accelerometer
  - klipper
  - kalico
  - printsim
related_ids:
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
  - references/dynamics/drive-peak-damping-measured-vs-read
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/frf-estimation-accelerometer-signal-processing
  - references/dynamics/belt-tooth-mesh-vfa-polygon-ripple
  - references/dynamics/empirical-printer-shaper-benchmarks
constants:
  psd_half_power_level_ratio: 0.5
  shaketune_half_power_level_ratio: 0.70710678
  damping_valley_rise_fraction: 0.1
  damping_max_sweep_smear_hz: 1.3
  shaper_max_damping_zv_mzv_zvd_ratio: 0.99
  shaper_max_damping_ei_ratio: 0.4
  shaper_max_damping_2hump_ei_ratio: 0.3
  shaper_max_damping_3hump_ei_ratio: 0.2
  sweep_analysis_cutoff_factor: 1.5
  rethonance_mzv_max_vibrations_ratio: 0.05
  rethonance_ei_max_vibrations_ratio: 0.02
  performance_max_vibrations_ratio: 0.05
  belt_imbalance_window_hz: 10.0
  belt_imbalance_min_consecutive_windows_count: 3
  belt_imbalance_floor_fraction: 0.05
  belt_imbalance_tolerance_ratio: 0.8
  belt_peak_pairing_cap_hz: 10.0
  belt_peak_prominence_fraction: 0.1
  belt_peak_window_bins_count: 5.0
  belt_unpaired_peak_penalty_points: 30.0
  belt_max_paired_peaks_count: 2
  motor_profile_smoothing_hz: 8.0
  shaketune_motor_profile_smoothing_bins_count: 20
  vibrations_cruise_anchor_margin_s: 0.05
  vibrations_measured_end_pause_s: 0.29
  axes_map_noise_warning_accel_fraction: 0.3
  axes_map_noise_too_high_accel_fraction: 0.6
  axes_map_min_confidence_ratio: 0.5
  axes_map_max_angle_error_deg: 15.0
  axes_map_gravity_tolerance_fraction: 0.2
variables:
  - symbol: \zeta
    description: Equivalent viscous damping ratio estimated from half-power PSD bandwidth
    unit: dimensionless
  - symbol: b
    description: Normalized half-power bandwidth (f_above - f_below) / f_r
    unit: dimensionless
  - symbol: r_{\text{sweep}}
    description: Frequency sweep rate during resonance testing
    unit: Hz/s
  - symbol: \text{figure}
    description: Median weak-to-strong belt power ratio over the worst 30 Hz run (0 to 1)
    unit: dimensionless
sources:
  - title: "mjonuschat/wobblescope — docs/differences-from-shaketune.md"
    type: github
    url: https://github.com/mjonuschat/wobblescope/blob/main/docs/differences-from-shaketune.md
    accessed: "2026-12-01"
    notes: Complete engineering rationale for deviations from Klippain Shake&Tune (pinned commit 354ee4b, 2026-01-16) across belt comparison, input shaper damping/search, axes map, and vibrations profiling.
  - title: "mjonuschat/wobblescope — crates/core/src/{resonance,psd,shaper,fit,selection,multichip,belts}.rs"
    type: github
    url: https://github.com/mjonuschat/wobblescope/tree/main/crates/core/src
    accessed: "2026-12-01"
    notes: Rust core implementations for half-power damping with valley stopping and doubled Welch window (MAX_SWEEP_SMEAR_HZ = 1.3), shaper max_damping limits, Rethonance/Performance selection profiles, multi-chip minimax shaper fitting, and windowed CoreXY belt level-imbalance scoring.
  - title: "mjonuschat/wobblescope — crates/core/src/vibrations/{cruise,motor}.rs and axes_map/quality.rs"
    type: github
    url: https://github.com/mjonuschat/wobblescope/tree/main/crates/core/src/vibrations
    accessed: "2026-12-01"
    notes: Constant-speed cruise windowing for vibrations profiles, 8 Hz edge-padded motor profile smoothing, interior peak selection, and axes-map validation thresholds.
  - title: "mjonuschat/wobblescope — crates/core/tests/data/real/PROVENANCE.txt and BELTS_README.md"
    type: github
    url: https://github.com/mjonuschat/wobblescope/blob/main/crates/core/tests/data/real/PROVENANCE.txt
    accessed: "2026-12-01"
    notes: Dual-accelerometer Voron-style CoreXY captures (ADXL345 Cartographer 3200 Hz + LIS2DW EBB36 ~400 Hz, 5-135 Hz @ 1 Hz/s, accel_per_hz 60, SWEEPING_PERIOD=0) and real CoreXY unequal-power belt fixtures.
  - title: "The-Original-Reth/Resonance-Stuff (Rethonance shaper selection rule)"
    type: github
    url: https://github.com/The-Original-Reth/Resonance-Stuff
    accessed: "2026-12-01"
    notes: Source of the Rethonance shaper selection profile (never ZV; MZV <= 5% vibrs, else EI <= 2%, else min-vibrs among EI/2HUMP_EI/3HUMP_EI).
---

## Overview

**Wobblescope** (`mjonuschat/wobblescope`) is a Rust + browser multi-accelerometer resonance testing and analysis service for Klipper and Kalico printers built on top of Klipper's `shaper_calibrate.py` and Klippain Shake&Tune (pinned at commit `354ee4b`, 2026-01-16). It documents and fixes several concrete signal-processing and diagnostic defects in standard Shake&Tune / Klipper workflows.

## 1. Damping Ratio Estimation from PSD (`resonance.rs`, `psd.rs`)

- **True half-power level ($0.5\,P_{\max}$):** Shake&Tune's `compute_mechanical_parameters` reads peak width at $P_{\max}/\sqrt{2} \approx 0.7071\,P_{\max}$ (the amplitude $-3\text{ dB}$ level rather than power $-3\text{ dB}$). Wobblescope uses `HALF_POWER_LEVEL = 0.5` for shaper fitting with the exact SDOF half-power conversion:
  $$b = \frac{f_{\text{above}} - f_{\text{below}}}{f_r}, \qquad \zeta = \sqrt{0.5 - \sqrt{\frac{1}{4 + 4b^2 - b^4}}}$$
- **Valley stopping for double/split peaks:** Walking away from the main peak stops at a local minimum above $0.5\,P_{\max}$ if the PSD subsequently climbs by at least `VALLEY_RISE = 0.1` ($10\%$ of peak height) before dropping to half-power. This prevents closely spaced dual peaks from merging into a single artificially wide damping estimate.
- **Doubled Welch window for slow sweeps:** Klipper's standard Welch window (`WINDOW_T_SEC = 0.5` s $\to 2048$ samples $= 0.64\text{ s}$ at $3200\text{ Hz}$, $\Delta f = 1.5625\text{ Hz}$) broadens narrow, lightly damped peaks (a synthetic $45\text{ Hz}$, $\zeta = 0.03$ resonator reads $> 1.4\,\zeta$ with the usual window). When `sweep_rate` ($r_{\text{sweep}}$) is known and $\frac{2 M_{\text{usual}}}{f_s}\cdot r_{\text{sweep}} \le 1.3\text{ Hz}$ (`MAX_SWEEP_SMEAR_HZ = 1.3`; validated accurate at $1.28\text{ Hz/window}$, fails at $2.56\text{ Hz/window}$), Wobblescope computes the damping estimate from a $2\times$ longer Welch window ($4096$ samples $= 1.28\text{ s}$, $\Delta f = 0.78125\text{ Hz}$ at $3200\text{ Hz}$), bringing the $\zeta = 0.03$ estimate within $\pm 25\%$ of truth.

## 2. Shaper Fitting, Damping Caps, Multi-Chip Minimax & Selection Profiles (`shaper.rs`, `fit.rs`, `selection.rs`, `multichip.rs`)

- **Polynomial validity caps on $\zeta$:** Shaper formulas have hard upper damping limits:
  - `zv`, `mzv`, `zvd`: $\zeta < 0.99$
  - `ei`: $\zeta < 0.40$
  - `2hump_ei`: $\zeta < 0.30$
  - `3hump_ei`: $\zeta < 0.20$
  When an estimated $\zeta$ exceeds a shaper's cap, Wobblescope excludes that shaper with a warning rather than aborting calibration.
- **Sweep-scaled search ceiling:** Upper PSD analysis frequency scales as $\max(1.5\,f_{\text{end}}, 200\text{ Hz})$, and shaper search extends to $\max(f_{\text{end}}, 150\text{ Hz})$, preventing stiff printers ($>150\text{ Hz}$) from clamping at $149.8\text{ Hz}$.
- **Multi-chip worst-case (minimax) fitting:** Rather than averaging PSDs across chips or probe points (which dilutes localized resonances), Wobblescope evaluates every eligible dataset individually and minimizes the **worst-case** remaining vibration $\max_i v_i$ across all datasets and test damping ratios $[0.075, 0.10, 0.15]$. Summed PSDs are display-only.
- **Recommendation profiles:**
  - **Balanced:** Klipper/Shake&Tune standard low-vibration score.
  - **Performance:** Highest `max_accel` among candidates with remaining vibrations $< 5\%$ (`PERFORMANCE_MAX_VIBRATIONS = 0.05`), else lowest remaining vibrations.
  - **Rethonance** (from Reth / `Resonance-Stuff`): Never selects `zv`. Picks `mzv` if remaining vibrations $\le 5\%$; else `ei` if $\le 2\%$; else lowest remaining vibrations among `["ei", "2hump_ei", "3hump_ei"]` (breaking ties by lower smoothing).

## 3. CoreXY Belt Comparison & Level-Imbalance Detection (`belts.rs`)

- **Pearson correlation blind spot:** Pure shape correlation (`similarity`) is scale-invariant; on Wobblescope's real `belts_unequal_power` CoreXY capture (two accelerometers: `adxl345 carto` and `adxl345 nh36`), Shake&Tune scored $99.6\%$ / $99.2\%$ ("Excellent mechanical health") despite one belt having much higher vibration power.
- **Windowed power-imbalance detector:** Divides the swept band into consecutive $10\text{ Hz}$ windows (`IMBALANCE_WINDOW_HZ = 10.0`), discards quiet windows where the stronger belt is $\le 5\%$ of the median stronger-belt window power (`IMBALANCE_FLOOR = 0.05`), finds all runs of $\ge 3$ consecutive windows ($30\text{ Hz}$ span, `IMBALANCE_RUN = 3`) where the same belt is stronger, and takes the minimum median weak/strong power ratio (`figure` $\in [0, 1]$).
- **Mechanical Health Index (MHI) scaling:**
  $$\text{MHI} = \text{clip}_{[0, 100]}\!\left(\text{similarity} \cdot \min\!\left(1, \frac{\text{figure}}{0.8}\right) \cdot \min\!\left(1, \frac{2}{N_{\text{pairs}}}\right) - 30 \sum_{p \in \text{unpaired}} \frac{P_p}{P_{\max}}\right)$$
  Belts within $25\%$ power ($\text{figure} \ge 0.8$) are treated as matched. Health bands: $>70$ Excellent, $>55$ Good, $>45$ Acceptable, $>30$ Potential signs, $>15$ Likely issue, $\ge 0$ Mechanical issue detected.
- **Peak-matching fixes:** Evaluates strictly inside the swept band (or $\ge 5\text{ Hz}$ when unrecorded), uses bin-scaled smoothing (`5` bins $\approx 8\text{ Hz}$ at $1.5625\text{ Hz/bin}$) and prominence $\ge 10\%$ (`PEAK_PROMINENCE = 0.1`) so peak count does not vary with `max_freq`, reads each peak's height from its own belt curve (fixing Shake&Tune's bug of reading belt A at both peaks), and enforces the exact $10\text{ Hz}$ pairing cap (`PAIR_CAP_HZ = 10.0`).

## 4. Vibrations Profile & Axes-Map Improvements (`vibrations/`, `axes_map/`)

- **Cruise-only windowing (`vibrations/cruise.rs`):** Isolates only constant-speed stretches of each pass by laying out strokes backward from the end-of-motion pause ($\approx 0.29\text{ s}$ on real captures, `ANCHOR_MARGIN_SECONDS = 0.05\text{ s}$), excluding acceleration/deceleration ramps and turnarounds that otherwise inflate high-speed vibration energy. Requires at least half a usual Welch window per stretch.
- **Motor-profile smoothing & peak selection (`vibrations/motor.rs`, `resonance.rs`):** Replaces Shake&Tune's 20-bin ($\approx 31\text{ Hz}$) zero-padded moving average (which over-broadens motor resonance peaks) with an $\approx 8\text{ Hz}$ (`PROFILE_SMOOTHING_HZ = 8.0`, 5 bins at $1.5625\text{ Hz/bin}$) edge-padded moving average, fixes angle-energy array indexing (`angle / 360 * n`), and selects the strongest interior peak that falls away on both sides rather than a rising slope at the upper frequency limit.
- **Axes-map quality (`axes_map/quality.rs`):** Measures pre- and post-move resting gravity separately to avoid toolhead tilt shift, infers Z from gravity on moving-bed printers, flags mirrored-chip determinants, and applies consistent acceleration-relative noise bands ($\le 30\%$ Fine, $\le 60\%$ High, $> 60\%$ Too High).

## 5. Multi-Accelerometer Empirical Observation (`PROVENANCE.txt`)

On a Voron-style CoreXY swept $5\text{--}135\text{ Hz}$ at $1\text{ Hz/s}$ (`accel_per_hz = 60`, `SWEEPING_PERIOD = 0`), simultaneous recordings from a Cartographer ADXL345 ($3200\text{ Hz}$) and an EBB36 LIS2DW ($\sim 400\text{ Hz}$) agreed identically on X (`mzv @ 61.4 Hz`) but diverged by nearly $20\text{ Hz}$ on Y (`3hump_ei @ 53.6 Hz` on Cartographer vs `3hump_ei @ 73.2 Hz` on EBB36), highlighting the impact of sensor mounting location and sample-rate bandwidth on multi-chip shaper calibration.
