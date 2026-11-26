---
id: references/dynamics/system-identification-least-squares-kalman
schema_version: 1
record_type: reference
domain: dynamics
title: System Identification — Linear Least Squares & Parameter Covariance, Single-Mode FRF Fitting, Belt EA from Axis Resonance, and the Kalman Filter
summary: Normal equations and covariance of a linear least-squares fit, linearised rational-fraction and circle fitting of a single-mode frequency response for natural frequency, damping and modal mass, separation of belt tensile stiffness from series compliance using axis resonances measured at several toolhead positions, and the discrete Kalman filter predict/update equations as the recursive state-estimation counterpart.
tags:
  - system-identification
  - least-squares
  - parameter-covariance
  - frf-fitting
  - circle-fit
  - rational-fraction-polynomial
  - kalman-filter
  - belt-stiffness
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "y, X, \\beta"
    unit: problem dependent
    description: Observation vector (n), design matrix (n by p) and parameter vector (p) of the linear model y = X beta + error
  - symbol: "s^2"
    unit: units of y squared
    description: Residual variance estimate, sum of squared residuals over n - p
  - symbol: "\\hat H(\\omega)"
    unit: m/N
    description: Measured receptance at angular frequency omega
  - symbol: "m, c, k"
    unit: "kg, N*s/m, N/m"
    description: Modal mass, damping coefficient and stiffness of the fitted mode
  - symbol: "EA"
    unit: N
    description: Belt tensile stiffness per unit strain as installed
  - symbol: "G(x)"
    unit: m
    description: Belt-path geometry factor at toolhead position x, 1 / (n_b (1/L_1 + 1/L_2))
  - symbol: "C_0"
    unit: m/N
    description: Position-independent series compliance (tooth mesh, motor, mounts, frame, toolhead)
  - symbol: "\\hat x_{k|k}, P_{k|k}"
    unit: problem dependent
    description: Kalman state estimate and its covariance after the measurement at step k
  - symbol: "Q_k, R_k"
    unit: problem dependent
    description: Process-noise and measurement-noise covariances
related_ids:
  - references/dynamics/frf-estimation-accelerometer-signal-processing
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/dynamics/modal-analysis-reduced-order-state-space
  - references/dynamics/klipper-resonance-measurement-shaper-autotune
  - references/dynamics/empirical-printer-shaper-benchmarks
  - references/dynamics/receptance-coupling-substructure-analysis
  - references/dynamics/friction-stribeck-lugre-stick-slip
  - components/belts/gates-2gt-6mm-ll
  - components/sensors/btt-adxl345-v1
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
sources:
  - type: paper
    title: Ordinary least squares (Wikipedia)
    url: https://en.wikipedia.org/wiki/Ordinary_least_squares
    accessed: "2026-11-26"
    notes: Linear model, normal equations (X^T X) beta = X^T y, estimator, residual variance s^2 with n - p degrees of freedom, estimator covariance sigma^2 (X^T X)^-1, standard errors, and loss of precision under multicollinearity.
  - type: paper
    title: Haywood-Alexander et al. (2023), Full-scale modal testing of a Hawk T1A aircraft for benchmarking vibration-based methods (arXiv 2310.04478), section 4.1
    url: https://ar5iv.labs.arxiv.org/html/2310.04478
    accessed: "2026-11-26"
    notes: Rational fraction polynomial model of an FRF as a ratio of polynomials in (j omega) with the leading denominator coefficient set to one, the linearised error (numerator minus denominator times measured FRF), its quadratic objective and block normal equations, the resulting bias toward higher frequencies, natural frequency and damping from the denominator roots (omega_r = |R_r|, zeta_r = -Re(R_r)/|R_r|), and fitting in pre-selected bands with extra numerator terms.
  - type: paper
    title: Bishop & Gladwell (1963), An investigation into the theory of resonance testing, Phil. Trans. R. Soc. A 255, 241-280
    url: https://engineering.purdue.edu/~ce573/Documents/Bishop%20and%20Gladwell_Structural%20damping_1963.pdf
    accessed: "2026-11-26"
    notes: Section 8, method of Kennedy and Pancu - near a resonance the receptance locus is a circular arc, the natural frequency lies where the arc is traversed fastest, the circle diameter gives the peak amplitude of that mode free of the other modes (displaced origin), and the damping factor is (omega_E - omega_B) / omega_r from the ends of the diameter parallel to the real axis (eq. 8.2).
  - type: paper
    title: Kalman filter (Wikipedia)
    url: https://en.wikipedia.org/wiki/Kalman_filter
    accessed: "2026-11-26"
    notes: Linear-Gaussian state and observation model, predict and update equations, optimal gain, Joseph form of the covariance update, and the conditions for optimality.
updated: "2026-11-26"
---

## Overview

A simulator predicts resonances from catalogue stiffness and mass; identification runs the other way, estimating physical parameters from measured data and stating how well they are determined. Three tools cover most printer cases: linear least squares when the model is linear in the unknowns, a linearised fit of a single resonance when a frequency response is available, and the Kalman filter when estimates must be updated sample by sample. The recurring practical question is whether the experiment separates the parameters at all, which the covariance matrix answers.

