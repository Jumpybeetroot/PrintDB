---
id: references/dynamics/input-shapers-multi-hump-smooth-extruder-sync
schema_version: 1
record_type: reference
domain: dynamics
title: Multi-Hump EI, Generalized MZV & Smooth Input Shapers, Corner Smoothing, and Extruder Synchronization
summary: 2HUMP_EI/3HUMP_EI closed forms and damped curve fits, which Klipper/Kalico builds run which EI definitions (with the 3HUMP_EI missing-comma bug and a fit/MZV frequency-ratio fingerprint), Klipper's generalized MZV(n,t), the shaper-variance to corner-deviation relation, Kalico bleeding-edge polynomial smooth shapers, and how pressure-advance extruder motion is smoothed or synchronized with input shaping.
tags:
  - input-shaping
  - 2hump-ei
  - 3hump-ei
  - firmware-history
  - shaper-calibrate
  - mzv
  - smooth-shaper
  - smoothing
  - pressure-advance
  - klipper
  - kalico
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "V_{\\text{tol}}"
    unit: dimensionless
    description: Vibration tolerance of EI-type shapers (Klipper 1/20 = 0.05)
  - symbol: "K"
    unit: dimensionless
    description: Half-period decay factor exp(-zeta*pi/sqrt(1-zeta^2))
  - symbol: "T_d"
    unit: s
    description: Damped period 1/(f*sqrt(1-zeta^2)) of the shaper frequency f
  - symbol: "A_i, t_i"
    unit: dimensionless / s
    description: Impulse amplitudes and times (D = sum A_i)
  - symbol: "\\sigma_t^2"
    unit: s^2
    description: Amplitude-weighted variance of the impulse times (or of the smoother kernel)
  - symbol: "w(t), T_{sm}"
    unit: "1/s, s"
    description: Smooth-shaper polynomial kernel on [-T_sm/2, T_sm/2] and its duration
  - symbol: "a, v_{\\text{scv}}"
    unit: "mm/s^2, mm/s"
    description: Print acceleration and square corner velocity
constants:
  ei_vibration_tolerance: 0.05
  smooth_zv_duration_coeff: 0.8025
  smooth_mzv_duration_coeff: 0.95625
  smooth_ei_duration_coeff: 1.06625
  smooth_2hump_ei_duration_coeff: 1.14875
  smooth_si_duration_coeff: 1.245
  smooth_zvd_ei_duration_coeff: 1.475
  smooth_zv_min_freq_hz: 18.0
  smooth_mzv_min_freq_hz: 20.0
  smooth_ei_min_freq_hz: 21.0
  smooth_2hump_ei_min_freq_hz: 21.5
  smooth_si_min_freq_hz: 21.5
  smooth_zvd_ei_min_freq_hz: 26.0
  hump2_ei_min_freq_hz: 39.0
  hump3_ei_min_freq_hz: 48.0
related_ids:
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/pressure-advance-extruder-flow
  - references/dynamics/empirical-printer-shaper-benchmarks
  - references/kinematics/motion-planning-junction-deviation
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
  - references/kinematics/s-curve-jerk-limited-profiles
