---
id: references/dynamics/klipper-resonance-measurement-shaper-autotune
schema_version: 1
record_type: reference
domain: dynamics
title: Klipper/Kalico Resonance Measurement & Automatic Input-Shaper Selection (SHAPER_CALIBRATE)
summary: Exact excitation sweep, Welch PSD settings, remaining-vibration estimate, smoothing metric, scoring/selection rules, and max_accel recommendation implemented in Klipper shaper_calibrate.py / resonance_tester.py, with the Kalico main and bleeding-edge-v2 differences.
tags:
  - input-shaping
  - shaper-calibrate
  - resonance
  - welch-psd
  - adxl345
  - klipper
  - kalico
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "f, f_s"
    unit: Hz
    description: Test / shaper frequency and measured accelerometer sampling rate (N samples / elapsed time)
  - symbol: "a_{\\text{hz}}"
    unit: mm/s^2 per Hz
    description: accel_per_hz, commanded test acceleration per Hz of excitation frequency
  - symbol: "P(f)"
    unit: (mm/s^2)^2/Hz
    description: One-sided Welch power spectral density, summed over X, Y, Z accelerometer axes
  - symbol: "A_i, t_i"
    unit: dimensionless / s
    description: Shaper impulse amplitudes (unnormalized in the source, D = sum A_i) and times
  - symbol: "V(f, \\zeta)"
    unit: dimensionless
    description: Shaper residual-vibration ratio at frequency f for an assumed damping ratio zeta
  - symbol: "v_r"
    unit: dimensionless
    description: Remaining-vibration fraction of a candidate shaper against the measured PSD
  - symbol: "s"
    unit: mm
    description: Smoothing metric (corner offset) at reference acceleration and square corner velocity
  - symbol: "v_{\\text{scv}}"
    unit: mm/s
    description: square_corner_velocity (default 5)
constants:
  welch_window_s: 0.5
  welch_kaiser_beta: 6.0
  welch_overlap_fraction: 0.5
  psd_min_freq_hz: 5.0
  psd_max_freq_hz: 200.0
  max_shaper_freq_hz: 150.0
  shaper_freq_step_hz: 0.2
  test_damping_ratio_low: 0.075
  test_damping_ratio_mid: 0.1
  test_damping_ratio_high: 0.15
  shaper_vibration_reduction: 20.0
  smoothing_reference_accel_mm_s2: 5000.0
  target_smoothing_mm: 0.12
  klipper_accel_per_hz_mm_s2_per_hz: 60.0
  kalico_accel_per_hz_mm_s2_per_hz: 75.0
  sweep_rate_hz_per_s: 1.0
  sweep_min_freq_hz: 5.0
  sweep_max_freq_hz: 135.0
  klipper_sweeping_accel_mm_s2: 400.0
  klipper_sweeping_period_s: 1.2
related_ids:
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/empirical-printer-shaper-benchmarks
  - references/dynamics/belt-stiffness-resonance
  - components/sensors/btt-adxl345-v1
  - components/sensors/btt-s2dw-v1-usb
  - references/dynamics/frf-estimation-accelerometer-signal-processing
  - references/dynamics/input-shapers-multi-hump-smooth-extruder-sync
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/kinematics/s-curve-jerk-limited-profiles
  - references/fluid_cooling/fan-acoustics-noise-scaling
