---
id: references/numerical_methods/adjoint-eigenvalue-sensitivities
schema_version: 1
record_type: reference
domain: numerical_methods
title: Design Sensitivities of Structural Models (Eigenvalue & Eigenvector Derivatives, Direct vs. Adjoint Method, Finite-Difference & Complex-Step Verification)
summary: Derivatives of natural frequencies and mode shapes with respect to stiffness and mass parameters for mass-normalised modes, the repeated-eigenvalue caveat, Nelson's method, direct and adjoint sensitivities of static responses with their cost trade-off, self-adjoint compliance, and verification by finite differences and the complex-step method.
tags:
  - sensitivity-analysis
  - adjoint-method
  - eigenvalue-derivative
  - eigenvector-derivative
  - finite-difference
  - complex-step
  - fea
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "K, M"
    unit: "N/m, kg"
    description: Stiffness and mass matrices, both functions of the design parameters
  - symbol: "p"
    unit: parameter dependent
    description: A design parameter (member stiffness, thickness, lumped mass, density variable)
  - symbol: "\\lambda_i, f_i"
    unit: "rad^2/s^2, Hz"
    description: Eigenvalue omega_i^2 and natural frequency of mode i, lambda_i = 4 pi^2 f_i^2
  - symbol: "\\phi_i"
    unit: "kg^-1/2"
    description: Mass-normalised eigenvector, phi_i^T M phi_i = 1
  - symbol: "u, F, g, \\psi"
    unit: "m, N, response unit, response unit per N"
    description: Static displacement and load vectors (K u = F), scalar response g(u, p) such as a nozzle displacement probe q^T u, and adjoint vector solving K psi = (dg/du)^T
  - symbol: "h"
    unit: unit of p
    description: Finite-difference or complex-step perturbation size
  - symbol: "N_p, N_g"
    unit: count
    description: Number of design parameters and number of response functions
constants:
  double_precision_epsilon_ratio: 2.220446e-16
  complex_step_quoted_step_ratio: 1.0e-200
  printsim_fd_check_relative_step_pct: 0.1
related_ids:
  - references/dynamics/modal-analysis-reduced-order-state-space
  - references/numerical_methods/eigensolvers-lanczos-shift-invert-subspace
  - references/numerical_methods/topology-optimization-simp-oc
  - references/dynamics/belt-stiffness-resonance
  - components/hotends/tricorn-long
  - components/belts/gates-2gt-9mm-ll
  - assemblies/toolheads/microwaved-bowden-tricorn-v2
sources:
  - type: paper
    title: S. G. Johnson - Notes on Adjoint Methods for 18.335 (MIT, created 2006, updated 30 April 2021)
    url: https://math.mit.edu/~stevenj/18.336/adjoint.pdf
    accessed: "2026-11-26"
    notes: Direct differentiation of A x = b needs one solve per parameter; adjoint equation A^T lambda = g_x^T and dg/dp = g_p - lambda^T (A_p x - b_p), eq. (1); the adjoint system reuses the factorization and is no harder than the original solve; eigenproblem adjoint eqs. (4)-(7) and the Hellmann-Feynman result; footnote that degenerate eigenvalues need special care.
  - type: paper
    title: Eigenvalue perturbation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Eigenvalue_perturbation
    accessed: "2026-11-26"
    notes: First-order eigenvalue and eigenvector perturbation of K x = lambda M x with M-orthonormal eigenvectors; requirement that eigenvalues be distinct; remark (Rellich) that eigenvectors of a repeated eigenvalue need not vary continuously.
  - type: paper
    title: J. de Leeuw (2025) - Differentiating Generalized Eigenvalues and Eigenvectors (arXiv 2508.09355)
    url: https://arxiv.org/abs/2508.09355
    accessed: "2026-11-26"
    notes: Eigenvector derivative as modal sum, eqs. (11)-(12); singular linear system eq. (16) with general solution eqs. (17)-(19); description of Nelson's method (delete the row and column of the largest eigenvector component) and the citation Nelson (1976), AIAA Journal.
  - type: paper
    title: Sun & Khandelwal (2025) - A cluster mean approach for topology optimization of natural frequencies and bandgaps with simple/multiple eigenfrequencies (arXiv 2501.14910)
    url: https://arxiv.org/abs/2501.14910
    accessed: "2026-11-26"
    notes: Simple-eigenvalue sensitivity eq. (19); repeated eigenvalues are in general only directionally (Gateaux) differentiable; a symmetric function of a complete cluster (e.g. the cluster mean, eq. (20)) is differentiable; relative clustering tolerance 1e-8 used there.
  - type: paper
    title: Numerical differentiation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Numerical_differentiation
    accessed: "2026-11-26"
    notes: Forward and central difference formulas and error orders; step-size trade-off and the sqrt(epsilon) x rule; complex-step formula Im f(x + ih)/h with O(h^2) error and the quoted step 1e-200; attribution to Lyness & Moler (1967), Squire & Trapp (1998), Martins, Sturdza & Alonso (2003).
  - type: github
    title: PrintSim - fea/sensitivity.py and docs/physics/02_modal_adjoint_shaper.md (local checkout)
    url: https://github.com/Jumpybeetroot/printsim
    accessed: "2026-11-26"
    notes: Read for context (static adjoint for nozzle-to-bed displacement, eigenvalue derivatives attributed there to Fox & Kapoor 1968, Euler sum identities, the r x r repeated-root matrix attributed there to Dailey 1989, verification against +/-0.1 % central differences). Fox & Kapoor, Dailey and Nelson's original papers were not opened.