sources:
  - type: github
    title: Kalico klippy/extras/shaper_defs.py (main) - closed-form EI, 2HUMP_EI, 3HUMP_EI
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/shaper_defs.py
    accessed: "2026-11-30"
    notes: Re-checked 2026-11-30; Kalico main (the repository's default branch) still has the closed forms and no _get_shaper_from_expansion_coeffs.
  - type: github
    title: Klipper klippy/extras/shaper_defs.py (master) - generalized MZV(n,t), damped EI and multi-hump curve fits
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/shaper_defs.py
    accessed: "2026-11-26"
  - type: github
    title: 'Klipper commit 5da026a337 (PR #7048) "input_shaper: Updated definitions of *EI input shapers"'
    url: https://github.com/Klipper3d/klipper/commit/5da026a337a681c29c66e47ca6d30dc52e9acf58
    accessed: "2026-11-30"
    notes: Authored 2024-02-14 by Dmitry Butyugin, merged to master 2025-09-22 (docs/Config_Changes.md entry dated 20250916). Replaces the closed-form EI, 2HUMP_EI and 3HUMP_EI with damping-polynomial fits evaluated by _get_shaper_from_expansion_coeffs; its 3HUMP_EI first amplitude row is missing a comma.
  - type: github
    title: 'Klipper commit 0d1445a723 (PR #7235) "shaper_defs: Fix missing comma in 3-HUMP EI shaper matrix"'
    url: https://github.com/Klipper3d/klipper/commit/0d1445a7236717c6ab77b020e9950817461227d2
    accessed: "2026-11-30"
    notes: Merged 2026-03-31. Changes the first 3HUMP_EI amplitude row from [0.11275, 0.76632, 3.29160 -1.44380] to [0.11275, 0.76632, 3.29160, -1.44380].
  - type: github
    title: Klipper klippy/extras/shaper_defs.py at tag v0.13.0 (2025-04-12) - closed-form EI family
    url: https://github.com/Klipper3d/klipper/blob/v0.13.0/klippy/extras/shaper_defs.py
    accessed: "2026-11-30"
    notes: Last tag before 5da026a337 (the GitHub compare v0.13.0...5da026a337 is "ahead"); tags are v0.13.0 then v0.14.0, so every tagged release up to v0.13.0 has the closed forms.
  - type: github
    title: Klipper klippy/extras/shaper_defs.py at tag v0.14.0 (2026-11-20) - polynomial EI family with the comma fix
    url: https://github.com/Klipper3d/klipper/blob/v0.14.0/klippy/extras/shaper_defs.py
    accessed: "2026-11-30"
    notes: First tag with the polynomial fits; it also contains 0d1445a723, so no tagged release has the missing comma.
  - type: github
    title: 'Kalico commit 1bf4608f "input_shaper: Updated definitions of *EI input shapers" (bleeding-edge-v2)'
    url: https://github.com/KalicoCrew/kalico/commit/1bf4608f2ababe8a886dfa524efb9e60f45e8aaf
    accessed: "2026-11-30"
    notes: Same patch (author date 2024-05-19), committed to bleeding-edge-v2 on 2026-11-02 together with the smoother series. bleeding-edge-v2 at fb200af0 (2026-10-05) still had the closed forms. Kalico's row is written [0.11275, 0.76632, 3.29160 - 1.44380], the same missing comma.
  - type: github
    title: Kalico commit e1c17dd6 - earlier copy of the *EI definitions patch on the smoother-series branches
    url: https://github.com/KalicoCrew/kalico/commit/e1c17dd6a20d989b12f0303b8f30c35a61f40239
    accessed: "2026-11-30"
    notes: Committed 2025-09-26 with the missing comma; still reachable from the upstream feature branches feat/cold_extrude_bev2 and feat/homing_samples_bev2 (GitHub compare "ahead").
  - type: github
    title: 'Kalico commit 9c85e6ec (PR #1082) "shaper_defs: fix missing comma in 3hump_ei expansion coefficients"'
    url: https://github.com/KalicoCrew/kalico/commit/9c85e6ec001e7b582c3cd4d5bfa7efbc0a43da21
    accessed: "2026-11-30"
    notes: Authored 2026-07-13, merged to bleeding-edge-v2 2026-11-18.
  - type: github
    title: 'Kalico commit fb4e09bc "docs: note 3hump_ei behavior change"'
    url: https://github.com/KalicoCrew/kalico/commit/fb4e09bc750b5a638ea873cb5211f95bd92efdac
    accessed: "2026-11-30"
    notes: docs/Config_Changes.md entry 20261109 says the fix alters 3hump_ei motion at non-zero damping ratios; bleeding-edge-v2 tip on 2026-11-30.
  - type: github
    title: Kalico fork Jumpybeetroot/kalico main at b24155fd - still has the missing comma
    url: https://github.com/Jumpybeetroot/kalico/commit/b24155fdf6077dd2a0de3fe3f91daeb4d2404a78
    accessed: "2026-11-30"
    notes: Fork based on a copy of the smoother series committed 2026-01-04 (the *EI patch as 36255dec, on top of upstream e1ca2fb4 of 2026-01-02).
  - type: github
    title: 'PrintSim PR #48 - EI, 2HUMP_EI and 3HUMP_EI fitted as each firmware build defined them (kinematics.shaper_ei_defs)'
    url: https://github.com/Jumpybeetroot/PrintSim/pull/48
    accessed: "2026-11-30"
    notes: Source of the fit/MZV frequency ratios. Computed 2026-11-30 by running Klipper's own shaper_calibrate.fit_shaper on synthesized clean single-peak PSDs with four Klipper builds - shaper_calibrate 16b4b6b302 + shaper_defs 16b4b6b302 (closed forms), 16b4b6b302 + 5da026a337 and baf188bd62 + baf188bd62 (missing comma), baf188bd62 + 0d1445a723 (fixed). The same harness checked PrintSim's port against Kalico b24155fd and fb4e09bc (3HUMP_EI fits within 0.22 Hz).
  - type: github
    title: Klipper docs/Resonance_Compensation.md (master) - "Input shapers" technical section
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Resonance_Compensation.md
    accessed: "2026-11-26"
    notes: MZV description (n = 3, t = 0.75 default; SNA-ZV / MIS-ZV as special cases), shaper duration and vibration-reduction-range table, ei(v_tol=...) option.
  - type: github
    title: Kalico klippy/extras/shaper_defs.py (bleeding-edge-v2) - smooth shaper polynomials and design notes
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/klippy/extras/shaper_defs.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico klippy/extras/shaper_calibrate.py (bleeding-edge-v2) - smoother residual and smoothing estimates
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/klippy/extras/shaper_calibrate.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico klippy/chelper/kin_extruder.c and klippy/extras/extruder_smoother.py (bleeding-edge-v2)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/klippy/chelper/kin_extruder.c
    accessed: "2026-11-26"
    notes: Extruder position built from shaped per-axis toolhead motion plus pa_func(smoothed velocity); extruder_smoother.py (same branch) fits polynomial extruder smoothers per shaper type.
  - type: github
    title: Klipper klippy/chelper/kin_extruder.c (master) - pressure advance with triangular smoothing
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/chelper/kin_extruder.c
    accessed: "2026-11-26"
  - type: github
    title: Kalico docs/Bleeding_Edge.md (bleeding-edge-v2) - smooth input shapers and extruder PA synchronization
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/docs/Bleeding_Edge.md
    accessed: "2026-11-26"
  - type: paper
    title: W. Singhose publication list (bibliographic entry for Singhose, Porter, Tuttle & Singer, "Vibration Reduction Using Multi-Hump Input Shapers", ASME JDSMC 119, 1997, pp. 320-326)
    url: https://stuff.mit.edu/people/wesing/pubs.html
    accessed: "2026-11-26"
    notes: Bibliographic pointer only. The paper itself could not be opened; the multi-hump amplitudes below are taken from the firmware source and their design conditions were verified numerically.
updated: "2026-11-30"
---

## Overview

`references/dynamics/input-shaping-zv-mzv-ei` covers ZV, ZVD, MZV and the three-impulse EI shaper. This file adds what it lacks: the two- and three-hump EI shapers, the newer damped curve-fit and generalized-MZV definitions in Klipper master, which firmware builds use which EI definitions (§2a), the geometric meaning of Klipper's smoothing number, the polynomial "smooth shapers" of Kalico's `bleeding-edge-v2` branch (not present in Kalico `main` or Klipper master), and the interaction with pressure advance.

## Governing Equations

### 1. Multi-Hump EI, Closed Form (Klipper through v0.13.0 / before 5da026a337; Kalico main)
With $V = V_{\text{tol}}$, impulses every $T_d/2$ and damping applied as powers of $K$:
$$
\textbf{2HUMP\_EI:}\quad X = \sqrt[3]{V^2\big(\sqrt{1 - V^2} + 1\big)},\quad a_1 = \frac{3X^2 + 2X + 3V^2}{16X},\quad A = \big[a_1,\ (\tfrac12 - a_1)K,\ (\tfrac12 - a_1)K^2,\ a_1K^3\big],\quad t = \big[0, \tfrac12, 1, \tfrac32\big]T_d
$$
$$
\textbf{3HUMP\_EI:}\quad a_1 = \frac{1 + 3V + 2\sqrt{2V(V+1)}}{16},\quad a_2 = \frac{1 - V}{4},\quad A = \big[a_1,\ a_2K,\ (\tfrac{1+V}{2} - 2a_1)K^2,\ a_2K^3,\ a_1K^4\big],\quad t = \big[0, \tfrac12, 1, \tfrac32, 2\big]T_d
$$
*Design check (undamped 2-hump, $c = \cos(\pi r/2)$, $r = f/f_s$):* the symmetric shaper has $V(r) = |c\,(8a_1c^2 - 8a_1 + 1)|$, zero at $r = 1$ and at two side zeros; requiring the two interior maxima to equal $V_{\text{tol}}$ gives the cubic solved by $X$. Numerically ($V_{\text{tol}} = 0.05$, $\zeta = 0$): $a_1 = 0.1598$, humps of exactly 0.0500 at $r = 0.827, 1.173$, zeros at $0.691, 1, 1.309$; 3-hump $A = [0.1124, 0.2375, 0.3002, 0.2375, 0.1124]$, humps of 0.0500 at $r = 0.677, 1, 1.323$.

### 2. Damped Curve Fits (Klipper 5da026a337 onward, v0.14.0, master; Kalico bleeding-edge-v2 from 2026-11-02)
Scaling amplitudes by powers of $K$ preserves exact zeros (ZV, ZVD, MZV) but not the tolerance humps of EI-type shapers. Current Klipper replaces the EI family with polynomial fits in $\zeta$ (times in units of $1/f$, not $T_d$). The tables below are the corrected ones; §2a gives the 3HUMP_EI row that builds before the comma fix actually evaluate:
$$
t_i = \big(t_{i0} + t_{i1}\zeta + t_{i2}\zeta^2 + t_{i3}\zeta^3\big)/f, \qquad A_i = a_{i0} + a_{i1}\zeta + a_{i2}\zeta^2 + a_{i3}\zeta^3
$$

| 2HUMP_EI | $t_{i0..3}$ | $a_{i0..3}$ |
| :--- | :--- | :--- |
| $i=1$ | 0, 0, 0, 0 | 0.16054, 0.76699, 2.26560, −1.22750 |
| $i=2$ | 0.49890, 0.16270, −0.54262, 6.16180 | 0.33911, 0.45081, −2.58080, 1.73650 |
| $i=3$ | 0.99748, 0.18382, −1.58270, 8.17120 | 0.34089, −0.61533, −0.68765, 0.42261 |
| $i=4$ | 1.49920, −0.09297, −0.28338, 1.85710 | 0.15997, −0.60246, 1.00280, −0.93145 |

| 3HUMP_EI | $t_{i0..3}$ | $a_{i0..3}$ |
| :--- | :--- | :--- |
| $i=1$ | 0, 0, 0, 0 | 0.11275, 0.76632, 3.29160, −1.44380 |
| $i=2$ | 0.49974, 0.23834, 0.44559, 12.4720 | 0.23698, 0.61164, −2.57850, 4.85220 |
| $i=3$ | 0.99849, 0.29808, −2.36460, 23.3990 | 0.30008, −0.19062, −2.14560, 0.13744 |
| $i=4$ | 1.49870, 0.10306, −2.01390, 17.0320 | 0.23775, −0.73297, 0.46885, −2.08650 |
| $i=5$ | 1.99960, −0.28231, 0.61536, 5.40450 | 0.11244, −0.45439, 0.96382, −1.46000 |

Three-impulse EI with adjustable tolerance $v$ (`ei(v_tol=...)`), $t = [0,\ t_2T_d,\ T_d]$, $a_2 = 1 - a_1 - a_3$:
$$
a_1 = 0.24968 + 0.24961v + (0.80008 + 1.23328v)\zeta + (0.49599 + 3.17316v)\zeta^2
$$
$$
a_3 = 0.25149 + 0.21474v + (-0.83249 + 1.41498v)\zeta + (0.85181 - 4.90094v)\zeta^2
$$
$$
t_2 = 0.4999 + (0.46159 + 8.57843v)v\,\zeta + (4.26169 - 108.644v)v\,\zeta^2 + (1.75601 + 336.989v)v\,\zeta^3
$$

### 2a. Which Builds Use Which EI Definitions
Firmware in use runs one of three definitions of EI, 2HUMP_EI and 3HUMP_EI. Dates are GitHub commit dates, checked 2026-11-30:

| Definitions | Klipper | Kalico |
| :--- | :--- | :--- |
| Closed form (§1; EI scaled by $[1, K, K^2]$) | Before 5da026a337, including every tagged release through v0.13.0 (2025-04-12) | `main` (the default branch, still on 2026-11-30); `bleeding-edge-v2` before 2026-11-02 |
| Polynomial, 3HUMP_EI missing comma | 5da026a337 (merged 2025-09-22) up to 0d1445a723; never in a tagged release | `bleeding-edge-v2` 1bf4608f (2026-11-02) up to 9c85e6ec (2026-11-18). Earlier copies of the patch sit on the smoother-series branches: e1c17dd6 (2025-09-26; upstream `feat/cold_extrude_bev2`, `feat/homing_samples_bev2`) and a 2026-01-04 copy (36255dec) carried by the fork Jumpybeetroot/kalico `main` (b24155fd) |
| Polynomial, fixed | 0d1445a723 (2026-03-31) onward; v0.14.0 (2026-11-20) | `bleeding-edge-v2` 9c85e6ec onward (tip fb4e09bc on 2026-11-30) |

**The missing comma.** 5da026a337 writes the first 3HUMP_EI amplitude row as `[0.11275, 0.76632, 3.29160 -1.44380]`. Python reads `3.29160 -1.44380` as one subtraction, so the row has three entries, $[0.11275,\ 0.76632,\ 1.84780]$. `_get_shaper_from_expansion_coeffs` takes the polynomial order from `len(a[0])`, so every 3HUMP_EI pulse, times and amplitudes alike, is evaluated as a quadratic in $\zeta$ and loses its cubic coefficient, not only row 1. EI and 2HUMP_EI are unaffected. The error is zero at $\zeta = 0$ and grows with damping. Computed from the tables at 50 Hz, $\zeta = 0.1$, missing comma vs fixed:
- raw amplitude sum 0.9856 vs 1.0000 (0.9964 at $\zeta = 0.05$, 0.9423 at $\zeta = 0.2$). Klipper divides by the sum in both `shaper_calibrate.py` and `kin_shaper.c`, so the pulse train is reshaped, not scaled;
- $A_1$ 0.2079 vs 0.2209; duration 39.55 vs 39.66 ms;
- residual-vibration humps (system $\zeta = 0.1$) 0.042 / 0.049 / 0.057 at $f/f_s$ = 0.645 / 0.987 / 1.393, vs 0.046 / 0.049 / 0.055 at 0.641 / 0.989 / 1.385;
- smoothing at 5000 mm/s² 0.355 vs 0.362 mm; suggested max_accel 1565 vs 1533 mm/s².

**Fingerprint: fitted frequency / MZV frequency.** The definitions change where `fit_shaper` places each EI-type shaper relative to MZV, whose definition did not change. On a clean single resonance peak, Klipper's own `fit_shaper` gives (computed 2026-11-30, PrintSim PR #48 harness):

| Shaper / MZV | Closed form | Polynomial, missing comma | Polynomial, fixed |
| :--- | :---: | :---: | :---: |
| EI | 1.19–1.20 | 1.20–1.23 | 1.20–1.23 |
| 2HUMP_EI | 1.48–1.51 | 1.54–1.58 | 1.54–1.58 |
| 3HUMP_EI | 1.78–1.82 | 1.93–1.96 | 1.97–1.99 |

2HUMP_EI and 3HUMP_EI separate closed forms from polynomials, and 3HUMP_EI also separates the missing comma from the fix; EI alone overlaps at 1.20.

### 3. Generalized MZV (Klipper master)
`mzv(n, t)`: $n \ge 3$ equally spaced impulses over total duration $t\,T_d$ ($t < (n-1)/2$; default $n = 3$, $t = 0.75$). Undamped amplitudes solve $\sum A_i = 1$ with residual-vibration zeros at $f\,(1 + j/\tau)$, $j = 0..n-2$, where $\tau = t(n-2)/(n-2t-1)$; damping is then applied as $A_i \leftarrow A_i\,\kappa^{\,i}$, $\kappa = \exp\!\big(-\tfrac{2t}{n-1}\,\zeta\pi/\sqrt{1-\zeta^2}\big)$. For the default this reproduces the classic MZV (zeros at $f$ and $\tfrac53 f$).

### 4. Shaper Variance and Corner Deviation (Derivation)
A shaped trajectory is $x_s(t) = \tfrac1D\sum A_i\,x(t - t_i)$. Near a reversal under constant acceleration, $x = \tfrac12 a t^2$, so
$$
x_s(t) = \tfrac{a}{2}\big[(t - t_s)^2 + \sigma_t^2\big] \quad\Longrightarrow\quad o_{180} = \tfrac12\,a\,\sigma_t^2, \qquad t_s = \tfrac1D\sum A_i t_i,\quad \sigma_t^2 = \tfrac1D\sum A_i (t_i - t_s)^2
$$
i.e. the turning point is pulled in by $\tfrac12 a\sigma_t^2$. For a 90° corner an impulse arriving $\tau = t_i - t_s$ late is still $v_{\text{scv}}\tau + \tfrac12 a\tau^2$ short of the corner, giving Klipper's $o_{90} = \tfrac{\sqrt2}{D}\sum_{t_i \ge t_s} A_i(v_{\text{scv}}\tau_i + \tfrac12 a\tau_i^2)$. The reported smoothing is $\max(o_{90}, o_{180})$ at 5000 mm/s². Since $\sigma_t^2 \propto 1/f^2$, smoothing scales as $a/f^2$.

### 5. Smooth Shapers (Kalico bleeding-edge-v2 only)
The impulse train is replaced by a polynomial kernel: $x_{sm}(T) = \int x(t)\,w(T - t)\,dt$, with $w$ supported on $[-T_{sm}/2, T_{sm}/2]$, $\int w = 1$, $w \ge 0$, $w(\pm T_{sm}/2) = 0$, and residual
$$
V(\omega,\zeta) = \Big|\int_{-T_{sm}/2}^{T_{sm}/2} w(s)\,e^{(\zeta\omega + i\omega_d)(s - T_{sm}/2)}\,ds\Big| \le 0.05 \ \text{over the design band}
$$
$T_{sm} = c_T/f$ and $w(t) = \tfrac{1}{T_{sm}}\sum_k c_k (t/T_{sm})^k$ (coefficients below, highest power first, rounded to 7 significant figures; damping ratio is not a parameter):

| Type | $c_T$ | Coefficients |
| :--- | :---: | :--- |
| `smooth_zv` | 0.8025 | −118.4265, 5.861885, 29.52796, −1.465471, 0.01966833 |
| `smooth_mzv` | 0.95625 | −1906.718, 125.8893, 698.0200, −37.75923, −62.18762, 1.571728, 1.713118 |
| `smooth_ei` | 1.06625 | −1797.049, 120.5311, 669.6653, −35.71976, −62.49388, 1.396748, 1.848277 |
| `smooth_2hump_ei` | 1.14875 | −22525.88, 2524.826, 10554.23, −1051.778, −1475.915, 121.2178, 57.95603, −4.018706, 0.8375785 |
| `smooth_si` | 1.245 | −6186.760, 1206.747, 2579.985, −476.8555, −295.5466, 52.69680, 4.234582, −2.226158, 1.267781 |
| `smooth_zvd_ei` | 1.475 | −18835.08, 1914.349, 8786.609, −807.3062, −1209.430, 96.48879, 43.15958, −3.577269, 1.083221 |

### 6. Extruder Motion Under Input Shaping
- **Klipper master / Kalico main:** $e_{pa}(t) = e(t) + k_{PA}\dot e(t)$ is averaged with a triangular weight of width `pressure_advance_smooth_time`: $e_{sm}(t) = \frac{1}{(t_s/2)^2}\int_{t - t_s/2}^{t + t_s/2} e_{pa}(x)\,\big(\tfrac{t_s}{2} - |t - x|\big)\,dx$. The extruder is not shaped, so its motion is not time-aligned with the shaped XY motion.
- **Kalico bleeding-edge-v2:** the extruder position is the sum over X, Y, Z of the nominal E motion projected on each axis and passed through that axis's shaper (exact impulses) or a fitted polynomial "extruder smoother" of the same duration; the pressure-advance term is $\text{pa\_func}$ of the correspondingly smoothed velocity (linear, or the `tanh` / reciprocal non-linear models). Lowest-order smoothers are $w \propto 1 - 4\tau^2$ and $\tfrac{15}{8}(1 - 4\tau^2)^2$ with $\tau = t/T_{sm}$. Synchronization is exact only when X and Y use the same shaper; otherwise it is a linearization.

## Assumptions & Valid Domain

- Residual-vibration formulas assume a linear second-order mode; Klipper's shaper frequency for EI-type shapers is the *center* of the suppression band, whereas a smoother's frequency is the lowest pole frequency it cancels.
- The closed-form multi-hump shapers meet $V_{\text{tol}}$ exactly only at $\zeta = 0$; with $\zeta = 0.1$ their center hump drops to 0.036 (EI) and 0.025 (3HUMP_EI), while the curve fits hold it near 0.05 (0.0506 and 0.0492, computed).
- Smooth-shaper properties quoted below are numerical integrations of the source polynomials, not vendor-stated values. The smooth shapers are an experimental branch feature.
- The Singhose et al. multi-hump paper was not opened; attribution of the closed forms and fit tables to it is by title only.
- Commit dates say when a branch changed, not what a given printer ran: a calibration dated after 2025-09-22 can still come from an older build. Use the §2a fingerprint when the firmware version is unknown. The fingerprint ratios hold for a clean single peak; on multi-peak or broad PSDs the fits move for other reasons.
- Kalico's `bleeding-edge-v2` is rebased, so its commit dates are when a commit last landed there; the same patch has other hashes and dates on older branches (§2a).

## Simulation Notes (`printsim` / `kalico`)

- **Which definition to simulate:** pick by firmware (§2a), or by the fit/MZV fingerprint when the build is unknown. PrintSim PR #48 exposes the choice as `kinematics.shaper_ei_defs` (`closed_form` | `polynomial_missing_comma` | `polynomial`; `auto` follows the pick rule). A `2hump_ei` at 50 Hz, $\zeta = 0.1$ has $\sigma_t^2 f^2 = 0.2159$ (closed form) vs 0.2265 (curve fit), i.e. about 5 % more smoothing and a lower suggested `max_accel` in Klipper master.
- **Smoothing constants** $\sigma_t^2 f^2$ at $\zeta = 0.1$ (so $o_{180} = a\,\sigma_t^2/2$): ZV 0.0616, MZV 0.0815, ZVD 0.1232, EI 0.1289, 2HUMP_EI 0.2159, 3HUMP_EI 0.3278 (closed forms); smoothers: `smooth_zv` 0.0670, `smooth_mzv` 0.0844, `smooth_ei` 0.0954, `smooth_2hump_ei` 0.0999, `smooth_si` 0.1005, `smooth_zvd_ei` 0.1472.
- **Smoother suppression bands** ($V \le 0.05$ at $\zeta = 0.1$, as multiples of the smoother frequency, computed): `smooth_zv` 0.96–1.05, `smooth_mzv` 0.93–1.09, `smooth_ei` 0.91–1.53, `smooth_2hump_ei` 0.91–2.34, `smooth_zvd_ei` 0.79–1.85, `smooth_si` 0.91 to beyond 6. Being continuous kernels they also attenuate high frequencies better than impulse shapers (max $V$ for $1 \le f/f_s \le 6$: 0.41 for `smooth_zv` vs 0.73 for ZV).
- **Pressure advance:** with unsynchronized PA, the PA smoothing window (default 0.04 s per the Kalico doc) is longer than most shaper durations; the bleeding-edge doc recommends retuning PA and reducing `pressure_advance_smooth_time` to about 0.02–0.01 s on direct-drive extruders when synchronization is enabled.

## Worked Example

Recomputed in Python from the source definitions ($\zeta = 0.1$, $v_{\text{scv}} = 5$ mm/s).
- **2HUMP_EI closed form at 50 Hz:** $V^2 = 0.0025$, $X = (0.0025 \times 1.99875)^{1/3} = 0.17096$, $a_1 = (0.08768 + 0.34192 + 0.0075)/2.7354 = 0.15980$. Duration $1.5\,T_d = 30.15$ ms; $\sigma_t^2 = 0.2159/2500 = 8.63\times10^{-5}$ s²; $o_{180}$ at 5000 mm/s² = 0.216 mm; suggested max_accel = 2767 mm/s² (90° term governs; $0.24/\sigma_t^2 = 2780$).
- **3HUMP_EI closed form at 50 Hz:** duration 40.2 ms, $o_{180}$ at 5000 mm/s² = 0.328 mm, max_accel 1690 mm/s²; the Klipper-master curve fit gives 1533 mm/s² (1565 mm/s² with the missing comma, §2a).
- **`smooth_zv` at 50 Hz:** $T_{sm} = 0.8025/50 = 16.05$ ms; kernel integrates to 1.000000 and vanishes at both ends; $V(50\ \text{Hz}, \zeta = 0.1) = 0.010$ (0.039 at $\zeta = 0.075$, 0.040 at 0.15); $o_{180}$ at 5000 mm/s² = 0.067 mm vs 0.062 mm for ZV, so $0.24/\sigma_t^2 = 8958$ vs 9743 mm/s².
- **Check against the Klipper docs example:** `2hump_ei` at 51.8 Hz → smoothing 0.201 mm, max_accel ≤ 3000 (doc); the closed form gives 0.2011 mm and 2983 mm/s², while the current curve fit gives 0.2110 mm and 2843 mm/s².
