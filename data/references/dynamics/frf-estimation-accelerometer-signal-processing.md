---
id: references/dynamics/frf-estimation-accelerometer-signal-processing
schema_version: 1
record_type: reference
domain: dynamics
title: Frequency Response Functions, H1/H2 Estimators, Coherence & Printer Accelerometer Signal Processing
summary: Receptance/mobility/accelerance and transmissibility relations, H1/H2 estimators and coherence, excitation choices, and the sampling-rate, bandwidth, resolution and noise limits of ADXL345 and LIS2DW12 accelerometers as configured by Klipper/Kalico.
tags:
  - frf
  - coherence
  - accelerometer
  - adxl345
  - lis2dw12
  - aliasing
  - welch-psd
  - resonance
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "H(\\omega)"
    unit: m/N
    description: Receptance (compliance) FRF, displacement per unit force
  - symbol: "Y(\\omega), A(\\omega)"
    unit: "m/(s*N), m/(s^2*N)"
    description: Mobility (velocity/force) and accelerance (acceleration/force)
  - symbol: "T(\\omega)"
    unit: dimensionless
    description: Motion transmissibility (response motion / base motion)
  - symbol: "G_{AA}, G_{BB}, G_{AB}"
    unit: signal units^2/Hz
    description: One-sided input and output autospectra and input-output cross spectrum (averaged)
  - symbol: "\\gamma^2(f)"
    unit: dimensionless
    description: Coherence function, 0..1
  - symbol: "f_s, M"
    unit: "Hz, samples"
    description: Sampling rate and Welch segment length
  - symbol: "r"
    unit: dimensionless
    description: Frequency ratio omega / omega_n
constants:
  adxl345_max_odr_hz: 3200.0
  adxl345_bandwidth_at_max_odr_hz: 1600.0
  adxl345_sensitivity_full_res_mg_per_lsb: 3.9
  adxl345_noise_xy_max_lsb_rms: 1.0
  adxl345_noise_z_max_lsb_rms: 1.5
  adxl345_noise_spec_odr_hz: 100.0
  adxl345_range_g: 16.0
  lis2dw12_max_odr_hz: 1600.0
  lis2dw12_bandwidth_at_1600_odr_hz: 400.0
  lis2dw12_noise_density_ug_per_rthz: 90.0
  lis2dw12_noise_density_low_noise_off_ug_per_rthz: 110.0
  lis2dw12_sensitivity_16g_mg_per_digit: 1.952
  lis2dw12_resolution_bits: 14
  klipper_adxl345_rate_hz: 3200.0
  klipper_lis2dw_rate_hz: 1600.0
  klipper_lis3dh_rate_hz: 1344.0
  klipper_welch_bin_spacing_hz: 1.5625
related_ids:
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/empirical-printer-shaper-benchmarks
  - references/dynamics/belt-stiffness-resonance
  - components/sensors/btt-adxl345-v1
  - components/sensors/adafruit-adxl345-breakout
  - components/sensors/btt-s2dw-v1-usb
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
  - references/dynamics/damping-models-rayleigh-modal-conversions
sources:
  - type: paper
    title: Dual Channel FFT Analysis (Part I), H. Herlufsen, Bruel & Kjaer Technical Review No. 1-1984
    url: https://www.bksv.com/media/doc/bv0013.pdf
    accessed: "2026-11-26"
    notes: Eq. 4.4 H1 = G_AB/G_AA, 4.7 H2 = G_BB/G_BA, 4.8 H1/H2 = coherence, 4.12-4.17 bias with output/input noise, coherent power and signal-to-noise ratio.
  - type: paper
    title: Structural Testing Part 1 - Mechanical Mobility Measurements, O. Dossing, Bruel & Kjaer (rev. April 1988)
    url: https://www.bksv.com/media/doc/br0458.pdf
    accessed: "2026-11-26"
    notes: Compliance / mobility / accelerance definitions; leakage; choice of estimator; crest factor; impact and random excitation pros and cons.
  - type: datasheet
    title: Analog Devices ADXL345 3-Axis Digital Accelerometer datasheet, Rev. 0 (2009), SparkFun mirror
    url: https://cdn.sparkfun.com/assets/9/1/8/9/9/ADXL345.pdf
    accessed: "2026-11-26"
    notes: Table 1 (noise <1.0 LSB rms X/Y and <1.5 LSB rms Z at 100 Hz data rate, 3.9 mg/LSB typ, 6.25-3200 Hz data rate) and Table 6 (bandwidth = half the output data rate). Only Rev. 0 could be opened; later revisions restate noise specifications.
  - type: datasheet
    title: STMicroelectronics LIS2DW12 datasheet DS11811 Rev 8 (July 2019), distributor mirror
    url: https://static.chipdip.ru/lib/986/DOC031986554.pdf
    accessed: "2026-11-26"
    notes: Table 3 (90 ug/rtHz high-performance mode at +/-2 g with low-noise enabled; sensitivity), Table 10 (110 ug/rtHz low-noise disabled, 14-bit, ODR 12.5-1600 Hz), Table 41 (BW_FILT = 00 gives ODR/2 up to 800 Hz ODR and 400 Hz at 1600 Hz ODR).
  - type: github
    title: Klipper klippy/extras/adxl345.py and lis2dw.py (master)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/lis2dw.py
    accessed: "2026-11-26"
    notes: lis2dw.py sets CTRL1 = 0x94 (1600 Hz high-performance), CTRL6 = 0x34 (ODR/2 filter setting, +/-16 g, low-noise), data_rate 1600 (LIS3DH 1344); adxl345.py in the same directory defaults rate 3200 and scale 3.774 mg/LSB (X/Y), 3.906 mg/LSB (Z).
  - type: github
    title: Klipper klippy/extras/shaper_calibrate.py (master)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/shaper_calibrate.py
    accessed: "2026-11-26"
    notes: Welch segment length rule (0.5 s rounded up to a power of two), Kaiser beta 6 window, 50 % overlap.
