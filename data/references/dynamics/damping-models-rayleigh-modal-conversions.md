---
id: references/dynamics/damping-models-rayleigh-modal-conversions
schema_version: 1
record_type: reference
domain: dynamics
title: Damping Models for Simulation (Rayleigh, Modal, Loss Factor, Q, Log Decrement, Half-Power Bandwidth)
summary: Rayleigh proportional damping coefficients from two target modal damping ratios, modal damping, conversions between damping ratio, loss factor, Q and logarithmic decrement, half-power bandwidth identification from an FRF/PSD peak, and what is (and is not) known about damping ratios of belt-driven printer axes.
tags:
  - damping
  - rayleigh-damping
  - modal-damping
  - loss-factor
  - q-factor
  - half-power-bandwidth
  - resonance
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "\\zeta_i"
    unit: dimensionless
    description: Viscous damping ratio (fraction of critical) of mode i
  - symbol: "\\omega_i"
    unit: rad/s
    description: Undamped natural angular frequency of mode i
  - symbol: "\\alpha"
    unit: 1/s
    description: Rayleigh mass-proportional coefficient
  - symbol: "\\beta"
    unit: s
    description: Rayleigh stiffness-proportional coefficient
  - symbol: "\\eta"
    unit: dimensionless
    description: Structural loss factor (ratio of loss to storage modulus, tan delta)
  - symbol: "Q"
    unit: dimensionless
    description: Quality / amplification factor
  - symbol: "\\delta"
    unit: dimensionless
    description: Logarithmic decrement (natural log of the ratio of successive free-decay peaks)
  - symbol: "\\Delta f"
    unit: Hz
    description: Width of a resonance peak between its half-power (-3 dB) points
constants:
  klipper_default_damping_ratio: 0.1
  klipper_test_damping_ratio_min: 0.075
  klipper_test_damping_ratio_max: 0.15
  loss_factor_aluminum_min: 0.0001
  loss_factor_aluminum_max: 0.02
  loss_factor_steel_min: 0.0001
  loss_factor_steel_max: 0.01
  loss_factor_rubber_min: 0.05
  loss_factor_rubber_max: 2.0
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/empirical-printer-shaper-benchmarks
  - references/dynamics/craig-bampton-cms-superelements
  - references/dynamics/modal-analysis-reduced-order-state-space
  - references/dynamics/frf-estimation-accelerometer-signal-processing
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
sources:
  - type: paper
    title: MIT OpenCourseWare 2.092/2.093 Finite Element Analysis of Solids and Fluids I (K. J. Bathe), Lecture 18 - modal damping and Rayleigh damping
    url: https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/4ac7bc87c5f192b25242c7f498b760f8_MIT2_092F09_lec18.pdf
    accessed: "2026-11-26"
    notes: Modal equations with 2*xi_i*omega_i damping; C = alpha*M + beta*K; alpha + beta*omega_i^2 = 2*xi_i*omega_i; implied damping of the other modes.
  - type: paper
    title: Oasys GSA theory reference - Rayleigh Damping
    url: https://docs.oasys-software.com/structural/gsa/references-theory/rayleigh-damping
    accessed: "2026-11-26"
    notes: Equal-damping closed form beta = 2*xi/(omega_i + omega_j), alpha = omega_i*omega_j*beta.
  - type: paper
    title: Damping in Structural Dynamics - Theory and Sources (H. Sonnerlind, COMSOL Blog, 2019)
    url: https://www.comsol.com/blogs/damping-in-structural-dynamics-theory-and-sources
    accessed: "2026-11-26"
    notes: Log decrement delta = 2*pi*zeta/sqrt(1 - zeta^2); Q = 1/(2*zeta*sqrt(1 - zeta^2)) ~ 1/(2*zeta); loss factor eta = E''/E', eta ~ 2*zeta at resonance only; rough material loss-factor ranges.
  - type: paper
    title: The Half Power Bandwidth Method for Damping Calculation (T. Irvine, 2005)
    url: http://www.vibrationdata.com/tutorials2/half_power_bandwidth.pdf
    accessed: "2026-11-26"
    notes: Q = 1/(2*xi), Q = f_n / Delta f between the -3 dB points; valid for multi-DOF systems only when modes are well separated.
  - type: paper
    title: Logarithmic decrement (Wikipedia)
    url: https://en.wikipedia.org/wiki/Logarithmic_decrement
    accessed: "2026-11-26"
    notes: delta = (1/n) ln(x(t)/x(t + nT)); zeta = delta / sqrt(4*pi^2 + delta^2); precision degrades for zeta above about 0.5.
  - type: github
    title: Klipper docs/Resonance_Compensation.md (master) - damping ratio statement
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Resonance_Compensation.md
    accessed: "2026-11-26"
    notes: Damping ratio is usually unknown; Klipper uses 0.1 by default and evaluates shapers over roughly 0.075-0.15.
  - type: github
    title: Shake&Tune shaketune/helpers/common_func.py (compute_mechanical_parameters)
    url: https://raw.githubusercontent.com/Frix-x/klippain-shaketune/main/shaketune/helpers/common_func.py
    accessed: "2026-11-26"
    notes: Community damping-ratio estimator applied to the normalized PSD; threshold max_power / sqrt(2) and exact half-power inversion formula.
