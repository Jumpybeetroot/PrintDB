---
id: references/dynamics/receptance-coupling-substructure-analysis
schema_version: 1
record_type: reference
domain: dynamics
title: Receptance Coupling Substructure Analysis (RCSA) & Frequency-Based Substructuring — Rigid and Flexible-Damped Point Coupling with Rotational DOF
summary: Generalised receptance matrices with translational and rotational coordinates, the rigid and flexible-damped equations for joining two substructures at a point, their equivalence to the dual (Lagrange-multiplier) frequency-based substructuring formula, closed-form receptances of simple components, and the noise and conditioning problems of the interface inversion.
tags:
  - rcsa
  - receptance-coupling
  - frequency-based-substructuring
  - lm-fbs
  - substructuring
  - frf
  - joint-stiffness
  - rotational-dof
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "h, l, n, p"
    unit: "m/N, 1/N, 1/N, 1/(N*m)"
    description: Receptances displacement per force, displacement per moment, rotation per force and rotation per moment
  - symbol: "R_{ij}"
    unit: mixed
    description: Generalised 2x2 component receptance matrix [[h, l], [n, p]] from coordinate j to coordinate i
  - symbol: "u_i, q_i"
    unit: "(m, rad), (N, N*m)"
    description: Component generalised displacement {x, theta} and force {f, M} vectors at coordinate i
  - symbol: "G_{ij}"
    unit: mixed
    description: Assembly receptance matrix between assembly coordinates i and j
  - symbol: "K"
    unit: "N/m, N*m/rad"
    description: Complex joint stiffness matrix, diag(k_x + i omega c_x, k_theta + i omega c_theta)
  - symbol: "Y, B"
    unit: mixed
    description: Block-diagonal matrix of uncoupled component receptances and signed Boolean compatibility matrix (B u = 0)
constants:
  schmitz_duncan_noise_level_tolerated_pct: 1
  schmitz_duncan_noise_level_unusable_pct: 5
  schmitz_duncan_savitzky_golay_polynomial_order_count: 3
  schmitz_duncan_savitzky_golay_frame_count: 125
related_ids:
  - references/dynamics/frf-estimation-accelerometer-signal-processing
  - references/dynamics/craig-bampton-cms-superelements
  - references/dynamics/modal-analysis-reduced-order-state-space
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/dynamics/tuned-mass-dampers-den-hartog
  - references/dynamics/system-identification-least-squares-kalman
  - references/dynamics/belt-stiffness-resonance
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - components/hotends/tricorn-long
  - components/belts/gates-2gt-6mm-ll
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
sources:
  - type: paper
    title: Schmitz & Duncan (2006), Receptance coupling for dynamics prediction of assemblies with coincident neutral axes, Journal of Sound and Vibration 289, 1045-1065
    url: https://mtrc.utk.edu/wp-content/uploads/sites/45/2019/09/coincident.pdf
    accessed: "2026-11-26"
    notes: Receptance definitions h, l, n, p and generalised matrices R_ij (eqs. 1-3); component equations, rigid compatibility and equilibrium conditions and the assembly receptance G11 = R11 - R12 (R22 + R2b2b)^-1 R21 (eqs. 6-10); non-rigid coupling K(u_b - u_a) = q_b with complex stiffness matrix, which adds K^-1 to the summed direct receptances (eqs. 36-37); limits of very large and very small stiffness; noise study (1 percent tolerable, 5 percent unusable, Savitzky-Golay order 3 over 125 samples) attributed to the matrix inversion (section 5).
  - type: paper
    title: Dynamic substructuring (Wikipedia)
    url: https://en.wikipedia.org/wiki/Dynamic_substructuring
    accessed: "2026-11-26"
    notes: Frequency-domain dynamic stiffness Z = -omega^2 M + j omega C + K and admittance Y = Z^-1; compatibility B u = 0 and equilibrium L^T g = 0; dual (LM-FBS) assembly u = Y f - Y B^T (B Y B^T)^-1 B Y f; primal assembly; remark that the dual form suits measured admittances and that decoupling requires all interface DOF to be represented.
updated: "2026-11-26"
---

## Overview

