---
id: references/dynamics/modal-analysis-reduced-order-state-space
schema_version: 1
record_type: reference
domain: dynamics
title: Modal Analysis, Truncation with Static Correction, Effective Modal Mass & State-Space Axis Models
summary: Generalized eigenproblem, mass normalization, modal superposition and truncation with static (residual-flexibility) correction, modal participation and effective mass, and physical/modal state-space forms of an n-DOF rotor-belt-carriage-toolhead chain.
tags:
  - modal-analysis
  - eigenproblem
  - model-reduction
  - static-correction
  - effective-modal-mass
  - state-space
  - resonance
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "M, K, C"
    unit: "kg, N/m, N*s/m"
    description: Mass, stiffness and damping matrices (n x n)
  - symbol: "\\omega_i, \\phi_i"
    unit: "rad/s, kg^-1/2"
    description: Natural angular frequency and mass-normalized mode shape of mode i
  - symbol: "x_i(t)"
    unit: "m*kg^1/2"
    description: Modal coordinate of mode i (U = sum phi_i x_i)
  - symbol: "R(t)"
    unit: N
    description: Applied load vector
  - symbol: "r"
    unit: dimensionless
    description: Rigid-body influence vector (displacement of every DOF for a unit base displacement)
  - symbol: "L_i, \\Gamma_i, m_{\\text{eff},i}"
    unit: "kg^1/2, kg^1/2, kg"
    description: Modal excitation coefficient, participation factor and effective modal mass (units shown for mass-normalized modes)
  - symbol: "p"
    unit: dimensionless
    description: Number of retained modes (p < n)
constants:
  cutoff_to_load_frequency_ratio: 4.0
  effective_mass_coverage_target: 0.9
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/dynamics/craig-bampton-cms-superelements
  - references/dynamics/input-shaping-zv-mzv-ei
  - components/motors/ldo-42sth48-2504ac
  - components/pulleys/generic-2gt-20t-6mm-drive-pulley
  - components/hotends/tricorn-long
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
  - references/dynamics/stepper-electromagnetic-spring-midband-resonance
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/dynamics/time-integration-newmark-hht-generalized-alpha
  - references/kinematics/corexz-hybrid-corexy-awd-transforms
  - references/materials_mechanics/aluminium-extrusion-frame-stiffness
sources:
  - type: paper
    title: MIT OpenCourseWare 2.092/2.093 Finite Element Analysis of Solids and Fluids I (K. J. Bathe), Lecture 15 - generalized eigenproblem, M-orthonormal modes, decoupled modal equations
    url: https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/9e6d4eb32acf145eba6ad47a42555b10_MIT2_092F09_lec15.pdf
    accessed: "2026-11-26"
  - type: paper
    title: MIT OpenCourseWare 2.092/2.093 (K. J. Bathe), Lecture 16 - mode superposition, Rayleigh quotient, modal initial conditions
    url: https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/6965d37c42e2f3be7c9f433a7c7d5351_MIT2_092F09_lec16.pdf
    accessed: "2026-11-26"
  - type: paper
    title: MIT OpenCourseWare 2.092/2.093 (K. J. Bathe), Lecture 19 - mode truncation, cut-off frequency rule and static correction
    url: https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/bbd2a44be3a8e399aaf8fdb75ad8ae5f_MIT2_092F09_lec19.pdf
    accessed: "2026-11-26"
    notes: omega_cutoff = 4 x highest load frequency; Delta R = R - sum(M phi_i r_i); K Delta U_S = Delta R.
  - type: paper
    title: Effective Modal Mass & Modal Participation Factors, Revision I (T. Irvine, 2015)
    url: http://www.vibrationdata.com/tutorials2/ModalMass.pdf
    accessed: "2026-11-26"
    notes: Equations (2)-(5) generalized mass, L = Phi^T M r, Gamma_i = L_i / m_ii, m_eff,i = L_i^2 / m_ii; suggestion to retain modes until 90 % of total mass is covered.
updated: "2026-11-26"
---

## Overview

A printer motion axis is well described by a handful of modes: the belt/carriage mode that input shaping targets, a rotor-on-magnetic-spring mode, and local toolhead/hotend flexure. Modal analysis turns the coupled model $M\ddot U + C\dot U + KU = R(t)$ into independent second-order systems, tells which modes a motor command can excite (effective mass / modal gains), and gives a compact state-space model for simulation, shaper evaluation or observer design.

## Governing Equations

