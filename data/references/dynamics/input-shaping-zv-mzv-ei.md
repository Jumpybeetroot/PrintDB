---
id: references/dynamics/input-shaping-zv-mzv-ei
schema_version: 1
record_type: reference
domain: dynamics
title: Input Shaping (ZV, ZVD, MZV, EI, 2HUMP_EI) Equations & Smoothing
summary: Impulse amplitudes, timing, residual vibration transfer functions, and Klipper/Kalico smoothing and acceleration limits for zero-vibration input shapers.
tags:
  - input-shaping
  - zv
  - mzv
  - ei
  - vibration
  - resonance
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "f_n"
    unit: Hz
    description: Target undamped natural resonance frequency
  - symbol: "\\zeta"
    unit: dimensionless
    description: Modal damping ratio (Klipper/Kalico default 0.10)
  - symbol: "T_d"
    unit: s
    description: Damped oscillation period, T_d = 1 / (f_n * sqrt(1 - zeta^2))
  - symbol: "K"
    unit: dimensionless
    description: Half-period exponential decay factor, K = exp(-zeta * pi / sqrt(1 - zeta^2))
  - symbol: "A_i, t_i"
    unit: dimensionless / s
    description: Shaper impulse amplitude (normalized so sum(A_i) = 1) and impulse delay time
  - symbol: "V(\\omega, \\zeta)"
    unit: dimensionless
    description: Residual vibration ratio at arbitrary frequency omega (0 = complete cancellation)
constants:
  default_damping_ratio: 0.1
  ei_tolerable_vibration: 0.05
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/kinematics/corexy-motion
  - references/dynamics/input-shapers-multi-hump-smooth-extruder-sync
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
sources:
  - type: paper
    title: Preshaping Command Inputs to Reduce System Vibration (N. C. Singer & W. P. Seering, ASME JDSMC, 1990)
    url: https://doi.org/10.1115/1.2894142
    accessed: "2026-11-26"
  - type: paper
    title: Extra-Insensitive Input Shapers for Controlling Flexible Spacecraft (W. Singhose, S. Derezinski, N. Singer, J. Guidance Control Dynamics 19(2), 385-391, 1996)
    url: https://doi.org/10.2514/3.21630
    accessed: "2026-11-26"
    notes: Citation corrected 2026-11-26 from DOI registry metadata; the DOI previously listed here (10.2514/3.21210) resolves to an unrelated 1994 aircraft-trajectory paper.
  - type: github
    title: Kalico klippy/extras/shaper_defs.py (main) — closed-form ZV, ZVD, MZV, EI definitions used in this file
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/shaper_defs.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper klippy/extras/shaper_defs.py (master) — generalized MZV(n, t) and damping-ratio polynomial EI fits
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/shaper_defs.py
    accessed: "2026-11-26"
  - type: github
    title: 'Klipper commit 5da026a337 (PR #7048) "input_shaper: Updated definitions of *EI input shapers"'
    url: https://github.com/Klipper3d/klipper/commit/5da026a337a681c29c66e47ca6d30dc52e9acf58
    accessed: "2026-11-30"
    notes: Merged 2025-09-22; the last tag with the closed-form EI family is v0.13.0 (2025-04-12), the first with the polynomial fits v0.14.0 (2026-11-20). Firmware history and the related Kalico commits are cited in references/dynamics/input-shapers-multi-hump-smooth-extruder-sync.
updated: "2026-11-30"
---

## Overview

Input shaping convolves a commanded motion trajectory with a short sequence of discrete impulses $\{(A_i, t_i)\}$ ($\sum A_i = 1$) so that vibrations excited by early impulses are destructively cancelled by later impulses. Longer shapers tolerate wider frequency errors (e.g., gantry position-dependent stiffness or dual-mode resonances) at the cost of increased corner smoothing.

## Governing Equations

### 1. Damped Period & Decay Constant
$$
T_d = \frac{1}{f_n \sqrt{1 - \zeta^2}}, \qquad K = \exp\!\left(\frac{-\zeta \pi}{\sqrt{1 - \zeta^2}}\right)
$$

### 2. Zero Vibration (ZV) — 2 Impulses (Duration $0.5\,T_d$)
$$
A_1 = \frac{1}{1 + K}, \quad A_2 = \frac{K}{1 + K}, \qquad t_1 = 0, \quad t_2 = \frac{T_d}{2}
$$

### 3. Zero Vibration Derivative (ZVD) — 3 Impulses (Duration $1.0\,T_d$)
Adds zero-slope sensitivity ($\partial V / \partial \omega = 0$) at $f_n$:
$$
A_1 = \frac{1}{(1+K)^2}, \quad A_2 = \frac{2K}{(1+K)^2}, \quad A_3 = \frac{K^2}{(1+K)^2}, \qquad t = \left[0,\; \frac{T_d}{2},\; T_d\right]
$$

