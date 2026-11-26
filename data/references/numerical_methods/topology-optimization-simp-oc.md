---
id: references/numerical_methods/topology-optimization-simp-oc
schema_version: 1
record_type: reference
domain: numerical_methods
title: Density-Based Topology Optimization (Modified SIMP, Filters, Heaviside Projection, Optimality Criteria, Eigenfrequency Variant)
summary: Modified SIMP stiffness interpolation, minimum-compliance problem with a volume constraint, compliance sensitivity, sensitivity and density filters with Heaviside projection, the optimality-criteria update, checkerboard and mesh-dependence control, and the eigenfrequency-maximisation variant with its localized low-density modes and mass-interpolation fix.
tags:
  - topology-optimization
  - simp
  - optimality-criteria
  - density-filter
  - heaviside-projection
  - eigenfrequency
  - fea
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "x_e, \\tilde x_e, \\hat x_e"
    unit: dimensionless
    description: Element design variable, filtered density and projected (physical) density, each in 0..1
  - symbol: "E_0, E_{\\min}, p"
    unit: "Pa, Pa, dimensionless"
    description: Young's modulus of solid material, small modulus assigned to void, and SIMP penalization exponent
  - symbol: "c, f"
    unit: "J, dimensionless"
    description: Compliance U^T K U = F^T U (twice the strain energy) and prescribed volume fraction V / V_0
  - symbol: "U, F, K, u_e, k_0"
    unit: "m, N, N/m, m, N/m per Pa"
    description: Global displacement, load and stiffness; element displacement vector and element stiffness matrix for unit Young's modulus
  - symbol: "r_{\\min}, H_{ei}"
    unit: "m, m"
    description: Filter radius and cone weight max(0, r_min - centre distance of elements e and i)
  - symbol: "\\beta, \\eta_H"
    unit: dimensionless
    description: Projection sharpness and projection threshold
  - symbol: "m, \\eta, \\lambda"
    unit: "dimensionless, dimensionless, J"
    description: Optimality-criteria move limit, damping exponent and volume-constraint Lagrange multiplier (per unit element volume)
  - symbol: "x_T, p_2"
    unit: dimensionless
    description: Density threshold and exponent of the low-density mass penalization used for eigenfrequency objectives
constants:
  top88_e_min_over_e0_ratio: 1.0e-9
  simp_penalization_exponent_typical_ratio: 3.0
  oc_move_limit_ratio: 0.2
  oc_damping_exponent_ratio: 0.5
  sensitivity_filter_gamma_ratio: 1.0e-3
  heaviside_beta_continuation_max_ratio: 512.0
  eigen_mass_penalty_exponent_ratio: 6.0
  eigen_mass_penalty_threshold_2d_ratio: 0.1
  eigen_mass_penalty_threshold_3d_ratio: 0.02
related_ids:
  - references/numerical_methods/adjoint-eigenvalue-sensitivities
  - references/numerical_methods/eigensolvers-lanczos-shift-invert-subspace
  - references/dynamics/craig-bampton-cms-superelements
  - references/materials_mechanics/fff-orthotropic-laminate-infill
  - materials/aluminum-6061-t6