sources:
  - type: github
    title: "Shake&Tune v6 shaper calibration implementation"
    url: "https://github.com/Frix-x/klippain-shaketune/blob/v6.0.0/shaketune/graph_creators/computations/shaper_computation.py"
    accessed: "2026-12-04"
  - type: github
    title: Klipper klippy/extras/shaper_calibrate.py (master)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/shaper_calibrate.py
    accessed: "2026-11-26"
    notes: _psd (Welch), normalize_to_frequencies, _estimate_shaper, _estimate_remaining_vibrations, _get_shaper_smoothing, fit_shaper, find_shaper_max_accel (TARGET_SMOOTHING = 0.12), find_best_shaper.
  - type: github
    title: Klipper klippy/extras/resonance_tester.py (master)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/resonance_tester.py
    accessed: "2026-11-26"
    notes: VibrationPulseTestGenerator and SweepingVibrationsTestGenerator defaults (accel_per_hz 60, hz_per_sec 1, min/max_freq 5/135, sweeping_accel 400, sweeping_period 1.2); calibration max_freq = 1.5 x test max_freq.
  - type: github
    title: Klipper klippy/extras/shaper_defs.py (master)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/shaper_defs.py
    accessed: "2026-11-26"
    notes: SHAPER_VIBRATION_REDUCTION = 20, DEFAULT_DAMPING_RATIO = 0.1, per-shaper min_freq.
  - type: github
    title: Klipper docs/Measuring_Resonances.md (master)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Measuring_Resonances.md
    accessed: "2026-11-26"
    notes: Example SHAPER_CALIBRATE output used to cross-check the smoothing/max_accel arithmetic; "Selecting max_accel" guidance.
  - type: github
    title: Kalico klippy/extras/shaper_calibrate.py and resonance_tester.py (main)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/shaper_calibrate.py
    accessed: "2026-11-26"
    notes: Same PSD/smoothing/score code; add_data averages data sets; resonance_tester.py (same directory) defaults accel_per_hz 75 and sweeping_period 0.
  - type: github
    title: Kalico klippy/extras/shaper_calibrate.py (bleeding-edge-v2 branch)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/klippy/extras/shaper_calibrate.py
    accessed: "2026-11-26"
    notes: Modified normalization (tanh), frequency-weighted vibration score, changed score formula, smoother support.
updated: "2026-12-04"
---

## Overview

`SHAPER_CALIBRATE` shakes one axis with a slowly rising square-wave acceleration, records toolhead (or bed) acceleration, converts it to a power spectral density (PSD), and then scores every candidate shaper/frequency pair by (a) how much PSD it would leave uncancelled and (b) how much corner smoothing it adds. This file documents the algorithm exactly as coded so `printsim` can reproduce a Klipper recommendation from a simulated frequency response. Shaper impulse definitions are in `references/dynamics/input-shaping-zv-mzv-ei`.

## Governing Equations

### 1. Excitation (resonance_tester.py)
For each half-cycle at frequency $f$ the toolhead accelerates at $+a$ for $t_{\text{seg}}$ and $-a$ for $t_{\text{seg}}$, then the sign flips:
$$
a = a_{\text{hz}}\,f, \qquad t_{\text{seg}} = \frac{1}{4f}, \qquad f \leftarrow f + 2\,t_{\text{seg}}\,\dot f \quad (\dot f = \texttt{hz\_per\_sec})
$$
The acceleration is therefore a square wave of amplitude $a_{\text{hz}} f$ and period $1/f$; peak velocity is constant, $v_{pk} = a\,t_{\text{seg}} = a_{\text{hz}}/4$, and travel per half-cycle is $a\,t_{\text{seg}}^2 = a_{\text{hz}}/(16 f)$. Klipper master additionally superimposes a slow $\pm$`sweeping_accel` square wave (period `sweeping_period`) so the axis keeps moving through static friction. Input shaping is disabled during the test.

### 2. Welch PSD (shaper_calibrate.py `_psd`)
Segment length $M = 2^{\lceil \log_2 (0.5\,f_s) \rceil}$ samples, Kaiser window $w$ with $\beta = 6$, 50 % overlap, mean removed per segment:
$$
P(f_k) = \frac{c_k}{f_s \sum_n w_n^2}\;\Big\langle \big|\mathrm{FFT}\{w_n (x_n - \bar{x})\}_k\big|^2 \Big\rangle_{\text{segments}}, \qquad c_k = 2 \;(1 \text{ at DC and Nyquist})
$$
The three axis PSDs are summed, $P = P_x + P_y + P_z$. Bin spacing is $f_s/M$.

### 3. Frequency Normalization (`normalize_to_frequencies`)
Because test acceleration grows $\propto f$, the PSD is divided by frequency and low-frequency noise is suppressed:
$$
\tilde P(f) = \frac{P(f)}{f + 0.1} \times \begin{cases} \exp\!\left[1 - \left(\dfrac{10}{f + 0.1}\right)^2\right] & f < 10\ \text{Hz} \\ 1 & \text{otherwise} \end{cases}
$$