updated: "2026-11-26"
---

## Overview

Design sensitivities answer "how much does this frequency or deflection change if that member is stiffened or that mass removed" without re-solving the model per parameter. `printsim` uses them to rank frame members, panels and lumped masses by Hz per unit change and by share of nozzle compliance, and topology optimisation (`references/numerical_methods/topology-optimization-simp-oc`) needs them for every element. The eigenproblem, mass normalisation and modal superposition themselves are in `references/dynamics/modal-analysis-reduced-order-state-space`. A prime denotes $\partial/\partial p$.

## Governing Equations

### 1. Eigenvalue Derivative (Simple Eigenvalue)
Differentiating $K\phi_i = \lambda_i M\phi_i$ and premultiplying by $\phi_i^T$ removes the unknown $\phi_i'$:
$$
\frac{\partial\lambda_i}{\partial p} = \phi_i^T\big(K' - \lambda_i M'\big)\phi_i \quad (\phi_i^T M\phi_i = 1), \qquad \frac{\partial f_i}{\partial p} = \frac{1}{8\pi^2 f_i}\,\frac{\partial\lambda_i}{\partial p}
$$
Only the mode itself is needed. If $K = \sum_e s_e K_e$ and $M = \sum_e \mu_e M_e$ are linear in stiffness and mass scale factors, then $\partial\lambda_i/\partial\ln s_e = \phi_i^T s_e K_e\phi_i$ (modal strain energy) and $\partial\lambda_i/\partial\ln\mu_e = -\lambda_i\,\phi_i^T\mu_e M_e\phi_i$ (modal kinetic energy), with the sum rules
$$
\sum_e \frac{\partial f_i}{\partial\ln s_e} = +\frac{f_i}{2}, \qquad \sum_e \frac{\partial f_i}{\partial\ln\mu_e} = -\frac{f_i}{2}
$$
which make a cheap implementation check.

### 2. Repeated Eigenvalues
If $\lambda_0$ has multiplicity $r$ with $M$-orthonormal basis $\Phi_R$, the eigensolver returns an arbitrary rotation of $\Phi_R$ and the formula of section 1 applied to a single returned vector is meaningless. The $r$ directional derivatives are the eigenvalues of the $r \times r$ matrix $D_p = \Phi_R^T(K' - \lambda_0 M')\Phi_R$, which is invariant under that rotation up to similarity. The lowest branch $\min_j\lambda_j$ is then only directionally differentiable (different slopes for $\pm\delta p$). A symmetric function of the *complete* cluster is differentiable; for the cluster mean $\partial\bar\lambda/\partial p = \operatorname{tr}(D_p)/r$.

### 3. Eigenvector Derivatives
Modal expansion (needs all modes, or a truncated sum with its truncation error):
$$
\frac{\partial\phi_i}{\partial p} = \sum_{j\ne i}\frac{\phi_j^T\big(K' - \lambda_i M'\big)\phi_i}{\lambda_i - \lambda_j}\,\phi_j \;-\; \tfrac12\big(\phi_i^T M'\phi_i\big)\phi_i
$$
**Nelson's method** needs only mode $i$. The derivative satisfies the singular but consistent system
$$
\big(K - \lambda_i M\big)\,\phi_i' = -\big(K' - \lambda_i M' - \lambda_i' M\big)\phi_i
$$
Write $\phi_i' = v + \gamma\,\phi_i$. Choose the index $k$ of the largest $|\phi_{i,k}|$, set $v_k = 0$ and solve the system with row and column $k$ deleted (non-singular for a simple eigenvalue). The normalisation $\phi_i^T M\phi_i = 1$ then fixes
$$
\gamma = -\phi_i^T M v - \tfrac12\,\phi_i^T M'\phi_i
$$
Both forms have $(\lambda_i - \lambda_j)$ or a near-singular reduced matrix in the denominator: eigenvector derivatives grow without bound as two modes approach each other.