## Governing Equations

### 1. Linear Least Squares and Covariance
$$
y = X\beta + \varepsilon, \qquad (X^TX)\hat\beta = X^Ty, \qquad s^2 = \frac{\lVert y - X\hat\beta\rVert^2}{n - p}, \qquad \operatorname{Cov}(\hat\beta) = \sigma^2 (X^TX)^{-1}
$$
Standard errors are the square roots of the diagonal of $s^2(X^TX)^{-1}$. With unequal measurement variances $\sigma_i^2$, weight each row by $1/\sigma_i$. Nearly collinear columns inflate the covariance and make the estimates strongly correlated.

### 2. Belt EA from Axis Resonance (Derivation)
A measured axis resonance $f$ with known moving mass $m$ gives the total compliance, which splits into a belt part that depends on position and a remainder that does not (`references/dynamics/belt-stiffness-resonance`):
$$
\frac{1}{m(2\pi f_i)^2} = C_0 + \frac{G(x_i)}{EA}, \qquad G(x) = \frac{1}{n_b\left(1/L_1(x) + 1/L_2(x)\right)}, \qquad \frac{\sigma_y}{y} = \frac{2\sigma_f}{f}
$$
This is Section 1 with $\beta = (C_0,\ 1/EA)$ and rows $(1,\ G_i)$. The same equation supports a belt swap (known $EA$ ratio, same $G$) or a tension sweep.

### 3. Linearised Single-Mode FRF Fit
A rational-fraction model $H(\omega) = \sum_k a_k (i\omega)^k / \sum_k b_k (i\omega)^k$ is made linear in its coefficients by minimising numerator minus denominator times the measured FRF. For one mode, $\hat H\,(k - m\omega^2 + i\omega c) = 1$ gives two real rows per frequency:
$$
\begin{bmatrix} \operatorname{Re}\hat H & -\omega^2\operatorname{Re}\hat H & -\omega\operatorname{Im}\hat H \\ \operatorname{Im}\hat H & -\omega^2\operatorname{Im}\hat H & \ \ \omega\operatorname{Re}\hat H \end{bmatrix}\begin{bmatrix} k \\ m \\ c \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}
$$
Then $\omega_n = \sqrt{k/m}$, $\zeta = c/(2\sqrt{km})$; in general the denominator roots $R_r$ give $\omega_r = |R_r|$ and $\zeta_r = -\operatorname{Re}(R_r)/|R_r|$. The linearised error is the true error multiplied by the denominator, which weights high frequencies more.

### 4. Circle Fit
The mobility $Y = i\omega H$ of a viscously damped mode traces an exact circle (derivation):
$$
\left(\operatorname{Re}Y - \frac{1}{2c}\right)^2 + (\operatorname{Im}Y)^2 = \frac{1}{4c^2}, \qquad Y(\omega_n) = \frac{1}{c}
$$
With $\theta_{a,b}$ the angles at the circle centre between the resonance point and points at $\omega_a < \omega_n < \omega_b$:
$$
\zeta = \frac{\omega_b^2 - \omega_a^2}{2\omega_n\left[\omega_a\tan(\theta_a/2) + \omega_b\tan(\theta_b/2)\right]}, \qquad \theta_a = \theta_b = 90^\circ:\ \ \zeta = \frac{\omega_b - \omega_a}{2\omega_n},\ \ \omega_n = \sqrt{\omega_a\omega_b}
$$
For hysteretic damping the receptance locus is the circle and the loss factor is $(\omega_E - \omega_B)/\omega_r$ from the ends of the diameter parallel to the real axis (Kennedy–Pancu). Fitting the circle rather than reading the peak removes the nearly constant contribution of neighbouring modes, which only displaces the circle.

### 5. Modal Mass
$$
|H(\omega_n)| = \frac{1}{c\,\omega_n} = \frac{1}{2\zeta k} \quad\Longrightarrow\quad m = \frac{1}{2\zeta\,\omega_n^2\,|H(\omega_n)|}
$$
This needs a force-referenced FRF. A response-only spectrum, or a transmissibility between commanded and measured motion, contains $\omega_n$ and $\zeta$ but not $m$ or $k$ separately.

### 6. Discrete Kalman Filter
Model $x_k = F_k x_{k-1} + B_k u_k + w_k$, $z_k = H_k x_k + v_k$, with $w_k \sim \mathcal N(0, Q_k)$, $v_k \sim \mathcal N(0, R_k)$.
$$
\text{Predict:}\quad \hat x_{k|k-1} = F_k\hat x_{k-1|k-1} + B_k u_k, \qquad P_{k|k-1} = F_k P_{k-1|k-1} F_k^T + Q_k
$$
$$
\text{Update:}\quad \tilde y_k = z_k - H_k\hat x_{k|k-1}, \quad S_k = H_k P_{k|k-1} H_k^T + R_k, \quad K_k = P_{k|k-1} H_k^T S_k^{-1}
$$
$$
\hat x_{k|k} = \hat x_{k|k-1} + K_k\tilde y_k, \qquad P_{k|k} = (I - K_kH_k)P_{k|k-1} = (I - K_kH_k)P_{k|k-1}(I - K_kH_k)^T + K_kR_kK_k^T
$$
The last (Joseph) form holds for any gain. With $F = I$, $Q = 0$ the filter is recursive least squares for constant parameters.

