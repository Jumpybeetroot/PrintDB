---
id: references/metrology/measurement-uncertainty-gum-monte-carlo
schema_version: 1
record_type: reference
domain: metrology
title: Measurement Uncertainty — Type A & Type B Evaluation, GUM Law of Propagation, Expanded Uncertainty & Monte Carlo Propagation
summary: Standard uncertainty from repeated readings (s over root n) and from bounds (rectangular, triangular, resolution), the GUM law of propagation with sensitivity coefficients and correlation, expanded uncertainty and coverage factor, and Monte Carlo propagation of distributions per GUM Supplement 1 with trial-count and convergence rules, tied to PrintDB verification tiers and printsim confidence scores.
tags:
  - uncertainty
  - gum
  - type-a
  - type-b
  - coverage-factor
  - monte-carlo
  - verification-tier
  - metrology
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "q_k, \\bar{q}, s(q_k), n, \\nu"
    unit: unit of q, count
    description: Individual observations, their mean and experimental standard deviation, the number of independent observations and the degrees of freedom (n - 1 for a mean)
  - symbol: "a"
    unit: unit of x
    description: Half-width of an interval a- to a+ assumed to contain the value of an input quantity
  - symbol: "u(x_i), c_i, r(x_i, x_j)"
    unit: unit of x_i, unit of y per unit of x_i, dimensionless
    description: Standard uncertainty of input estimate x_i, sensitivity coefficient (partial derivative of the model f at the estimates) and estimated correlation coefficient between two inputs
  - symbol: "u_c(y), U, k, p"
    unit: unit of y, unit of y, dimensionless, dimensionless
    description: Combined standard uncertainty, expanded uncertainty, coverage factor and coverage probability of the stated interval
  - symbol: "M, y_r"
    unit: count, unit of y
    description: Number of Monte Carlo trials and the model value of trial r
  - symbol: "n_{dig}, \\delta"
    unit: count, unit of y
    description: Number of significant digits regarded as meaningful in u(y) and the corresponding numerical tolerance
constants:
  rectangular_divisor_ratio: 1.732
  triangular_divisor_ratio: 2.449
  resolution_standard_uncertainty_ratio: 0.29
  coverage_factor_approx_95_pct_ratio: 2
  coverage_factor_approx_99_pct_ratio: 3
  normal_95_pct_quantile_ratio: 1.960
  normal_99_pct_quantile_ratio: 2.576
  type_a_uncertainty_of_s_at_10_observations_pct: 24
  effective_dof_for_k2_min_count: 10
  mcm_typical_trials_count: 1000000
  mcm_trials_times_tail_probability_min_count: 10000
  mcm_adaptive_batch_min_count: 10000
  mcm_validation_tolerance_divisor_ratio: 5
  printsim_confidence_exact_min_pct: 90
  printsim_confidence_calibrated_min_pct: 70
  printsim_confidence_estimate_min_pct: 50
related_ids:
  - references/metrology/geometric-error-budget-abbe-htm
  - references/metrology/toolchanger-kinematic-coupling-repeatability
  - references/electromechanical/bed-probe-sensor-physics
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/empirical-printer-shaper-benchmarks
  - assemblies/toolheads/voron-stealthburner-cw2-dragon-hf
  - components/belts/gates-2gt-6mm-ll