### 4. Static Responses: Direct vs. Adjoint, Self-Adjoint Compliance
For $K u = F$ and a response $g(u, p)$:
$$
\text{direct:}\quad K\,\frac{\partial u}{\partial p_i} = F'_i - K'_i u, \qquad \frac{dg}{dp_i} = \frac{\partial g}{\partial p_i} + \frac{\partial g}{\partial u}\frac{\partial u}{\partial p_i}
$$
$$
\text{adjoint:}\quad K^T\psi = \Big(\frac{\partial g}{\partial u}\Big)^T, \qquad \frac{dg}{dp_i} = \frac{\partial g}{\partial p_i} + \psi^T\big(F'_i - K'_i u\big)
$$
Both reuse the factorisation of $K$. The direct method costs one back-substitution per parameter and then gives every response; the adjoint method costs one per response and then gives every parameter. Use adjoint when $N_g < N_p$ (a few probes, thousands of elements) and direct when $N_p < N_g$ (a few parameters, a full displacement or stress field). For a linear probe $g = q^T u$ the adjoint vector $\psi = K^{-1}q$ is independent of the load case. Compliance $c = F^T u$ is **self-adjoint**: the adjoint equation is $K\psi = F$, so $\psi = u$ and no extra solve is needed:
$$
\frac{dc}{dp} = -u^T K' u + 2\,u^T F'
$$
The second term vanishes for design-independent loads and must be kept for inertial or self-weight loads.

### 5. Finite-Difference and Complex-Step Verification
$$
\frac{g(p + h) - g(p)}{h} = g' + O(h), \qquad \frac{g(p + h) - g(p - h)}{2h} = g' + O(h^2), \qquad \frac{\operatorname{Im}\,g(p + ih)}{h} = g' + O(h^2)
$$
Truncation error falls with $h$ while subtractive round-off grows as $\epsilon|g|/h$, so real-step differences have an optimum step (about $\sqrt\epsilon\,|p|$ for the forward formula when nothing is known about $g$) and limited attainable accuracy. The complex step involves no subtraction, so $h$ can be made tiny and the result is accurate to round-off, provided the whole code path is analytic in $p$ (no `abs`, no real-only solvers).

## Assumptions & Valid Domain

- First-order (linear) information only, for symmetric linear models; with contact or other nonlinearity the adjoint system is that of the linearised state equations. Frequencies vary as the square root of stiffness, so large changes must be re-analysed (example below).
- Sections 1 and 3 require a simple eigenvalue; "nearly repeated" modes have valid but rapidly varying derivatives and ill-conditioned eigenvector derivatives.
- Mode order can swap between the base and perturbed models; finite-difference checks of eigen-quantities must track modes by shape (modal assurance criterion), not by index.
- $K'$ and $M'$ must be the derivatives of what the model actually assembles: plate bending stiffness scales with thickness cubed while membrane stiffness and mass scale linearly, so "thickness" is not a pure stiffness scale factor.

## Simulation Notes (`printsim` / `kalico`)

