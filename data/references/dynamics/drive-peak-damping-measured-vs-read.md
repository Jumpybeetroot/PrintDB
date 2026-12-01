---
id: references/dynamics/drive-peak-damping-measured-vs-read
schema_version: 1
record_type: reference
domain: dynamics
title: Drive-Peak Damping Ratio as Klipper and Shake&Tune Read It, Measured Belt-Span Damping, and Tension Sweeps
summary: How a damping ratio printed by Shake&Tune or read off a SHAPER_CALIBRATE CSV relates to the damping of the resonance (Klipper's Kaiser-window PSD, the end of the pulse test, the P_max/sqrt(2) reader), the only measured longitudinal damping of belt spans found (automotive belts at 185-309 N, zeta 0.014-0.016), and same-machine 3D-printer tension sweeps whose peaks narrow as tension rises.
tags:
  - damping
  - belt
  - shaper-calibrate
  - shaketune
  - welch-psd
  - kaiser-window
  - tension
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "\\zeta"
    unit: dimensionless
    description: Damping ratio of the resonance (equivalent viscous)
  - symbol: "\\zeta_{ST}"
    unit: dimensionless
    description: Damping ratio Shake&Tune prints (compute_mechanical_parameters on Klipper's normalized psd_sum)
  - symbol: "\\zeta_{hp}"
    unit: dimensionless
    description: Half-power (P_max / 2) damping ratio read off the same PSD
  - symbol: "T(f)"
    unit: dimensionless
    description: Base-motion transmissibility of the drive mode, (1 + (2 zeta r)^2) / ((1 - r^2)^2 + (2 zeta r)^2) in power, r = f / f_n
  - symbol: "W(\\Delta f)"
    unit: dimensionless
    description: Fourier transform of Klipper's Kaiser window (beta 6, 2048 samples at 3200 Hz)
constants:
  shaketune_width_ratio: 0.6436
  klipper_window_samples_at_3200hz_count: 2048
  klipper_psd_bin_hz: 1.5625
  klipper_window_length_s: 0.64
  klipper_test_max_freq_hz: 135.0
  klipper_legacy_test_max_freq_hz: 133.33
  shaketune_reading_of_0p05_at_40hz_ratio: 0.043
  shaketune_reading_of_0p05_at_120hz_ratio: 0.034
  half_power_reading_of_0p05_at_40hz_ratio: 0.061
  half_power_reading_of_0p05_at_120hz_ratio: 0.052
  manin2003_belt_span_damping_ratio: 0.0157
  manin2003_preload_n: 309
  manin2003_frequency_hz: 34.0
  dasilva2018_belt_span_damping_ratio: 0.0142
  dasilva2018_belt_span_damping_min_ratio: 0.0119
  dasilva2018_belt_span_damping_max_ratio: 0.0156
  dasilva2018_preload_n: 185
  dasilva2018_frequency_hz: 27.89
  cepon2011_kelvin_voigt_time_constant_s: 1.35e-4
  printsim_benchmark_damping_axes_count: 14
  printsim_benchmark_measured_mean_damping_ratio: 0.0748
  printsim_benchmark_predicted_mean_damping_ratio: 0.0515
related_ids:
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
  - references/dynamics/empirical-printer-shaper-benchmarks
  - references/dynamics/component-loss-factors-modal-strain-energy
  - references/dynamics/belt-dynamic-vs-static-stiffness-evidence
  - references/dynamics/twisted-cord-small-amplitude-stiffness-vs-preload
  - references/dynamics/frf-estimation-accelerometer-signal-processing
  - references/dynamics/damping-models-rayleigh-modal-conversions
sources:
  - type: github
    title: Shake&Tune shaketune/helpers/common_func.py compute_mechanical_parameters (main)
    url: https://raw.githubusercontent.com/Frix-x/klippain-shaketune/main/shaketune/helpers/common_func.py
    accessed: "2026-11-30"
    notes: "half_power = max_power / math.sqrt(2); crossings linearly interpolated between bins; zeta = sqrt(0.5 - sqrt(1 / (4 + 4 b^2 - b^4))), b = bandwidth / fr. No smoothing."
  - type: github
    title: Shake&Tune graph_creators/computations/shaper_computation.py and commands/axes_shaper_calibration.py (main)
    url: https://raw.githubusercontent.com/Frix-x/klippain-shaketune/main/shaketune/graph_creators/computations/shaper_computation.py
    accessed: "2026-11-30"
    notes: "_calibrate_shaper: process_accelerometer_data, normalize_to_frequencies, then compute_mechanical_parameters(calib_data.psd_sum, calib_data.freq_bins); zeta printed on the graph title and in the recommendation text. axes_shaper_calibration.py: FREQ_END defaults to the firmware's [resonance_tester] max_freq, HZ_PER_SEC 1."
  - type: github
    title: "Klipper commit 16b4b6b3 (2024-12-06): resonance_tester: Added a new sweeping_vibrations resonance test method (#6723)"
    url: https://github.com/Klipper3d/klipper/commit/16b4b6b3
    accessed: "2026-11-30"
    notes: "Default max_freq 10000/75 (133.33 Hz) -> 135 Hz, accel_per_hz 75 -> 60, sweeping_accel 400 mm/s^2 and sweeping_period 1.2 s added. In v0.13.0, not in v0.12.0 (GitHub compare)."
  - type: github
    title: Kalico klippy/extras/resonance_tester.py (main)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/resonance_tester.py
    accessed: "2026-11-30"
    notes: "max_freq default 135.0, accel_per_hz default 75.0."
  - type: paper
    title: "Manin, Michon, Comble & Dufour (2003), Determination experimentale des caracteristiques mecaniques de courroies de transmission, Revue des Composites et des Materiaux Avances 13(3), 317-326 (doi 10.3166/rcma.13.317-326)"
    url: https://oatao.univ-toulouse.fr/3312/1/Michon_3312.pdf
    archive_url: http://web.archive.org/web/20190427233353/http://oatao.univ-toulouse.fr/3312/1/Michon_3312.pdf
    accessed: "2026-11-30"
    notes: "Section 2.2 (PDF pp. 7-9) describes free decay of a mass on a belt strip (frequency by FFT, damping rate by log decrement, C = 4 pi alpha m F_r) but prints no damping value. Fig. 6 (PDF p. 9), 31.5 kg on 50 pitches of an 8 mm pitch glass-cord rubber synchronous belt (about 309 N, 400 mm), read by an automated research run fitting an exponential to 15 peaks of the plotted trace: 34.0 Hz, log decrement 0.099, zeta 0.0157 (troughs 0.0159; first half of the decay 0.0177, second half 0.0136). A figure reading, not a reported value; includes clamp losses; amplitude only in accelerometer volts; belt width not given."
  - type: paper
    title: "C. A. Ferreira da Silva (2018), PhD thesis, INSA Lyon (tel-02187312), Table 6.1"
    url: https://theses.hal.science/tel-02187312/document
    archive_url: http://web.archive.org/web/20240724015334/https://theses.hal.science/tel-02187312/document
    accessed: "2026-11-30"
    notes: "Table 6.1 (p. 134): free decay of a 10-rib PK poly-V belt (PET cord, EPDM body), 18.9 kg (about 185 N), 0.34 m: zeta 0.0152 / 0.0156 / 0.0119, mean 0.0142, 27.89 Hz, k 580,500 N/m, c 94.2 N s/m, EA 197,370 N. One tension and amplitude. Table 2.4 (p. 67) full-belt DMA tan delta about 0.15, nearly flat 30-180 Hz, but its E' is about 4x below a cord-dominated value, so it is not the span's damping."
  - type: paper
    title: "Cepon, Manin & Boltezar (2011), Validation of a Flexible Multibody Belt-Drive Model, Strojniski vestnik - J. Mech. Eng. 57:539-546, Table 1"
    url: https://hal.science/hal-00756331
    accessed: "2026-11-30"
    notes: "5PK V-ribbed belt: EA 30,400 N/rib, viscous damping cA 4.1 N s/rib, so tau = cA / EA = 1.35e-4 s (zeta 0.013 at 30 Hz if purely viscous). Identified in Cepon et al. JSV 324 (2009) 283-296, not opened (paywalled). Read via a Wayback snapshot of the HAL record."
  - type: measurement
    title: "LH, Klipper Discord #input-shaper, same-machine X-axis belt tension sweep (msg 1134605953539506286, 2023-07-28)"
    accessed: "2026-11-30"
    notes: "Three calibrate_shaper.py runs 10 min apart, 'much looser' / 'looser' / 'tight': ZV 71.2 / 72.4 / 73.0 Hz leaving 5.1 / 4.5 / 3.5 %, MZV 66.4 / 67.6 / 68.2 Hz, peak PSD about 3.2e4 / 3.4e4 / 3.8e4. Tensions not measured."
  - type: measurement
    title: "CloakedWayne, Monolith 300 AWD 12 mm Gates GT3 2MGT at 89 N and 200 N, Y axis (Klipper graphs, 2024-12-23 / 2024-12-27)"
    accessed: "2026-11-30"
    notes: "89 N: ZV 111.0 Hz leaving 1.3 %, MZV 111.4 Hz; 200 N: ZV 115.4 Hz leaving 0.9 %, MZV 117.8 Hz. Posted on zen3d.eu / Monolith Discord; captured in PrintSim data/touchstones/belt_calibration_captures.md."
  - type: measurement
    title: "Eddie the Engineer, 250 x 250 CoreXY belt tension sweep (YouTube video M8I7W6fVTQg)"
    url: https://www.youtube.com/watch?v=M8I7W6fVTQg
    accessed: "2026-11-30"
    notes: "Seven tensioner steps (+0.5 mm each), TEST_VIBRATIONS 10-100 Hz: peak frequency and height rise and the damping ratio falls from about 0.30 (loosest) to about 0.15 (tightest); C-E clean single peaks, F-G split. From a transcript summary; no per-step numbers."
updated: "2026-11-30"
---

## Overview

A damping ratio printed by Shake&Tune, or read off a SHAPER_CALIBRATE CSV, is a reading of Klipper's PSD, not the damping ratio of the resonance. This record gives what sits between them, a table of the readings to expect, the only measured belt-span damping found, and the same-machine tension sweeps PrintSim's drive-damping comparison rests on. PrintSim implements the mapping in `printsim.fea.psd_damping_reading` and reports it in `printsim shaper-benchmark` (`summary.damping`).

## Governing Equations

### 1. What Klipper records for one drive mode (derivation)
The pulse test drives acceleration $a_{hz} f$ at the instantaneous frequency $f$ and the PSD is divided by frequency (`normalize_to_frequencies`), so for a base-excited mode the recorded shape is
$$
\tilde P(f) \propto \Big[f\,|T(f)|^2\,\mathbb{1}(f \le f_{\text{end}})\Big] * \frac{|W(f)|^2}{\int |W|^2}
$$
sampled on the bins $k\,f_s/M$, with $M = 2^{\lceil \log_2 (0.5 f_s) \rceil}$ (2048 at 3200 Hz: 0.64 s, 1.5625 Hz bins) and $f_{\text{end}}$ the test's `max_freq`. At Klipper's 1 Hz/s the response is quasi-steady: a time-domain run of the pulse test through Klipper's `_psd` agrees within 4 % (PrintSim `tests/test_psd_damping_reading.py`).

### 2. Shake&Tune's reader
On an ideal peak $1/(1+x^2)$, $x = (f - f_n)/(\zeta f_n)$, the level $P_{\max}/\sqrt2$ is reached at $x = \pm\sqrt{\sqrt2 - 1}$, so the width there is $0.6436$ of the half-power width, and Shake&Tune's conversion (which treats it as the half-power width) prints $\zeta_{ST} \approx 0.644\,\zeta$.

### 3. Readings to expect (calculated, mean over the peak's place on the bin grid, test running to 200 Hz)

| Peak (Hz) | $\zeta_{ST}$ for $\zeta$ = 0.03 / 0.05 / 0.08 / 0.12 | $\zeta_{hp}$ for $\zeta$ = 0.03 / 0.05 / 0.08 / 0.12 |
| ---: | :---: | :---: |
| 30 | 0.039 / 0.049 / 0.064 / 0.086 | 0.049 / 0.067 / 0.093 / 0.130 |
| 40 | 0.033 / 0.043 / 0.059 / 0.083 | 0.044 / 0.061 / 0.088 / 0.126 |
| 50 | 0.029 / 0.040 / 0.057 / 0.080 | 0.040 / 0.058 / 0.086 / 0.124 |
| 60 | 0.027 / 0.038 / 0.055 / 0.080 | 0.038 / 0.056 / 0.084 / 0.123 |
| 80 | 0.024 / 0.036 / 0.054 / 0.078 | 0.035 / 0.054 / 0.083 / 0.122 |
| 100 | 0.023 / 0.034 / 0.053 / 0.078 | 0.033 / 0.052 / 0.082 / 0.122 |
| 120 | 0.022 / 0.034 / 0.052 / 0.077 | 0.033 / 0.052 / 0.081 / 0.121 |

With the test ending at 135 Hz a 140 Hz peak reads 0.017 / 0.027 for a true 0.05 (Shake&Tune / half power), against 0.033 / 0.051 when the test runs to 200 Hz: the upper half of the peak is not excited.

## Measured belt-span damping

The only measured longitudinal damping of belt spans found (literature search 2026-11-30, 20+ sources opened) is on automotive belts at 185-309 N and 28-34 Hz:

| Source | Belt | Preload | Frequency | $\zeta$ |
| :--- | :--- | ---: | ---: | ---: |
| Manin et al. 2003, Fig. 6 (figure reading) | 8 mm pitch glass-cord rubber synchronous | ~309 N | 34 Hz | 0.0157 |
| Ferreira da Silva 2018, Table 6.1 | 10-rib PK poly-V, PET / EPDM | ~185 N | 27.9 Hz | 0.0142 (0.0119-0.0156) |
| Cepon, Manin & Boltezar 2011, Table 1 | 5PK V-ribbed | n/a | n/a | $\tau = 1.35\times10^{-4}$ s |

No source measures belt damping against pretension or at GT2 tensions (9-90 N). Opened without a measured value: Wang et al. 2018 (GT2 stiffness only), Sharma & Patterson 2025 (5 N s/m, no method), Sollmann 2007, Gruber 2017, Passos 2020, Michon et al. 2005 (lumped rig value, not physical).

## Same-machine tension sweeps on printers

Every one found narrows as tension rises (see Sources): LH's X axis (ZV leaving 5.1 → 3.5 %), CloakedWayne's 12 mm GT3 at 89 → 200 N (1.3 → 0.9 %), Eddie the Engineer's 250 mm CoreXY ($\zeta$ about 0.30 → 0.15). Fujino et al. (1955, `references/dynamics/twisted-cord-small-amplitude-stiffness-vs-preload`) put the inter-fibre friction loss of twisted cords at low preload.

## Simulation Notes (`printsim`)

- On 14 benchmark axes (PrintSim main 540b1df), readings mapped back give a measured mean of 0.0748 against PrintSim's 0.0515. Stock Voron 2.4 / Trident builds at about 9 N on 6 mm belts are wider on 10 of 11 axes (up to 2.8×, bsmt Y 0.136 against 0.049); Nef (56.7 N) and Tridentbert (17.8 N recorded) match or sit below. PrintSim's drive damping barely moves with tension (0.057 → 0.045 from 5 to 72 N on one Voron Y axis).
- Using the measured belt-span value in place of PrintSim's assumed cord loss factor (eta 0.088, zeta 0.044) narrows every belt peak and costs shaper-type agreement (26 → 23 of 34 pre-c339bb0c axes), so PrintSim keeps the assumed value and its audit item B-25 stays open.
- The measurement that would settle it: free decay of a mass hung on a 6 mm and a 9 mm GT2 strand at 5-90 N, read by log decrement, with the span length chosen so the decay runs at 30-150 Hz.
- A peak within about 10 % of the test's end frequency cannot be read reliably unless the run's `FREQ_END` is known.
