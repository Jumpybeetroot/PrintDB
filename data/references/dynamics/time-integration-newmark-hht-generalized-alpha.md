---
id: references/dynamics/time-integration-newmark-hht-generalized-alpha
schema_version: 1
record_type: reference
domain: dynamics
title: Time Integration for Structural Dynamics (Central Difference, Newmark-beta, HHT-alpha, Generalized-alpha)
summary: Update equations, parameter sets, stability limits, period error and high-frequency numerical damping of explicit central difference and the Newmark / HHT-alpha / generalized-alpha implicit families, with spectral-radius parameterization for printer structural simulation.
tags:
  - time-integration
  - newmark
  - generalized-alpha
  - hht-alpha
  - central-difference
  - numerical-damping
  - stability
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "M, C, K"
    unit: "kg, N*s/m, N/m"
    description: Mass, damping and stiffness matrices of the semi-discrete model
  - symbol: "d_n, v_n, a_n"
    unit: "m, m/s, m/s^2"
    description: Displacement, velocity and acceleration vectors at time step n
  - symbol: "\\Delta t"
    unit: s
    description: Time step
  - symbol: "\\Omega"
    unit: dimensionless
    description: Dimensionless step omega * Delta t for a mode of angular frequency omega
  - symbol: "\\gamma, \\beta"
    unit: dimensionless
    description: Newmark velocity and displacement weighting parameters
  - symbol: "\\alpha_m, \\alpha_f"
    unit: dimensionless
    description: Generalized-alpha inertia and force averaging parameters (Chung-Hulbert convention, weights applied to the old step n)
  - symbol: "\\rho_\\infty"
    unit: dimensionless
    description: Spectral radius of the amplification matrix as Omega goes to infinity (1 = no dissipation, 0 = asymptotic annihilation)
constants:
  central_difference_critical_omega_dt: 2.0
  linear_acceleration_critical_omega_dt: 3.4641
  hht_alpha_min: -0.3333
  hht_rho_inf_min: 0.5
related_ids:
  - references/dynamics/craig-bampton-cms-superelements
  - references/dynamics/belt-stiffness-resonance
  - references/materials_mechanics/newmark-composite-beam-rail
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/dynamics/modal-analysis-reduced-order-state-space
sources:
  - type: paper
    title: MIT OpenCourseWare 2.092/2.093 Finite Element Analysis of Solids and Fluids I (K. J. Bathe), Lecture 16 - central difference method and critical time step
    url: https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/6965d37c42e2f3be7c9f433a7c7d5351_MIT2_092F09_lec16.pdf
    accessed: "2026-11-26"
    notes: Central difference formulas; stability Delta t <= T_n / pi with T_n the smallest period.
  - type: paper
    title: MIT OpenCourseWare 2.092/2.093 (K. J. Bathe), Lecture 18 - explicit central difference vs. implicit trapezoidal rule
    url: https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/4ac7bc87c5f192b25242c7f498b760f8_MIT2_092F09_lec18.pdf
    accessed: "2026-11-26"
    notes: Trapezoidal rule (constant average acceleration) equations and unconditional stability; step chosen for accuracy only.
  - type: paper
    title: Newmark-beta method (Wikipedia; cites N. M. Newmark 1959, ASCE J. Eng. Mech. Div. 85(EM3) 67-94)
    url: https://en.wikipedia.org/wiki/Newmark-beta_method
    accessed: "2026-11-26"
    notes: Update formulas and per-mode characteristic equation used here to derive stability limits and period error.
  - type: github
    title: OpenSees wiki - Newmark Method
    url: https://opensees.berkeley.edu/wiki/index.php/Newmark_Method
    accessed: "2026-11-26"
    notes: Average-acceleration (1/2, 1/4) and linear-acceleration (1/2, 1/6) sets; gamma > 1/2 adds numerical damping; second order only for gamma = 1/2. The page words the beta >= gamma/2 >= 1/4 condition as "conditionally stable"; the characteristic-equation derivation below shows it is the unconditional-stability condition.
  - type: github
    title: OpenSees wiki - Hilber-Hughes-Taylor Method (cites Hilber, Hughes & Taylor 1977, Earthquake Eng. Struct. Dyn. vol. 5)
    url: https://opensees.berkeley.edu/wiki/index.php/Hilber-Hughes-Taylor_Method
    accessed: "2026-11-26"
    notes: OpenSees alpha = 1 - alpha_f, valid 2/3..1, gamma = 3/2 - alpha, beta = (2 - alpha)^2 / 4.
  - type: github
    title: OpenSees wiki - Generalized Alpha Method (cites Chung & Hulbert 1993, ASME J. Appl. Mech. 60, 371-375)
    url: https://opensees.berkeley.edu/wiki/index.php/Generalized_Alpha_Method
    accessed: "2026-11-26"
    notes: Second-order and unconditional-stability conditions; OpenSees alphaM = 1 - alpha_m, alphaF = 1 - alpha_f.
  - type: github
    title: suanPan manual - GeneralizedAlpha integrator
    url: https://suanpan-manual.readthedocs.io/en/3.7/Library/Integrator/GeneralizedAlpha/
    accessed: "2026-11-26"
    notes: alpha_f, alpha_m, gamma, beta in terms of spectral radius; recommended rho_inf 0.5-0.8.