Receptance coupling predicts the frequency response of an assembly from the frequency responses of its parts, each known only at the connection points and at the points of interest. The parts may come from different sources: a beam formula, a finite-element superelement, or a measurement. For a printer this allows the nozzle-tip response of a toolhead to be recomputed when one component (hotend, mount, carriage) is exchanged, without rebuilding the whole model. `references/dynamics/frf-estimation-accelerometer-signal-processing` defines receptance for a single coordinate; this file adds the rotational coordinates and the coupling algebra.

## Governing Equations

### 1. Generalised Receptances
For harmonic force $f_j$ and moment $M_j$ at coordinate $j$:
$$
\begin{Bmatrix} x_i \\ \theta_i \end{Bmatrix} = \begin{bmatrix} h_{ij} & l_{ij} \\ n_{ij} & p_{ij} \end{bmatrix}\begin{Bmatrix} f_j \\ M_j \end{Bmatrix}, \qquad u_i = R_{ij}\,q_j
$$
$R_{ii}$ is symmetric ($l_{ii} = n_{ii}$) and $R_{ji} = R_{ij}^T$ by reciprocity.

### 2. Rigid Coupling at One Point
Substructure A carries coordinates 1 (free) and 2 (interface); substructure B carries 2b (interface) and 3 (free):
$$
u_1 = R_{11}q_1 + R_{12}q_2, \quad u_2 = R_{21}q_1 + R_{22}q_2, \quad u_{2b} = R_{2b2b}q_{2b} + R_{2b3}q_3, \quad u_3 = R_{32b}q_{2b} + R_{33}q_3
$$
Compatibility $u_2 - u_{2b} = 0$ and equilibrium $q_2 + q_{2b} = 0$ with an external load $Q_1$ at coordinate 1 give
$$
G_{11} = R_{11} - R_{12}\left(R_{22} + R_{2b2b}\right)^{-1}R_{21}
$$
The same steps (derivation) give the transfer and far-end receptances:
$$
G_{31} = R_{32b}\left(R_{22} + R_{2b2b}\right)^{-1}R_{21}, \qquad G_{33} = R_{33} - R_{32b}\left(R_{22} + R_{2b2b}\right)^{-1}R_{2b3}
$$

### 3. Flexible-Damped Coupling
A joint of finite stiffness and damping replaces compatibility by $K(u_{2b} - u_2) = q_{2b}$:
$$
K = \begin{bmatrix} k_x + i\omega c_x & 0 \\ 0 & k_\theta + i\omega c_\theta \end{bmatrix}, \qquad \left(R_{22} + R_{2b2b}\right)^{-1} \ \longrightarrow\ \left(R_{22} + R_{2b2b} + K^{-1}\right)^{-1}
$$
in every expression of Section 2. $K \to \infty$ recovers the rigid result and $K \to 0$ leaves the substructures uncoupled. A hysteretic joint uses $k(1 + i\eta)$ in place of $k + i\omega c$.

### 4. Dual (Lagrange-Multiplier) Form
With all component receptances in one block-diagonal $Y$ and compatibility written $Bu = 0$:
$$
\tilde Y = Y - Y B^T\left(B\,Y B^T + K^{-1}\right)^{-1} B\,Y
$$
($K^{-1} = 0$ for rigid joints). For the two-body case $B$ selects $u_2 - u_{2b}$, $B\,Y B^T = R_{22} + R_{2b2b}$, and the blocks of $\tilde Y$ are the expressions of Sections 2–3. This form handles any number of substructures and interface points.

### 5. Component Receptances in Closed Form (Derivation)
$$
\text{grounded mode:}\ \ h = \frac{1}{k - m\omega^2 + i\omega c}, \qquad \text{free rigid body, interface offset } d \text{ from the centre of mass:}\ \ R = -\frac{1}{\omega^2}\begin{bmatrix} \dfrac{1}{m} + \dfrac{d^2}{J} & \dfrac{d}{J} \\[2mm] \dfrac{d}{J} & \dfrac{1}{J} \end{bmatrix}
$$
The sign of the off-diagonal term follows the sign convention chosen for $d$ and $\theta$. Free components need their rigid-body terms; a modal model needs enough modes, or a residual flexibility term, to give the correct static receptance at the interface.

## Assumptions & Valid Domain