sources:
  - type: paper
    title: Andreassen, Clausen, Schevenels, Lazarov & Sigmund - Efficient topology optimization in MATLAB using 88 lines of code (preprint of Struct. Multidisc. Optim. 43, 2011)
    url: https://lirias.kuleuven.be/retrieve/225946
    accessed: "2026-11-26"
    notes: Modified SIMP eq. (1) with typical p = 3; problem statement eq. (2); OC update eqs. (3)-(4) with damping 1/2; sensitivities eqs. (5)-(6); sensitivity filter eqs. (7)-(8) with gamma = 1e-3; density filter eqs. (9)-(10); Heaviside filter eqs. (21), (23) and the beta 1 to 512 continuation; statement that both filters suppress checkerboards and give mesh-independent designs with r_min = 0.04 x domain width.
  - type: github
    title: top88.m - 88-line MATLAB topology optimization code (DTU TopOpt group)
    url: https://www.topopt.mek.dtu.dk/-/media/subsites/topopt/apps/dokumenter-og-filer-til-apps/top88.m
    accessed: "2026-11-26"
    notes: Source listing read for E0 = 1, Emin = 1e-9, move = 0.2, the bisection bracket l1 = 0, l2 = 1e9 with relative tolerance 1e-3, the square-root OC update and the stop test change > 0.01.
  - type: paper
    title: Ferrari & Sigmund (2020) - A new generation 99 line Matlab code for compliance topology optimization and its extension to 3D (arXiv 2005.05436)
    url: https://arxiv.org/abs/2005.05436
    accessed: "2026-11-26"
    notes: Threshold (tanh) projection eq. (1) and its derivative eq. (9); filter operator eq. (2); chain rule eq. (8); OC rule eqs. (10)-(11); volume-preserving threshold found by Newton iteration; continuation data structure and the example schedule betaCnt = {250, 16, 25, 2}.
  - type: paper
    title: Sun & Khandelwal (2025) - A cluster mean approach for topology optimization of natural frequencies and bandgaps with simple/multiple eigenfrequencies (arXiv 2501.14910)
    url: https://arxiv.org/abs/2501.14910
    accessed: "2026-11-26"
    notes: Pseudo (localized) eigenmodes in low-density regions under standard SIMP; modified stiffness/mass interpolation eq. (8) with p1 = 3, p2 = 6 and threshold 0.1 (2D, plates) or 0.02 (3D), attributed there to Du & Olhoff (2007) and Pedersen (2000); bound formulation; eigenvalue sensitivity eq. (19); non-differentiability of repeated eigenvalues; MMA used as the optimizer.
  - type: paper
    title: Topology optimization (Wikipedia)
    url: https://en.wikipedia.org/wiki/Topology_optimization
    accessed: "2026-11-26"
    notes: General problem statement, statement that the SIMP penalization introduces non-convexity, and the description of mesh dependency (features become more intricate as the mesh is refined) and filter-based remedies.
  - type: github
    title: PrintSim - fea/topology.py, fea/bracket_designer.py and docs/physics/04_solid_fem_cms_topology.md (local checkout)
    url: https://github.com/Jumpybeetroot/printsim
    accessed: "2026-11-26"
    notes: Read for context only (Hex8 voxel SIMP with cone sensitivity filter, OC update, top-k thresholding and island pruning; the scale-dependence of a fixed OC bisection bracket in SI units). No numeric value in this reference is taken from PrintSim.
updated: "2026-11-26"
---

## Overview

Density-based topology optimisation assigns every finite element a density $x_e \in [0, 1]$ and lets an optimiser distribute a limited amount of material so that a structural objective is extremised. `printsim` uses it to propose bracket and mount geometries on Hex8 voxel grids. This reference collects the standard formulation from the open teaching codes of the DTU group (88-line and 99-line MATLAB codes) and one open paper on eigenfrequency objectives. Bendsøe (1989), Sigmund's original 99-line paper (2001), Bendsøe & Sigmund's monograph, Pedersen (2000) and Du & Olhoff (2007) were not opened; what is attributed to them is as reported by the sources listed. Derivative formulas for eigenvalues and the adjoint argument are in `references/numerical_methods/adjoint-eigenvalue-sensitivities`.

## Governing Equations

### 1. Modified SIMP Interpolation
$$
E_e(\hat x_e) = E_{\min} + \hat x_e^{\,p}\,(E_0 - E_{\min}), \qquad \hat x_e \in [0, 1]
$$
$E_{\min} \ll E_0$ keeps $K$ non-singular (top88: $E_{\min}/E_0 = 10^{-9}$) and $p$ (typically 3) penalises intermediate densities: stiffness per unit mass scales as $\hat x^{\,p-1}$, so grey material is uneconomical. The classical form $E = x^p E_0$ instead bounds $x$ away from zero.