updated: "2026-11-26"
---

## Overview

A printer structural model $M\ddot d + C\dot d + Kd = F(t)$ (beam/shell frame, belt springs, Craig–Bampton superelements) contains a few low modes that matter (20–200 Hz) and many stiff, poorly resolved high modes. Explicit central difference is cheap per step but its step is bounded by the *highest* mode; implicit Newmark-family schemes are unconditionally stable, and the HHT-α / generalized-α variants add controllable damping of unresolved high-frequency modes while staying second-order accurate. The primary papers (Newmark 1959; Hilber, Hughes & Taylor 1977; Chung & Hulbert 1993) were not opened; equations are taken from the open sources listed and every parameter relation below was re-verified numerically (eigenvalues of the SDOF amplification matrix).

## Governing Equations

### 1. Explicit Central Difference
Equilibrium is enforced at $t_n$ with
$$
v_n = \frac{d_{n+1} - d_{n-1}}{2\Delta t}, \qquad a_n = \frac{d_{n+1} - 2 d_n + d_{n-1}}{\Delta t^2}
$$
$$
\Big(\frac{M}{\Delta t^2} + \frac{C}{2\Delta t}\Big) d_{n+1} = F_n - \Big(K - \frac{2M}{\Delta t^2}\Big) d_n - \Big(\frac{M}{\Delta t^2} - \frac{C}{2\Delta t}\Big) d_{n-1}
$$
With lumped (diagonal) $M$ and $C$ no factorization is needed. Stability requires
$$
\Delta t \le \Delta t_{cr} = \frac{T_{\min}}{\pi} = \frac{2}{\omega_{\max}}
$$

### 2. Newmark-β Family
$$
d_{n+1} = d_n + \Delta t\,v_n + \Delta t^2\big[(\tfrac12 - \beta)\,a_n + \beta\,a_{n+1}\big], \qquad
v_{n+1} = v_n + \Delta t\big[(1-\gamma)\,a_n + \gamma\,a_{n+1}\big]
$$
with equilibrium at $t_{n+1}$; solving for $d_{n+1}$ gives the effective stiffness $K^* = K + \frac{\gamma}{\beta\Delta t} C + \frac{1}{\beta \Delta t^2} M$.

| Method | $\gamma$ | $\beta$ | Stability ($\Omega = \omega\Delta t$) | Relative period error |
| :--- | :---: | :---: | :--- | :--- |
| Average acceleration (trapezoidal) | 1/2 | 1/4 | unconditional | $+\Omega^2/12$ |
| Linear acceleration | 1/2 | 1/6 | $\Omega \le \sqrt{12} \approx 3.46$ | $+\Omega^2/24$ |
| Central difference | 1/2 | 0 | $\Omega \le 2$ | $-\Omega^2/24$ |

### 3. Stability and Period Error (Derivation)
For an undamped mode the amplification eigenvalues satisfy
$$
\lambda^2 - \big(2 - (\gamma + \tfrac12)\eta^2\big)\lambda + 1 - (\gamma - \tfrac12)\eta^2 = 0, \qquad \eta^2 = \frac{\Omega^2}{1 + \beta\Omega^2}
$$
For $\gamma = \tfrac12$ the roots are $e^{\pm i\phi}$ with $\cos\phi = 1 - \eta^2/2$: no amplitude decay, and stability needs $\eta^2 \le 4$, i.e.
$$
\Omega \le \Omega_{cr} = \frac{1}{\sqrt{\gamma/2 - \beta}} \quad (\beta < \gamma/2), \qquad \text{unconditionally stable if } \beta \ge \gamma/2 \ge \tfrac14
$$
Expanding $\phi(\Omega)$ gives the numerical period $\bar T/T = \Omega/\phi \approx 1 + (\beta - \tfrac{1}{12})\,\Omega^2/2$, which yields the last column of the table. $\gamma > \tfrac12$ damps all modes but reduces accuracy to first order.