updated: "2026-11-26"
---

## Overview

A frequency response function (FRF) is the complex ratio of response to excitation at each frequency. Printer firmware normally records only the response (toolhead acceleration) and works with its power spectral density; a simulator has both input and output and can form true FRFs, coherence and transmissibility. This file collects the definitions, the estimator choices, and the hard limits imposed by the MEMS accelerometers used for input-shaper calibration.

## Governing Equations

### 1. FRF Forms
For harmonic motion $x = Xe^{i\omega t}$, velocity is $i\omega X$ and acceleration $-\omega^2 X$, so the three motion-per-force FRFs (compliance/receptance, mobility, accelerance) are algebraically related:
$$
H(\omega) = \frac{X}{F}, \qquad Y(\omega) = \frac{\dot X}{F} = i\omega H(\omega), \qquad A(\omega) = \frac{\ddot X}{F} = -\omega^2 H(\omega)
$$
Compliance is the usual modelling form; accelerance is what an accelerometer measures.

### 2. Single-Mode FRF and Transmissibility (Derivation)
For $m\ddot x + c\dot x + kx = F$ with $r = \omega/\omega_n$, $\zeta = c/(2\sqrt{km})$:
$$
H(\omega) = \frac{1}{k - m\omega^2 + ic\omega} = \frac{1/k}{1 - r^2 + 2i\zeta r}
$$
If instead the base moves by $y(t)$ (motor/belt command), $m\ddot x + c(\dot x - \dot y) + k(x - y) = 0$ gives
$$
T(\omega) = \frac{X}{Y} = \frac{1 + 2i\zeta r}{1 - r^2 + 2i\zeta r}, \qquad |T(\omega_n)| = \frac{\sqrt{1 + 4\zeta^2}}{2\zeta} \approx Q
$$
and the same ratio relates toolhead acceleration to commanded acceleration.

### 3. H1 / H2 Estimators and Coherence
With averaged one-sided spectra of input $a(t)$ and output $b(t)$:
$$
H_1(f) = \frac{G_{AB}(f)}{G_{AA}(f)}, \qquad H_2(f) = \frac{G_{BB}(f)}{G_{BA}(f)}, \qquad \gamma^2(f) = \frac{|G_{AB}(f)|^2}{G_{AA}(f)\,G_{BB}(f)} = \frac{H_1(f)}{H_2(f)}
$$
- Uncorrelated noise on the **output** only: $H_1$ is unbiased; $H_2 = H\,(1 + G_{NN}/G_{VV})$ overestimates.
- Uncorrelated noise on the **input** only: $H_2$ is unbiased; $H_1 = H/(1 + G_{MM}/G_{UU})$ underestimates.
- With noise on both, $|H_1| \le |H| \le |H_2|$. Both have the correct phase (it comes from the cross spectrum).
- Coherent output power $= \gamma^2 G_{BB}$; output signal-to-noise ratio $= \gamma^2/(1-\gamma^2)$. $\gamma^2 < 1$ indicates noise, non-linearity, leakage, or uncompensated delay.

### 4. Sampling, Aliasing and Resolution
$$
f_{\text{Nyq}} = \frac{f_s}{2}, \qquad \Delta f = \frac{f_s}{M}, \qquad M = 2^{\lceil \log_2(0.5\,f_s) \rceil}\ \ (\text{Klipper}), \qquad B_e = \mathrm{ENBW} \times \Delta f
$$
Content above $f_{\text{Nyq}}$ that passes the sensor's internal filter folds back to $|f - k f_s|$. A resonance with half-power width $2\zeta f_n$ is resolved only if $2\zeta f_n \gg B_e$; otherwise the peak is measured too low and too broad (leakage / resolution bias).

### 5. Sensor Limits (Datasheet Values)