updated: "2026-11-26"
---

## Overview

Damping is the least certain input of any printer vibration model. Simulation needs it in one of three forms: a per-mode ratio $\zeta_i$ (modal models), a Rayleigh pair $(\alpha, \beta)$ (direct time integration with physical matrices), or a material loss factor $\eta$ (frequency-domain / complex-stiffness models). This file gives the conversions, the two-point Rayleigh fit, and how $\zeta$ is identified from a measured resonance peak.

## Governing Equations

### 1. Modal Damping
With mass-normalized modes $\phi_i$ and $\Phi^T C \Phi$ assumed diagonal, each modal coordinate obeys
$$
\ddot x_i + 2\zeta_i\omega_i\,\dot x_i + \omega_i^2 x_i = \phi_i^T R(t)
$$
so $\zeta_i$ can be assigned mode by mode (the natural form for measured data).

### 2. Rayleigh (Proportional) Damping
$$
C = \alpha M + \beta K \quad\Longrightarrow\quad \alpha + \beta\omega_i^2 = 2\zeta_i\omega_i, \qquad \zeta(\omega) = \frac{\alpha}{2\omega} + \frac{\beta\,\omega}{2}
$$
Fitting two modes $(\omega_1, \zeta_1)$ and $(\omega_2, \zeta_2)$ (solving the $2\times2$ system):
$$
\beta = \frac{2(\zeta_2\omega_2 - \zeta_1\omega_1)}{\omega_2^2 - \omega_1^2}, \qquad \alpha = 2\zeta_1\omega_1 - \beta\,\omega_1^2
$$
For equal ratios $\zeta_1 = \zeta_2 = \zeta$: $\beta = 2\zeta/(\omega_1 + \omega_2)$, $\alpha = \omega_1\omega_2\,\beta$. The implied curve has a minimum $\zeta_{\min} = \sqrt{\alpha\beta}$ at $\omega = \sqrt{\alpha/\beta}$ (from $d\zeta/d\omega = 0$); the mass term dominates below it and the stiffness term grows linearly above it.