### 2. Minimum-Compliance Problem and Sensitivities
$$
\min_{x}\; c(x) = U^T K U = \sum_{e=1}^{N} E_e(\hat x_e)\, u_e^T k_0 u_e \quad \text{s.t.} \quad K U = F, \qquad \frac{V(\hat x)}{V_0} = \frac{\sum_e v_e \hat x_e}{\sum_e v_e} \le f, \qquad 0 \le x \le 1
$$
Because adding material never increases compliance, the volume constraint is active at the optimum and the update below enforces it as an equality. Sensitivities with respect to the physical densities:
$$
\frac{\partial c}{\partial \hat x_e} = -p\,\hat x_e^{\,p-1}(E_0 - E_{\min})\, u_e^T k_0 u_e \le 0, \qquad \frac{\partial V}{\partial \hat x_e} = v_e
$$
No adjoint solve is needed (compliance is self-adjoint for design-independent loads).

### 3. Filters, Projection, Checkerboards and Mesh Dependence
With cone weights $H_{ei} = \max(0,\, r_{\min} - \Delta(e, i))$ over the neighbourhood $N_e$:
$$
\text{sensitivity filter:}\quad \widehat{\frac{\partial c}{\partial x_e}} = \frac{1}{\max(\gamma, x_e)\sum_{i \in N_e} H_{ei}} \sum_{i \in N_e} H_{ei}\, x_i\, \frac{\partial c}{\partial x_i}, \qquad \gamma = 10^{-3}
$$
The sensitivity filter is a heuristic (physical density = design variable). The density filter instead defines the physical field $\tilde x_e = \sum_{i \in N_e} H_{ei} x_i / \sum_{i \in N_e} H_{ei}$ and is differentiated exactly by the chain rule, $\partial\psi/\partial x_j = \sum_{e \in N_j} \big(H_{je}/\sum_{i \in N_e} H_{ei}\big)\,\partial\psi/\partial\tilde x_e$, for $\psi = c$ and $\psi = V$ alike. A projection sharpens the filtered field: the Guest-type Heaviside filter of the 88-line paper, $\hat x_e = 1 - e^{-\beta\tilde x_e} + \tilde x_e e^{-\beta}$ with derivative $\beta e^{-\beta\tilde x_e} + e^{-\beta}$, or the threshold projection of the 99-line code:
$$
\hat x_e = \frac{\tanh(\beta\eta_H) + \tanh(\beta(\tilde x_e - \eta_H))}{\tanh(\beta\eta_H) + \tanh(\beta(1 - \eta_H))}, \qquad \frac{\partial \hat x_e}{\partial \tilde x_e} = \frac{\beta\,\big(1 - \tanh^2(\beta(\tilde x_e - \eta_H))\big)}{\tanh(\beta\eta_H) + \tanh(\beta(1 - \eta_H))}
$$
$\beta \to 0$ recovers the density filter and $\beta \to \infty$ a step function; the design sensitivity is the projection derivative times the filtered chain rule. Projection is not volume preserving, so either the volume constraint is evaluated on $\hat x$ inside the update or $\eta_H$ is solved (Newton) so that the projected volume equals $f$. $\beta$ is raised by continuation: 1 to 512, doubling every 50 iterations or when the design change drops below 0.01 (88-line paper), or in steps of 2 every 25 iterations up to 16 (a 99-line example).

Without a restriction on the design the discrete problem has no mesh-converged solution: refining the mesh produces ever finer members, and alternating solid/void (checkerboard) patterns appear as a numerical artefact. A filter with $r_{\min}$ fixed in *physical* length imposes a minimum feature scale; with it, refinement only refines the boundary of the same topology. The 88-line paper demonstrates this with $r_{\min} = 0.04 \times$ domain width on three meshes.