- **Report log-derivatives** ($\partial f/\partial\ln s_e$ in Hz, i.e. Hz per 100 % change, divide by 100 for Hz per 1 %): they are comparable across members and obey the sum rules of section 1.
- **Nozzle compliance shares:** with $g = q^T u$ (nozzle-to-bed relative displacement) and stiffness scale factors, $\sum_e \partial g/\partial\ln s_e = -g$ for design-independent loads, so $-(\partial g/\partial\ln s_e)/g$ is each member's share of the deflection.
- **Symmetric frames** (equal X and Y modes) must use $D_p$ of section 2; projecting the pair onto an excitation direction gives a deterministic vector but not the derivative of the lowest frequency.
- **Verification recipe:** central differences at a relative step near $10^{-3}$ to $10^{-5}$ (PrintSim's own check uses $\pm0.1\,\%$), plus the sum rules; reserve the complex step for code paths written to accept complex input.
- A frequency sensitivity is also the first-order detuning seen by an input shaper when belt tension or toolhead mass drifts (`references/dynamics/input-shaping-zv-mzv-ei`).

## Worked Example

Illustrative two-DOF axis model, values recomputed in Python. DOF 1 is the toolhead body on the belt, DOF 2 the hot block on the hotend's lateral tip stiffness: total 192.0 g (`assemblies/toolheads/microwaved-bowden-tricorn-v2`) of which $m_2 = 31.4$ g block and $k_2 = 265$ N/mm (`components/hotends/tricorn-long`), so $m_1 = 160.6$ g; $k_1 = 4EA/L = 102$ N/mm from $EA = 25500$ N (`components/belts/gates-2gt-9mm-ll`) and an assumed 1.0 m total span (`references/dynamics/belt-stiffness-resonance`). $K = \begin{bmatrix} k_1 + k_2 & -k_2 \\ -k_2 & k_2 \end{bmatrix}$, $M = \mathrm{diag}(m_1, m_2)$.
- **Modes:** $f = 115.38$ and $508.28$ Hz; $\phi_1 = (2.2570, 2.4069)$, $\phi_2 = (-1.0643, 5.1043)\ \text{kg}^{-1/2}$.
- **Eigenvalue derivatives, mode 1:** $\partial\lambda_1/\partial k_1 = \phi_{11}^2 = 5.094$, $\partial\lambda_1/\partial k_2 = (\phi_{11} - \phi_{21})^2 = 0.02246\ \text{kg}^{-1}$, $\partial\lambda_1/\partial m_2 = -\lambda_1\phi_{21}^2 = -3.044\times10^6\ \text{s}^{-2}\text{kg}^{-1}$.
- **Log form:** $\partial f_1/\partial\ln k_1 = 57.04$ Hz, $\partial f_1/\partial\ln k_2 = 0.65$ Hz (sum $57.69 = f_1/2$); $\partial f_1/\partial\ln m_1 = -47.20$, $\partial f_1/\partial\ln m_2 = -10.49$ Hz (sum $-57.69$). The belt holds 98.9 % of the mode-1 strain energy. For mode 2: $\partial f_2/\partial\ln k_2 = 251.26$, $\partial f_2/\partial\ln k_1 = 2.88$ Hz (sum $254.14 = f_2/2$). Range of validity: $+10\,\%$ belt stiffness gives $+5.70$ Hz by the linear estimate and $+5.56$ Hz exactly; doubling it gives $+57.0$ Hz linear against $+46.8$ Hz exact.
- **Finite differences on $\partial\lambda_1/\partial k_2$ (relative error):** forward $1.0\times10^{-3}$, $1.0\times10^{-5}$, $4\times10^{-6}$, $6.6\times10^{-3}$ at $h/k_2 = 10^{-3}, 10^{-5}, 10^{-8}, 10^{-11}$; central $1.1\times10^{-6}$, $1.7\times10^{-9}$, $2.9\times10^{-6}$ at $10^{-3}, 10^{-5}, 10^{-8}$ and 27 % at $10^{-13}$. Complex step with $h = 10^{-20}$ on the closed-form $\lambda_1(k_2)$: $1.5\times10^{-13}$. With $h = 10^{-200}$ the same NumPy code returned a wrong value because its complex square root returned zero imaginary part for a $10^{-196}$-sized imaginary input (it still worked at $h = 10^{-150}$), so test the step on the actual code path.
- **Eigenvector derivative:** $\partial\phi_1/\partial k_2 = (-1.0172, 4.8784)\times10^{-7}$ from the modal sum, from Nelson's method (pivot DOF 2) and from central differences alike.
- **Static adjoint:** a $10\ \text{m/s}^2$ inertial load $F = (1.606, 0.314)$ N gives $u = (18.82, 20.01)$ µm. For $g = u_2$ the adjoint vector is $\psi = (1/k_1,\ 1/k_1 + 1/k_2) = (9.804, 13.578)$ µm/N, and $\partial g/\partial\ln k_1 = -k_1\psi_1 u_1 = -18.82$ µm, $\partial g/\partial\ln k_2 = -k_2(\psi_2 - \psi_1)(u_2 - u_1) = -1.18$ µm, summing to $-u_2$; the load term gives $\partial g/\partial m_2 = a\,\psi_2 = 0.136$ µm per gram. One adjoint solve produced all three; the series-spring formula $u_2 = a(m_1 + m_2)/k_1 + a m_2/k_2$ confirms each. Compliance: $c = F^T u = 36.51$ µJ; $\partial c/\partial k_1 = -u_1^2 = -3.543\times10^{-10}$ and $\partial c/\partial k_2 = -(u_2 - u_1)^2 = -1.404\times10^{-12}$ J per N/m at fixed load, with $\sum_e k_e\,\partial c/\partial k_e = -c$.
- **Repeated pair:** $K = k I$, $M = m I$ with $m = 0.192$ kg, and a parameter that stiffens X only ($K' = \mathrm{diag}(1, 0)$). The single-vector formula gives 5.208 and 0 $\text{kg}^{-1}$ for the axis-aligned basis but 2.604 for *both* vectors of the equally valid 45° basis; the eigenvalues of $D_p$ are $\{0, 5.208\} = \{0, 1/m\}$ in either basis. The lowest frequency therefore has slope 0 for stiffening and $1/m$ for softening.