### 4. Modified Zero Vibration (MZV) — 3 Impulses (Duration $0.75\,T_d$, Klipper/Kalico Favorite)
Used widely in Klipper/Kalico as the best smoothing-vs-robustness compromise:
$$
\tilde{K} = \exp\!\left(\frac{-0.75\,\zeta\pi}{\sqrt{1-\zeta^2}}\right), \qquad t = \left[0,\; 0.375\,T_d,\; 0.75\,T_d\right]
$$
with impulse weights proportional to $[1 - \frac{1}{\sqrt{2}},\; (\sqrt{2} - 1)\tilde{K},\; (1 - \frac{1}{\sqrt{2}})\tilde{K}^2]$ normalized to sum to 1. This is the exact form in Kalico `main` `shaper_defs.py`; Klipper master now builds MZV from a generalized $n$-impulse definition (default $n = 3$, duration $0.75\,T_d$).

### 5. Extra-Insensitive (EI) — 3 Impulses (Duration $1.0\,T_d$, $V_{\text{tol}} = 5\%$)
Allows up to $V_{\text{tol}} = 0.05$ residual vibration at $f_n$ in exchange for a much wider insensitive band ($\pm 20\%$ frequency error). For $\zeta = 0$:
$$
A_1 = \frac{1 + V_{\text{tol}}}{4}, \quad A_2 = \frac{1 - V_{\text{tol}}}{2}, \quad A_3 = \frac{1 + V_{\text{tol}}}{4}, \qquad t = \left[0,\; \frac{T_d}{2},\; T_d\right]
$$
For $\zeta > 0$ Kalico `main` scales these by $[1, K, K^2]$ and renormalizes, as did Klipper through v0.13.0. Klipper commit 5da026a337 (merged 2025-09-22; first tag v0.14.0) replaced EI, 2HUMP_EI and 3HUMP_EI with polynomial fits in $\zeta$ and $V_{\text{tol}}$, and Kalico `bleeding-edge-v2` took the same patch on 2026-11-02. Those fits, the `2HUMP_EI` / `3HUMP_EI` impulse tables, the 3HUMP_EI missing-comma bug (Klipper master 2025-09-22 to 2026-03-31) and a fit/MZV frequency-ratio test for telling the definitions apart are in `references/dynamics/input-shapers-multi-hump-smooth-extruder-sync` (§2a).

### 6. Residual Vibration Ratio at Arbitrary Frequency $\omega$
$$
V(\omega, \zeta) = e^{-\zeta \omega t_N}\sqrt{\left(\sum_{i=1}^{N} A_i e^{\zeta\omega t_i}\cos(\omega_d t_i)\right)^2 + \left(\sum_{i=1}^{N} A_i e^{\zeta\omega t_i}\sin(\omega_d t_i)\right)^2}
$$
where $\omega_d = \omega\sqrt{1 - \zeta^2}$ and $t_N$ is the final impulse time.

## Assumptions & Valid Domain

- Linear time-invariant (LTI) second-order modal superposition. Strong nonlinearities (loose bearings, belt tooth skipping, stepper stall) are not cancelled by input shaping.
- Because the shaper acts as a low-pass convolution filter of duration $t_N$, higher commanded acceleration $a$ rounds $90^\circ$ corners proportionally to $a \cdot t_N^2 \propto a / f_n^2$.

## Simulation Notes (`printsim` / `kalico`)

- **Smoothing metric:** Klipper/Kalico scores shaper smoothing from the impulse centroid variance; keeping smoothing below a fixed geometric threshold yields $a_{\text{max}} \propto f_n^2$.
- **Shaper selection hierarchy:** `ZV` (lowest smoothing, narrowest notch) → `MZV` (default sweet spot) → `EI` (broad/asymmetric peaks) → `2HUMP_EI` / `3HUMP_EI` (multi-modal or heavily shifting gantries).

## Worked Example

For $f_n = 60\ \text{Hz}$ and $\zeta = 0.10$:
- $T_d = 1 / (60\sqrt{1 - 0.01}) = 16.75\ \text{ms}$, $K = \exp(-0.1\pi / 0.995) = 0.729$.
- **ZV:** $A_1 = 0.578, A_2 = 0.422$ at $t = [0, 8.38\ \text{ms}]$.
- **ZVD:** $A = [0.335, 0.488, 0.178]$ at $t = [0, 8.38, 16.75\ \text{ms}]$.