sources:
  - type: paper
    title: "JCGM 100:2008, Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM 1995 with minor corrections)"
    url: https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
    accessed: "2026-11-26"
    notes: "Eqs. (3)-(5): mean, experimental variance and variance of the mean s^2/n (4.2). Eq. (7): rectangular u^2 = a^2/3; Eq. (9a)/(9b): trapezoidal a^2 (1 + beta^2)/6 and triangular a^2/6; 4.3.9 Note 1: a^2/9 for 99.73 % normal limits. F.2.2.1: resolution dx gives u = 0.29 dx. Eq. (10), (13), (14), (16): law of propagation without and with correlation; 5.2.2 Note 1: linear sum for r = +1; Eq. (12): relative form for product models. Eq. (18) and 6.3.3: U = k u_c, k = 2 about 95 %, k = 3 about 99 %. G.4 Eq. (G.2b): Welch-Satterthwaite; G.6.6: effective degrees of freedom above about 10; Table G.2 t-values. E.4.3 and Table E.1: relative uncertainty of s is about [2(n-1)]^(-1/2), 24 % at n = 10. 7.2.6: at most two significant digits."
  - type: paper
    title: "JCGM 101:2008, Supplement 1 to the GUM — Propagation of distributions using a Monte Carlo method"
    url: https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf
    accessed: "2026-11-26"
    notes: "5.9.6: procedure and M^(-1/2) convergence of the average. 5.7-5.8 and 5.11.4: conditions for the GUM framework and what the Monte Carlo method does not need. 7.2: M = 10^6 often adequate for a 95 % interval; M at least 10^4 times 1/(1-p). 7.5-7.7: sorted model values, Eqs. (16)-(17) for y and u(y), probabilistically symmetric and shortest coverage intervals. 7.9: adaptive procedure with M = max(J, 10^4), J = ceil(100/(1-p)), numerical tolerance delta = (1/2) 10^l, stabilisation when twice the standard deviation of each result is below delta. 8.1-8.2: validation of the GUM framework by comparing interval endpoints to within delta, with Monte Carlo run to delta/5 (about 25 times more trials)."
  - type: paper
    title: "NIST Reference on Constants, Units and Uncertainty — Type B evaluation and expanded uncertainty (web version of NIST TN 1297)"
    url: https://physics.nist.gov/cuu/Uncertainty/typeb.html
    accessed: "2026-11-26"
    notes: "Cross-check of the Type B divisors: quoted 95 % and 99 % intervals divided by 1.960 and 2.576, rectangular a/sqrt(3), triangular a/sqrt(6), normal 99.73 % limits a/3. The companion coverage page (physics.nist.gov/cuu/Uncertainty/coverage.html) restates U = k u_c with k typically 2 to 3."
  - type: github
    title: "printsim src/printsim/schema/confidence.py — confidence_tier() and item confidence registry"
    url: https://github.com/Jumpybeetroot/printsim
    accessed: "2026-11-26"
    notes: "Read in a local checkout, for context only. confidence_tier maps an integer trust_pct to exact (90 and above), calibrated (70 and above), estimate (50 and above) or heuristic; each registry entry carries a basis and a caveat string, e.g. the stealthburner preset (trust_pct 88) states that harness, toolboard, LED and motor variants shift real mass by +/-12 g."
updated: "2026-11-26"
---

## Overview

Every value in PrintDB is an estimate, and every `printsim` output is a function of many such estimates. The *Guide to the expression of uncertainty in measurement* (GUM) gives the common language: describe each input by a standard uncertainty (an estimated standard deviation), whether it came from statistics on repeated readings (Type A) or from any other knowledge such as a datasheet tolerance (Type B); push those through the model with sensitivity coefficients; and report a combined standard uncertainty, optionally expanded by a coverage factor. Where the model is non-linear or one non-Gaussian input dominates, Supplement 1 replaces the linearised propagation with Monte Carlo sampling of the input distributions.

## Governing Equations

### 1. Type A Evaluation (Repeated Observations)
$$
\bar{q} = \frac{1}{n}\sum_{k=1}^{n} q_k, \qquad s^2(q_k) = \frac{1}{n-1}\sum_{k=1}^{n}(q_k - \bar{q})^2, \qquad u(\bar{q}) = \frac{s(q_k)}{\sqrt{n}}, \qquad \nu = n - 1
$$
The standard deviation is itself uncertain by about $[2(n-1)]^{-1/2}$ in relative terms: 24 % for ten readings.

### 2. Type B Evaluation (Bounds and Other Knowledge)
For a value known only to lie within $\pm a$ of its estimate:
$$
u = \frac{a}{\sqrt{3}}\ \text{(rectangular)}, \qquad u = \frac{a}{\sqrt{6}}\ \text{(triangular)}, \qquad u^2 = \frac{a^2(1+\beta^2)}{6}\ \text{(trapezoid, top width } 2a\beta)
$$
A digital indication of resolution $\delta x$ is a rectangular distribution of full width $\delta x$: $u = \delta x/\sqrt{12} = 0.29\,\delta x$. Limits that are understood as 99.73 % normal limits give $u = a/3$; a quoted expanded uncertainty gives $u = U/k$, and a quoted 95 % or 99 % interval is divided by 1.960 or 2.576.