### 4. Optimality-Criteria (OC) Update
$$
x_e^{\text{new}} = \min\!\Big(\min(1,\, x_e + m),\; \max\!\big(\max(0,\, x_e - m),\; x_e B_e^{\,\eta}\big)\Big), \qquad B_e = \frac{-\,\partial c/\partial x_e}{\lambda\,\partial V/\partial x_e}
$$
with move limit $m = 0.2$ and damping $\eta = 1/2$ in top88. $\lambda$ is found by bisection so that the updated design meets the volume constraint; at a converged interior element $B_e = 1$. Iteration stops when $\max_e |x_e^{\text{new}} - x_e| \le 0.01$.

### 5. Eigenfrequency Maximisation
For $K(\hat x)\phi_j = \lambda_j M(\hat x)\phi_j$ the non-smooth objective $\max\min_j\lambda_j$ is written in bound form, $\max \beta_b$ subject to $\lambda_j(\hat x) \ge \beta_b$ ($j = 1, \dots, J$) and $V(\hat x)/V_0 \le f$, with $\partial\lambda_j/\partial\hat x_e = \phi_j^T(\partial K/\partial\hat x_e - \lambda_j\,\partial M/\partial\hat x_e)\phi_j$ for simple, mass-normalised modes. Two difficulties are specific to this objective:

- **Localized modes.** With $E \propto \hat x^{\,p}$ and mass $\propto \hat x$, the stiffness-to-mass ratio of a low-density region scales as $\hat x^{\,p-1} \to 0$, so void regions produce spurious low-frequency modes that take over the lowest eigenvalues. The remedy is to penalise mass more strongly than stiffness below a threshold $x_T$ ($p_2 = 6 > p = 3$; $x_T = 0.1$ in 2D, 0.02 in 3D; $c_1$, $c_2$ follow from the $C^1$-continuity condition at $x_T$ stated by the source, their closed forms are derived here):
$$
m_e(\hat x_e) = \rho_s v_e \begin{cases} \hat x_e, & \hat x_e \ge x_T \\ c_1 \hat x_e^{\,p_2} + c_2 \hat x_e^{\,p_2 + 1}, & \hat x_e < x_T \end{cases} \qquad c_1 = p_2\, x_T^{\,1 - p_2}, \quad c_2 = (1 - p_2)\, x_T^{-p_2}
$$
- **Repeated eigenvalues.** Maximising the lowest eigenvalue drives modes together; a repeated eigenvalue is in general only directionally differentiable. Use the cluster treatment in `references/numerical_methods/adjoint-eigenvalue-sensitivities`.

## Assumptions & Valid Domain

- Linear elasticity, small displacements and design-independent loads. Self-weight or inertial (acceleration) loads depend on density and add a load-derivative term to the sensitivity.
- For $p > 1$ the problem is non-convex: the result depends on the starting design, $p$, $r_{\min}$ and the continuation schedule, and is a local optimum at best.
- Intermediate densities are a numerical device. Thresholding a grey design changes both stiffness and volume, so the final 0/1 geometry must be re-analysed.
- SIMP as written is isotropic. Printed (FFF) parts are orthotropic with a weak build direction (`references/materials_mechanics/fff-orthotropic-laminate-infill`); the same interpolation then scales the full orthotropic elasticity matrix.
- The OC update is a heuristic fixed-point scheme for one monotone objective and one volume constraint. Eigenfrequency, stress or multi-constraint problems need a general optimiser; the eigenfrequency source uses the method of moving asymptotes (MMA), which is not covered here.

## Simulation Notes (`printsim` / `kalico`)

- **Void floor:** keep $E_{\min}/E_0$ near $10^{-9}$. At $p = 3$ a floor of $10^{-3}$ makes void as stiff as $\hat x = 0.1$ material, so "empty" voxels carry load and the continuous and thresholded designs diverge.
- **Units:** $B_e$ and $\lambda$ carry the units of $\partial c/\partial x$ (J per unit density). The fixed bracket `l2 = 1e9` in top88 assumes unit modulus and load; in SI units normalise the sensitivities or grow the bracket until the trial volume falls below target.
- **Filter radius in millimetres**, not voxels, if designs are to be comparable across voxel sizes; a radius below one element spacing disables the filter.
- **Passive regions:** bolt bosses, load pads and keep-outs are held at $x = 1$ or $0$ and excluded from the update; count them in the volume constraint, and evaluate compliance, volume and sensitivities on the same physical field $\hat x$.
- Condensing an optimised bracket into a superelement follows `references/dynamics/craig-bampton-cms-superelements`; frequency objectives need the eigen-solve of `references/numerical_methods/eigensolvers-lanczos-shift-invert-subspace`.