- Linear, time-invariant parts joined at points; only the coordinates included in $R$ are constrained. A real bolted or clamped interface is a surface, so the joint matrix $K$ is an equivalent quantity that has to be identified, not looked up.
- Omitting the rotational coordinates is not a small error when the joint transmits moment: the translational-only formula uses $h$ alone and ignores the $l$, $n$, $p$ paths. Two offset rigid bodies coupled with the full $2\times2$ matrices reproduce the combined body exactly; coupled through $h$ alone they do not (checked numerically here).
- The interface matrix is inverted at every frequency. Schmitz and Duncan found 1 % random noise on the component receptances tolerable and 5 % enough to make the assembly response unusable across the band, and recovered it by smoothing the inputs (Savitzky–Golay, order 3, 125 samples) before coupling.
- $R$ mixes units (m/N, 1/N, 1/(N·m)); scale the coordinates before judging the condition number. A single-axis accelerometer and a force input give $h$ only, so the rotational entries need a model or an indirect estimate from several translational measurements.
- Decoupling (removing a known part from a measured assembly to identify a joint or an unmeasurable part) requires every interface DOF of the removed part to be represented in the assembly data, which is difficult with measurements.

## Simulation Notes (`printsim` / `kalico`)

- Use the Section 4 form with a linear solve, not an explicit inverse, and symmetrise the result; include the joint as $K^{-1}$ added to $B\,Y B^T$.
- Joint stiffness and damping must come from a measurement or a detailed model of that joint (for example a PrintDB `tip_stiffness_n_per_mm` from a superelement, `references/dynamics/craig-bampton-cms-superelements`). No generic rotational joint constants are given here because none were found in a source.
- An attached sprung mass shows up as an antiresonance of the host at the mass's fixed-base frequency, the absorber effect of `references/dynamics/tuned-mass-dampers-den-hartog`; a missing antiresonance in a coupled prediction usually means the joint was entered as rigid.
- Component receptances from truncated modal models need the static correction of `references/dynamics/modal-analysis-reduced-order-state-space` at the interface coordinates.

## Worked Example

Translational coupling, illustrative combination of records. A: the 0.382 kg `assemblies/toolheads/voron-stealthburner-cw2-revo-baseline` on the belt stiffness $k_A = 6.76\times10^4$ N/m of `references/dynamics/belt-stiffness-resonance` with $\zeta = 0.1$ ($c_A = 32.14$ N·s/m), $h_A = 1/(k_A - m_A\omega^2 + i\omega c_A)$, resonance 66.95 Hz. B: the 31.4 g heater block of `components/hotends/tricorn-long` as a free mass, $h_B = -1/(m_B\omega^2)$, joined through the record's lateral tip stiffness $k_j = 265$ N/mm (undamped joint). Computed in Python and checked against direct inversion of the 2-DOF dynamic stiffness matrix (agreement to $10^{-15}$).
- **Formulas used:** $D = h_A + h_B + 1/k_j$; $G_{AA} = h_A - h_A^2/D$; $G_{BA} = h_B h_A/D$; $G_{BB} = h_B - h_B^2/D$.
- **Uncoupled:** block on its tip stiffness with a fixed base, $\frac{1}{2\pi}\sqrt{2.65\times10^5/0.0314} = 462.4$ Hz.
- **Coupled modes (undamped):** 64.31 Hz and 481.35 Hz; a rigid joint would give $\frac{1}{2\pi}\sqrt{k_A/(m_A + m_B)} = 64.36$ Hz and no second mode.
- **Host receptance $G_{AA}$:** static $1/k_A = 14.79$ µm/N; peak 77.4 µm/N at 63.7 Hz (host alone: 74.0 µm/N at its 66.95 Hz natural frequency); antiresonance at 462.4 Hz, where the block absorbs the motion.
- **Nozzle-side receptance $G_{BB}$:** static $1/k_A + 1/k_j = 18.57$ µm/N; 80.9 µm/N at the 63.5 Hz peak; at 100 Hz $|G_{BB}| = 7.37$ µm/N against $|G_{AA}| = 10.17$ µm/N and $|G_{BA}| = 10.67$ µm/N.
- **Damped joint:** adding $c_j = 5$ N·s/m (arbitrary test value) as $K = k_j + i\omega c_j$ again matches the direct solution, confirming Section 3.