### 3. Law of Propagation of Uncertainty
For $y = f(x_1, \dots, x_N)$ with $c_i = \partial f/\partial x_i$:
$$
u_c^2(y) = \sum_{i=1}^{N} c_i^2\,u^2(x_i) + 2\sum_{i=1}^{N-1}\sum_{j=i+1}^{N} c_i c_j\,u(x_i)\,u(x_j)\,r(x_i, x_j)
$$
Uncorrelated inputs leave the root-sum-square of the first term; with every $r = +1$ the expression collapses to the linear sum $u_c = \left|\sum c_i u(x_i)\right|$. For a product model $Y = c\,X_1^{p_1}X_2^{p_2}\cdots$ with uncorrelated inputs,
$$
\left[\frac{u_c(y)}{y}\right]^2 = \sum_i \left[p_i\,\frac{u(x_i)}{x_i}\right]^2
$$
Inputs become correlated when they share an instrument, a reference or a datum; adding the shared quantity as an explicit input removes the correlation.

### 4. Expanded Uncertainty
The result is stated as $Y = y \pm U$ with $U = k\,u_c(y)$. With an approximately normal output and sufficient degrees of freedom, $k = 2$ gives about 95 % and $k = 3$ about 99 % coverage. When Type A components with few readings matter, use the Welch-Satterthwaite effective degrees of freedom and the $t$-distribution:
$$
\nu_{\text{eff}} = \frac{u_c^4(y)}{\sum_i \dfrac{c_i^4 u^4(x_i)}{\nu_i}}, \qquad k = t_p(\nu_{\text{eff}})
$$
($t_{95} = 2.78$ at $\nu = 4$, $2.23$ at $\nu = 10$, $1.96$ as $\nu \to \infty$). Report $u_c$ or $U$ to at most two significant digits.

### 5. Monte Carlo Propagation of Distributions (Supplement 1)
Assign a probability density to each input, draw $M$ input vectors, evaluate the model for each and use the sorted outputs:
$$
y = \frac{1}{M}\sum_{r=1}^{M} y_r, \qquad u^2(y) = \frac{1}{M-1}\sum_{r=1}^{M}(y_r - y)^2
$$
A $100p$ % coverage interval is $[y_{(r)}, y_{(r+q)}]$ with $q = pM$; $r = (M - q)/2$ gives the probabilistically symmetric interval and the $r$ minimising its length gives the shortest. No sensitivity coefficients, no Type A/B distinction and no normality assumption are needed, and the interval need not be centred on $y$.

### 6. Trial Count and Convergence
- The average of $M$ trials converges as $M^{-1/2}$. $M = 10^6$ can often be expected to deliver a 95 % interval correct to one or two significant digits; $M$ should be at least $10^4$ times $1/(1-p)$.
- **Adaptive procedure:** run batches of $M = \max(J, 10^4)$ trials, $J = \lceil 100/(1-p) \rceil$. After each batch $h \ge 2$ compute the standard deviation of the mean of the $h$ batch values of $y$, $u(y)$ and both interval endpoints. With $u(y)$ written as $c \times 10^{\ell}$ ($c$ an integer of $n_{dig}$ digits) the numerical tolerance is $\delta = \tfrac12 10^{\ell}$; stop when twice each of those four standard deviations is below $\delta$, and report from all $hM$ trials.
- **Validating the GUM result:** compute $d_{\text{low}} = |y - U_p - y_{\text{low}}|$ and $d_{\text{high}} = |y + U_p - y_{\text{high}}|$ against a Monte Carlo run converged to $\delta/5$ (about 25 times more trials); the linearised result is validated for that $p$ if both are no larger than $\delta$.

### 7. PrintDB Verification Tiers as Uncertainty Evaluations
| Tier | How the standard uncertainty is obtained |
| :--- | :--- |
| `measured` | Type A on the repeat readings, combined with Type B terms for instrument resolution ($\delta x/\sqrt{12}$) and calibration |
| `datasheet` | Type B: a stated tolerance $\pm a$ as rectangular ($a/\sqrt3$), a stated $U$ as $U/k$, a rounded table entry as its rounding half-width |
| `cad_estimate` | Type B bounds on the inputs (density, infill, omitted hardware), propagated with section 3 |
| `calculated` | Section 3 or 5 applied to the uncertainties of the source records, including correlation when records share a source |
| `community_reported` | Type B from the spread of independent reports, range treated as bounds: $(\max - \min)/(2\sqrt3)$ |
| `unverified` | No defensible bound; exclude from quantitative uncertainty statements |

## Assumptions & Valid Domain