## Assumptions & Valid Domain

- Least-squares covariance assumes independent errors of equal (or correctly weighted) variance and a correct model; a wrong model shows up as structured residuals, not as a larger covariance.
- Section 2 attributes all position dependence to the belt spans. Frame compliance that varies with toolhead position is absorbed into $EA$. The identified $EA$ is the small-amplitude dynamic value, which need not equal the static datasheet value (`references/dynamics/belt-tooth-wrap-and-2dof-coupling`).
- Sections 3–5 assume one mode dominates the fitted band. The linearised fit is biased by noise and by its high-frequency weighting; fitting narrow bands around each peak, with extra numerator terms for out-of-band modes, is the remedy used in the cited flight-test work.
- The Kalman filter is the minimum mean-square-error linear estimator only if the model and both covariances are right; $Q$ and $R$ are tuning inputs in practice.
- Klipper resonance data are response spectra without a force channel (`references/dynamics/klipper-resonance-measurement-shaper-autotune`), so they supply $f_n$ and $\zeta$ only; mass must come from weighed PrintDB records.

## Simulation Notes (`printsim` / `kalico`)

- Scale the columns of every design matrix before solving. The raw single-mode matrix of the worked example has condition number $5\times10^5$, the column-normalised one 5.3; conditioning worsens rapidly with polynomial order, another reason to fit one band at a time.
- Report identified parameters with their standard errors and correlation. A belt stiffness quoted without them hides the fact that $EA$ and $C_0$ trade off almost one for one when the position range is short.
- Fit model parameters to measured peaks in the order mass (from records), then $EA$ and $C_0$ (position sweep), then damping; fitting all at once from one spectrum is not identifiable.

## Worked Example

Axis of `references/dynamics/belt-stiffness-resonance`: 0.382 kg `assemblies/toolheads/voron-stealthburner-cw2-revo-baseline`, two `components/belts/gates-2gt-6mm-ll` belts ($EA = 16900$ N), 1.4 m loops, $k_{\text{eff}} = 6.76\times10^4$ N/m at centre, hence $C_0 = 4.438\times10^{-6}$ m/N. The frequencies below are synthetic, generated from these record values and rounded to 0.1 Hz; they are not measurements. Computed in Python.
- **Data:** offsets 0, 0.1, 0.2, 0.3, 0.4 m from centre give $G = 0.1750,\ 0.1714,\ 0.1607,\ 0.1429,\ 0.1179$ m and $f = 67.0,\ 67.4,\ 69.0,\ 71.7,\ 76.2$ Hz.
- **Fit:** $\hat{EA} = 16990$ N and $\hat C_0 = 4.485\times10^{-6}$ m/N (true 16900 and 4.438), the difference being the 0.1 Hz rounding. The two extreme points alone give 17050 N.
- **Uncertainty:** an assumed 0.5 Hz standard error per peak is 1.5 % in compliance ($\sigma_y \approx 2\times10^{-7}$ m/N) and propagates to $\sigma_{EA}/EA = 7.0\,\%$ (1190 N) and $\sigma_{C_0}/C_0 = 14\,\%$, with correlation $-0.99$ between the two. At 0.1 Hz the belt figure is 1.4 %.
- **Single-mode fit:** receptance of the same axis with $\zeta = 0.1$ ($c = 32.14$ N·s/m), 30–120 Hz in 1 Hz steps. Noise-free data return $k$, $m$, $c$ exactly. With 5 % relative complex Gaussian noise (2000 trials) the means are 66.949 Hz, $\zeta = 0.1000$, $m = 0.3811$ kg, with standard deviations 0.054 Hz, 0.0009 and 0.0016 kg.
- **Circle:** mobility diameter $1/c = 0.0311$ (m/s)/N; the $\pm90^\circ$ points lie at 60.59 and 73.98 Hz, giving $\zeta = 13.39/(2\times66.95) = 0.100$ and $\sqrt{60.59\times73.98} = 66.95$ Hz. Points at 60 and 75 Hz (centre angles 95.4° and 97.4°) return the same 0.100.
- **Modal mass:** $|H(\omega_n)| = 73.96$ µm/N gives $m = 1/(2\times0.1\times420.67^2\times73.96\times10^{-6}) = 0.382$ kg.
- **Kalman update (illustrative numbers):** prior 66.95 Hz with $\sigma = 5$ Hz ($P = 25$), measurement 64.0 Hz with $\sigma = 0.5$ Hz ($R = 0.25$): $K = 25/25.25 = 0.990$, estimate 64.03 Hz, $P = 0.248$ ($\sigma = 0.50$ Hz). A second measurement of 64.6 Hz: $K = 0.498$, estimate 64.31 Hz, $\sigma = 0.35$ Hz, the running mean of the two measurements to within the weight of the prior.