### 3. Conversions Between Damping Measures
$$
\delta = \frac{1}{n}\ln\frac{x(t)}{x(t + nT_d)} = \frac{2\pi\zeta}{\sqrt{1-\zeta^2}}, \qquad \zeta = \frac{\delta}{\sqrt{4\pi^2 + \delta^2}}
$$
$$
Q_{\text{peak}} = \frac{1}{2\zeta\sqrt{1-\zeta^2}} \approx \frac{1}{2\zeta}, \qquad \eta = \frac{E''}{E'} = \tan\delta_{\text{loss}} \approx 2\zeta \ \ (\text{at resonance only})
$$
Free vibration decays as $e^{-\zeta\omega_n t}$, i.e. by the factor $e^{-\delta}$ per cycle. Note that Klipper's shaper constant $K = e^{-\zeta\pi/\sqrt{1-\zeta^2}} = e^{-\delta/2}$ is the half-cycle decay factor.

### 4. Half-Power Bandwidth Identification
For a well-separated peak at $f_n$ whose *amplitude* falls to $1/\sqrt{2}$ of the peak (power to $1/2$, $-3$ dB) at $f_1 < f_n < f_2$:
$$
Q = \frac{f_n}{\Delta f}, \qquad \zeta \approx \frac{\Delta f}{2 f_n}, \qquad \Delta f = f_2 - f_1
$$
For the displacement response of a viscously damped SDOF the half-power points are exactly (derivation: set $|H|^2$ to half its peak value)
$$
\Big(\frac{f_{1,2}}{f_n}\Big)^2 = 1 - 2\zeta^2 \mp 2\zeta\sqrt{1-\zeta^2}, \qquad f_{\text{peak}} = f_n\sqrt{1 - 2\zeta^2}
$$
which inverts to the closed form used by Shake&Tune, with $b = \Delta f / f_{\text{peak}}$:
$$
\zeta = \sqrt{\tfrac12 - \sqrt{\frac{1}{4 + 4b^2 - b^4}}}
$$

## Assumptions & Valid Domain

- Rayleigh damping can match only two frequencies; every other mode gets whatever $\zeta(\omega)$ implies. Stiffness-proportional damping over-damps high modes and (in explicit integration) reduces the stable time step.
- $\eta \approx 2\zeta$ holds only at the resonance; a constant loss factor dissipates the same energy per cycle at all frequencies, a viscous damper does not.
- The half-power method needs a resolved peak: the analysis bandwidth must be several times smaller than $\Delta f = 2\zeta f_n$, and neighbouring modes must not overlap. Under-resolved peaks look wider (damping overestimated).
- **Printer-axis damping ratios:** no peer-reviewed data set of damping ratios for belt-driven FFF axes was located in this research. The only primary statements are firmware conventions: Klipper assumes $\zeta = 0.1$ and scores shapers over 0.075–0.15, and its docs call the true value "usually unknown". Community Shake&Tune-style reports (e.g. the 0.044 and 0.063 values recorded in `references/dynamics/empirical-printer-shaper-benchmarks`) are lower, but are subject to the estimator caveat below. Treat $\zeta$ as a per-machine fitted parameter.

## Simulation Notes (`printsim` / `kalico`)

- **Prefer modal damping** when the model is modal (reduced-order or Craig–Bampton); use Rayleigh only for direct integration, fitted at the first axis mode and the highest mode of interest.
- **Shake&Tune estimator caveat (verified numerically here):** `compute_mechanical_parameters` thresholds the *PSD* at `max_power / sqrt(2)` and then applies the amplitude half-power formula above. A PSD is a power quantity, so that threshold is a $-1.5$ dB point; on an ideal SDOF it returns $\approx 0.65\,\zeta$ (factor $\sqrt{\sqrt2 - 1} = 0.644$ for a Lorentzian peak). Thresholding the PSD at `max_power / 2` recovers $\zeta$. Community-reported damping ratios produced this way may therefore be low by about one third, partly offset by window/resolution broadening.
- **Input-shaper sensitivity:** a ZV-type shaper designed for $\zeta = 0.1$ and used on a $\zeta = 0.05$ axis is slightly mistuned in both amplitude ratio and timing ($T_d$ changes by only 0.4 %, $K$ from 0.729 to 0.854); EI-family shapers absorb this, which is why Klipper pessimizes over several $\zeta$ values.

## Worked Example

Recomputed in Python.
- **Conversions for $\zeta = 0.10$:** $\eta \approx 0.20$; $Q \approx 5.0$ ($Q_{\text{peak}} = 5.025$); $\delta = 0.6315$; successive-peak ratio $e^{-\delta} = 0.532$; 4.7 cycles to decay to 5 %. For $\zeta = 0.05$: $Q \approx 10$, $\delta = 0.3146$, ratio 0.730, 9.5 cycles.
- **Half-power bandwidth at 50 Hz:** $\zeta = 0.10 \Rightarrow \Delta f \approx 10$ Hz (exact points $0.8837 f_n$ and $1.0858 f_n$, peak at $0.990 f_n$); $\zeta = 0.02 \Rightarrow \Delta f = 2$ Hz, which is narrower than the $\approx 2.3$ Hz noise bandwidth of Klipper's Welch estimator and cannot be identified from it.
- **Estimator check on an ideal 50 Hz SDOF, $\zeta = 0.10$:** amplitude spectrum with $1/\sqrt2$ threshold → 0.1000; power spectrum with $1/\sqrt2$ threshold → 0.0649; power spectrum with $1/2$ threshold → 0.1000. For $\zeta = 0.05$: 0.0500, 0.0323, 0.0500.
- **Rayleigh fit, $\zeta = 0.10$ at 40 Hz and 150 Hz:** $\omega_1 = 251.3$, $\omega_2 = 942.5$ rad/s → $\beta = 0.2/(251.3 + 942.5) = 1.675\times10^{-4}$ s, $\alpha = \omega_1\omega_2\beta = 39.68\ \text{s}^{-1}$. Implied: $\zeta = 0.0815$ at 77.5 Hz (the minimum), 0.218 at 400 Hz, 0.321 at 10 Hz.
- **Unequal targets** ($\zeta_1 = 0.10$ at 60.9 Hz, $\zeta_2 = 0.05$ at 299.6 Hz, the first two modes of the example in `references/dynamics/modal-analysis-reduced-order-state-space`): $\alpha = 71.77\ \text{s}^{-1}$, $\beta = 3.287\times10^{-5}$ s; the third mode (325.6 Hz) then gets $\zeta = 0.051$.