| Sensor (Klipper config) | $f_s$ | Internal bandwidth | Scale | Noise |
| :--- | :---: | :---: | :---: | :--- |
| ADXL345 (`rate: 3200`, full-res ±16 g) | 3200 Hz | 1600 Hz (= ODR/2) | 3.9 mg/LSB typ, 13-bit | < 1.0 LSB rms X/Y, < 1.5 LSB rms Z, specified at 100 Hz data rate |
| LIS2DW12 (1600 Hz high-performance, ±16 g, low-noise) | 1600 Hz | 400 Hz at 1600 Hz ODR | 1.952 mg/digit, 14-bit | 90 µg/√Hz (specified at ±2 g, low-noise on; 110 with it off) |

## Assumptions & Valid Domain

- H1/H2 bias results assume a linear system, uncorrelated noise, enough averages, and negligible leakage.
- The ADXL345 datasheet (Rev. 0) gives no noise density; any µg/√Hz figure for it is an inference from the rms specification. The LIS2DW12 noise density is specified at ±2 g, not at the ±16 g range Klipper selects.
- Klipper derives $f_s$ from sample count / elapsed time, so the effective rate (and $\Delta f$) deviates slightly from nominal ODR.
- MPU-9250 / ICM-20948 / LIS3DH devices also supported by Klipper are not covered: their datasheets could not be opened in this research.

## Simulation Notes (`printsim` / `kalico`)

- **What Klipper actually computes:** an output autospectrum $G_{BB}$ (summed over axes) under a swept square-wave acceleration, not an FRF. In simulation, use the commanded acceleration as channel A and prefer $H_1$ (noise is on the accelerometer output); report $\gamma^2$ to flag non-linear or under-excited bands.
- **Swept sine vs. impact:** the firmware sweep concentrates energy at one frequency at a time (good signal-to-noise with a noisy MEMS sensor, controllable amplitude, suited to probing non-linearity) but takes minutes. Impact/tap tests need only a few averages and add no mass loading, but have a high crest factor (provoking non-linear behaviour and wasting dynamic range), a spectrum that rolls off with frequency, and a coherence function that cannot reveal leakage or non-linearity.
- **Band limits:** Klipper analyses 5–200 Hz. With the ADXL345 at 3200 Hz the first alias images of that band lie at 3000–3400 Hz; with the LIS2DW12 the internal 400 Hz low-pass sits a factor of two above the analysis band.
- **Resolution:** both sensors give $\Delta f = 1.5625$ Hz and an effective noise bandwidth of about 2.3 Hz (Kaiser $\beta = 6$, computed ENBW 1.47 bins); peaks narrower than a few Hz (e.g. $\zeta < 0.03$ at 50 Hz) are smeared.
- **Clipping check:** near resonance the toolhead sees about $Q$ times the commanded acceleration fundamental ($4/\pi$ times the square-wave amplitude); keep this below the ±16 g range.

## Worked Example

Recomputed in Python.
- **Welch geometry:** $f_s = 3200$ Hz → $M = 2048$, $\Delta f = 1.5625$ Hz, 0.64 s segments; $f_s = 1600$ Hz → $M = 1024$, same $\Delta f$; LIS3DH at 1344 Hz → $M = 1024$, $\Delta f = 1.3125$ Hz. A 130 s sweep (5→135 Hz at 1 Hz/s) yields 405 half-overlapped segments, but the excitation dwells within one 1.5625 Hz bin for only about 1.6 s (about five segment starts at the 0.32 s hop).
- **Resolution vs. damping at 50 Hz:** $\zeta = 0.10$ → half-power width 10 Hz (≈ 4.4 noise bandwidths, resolved); $\zeta = 0.02$ → 2 Hz (< 2.3 Hz, not resolved).
- **LIS2DW12 noise floor:** $90\ \mu g/\sqrt{\text{Hz}} = 0.883\ \text{mm/s}^2/\sqrt{\text{Hz}}$ → PSD floor $0.78\ (\text{mm/s}^2)^2/\text{Hz}$ per axis; integrated over 400 Hz: 1.8 mg rms. One raw count is $1.952/4 = 0.488$ mg (4.79 mm/s²).
- **ADXL345 noise bound:** 1 LSB = 3.9 mg = 38.2 mm/s². *If* the < 1 LSB rms figure is white noise over the 50 Hz bandwidth of the 100 Hz data rate, the density is below $\approx 0.55\ \text{mg}/\sqrt{\text{Hz}}$, i.e. a PSD floor below $\approx 29\ (\text{mm/s}^2)^2/\text{Hz}$ (upper bound, inferred). Quantization alone contributes $3.9/\sqrt{12} = 1.13$ mg rms.
- **Signal level:** at a 50 Hz resonance with $\zeta = 0.1$ and `accel_per_hz = 60`, the commanded square wave is 3000 mm/s² (fundamental 3820 mm/s²) and the quasi-steady toolhead response is $\approx 3820/(2\times0.1) = 19{,}100\ \text{mm/s}^2 \approx 1.9\,g$. At 120 Hz with $\zeta = 0.05$ it is $\approx 9.3\,g$, still inside ±16 g.