### 4. Generalized-α (Chung–Hulbert) and HHT-α
Newmark updates are kept, but the balance is taken at intermediate points:
$$
M\big[(1-\alpha_m)a_{n+1} + \alpha_m a_n\big] + C\big[(1-\alpha_f)v_{n+1} + \alpha_f v_n\big] + K\big[(1-\alpha_f)d_{n+1} + \alpha_f d_n\big] = (1-\alpha_f)F_{n+1} + \alpha_f F_n
$$
Second-order accuracy and unconditional stability with maximal high-frequency dissipation:
$$
\gamma = \tfrac12 - \alpha_m + \alpha_f, \qquad \beta = \tfrac14(1 - \alpha_m + \alpha_f)^2, \qquad \alpha_m \le \alpha_f \le \tfrac12
$$
One-parameter family in terms of the user-chosen $\rho_\infty \in [0, 1]$:
$$
\alpha_m = \frac{2\rho_\infty - 1}{\rho_\infty + 1}, \qquad \alpha_f = \frac{\rho_\infty}{\rho_\infty + 1}, \qquad \gamma = \frac{3 - \rho_\infty}{2(1 + \rho_\infty)}, \qquad \beta = \frac{1}{(1 + \rho_\infty)^2}
$$
**HHT-α** is the special case $\alpha_m = 0$, $\alpha_f = -\alpha_{\text{HHT}}$ with $\alpha_{\text{HHT}} \in [-\tfrac13, 0]$, $\gamma = \tfrac12 - \alpha_{\text{HHT}}$, $\beta = \tfrac14(1 - \alpha_{\text{HHT}})^2$, for which
$$
\rho_\infty = \frac{1 + \alpha_{\text{HHT}}}{1 - \alpha_{\text{HHT}}} \in [\tfrac12, 1]
$$
$\alpha_m = \alpha_f = 0$ recovers Newmark; $\rho_\infty = 1$ gives $\alpha_m = \alpha_f = \tfrac12$ with no dissipation.

## Assumptions & Valid Domain

- Stability statements are for linear systems; none of the cited sources claims unconditional stability for nonlinear problems (contact, belt tooth lift-off, friction).
- Stability is not accuracy: an unconditionally stable scheme still needs $\Omega \lesssim 0.3$ ($\approx 20$ steps per period) for about 1 % period error in the mode of interest.
- Parameter-sign conventions differ between codes (OpenSees `alphaM = 1 - α_m`, `alphaF = 1 - α_f`, HHT `alpha = 1 + α_HHT`); always convert before copying values.
- The central-difference limit uses the highest frequency of the *discrete* model, which stiff superelements or small elements can push to tens of kHz.

## Simulation Notes (`printsim` / `kalico`)

- **Recommended default for implicit printer-frame transients:** generalized-α with $\rho_\infty \approx 0.8$–$0.9$; the suanPan manual recommends 0.5–0.8 in general. Low modes are barely damped while unresolved modes decay by $\rho_\infty$ per step.
- **Do not use algorithmic damping as physical damping:** set modal/Rayleigh damping explicitly (see `references/dynamics/damping-models-rayleigh-modal-conversions`) and keep the algorithmic contribution in the modes of interest below about 1 % of it.
- **Explicit runs** suit stepper-pulse-resolved or contact-rich simulations; use lumped mass and check $\Delta t_{cr}$ from the largest eigenvalue of $M^{-1}K$.
- **Modal models** (`references/dynamics/modal-analysis-reduced-order-state-space`) can instead be integrated exactly per mode, avoiding period error entirely.

## Worked Example

Values recomputed in Python from the SDOF amplification matrix.
- **Explicit limit:** if the stiffest retained mode is 2 kHz, $\Delta t_{cr} = 1/(\pi \times 2000) = 159\ \mu\text{s}$; at 5 kHz it is $63.7\ \mu\text{s}$.
- **Period error of a 60 Hz belt mode at $\Delta t = 1$ ms** ($\Omega = 0.377$): trapezoidal $+1.17\,\%$ ($\Omega^2/12 = 1.18\,\%$), linear acceleration $+0.59\,\%$, central difference $-0.60\,\%$. At $\Delta t = 0.2$ ms ($\Omega = 0.0754$): $+0.047\,\%$, $+0.024\,\%$, $-0.024\,\%$.
- **Generalized-α, $\rho_\infty = 0.8$:** $\alpha_m = 0.3333$, $\alpha_f = 0.4444$, $\gamma = 0.6111$, $\beta = 0.3086$; computed spectral radius at $\Omega = 10^5$ is 0.8004. At $\Omega = 0.377$: period error $+1.24\,\%$, algorithmic damping ratio $4\times10^{-5}$. A 2 kHz mode at the same step ($\Omega = 12.6$) is damped with spectral radius 0.917 per step (equivalent $\zeta \approx 0.03$).
- **Generalized-α, $\rho_\infty = 0.5$:** $\alpha_m = 0$, $\alpha_f = 1/3$, $\gamma = 0.8333$, $\beta = 0.4444$ (identical to HHT with $\alpha_{\text{HHT}} = -1/3$); at $\Omega = 0.377$ period error $+1.74\,\%$ and algorithmic $\zeta = 9\times10^{-4}$; at $\Omega = 0.754$ (120 Hz, 1 ms) $\zeta = 6\times10^{-3}$.
- **HHT, $\alpha_{\text{HHT}} = -0.3$:** computed $\rho_\infty = 0.5385 = 0.7/1.3$.
- **Linear acceleration instability:** spectral radius 1.000 at $\Omega = 3.40$ but 1.07 at $\Omega = 3.47$, bracketing $\sqrt{12} = 3.464$.