- The law of propagation is first order: it needs no further condition for a linear model, and for a non-linear one requires the higher-order terms to be negligible over the range of the inputs. A $k = 2$ interval additionally assumes a near-normal output, which fails when one rectangular input dominates.
- Section 7 is an interpretation offered here, not a PrintDB schema rule: tiers record *how* a value was obtained and carry no numeric uncertainty. The tier order is not an uncertainty order — the GUM itself notes that a Type A estimate from few readings can be less reliable than a well-founded Type B one.
- A rectangular distribution is the conservative choice when only limits are known; if a datasheet "tolerance" is in fact a typical value with no stated limits, no Type B evaluation is possible from it alone.
- Monte Carlo propagation requires the model to be continuous near the estimates and a sound random number generator; it does not repair wrong input distributions or missing inputs.
- A `printsim` `trust_pct` is an engineering score mapped to four labels at 90, 70 and 50. It is not a coverage probability and must not be converted to one; the registry's caveat strings (for example ±12 g, ±8 %) are the usable Type B bounds.

## Simulation Notes (`printsim` / `kalico`)

- Carry a standard uncertainty with each catalogue input and report outputs as $y \pm U$ with the $k$ and $p$ stated. For frequency-like outputs of the form $\sqrt{k/m}$ the relative form of section 3 applies with $p_i = \pm\tfrac12$.
- Use Monte Carlo when the output depends on a threshold, a maximum over modes or a ratio near a limit, where linearisation fails. If one model evaluation is expensive (a modal or finite-element solve), Supplement 1 allows a small run of 50 to 100 trials whose mean and standard deviation define a normal approximation; this captures non-linearity of the mean but not the shape of the distribution.
- Sample correlated inputs jointly: masses summed from one BOM, or stiffnesses scaled from one belt record, share their source error.
- Probe and accelerometer statistics reported by Klipper/Kalico are Type A quantities; the caveat on correlated samples in `references/electromechanical/bed-probe-sensor-physics` is the $r \ne 0$ case of section 3.

## Worked Example

Uncertainty of the X resonance of a stock Voron Trident 300 arising from two record values, with $f \propto \sqrt{EA/m}$ (`references/dynamics/belt-stiffness-resonance`) and the 52.5 Hz baseline of `references/dynamics/empirical-printer-shaper-benchmarks`.
- **Mass (Type B):** `assemblies/toolheads/voron-stealthburner-cw2-dragon-hf` gives `dressed_mass_g: 444.0` (tier `cad_estimate`). Taking the `printsim` caveat of ±12 g as rectangular bounds, $u(m) = 12/\sqrt3 = 6.93$ g (1.56 %). The 433-450 g community weigh-ins cited in the record, treated as a range, give $8.5/\sqrt3 = 4.91$ g about a midpoint of 441.5 g. For comparison, the 0.1 g resolution of a scale contributes $0.1/\sqrt{12} = 0.029$ g.
- **Belt stiffness (Type B):** `components/belts/gates-2gt-6mm-ll` derives $EA = 16900$ N from a table entry of 3.8 lb for 0.1 % elongation. Rounding to 0.1 lb is a half-width of $0.05/3.8 = 1.32$ %, so $u(EA)/EA = 0.76$ % (128 N). This covers the table rounding only.
- **Propagation:** $u(f)/f = \tfrac12\sqrt{0.0156^2 + 0.0076^2} = 0.868$ %, i.e. $u(f) = 0.456$ Hz, of which 81 % of the variance is from mass. $U = 2u = 0.91$ Hz: $f = 52.5 \pm 0.9$ Hz, or 51.59 to 53.41 Hz.
- **Monte Carlo** (both inputs rectangular, $p = 0.95$): batches of $\max(2000, 10^4) = 10^4$; $\delta = 0.005$ Hz for $u = 0.46$ Hz. Five repeat runs of the adaptive procedure stopped after 3 to 9 batches; converged to $\delta/5$ it took 210 batches ($2.1 \times 10^6$ trials) and gave $y = 52.504$ Hz, $u(y) = 0.456$ Hz and a symmetric 95 % interval of 51.68 to 53.35 Hz. The minimum by the $10^4/(1-p)$ rule is $2 \times 10^5$ trials.
- **Comparison:** the standard uncertainties agree, and the mean shift of $+0.004$ Hz matches the second-order term $\tfrac38 f\,[u(m)/m]^2 = 0.005$ Hz. The Monte Carlo interval half-width is 0.83 Hz, $1.83\,u$ rather than $2u$, because the output is close to the rectangular mass distribution (a pure rectangular gives $1.645\,u$). $d_{\text{low}} = 0.09$ Hz and $d_{\text{high}} = 0.065$ Hz both exceed $\delta$, so the $k = 2$ interval is not validated and the Monte Carlo interval should be reported.