### 4. Remaining Vibrations
For shaper impulses $(A_i, t_i)$ with $D = \sum A_i$, $\omega = 2\pi f$, $\omega_d = \omega\sqrt{1-\zeta^2}$:
$$
V(f,\zeta) = \frac{1}{D}\sqrt{\Big(\sum_i A_i e^{-\zeta\omega(t_N - t_i)}\sin\omega_d t_i\Big)^2 + \Big(\sum_i A_i e^{-\zeta\omega(t_N - t_i)}\cos\omega_d t_i\Big)^2}
$$
$$
v_r = \max_{\zeta \in \{0.075,\,0.1,\,0.15\}} \frac{\sum_k \max\!\big(V(f_k,\zeta)\,\tilde P_k - \theta,\ 0\big)}{\sum_k \max\!\big(\tilde P_k - \theta,\ 0\big)}, \qquad \theta = \frac{\max_k \tilde P_k}{20}
$$
Only bins up to `max_freq` are used: $1.5 \times$ the test `max_freq` ($1.5 \times 135 = 202.5$ Hz) from `SHAPER_CALIBRATE`, or 200 Hz by default in the offline script. Note that $V$ (an amplitude ratio) multiplies a *power* density; the source comment itself calls the result a comparison score.

### 5. Smoothing Metric (`_get_shaper_smoothing`)
With centroid $t_s = \sum A_i t_i / D$, reference acceleration $a_{\text{ref}}$ (5000 mm/s² when ranking) and $v_{\text{scv}}$:
$$
o_{180} = \frac{a_{\text{ref}}}{2D}\sum_i A_i (t_i - t_s)^2, \qquad
o_{90} = \frac{\sqrt{2}}{D}\sum_{t_i \ge t_s} A_i \Big(v_{\text{scv}} + \frac{a_{\text{ref}}}{2}(t_i - t_s)\Big)(t_i - t_s), \qquad s = \max(o_{90}, o_{180})
$$

### 6. Score and Selection
$$
\text{score} = s\,\big(v_r^{1.5} + 0.2\,v_r + 0.01\big)
$$
- **Per shaper type:** frequencies from the type's `min_freq` to 150 Hz in 0.2 Hz steps are scanned high to low. `best` = lowest $v_r$; the pick is the lowest-score candidate with $v_r < 1.1\,v_{r,\text{best}}$ (Klipper master: $+\,0.0005$).
- **Across types** (order `zv, mzv, ei, 2hump_ei, 3hump_ei`): a later type replaces the incumbent only if its score is more than 20 % lower ($1.2\,\text{score} < \text{score}_{\text{best}}$), or 5 % lower *and* its smoothing is 10 % lower.
- **Klipper master only:** after each type is fitted, any scanned frequency of that type with both lower $v_r$ and lower smoothing than the incumbent replaces it; if the final winner is `zv`, it is replaced by the first other type whose $v_r$ is more than 10 % lower; an optional `max_vibrations` limit can force lower-vibration choices; multiple data sets are scored separately and the worst case kept.

### 7. Recommended max_accel
The printed "suggested max_accel" is the largest acceleration for which $s \le 0.12$ mm, found by bisection. Since both offsets are linear in acceleration it has the closed form
$$
a_{\max} = \min\!\left(\frac{0.24}{\sigma_t^2},\ \frac{2\,(0.12/\sqrt{2} - v_{\text{scv}}\,m_1)}{m_2}\right), \quad \sigma_t^2 = \tfrac{1}{D}\!\sum A_i (t_i - t_s)^2,\quad m_j = \tfrac{1}{D}\!\!\sum_{t_i \ge t_s}\!\! A_i (t_i - t_s)^j
$$
and is rounded to the nearest 100 mm/s² in the console message.

## Assumptions & Valid Domain

- The scoring formula has no physical derivation; the source states it "simply shows good results on real user data". Treat $v_r$ and the score as ranking heuristics, not predicted ringing amplitudes.
- Sampling rate is inferred from sample count / elapsed time, so $M$ and the bin spacing depend on the sensor (see `references/dynamics/frf-estimation-accelerometer-signal-processing`).
- The suggested `max_accel` is a smoothing limit only; the Klipper docs state it is not a recommendation for achievable acceleration (motor torque and frame limits are separate).
- The Klipper Markdown doc still says the `accel_per_hz` default is 75; current master code uses 60 (75 is the Kalico main default).

## Simulation Notes (`printsim` / `kalico`)