## Worked Example

Two-element bar models, values recomputed in Python. Material `materials/aluminum-6061-t6` ($E_0 = 68.9$ GPa); each element is a $10 \times 10 \times 20$ mm bar, $k_0 = E_0 A/L = 344.5$ N/µm; $E_{\min} = 10^{-9}E_0$, $f = 0.5$.
- **Why penalise (bars in parallel, 100 N):** the grey design $x = (0.5, 0.5)$ at $p = 3$ has stiffness $2 \times 0.125\,k_0 = 0.25\,k_0$, $c = F^2/k = 0.1161$ mJ. The 0/1 design $(1, 0)$ with the same volume has $c = 0.0290$ mJ, four times lower; with $p = 1$ both give 0.0290 mJ. The uniform grey design nevertheless satisfies the OC stationarity condition (equal sensitivities) although it is the *worst* point on the constraint line, an elementary instance of the non-convexity.
- **Sensitivity (bars in series, 100 N at the mid node and at the tip, member forces 200 N and 100 N):** $c = \sum_e N_e^2/(k_0 E_e/E_0)$. At $x = (0.5, 0.5)$, $p = 3$: $c = 1.1611$ mJ (solid: 0.1451 mJ), $\partial c/\partial x = (-5.573, -1.393)$ mJ, ratio $4 = (N_1/N_2)^2$; central differences agree to $10^{-11}$ relative.
- **OC step, $p = 1$:** $B_1/B_2 = 4$, so $x \propto \sqrt{B}$ gives $(2/3, 1/3)$ in one step, inside the move limit; $c$ falls from 0.2903 to 0.2612 mJ, the exact optimum (equal strain-energy density).
- **OC step, $p = 3$:** the same update gives $(2/3, 1/3)$ with $\lambda = 3.135$ mJ, but $c$ *rises* to 1.1756 mJ and the next step returns to $(0.5, 0.5)$. For this statically determinate chain $B_e \propto N_e^2/x_e^{\,p+1}$, so $\eta = 1/2$ maps $r = x_1/x_2$ to $2/r$, a 2-cycle. The optimum is $r = (N_1/N_2)^{2/(p+1)} = \sqrt 2$, $x = (0.586, 0.414)$, $c = 0.9861$ mJ (confirmed by a brute-force scan) and is reached in one step with $\eta = 1/(p+1)$. The damping exponent is a heuristic: monitor the compliance history.
- **Filter and projection:** on a 1D row with $r_{\min} = 1.5$ element widths the weights are 1.5 (self) and 0.5 (each neighbour); an alternating 1/0 pattern filters to 0.6/0.4. Threshold projection with $\eta_H = 0.5$ maps 0.6/0.4 to 0.630/0.370 ($\beta = 2$), 0.832/0.168 ($\beta = 8$) and 0.998/0.002 ($\beta = 32$), with slope 1.31, 4.00 and 16.0 at the threshold: a radius of 1.5 elements is too small to hold a length scale once the projection is sharp.
- **Localized modes:** with $p = 3$ and linear mass the local frequency scale $\sqrt{E_e/m_e}$ relative to solid is $\hat x$: 0.1, 0.01 and 0.001 at $\hat x = 0.1$, 0.01, 0.001. With $p_2 = 6$, $x_T = 0.1$: $c_1 = 6\times10^5$, $c_2 = -5\times10^6$; at $\hat x = 0.01$ the mass factor is $5.5\times10^{-7}$ against a stiffness factor $10^{-6}$, frequency scale 1.35, and at $\hat x = 0.001$ it is 41, so void modes leave the low spectrum. At $x_T$ itself the scale is still 0.1.