### 1. Generalized Eigenproblem and Mass Normalization
Free vibration $U = \phi\sin\omega(t - t_0)$ gives
$$
K\phi_i = \omega_i^2 M\phi_i, \qquad \det(K - \omega^2 M) = 0, \qquad 0 \le \omega_1^2 \le \dots \le \omega_n^2
$$
With each mode scaled so that $\phi_i^T M\phi_i = 1$:
$$
\phi_i^T M\phi_j = \delta_{ij}, \qquad \phi_i^T K\phi_j = \omega_i^2\,\delta_{ij}
$$
$\omega^2 = 0$ modes are rigid-body motions (no strain energy); a massless DOF gives $\omega^2 = \infty$.

### 2. Modal Superposition
Substituting $U = \Phi X = \sum_i \phi_i x_i$ and assuming $\Phi^T C\Phi$ diagonal:
$$
\ddot x_i + 2\zeta_i\omega_i\dot x_i + \omega_i^2 x_i = \phi_i^T R(t) \equiv r_i(t), \qquad x_i(0) = \phi_i^T M\,U(0), \quad \dot x_i(0) = \phi_i^T M\,\dot U(0)
$$

### 3. Truncation and Static Correction
Keep $p < n$ modes, $U^p = \sum_{i=1}^{p}\phi_i x_i$. Bathe's rule: choose a cut-off $\omega_{co} = 4\,\omega_u$ ($\omega_u$ = highest frequency in the loading) and retain modes up to it. The load not represented by the kept modes is
$$
\Delta R = R - \sum_{i=1}^{p} M\phi_i\, r_i, \qquad K\,\Delta U^S = \Delta R, \qquad U \approx U^p + \Delta U^S
$$
Because $K^{-1}M\phi_i = \phi_i/\omega_i^2$, this is equivalent to adding a constant *residual flexibility* (the mode-acceleration form):
$$
U \approx \sum_{i=1}^{p}\phi_i x_i + \Big(K^{-1} - \sum_{i=1}^{p}\frac{\phi_i\phi_i^T}{\omega_i^2}\Big) R(t)
$$
i.e. the discarded modes respond quasi-statically. ($K$ must be non-singular; constrain or deflate rigid-body modes first.)

### 4. Modal Participation and Effective Mass
For generalized mass $\hat m_{ii} = \phi_i^T M\phi_i$ and influence vector $r$:
$$
L_i = \phi_i^T M\,r, \qquad \Gamma_i = \frac{L_i}{\hat m_{ii}}, \qquad m_{\text{eff},i} = \frac{L_i^2}{\hat m_{ii}}, \qquad \sum_{i=1}^{n} m_{\text{eff},i} = r^T M r
$$
(the sum rule follows from $\Phi\Phi^T = M^{-1}$ for mass-normalized modes). Modes with large $m_{\text{eff}}$ are the ones excited by base/frame acceleration.

### 5. State-Space Form
Physical coordinates, state $z = [U;\ \dot U]$, input $u$ through $B_f$, output $y$:
$$
\dot z = \begin{bmatrix} 0 & I \\ -M^{-1}K & -M^{-1}C \end{bmatrix} z + \begin{bmatrix} 0 \\ M^{-1}B_f \end{bmatrix} u, \qquad y = C_y z + D_y u
$$
Modal coordinates (block-diagonal, $2p$ states), for a displacement output $y = c^T U$:
$$
\frac{d}{dt}\begin{bmatrix} x_i \\ \dot x_i \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ -\omega_i^2 & -2\zeta_i\omega_i \end{bmatrix}\begin{bmatrix} x_i \\ \dot x_i \end{bmatrix} + \begin{bmatrix} 0 \\ \phi_i^T B_f \end{bmatrix} u, \qquad
G(s) = \sum_{i=1}^{p}\frac{(c^T\phi_i)(\phi_i^T B_f)}{s^2 + 2\zeta_i\omega_i s + \omega_i^2} + D_{\text{res}}
$$
with $D_{\text{res}} = c^T\big(K^{-1} - \sum_{i\le p}\phi_i\phi_i^T/\omega_i^2\big)B_f$ from the static correction. For an accelerometer output, differentiate twice ($y = c^T\ddot U$ is a row of the bottom block of $A$ and $B$).