- **Kalico main vs. Klipper master:** identical PSD, $V$, smoothing, score and $a_{\max}$ code. Kalico main defaults to `accel_per_hz = 75` with the slow sweep disabled (`sweeping_period = 0`), averages multiple data sets (`add_data`) instead of taking the worst case, and lacks the `+0.0005` tolerance, the `zv` demotion and `max_vibrations`. Kalico main also keeps the older closed-form EI / multi-hump shaper definitions, so fitted EI-family numbers differ slightly from Klipper master.
- **Kalico bleeding-edge-v2:** normalization becomes $\tilde P = P \tanh(0.1 f)/(f + 0.1)$; the vibration score uses a frequency-proportional threshold and $f^2$ weighting; score $= s\,(2 v_r^{1.5} + 0.2 v_r + 0.001 + 0.002 s)$; acceptance window $v_r < 1.2\,v_{r,\text{best}}$ or $< v_{r,\text{best}} + 0.0075$; smooth shapers are fitted first.
- **Reproducing a recommendation:** feed the simulated toolhead acceleration PSD through steps 3–7; to mimic the sweep, scale a simulated base-acceleration FRF by $f^2$ in power before normalization.
- **Useful scalings (legacy definitions, $\zeta = 0.1$, $v_{\text{scv}} = 5$):** where the 180° term governs, $a_{\max} = 0.24/\sigma_t^2 \approx 3.90 f^2$ (ZV, $f \ge 40$ Hz), $2.95 f^2$ (MZV, $f \ge 28$ Hz), $1.86 f^2$ (EI, $f \ge 33$ Hz), $1.11 f^2$ (2HUMP_EI, $f \ge 51$ Hz), $0.73 f^2$ (3HUMP_EI, $f \ge 63$ Hz), with $f$ in Hz and $a$ in mm/s². Below those frequencies the 90° term (which contains $v_{\text{scv}}$) is the smaller limit.

## Worked Example

MZV at $f = 50$ Hz, $\zeta = 0.1$, $v_{\text{scv}} = 5$ mm/s (recomputed in Python from the source formulas):
- Impulses: $A/D = [0.3651, 0.4075, 0.2274]$ at $t = [0, 7.538, 15.076]$ ms; centroid $t_s = 6.499$ ms; $\sigma_t^2 = 3.2587\times10^{-5}$ s².
- Smoothing at 5000 mm/s²: $o_{180} = 2500 \times 3.2587\times10^{-5} = 0.0815$ mm (larger than $o_{90}$), so $s = 0.0815$ mm.
- $a_{\max} = \min(0.24/3.2587\times10^{-5},\ 8505) = 7365 \rightarrow$ reported as 7400 mm/s².
- Score with $v_r = 2\,\%$: $0.0815 \times (0.02^{1.5} + 0.004 + 0.01) = 1.37\times10^{-3}$; with $v_r = 0$: $8.1\times10^{-4}$.
- Cross-check against the Klipper doc example (`mzv` 34.6 Hz → smoothing 0.170, max_accel ≤ 3500): the same code gives 0.1701 mm and 3527 mm/s².
- Synthetic end-to-end run (single mode 50 Hz, $\zeta = 0.1$, PSD $\propto f^2 |T|^2$ with $T$ the base-motion transmissibility, 1.5625 Hz bins, Kalico main rules): fitted `zv` 50.2 Hz ($v_r$ 2.5 %, $s$ 0.067), `mzv` 50.0 Hz (0.0 %, 0.081), `ei` 60.2 Hz (0.0 %, 0.089) → recommended `mzv` @ 50.0 Hz, max_accel ≤ 7400.
- Sweep kinematics at `accel_per_hz = 60`: peak velocity 15 mm/s; half-cycle travel 0.75 mm at 5 Hz and 0.075 mm at 50 Hz; commanded acceleration 8100 mm/s² at 135 Hz; 5→135 Hz at 1 Hz/s takes 130 s.

### Shake&Tune filter design damping

The normal calibration path reads the width of the normalized summed spectrum and passes the estimate as damping_ratio to Klipper. If the width cannot be read, it uses 0.1. Its test_damping_ratios argument stays unset, which leaves Klipper’s robustness range in effect. Older incompatible firmware follows a fallback path. The sweep end controls excitation bandwidth and is distinct from the shaper frequency search ceiling.