### 6. Printer-Axis Chain (Rotor – Belt – Carriage – Toolhead Flex)
Linear coordinates along the belt, pulley pitch radius $r_p$:
$$
M = \mathrm{diag}\Big(\frac{J_{\text{rot}}}{r_p^2},\ m_c,\ m_h\Big), \qquad
K = \begin{bmatrix} k_{em} + k_b & -k_b & 0 \\ -k_b & k_b + k_h & -k_h \\ 0 & -k_h & k_h \end{bmatrix}, \qquad B_f = \begin{bmatrix} k_{em} \\ 0 \\ 0 \end{bmatrix}
$$
where the input $u$ is the commanded belt position, $k_{em} = N_r T_{\text{hold}}/r_p^2$ is the reflected stepper magnetic spring (see `references/dynamics/stepper-electromagnetic-spring-midband-resonance`), $k_b$ the belt stiffness and $k_h$ the hotend/toolhead flexure.

## Assumptions & Valid Domain

- Linear, time-invariant, small motion; classical (modal) damping. Belt stiffness varies with carriage position, so modes are position dependent; evaluate at several positions.
- Truncation with static correction is accurate when the discarded modes lie well above the excitation band (Bathe: factor 4). It does not reproduce their resonant dynamics.
- The chain model is a single-motor, single-axis idealization; CoreXY needs both motors and the kinematic coupling (`references/kinematics/corexy-motion`).

## Simulation Notes (`printsim` / `kalico`)

- **Shaper evaluation:** apply shaper impulses to $G(s)$ mode by mode; residual vibration of each mode follows `references/dynamics/input-shaping-zv-mzv-ei` with that mode's $(\omega_i, \zeta_i)$, weighted by its modal gain $(c^T\phi_i)(\phi_i^T B_f)/\omega_i^2$.
- **Always include $D_{\text{res}}$** (or the static correction) in reduced models; otherwise the DC gain from command to nozzle is wrong (8 % in the example below).
- **Effective mass coverage:** Irvine suggests retaining modes until about 90 % of the total mass is represented.
- Superelements from `references/dynamics/craig-bampton-cms-superelements` assemble into $M$ and $K$ before the eigen-solve.

## Worked Example

Illustrative single-axis chain (values recomputed in Python; inputs from repo records where noted): rotor inertia $84.5\ \text{g·cm}^2$ and $T_{\text{hold}} = 0.55$ N·m (`components/motors/ldo-42sth48-2504ac`, $N_r = 50$, rated current), 20-tooth 2GT pulley $r_p = 6.366$ mm, $m_c = 0.300$ kg, $m_h = 0.082$ kg (382 g total), $k_b = 6.2\times10^4$ N/m (illustrative effective belt stiffness; the worked example in `references/dynamics/belt-stiffness-resonance` gave this value with the belt record's earlier $EA = 15500$ N and gives $6.76\times10^4$ N/m with the current 16900 N), $k_h = 2.65\times10^5$ N/m (`components/hotends/tricorn-long` unbraced tip stiffness).
- Reflected rotor mass $J/r_p^2 = 0.2085$ kg; $k_{em} = 50 \times 0.55 / (6.366\times10^{-3})^2 = 6.785\times10^5$ N/m.
- Natural frequencies: **60.9 Hz** (carriage + hotend on belt, rotor nearly fixed; shape $[0.083, 0.955, 1]$), **299.6 Hz** (rotor on magnetic spring; $[-3.13, -0.10, 1]$), **325.6 Hz** (hotend flexure; $[0.14, -0.29, 1]$). Rigid-rotor estimate $\frac{1}{2\pi}\sqrt{k_b/0.382} = 64.1$ Hz; series-spring estimate 61.4 Hz.
- Effective modal masses for $r = [1,1,1]^T$: 0.4170, 0.1690, 0.0045 kg (70.6 %, 28.6 %, 0.8 %), summing to the total 0.5905 kg.
- Command-to-nozzle static gain by mode: $1.081 - 0.282 + 0.201 = 1.000$. A one-mode model without static correction over-predicts the DC gain by 8.1 %; $D_{\text{res}} = -0.081$ restores it.
- Nozzle compliance to a force at the nozzle: exact $1/k_{em} + 1/k_b + 1/k_h = 21.38\ \mu\text{m/N}$; mode 1 alone gives 19.11 (89.4 %), modes 1–2 give 19.24, so the residual flexibility of a one-mode model is $2.27\ \mu\text{m/N}$.
- With $\zeta_i = 0.1$ the mode-1 poles are $-38.3 \pm 381.0j$ rad/s ($f_d = 60.6$ Hz).
