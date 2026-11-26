---
id: references/numerical_methods/eigensolvers-lanczos-shift-invert-subspace
schema_version: 1
record_type: reference
domain: numerical_methods
title: Generalized Symmetric Eigensolvers for Modal Analysis (Cholesky Reduction, Shift-and-Invert, Lanczos, Subspace Iteration, Sturm Check, Sign & Ordering Conventions)
summary: How the lowest modes of K phi = lambda M phi are computed - reduction to standard form, the shift-and-invert spectral transformation, Lanczos iteration with loss of orthogonality and reorthogonalisation, subspace iteration, the Sturm-sequence check for missed modes, shifting for rigid-body modes, mass normalisation, and deterministic sign and ordering conventions for ARPACK / scipy eigsh results.
tags:
  - eigensolver
  - lanczos
  - shift-invert
  - subspace-iteration
  - sturm-sequence
  - arpack
  - determinism
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "K, M"
    unit: "N/m, kg"
    description: Symmetric stiffness matrix (positive semi-definite) and mass matrix (positive definite, or semi-definite with massless DOFs)
  - symbol: "\\lambda_i, \\phi_i"
    unit: "rad^2/s^2, kg^-1/2"
    description: Eigenvalue omega_i^2 and mass-normalised eigenvector
  - symbol: "L, C"
    unit: "kg^1/2, 1/s^2"
    description: Cholesky factor of M and the reduced standard-form matrix L^-1 K L^-T
  - symbol: "\\sigma, \\mu, \\theta_i"
    unit: "rad^2/s^2, rad^2/s^2, s^2/rad^2"
    description: Spectral shift (shift-and-invert target), positive rigid-body shift (sigma = -mu), and eigenvalue 1 / (lambda_i - sigma) of the shift-inverted operator
  - symbol: "v_j, \\alpha_j, \\beta_j, T_j"
    unit: "kg^-1/2, s^2, s^2, s^2"
    description: Lanczos vectors, recurrence coefficients and the j x j tridiagonal projection
  - symbol: "p, q, \\epsilon"
    unit: "count, count, dimensionless"
    description: Number of wanted modes, number of iteration vectors in subspace iteration, and floating-point machine precision
constants:
  eigsh_default_ncv_floor_count: 20
  subspace_iteration_extra_vectors_count: 8
  lanczos_semiorthogonality_sqrt_epsilon_ratio: 1.490116e-8
  reorthogonalization_repeat_norm_drop_ratio: 0.7071
related_ids:
  - references/dynamics/modal-analysis-reduced-order-state-space
  - references/dynamics/craig-bampton-cms-superelements
  - references/numerical_methods/adjoint-eigenvalue-sensitivities
  - references/numerical_methods/topology-optimization-simp-oc
  - references/dynamics/time-integration-newmark-hht-generalized-alpha
  - components/hotends/tricorn-long
  - components/belts/gates-2gt-9mm-ll
  - assemblies/toolheads/microwaved-bowden-tricorn-v2
sources:
  - type: paper
    title: SciPy API reference - scipy.sparse.linalg.eigsh
    url: https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.eigsh.html
    accessed: "2026-11-26"
    notes: Wrapper of ARPACK SSEUPD/DSEUPD (implicitly restarted Lanczos); sigma / mode='normal' operator [A - sigma M]^-1 M with w' = 1/(w - sigma); `which` applies to the shifted eigenvalues; M may be semi-definite when sigma is given; v0 default random; ncv default min(n, max(2k+1, 20)) and ncv > 2k recommended; maxiter default 10 n; tol 0 means machine precision; ArpackNoConvergence carries the converged pairs.
  - type: paper
    title: SciPy tutorial - Sparse eigenvalue problems with ARPACK
    url: https://docs.scipy.org/doc/scipy/tutorial/arpack.html
    accessed: "2026-11-26"
    notes: ARPACK needs only matrix-vector products and is better at extremal (large-magnitude) eigenvalues; which='SM' may be slow or fail (example did not converge in 1001 iterations) whereas sigma=0, which='LM' gave the small eigenvalues quickly.
  - type: paper
    title: K. J. Bathe - MIT OpenCourseWare RES.2-002 Finite Element Procedures for Solids and Structures, Lecture 12 (solution methods for frequencies and mode shapes)
    url: https://ocw.mit.edu/courses/res-2-002-finite-element-procedures-for-solids-and-structures-spring-2010/5b721df28448c3445a86f2b73537f52d_MITRES2_002S10_lec12.pdf
    accessed: "2026-11-26"
    notes: Rigid-body shift (K + mu M) phi = (omega^2 + mu) M phi; reduction via M = L L^T; Sturm sequence property (number of negative elements of D in K - mu M = L D L^T equals the number of eigenvalues below mu); subspace iteration steps, starting-subspace condition and the closing Sturm sequence check. The convergence-rate formula on the slide is not legible in the scanned text.
  - type: paper
    title: Bai, Demmel, Dongarra, Ruhe & van der Vorst (eds.) - Templates for the Solution of Algebraic Eigenvalue Problems, SIAM 2000 (online edition)
    url: https://netlib.org/utk/people/JackDongarra/etemplates/book.html
    accessed: "2026-11-26"
    notes: Pages node107 (spectral transformation, inertia of the LDL^T factor counts eigenvalues on each side of the shift), node108-110 (duplicate Ritz values after convergence, full reorthogonalization with the 1/sqrt(2) repeat test, semiorthogonality at sqrt(eps), selective / partial / periodic variants), node163 (Cholesky reduction, advisable when B is well conditioned), node169-171 (Lanczos for the generalized problem, B-orthogonal basis, lambda = sigma + 1/theta, residual estimate, full reorthogonalization advised with shift-invert, singular B), node98-99 (subspace iteration, p = min(2 nev, nev + 8), convergence ratio).
  - type: paper
    title: Lanczos algorithm (Wikipedia)
    url: https://en.wikipedia.org/wiki/Lanczos_algorithm
    accessed: "2026-11-26"
    notes: Three-term recurrence and T = V* A V; orthogonality lost in floating point with spurious eigenvalues; restart variants (implicitly restarted Lanczos in ARPACK, thick restart); random normal starting vector; a start vector depleted of an eigencomponent delays convergence to it.
  - type: github
    title: PrintSim - docs/PHYSICS_AUDIT_2026-11.md item A-07 and fea/sensitivity.py (local checkout)
    url: https://github.com/Jumpybeetroot/printsim
    accessed: "2026-11-26"
    notes: Context for the determinism requirement (eigsh without v0 gave run-to-run sign flips; seeded start vector plus a largest-component sign rule as remedy). The behaviour was re-tested independently for the worked example; no number is taken from PrintSim.
updated: "2026-11-26"
---

## Overview

A printer frame or toolhead model can have anywhere from hundreds of DOFs (beam/shell frames) to many thousands (solid meshes before condensation), but only its lowest modes matter. This reference covers how those modes are extracted reliably and reproducibly; what the modes mean and how they are used is in `references/dynamics/modal-analysis-reduced-order-state-space`, and reduced superelement matrices that feed the same solvers are in `references/dynamics/craig-bampton-cms-superelements`. The ARPACK Users' Guide and the primary papers (Lanczos 1950, Paige 1971, Ericsson & Ruhe 1980, Bathe & Wilson) were not opened; statements follow the open sources listed.

## Governing Equations

### 1. Problem and Reduction to Standard Form
$$
K\phi_i = \lambda_i M\phi_i, \qquad 0 \le \lambda_1 \le \lambda_2 \le \dots, \qquad f_i = \frac{\sqrt{\lambda_i}}{2\pi}
$$
With the Cholesky factor $M = LL^T$ the problem becomes $C y = \lambda y$ with $C = L^{-1} K L^{-T}$ and $\phi = L^{-T} y$. $C$ is symmetric with the same eigenvalues, and orthonormal $y$ give mass-normalised $\phi$. The reduction is advisable when $M$ is well conditioned and is trivial for a lumped (diagonal) mass matrix. Dense solvers on $C$ return all modes and suit small models; for large sparse models only products with, and solves of, the original matrices are used.

### 2. Shift-and-Invert Spectral Transformation
Krylov methods converge first to well-separated extreme eigenvalues, whereas the wanted structural modes are the *smallest*. Iterating instead with
$$
A_\sigma = (K - \sigma M)^{-1} M, \qquad A_\sigma\phi_i = \theta_i\phi_i, \qquad \theta_i = \frac{1}{\lambda_i - \sigma}, \qquad \lambda_i = \sigma + \frac{1}{\theta_i}
$$
maps the eigenvalues nearest the shift $\sigma$ to the largest $|\theta|$. $A_\sigma$ is self-adjoint in the $M$-inner product, so the symmetric Lanczos recurrence applies with $x^T M y$ replacing $x^T y$. One sparse factorisation $K - \sigma M = L_\sigma D L_\sigma^T$ is computed up front and reused for every iteration. In `eigsh` this is `sigma=σ, which='LM'` (default `mode='normal'`); `which` then refers to $\theta$, not $\lambda$.

### 3. Lanczos Iteration
Starting from $v_1$ with $v_1^T M v_1 = 1$, $\beta_0 = 0$:
$$
w = A_\sigma v_j - \beta_{j-1} v_{j-1}, \qquad \alpha_j = v_j^T M w, \qquad w \leftarrow w - \alpha_j v_j, \qquad \beta_j = \sqrt{w^T M w}, \qquad v_{j+1} = w/\beta_j
$$
$$
T_j = V_j^T M A_\sigma V_j = \mathrm{tridiag}(\beta_{k-1}, \alpha_k, \beta_k), \qquad T_j s = \theta s \;\Rightarrow\; \lambda \approx \sigma + 1/\theta, \quad \phi \approx V_j s
$$
A Ritz pair has converged when $|\beta_j s_j/\theta|$ is small ($s_j$ = last component of $s$). $\beta_j = 0$ means the Krylov space is invariant: all of its eigenpairs are exact and nothing outside it can be reached from $v_1$.

**Loss of orthogonality.** The recurrence enforces orthogonality only against the two latest vectors. In floating point, as soon as a Ritz pair converges the new vectors regain components along it and a duplicate ("ghost") copy of that eigenvalue appears in $T_j$. Remedies: full reorthogonalisation ($h = V_j^T M v_{j+1}$, $v_{j+1} \leftarrow v_{j+1} - V_j h$, repeated if the norm falls below $1/\sqrt2$ of its previous value), which is advised with shift-and-invert because few steps are needed; selective, partial or periodic reorthogonalisation that keeps the basis semi-orthogonal to $\sqrt\epsilon$; or restarting with a bounded basis (the implicitly restarted Lanczos method of ARPACK, basis size `ncv`).

### 4. Subspace Iteration
For the $p$ lowest modes iterate with $q > p$ vectors $X_k$:
$$
K\bar X_{k+1} = M X_k, \qquad K_r = \bar X_{k+1}^T K \bar X_{k+1}, \quad M_r = \bar X_{k+1}^T M \bar X_{k+1}, \qquad K_r Q = M_r Q\Lambda, \qquad X_{k+1} = \bar X_{k+1} Q
$$
i.e. simultaneous inverse iteration followed by a Rayleigh–Ritz projection, which also keeps the vectors $M$-orthonormal. The usual choice is $q = \min(2p,\ p + 8)$; mode $i$ converges linearly with ratio $\lambda_i/\lambda_{q+1}$ in the vectors (the dominant-subspace ratio of the sources restated for $K^{-1}M$). The starting subspace must not be $M$-orthogonal to any wanted mode.

### 5. Sturm-Sequence Check
For any shift $\mu$ that is not an eigenvalue, factor
$$
K - \mu M = L_\mu D L_\mu^T \quad\Rightarrow\quad \#\{d_{ii} < 0\} = \#\{\lambda_i < \mu\}
$$
(the factorisation is a congruence, which preserves the numbers of negative and positive eigenvalues; with pivoting $D$ has 1×1 and 2×2 blocks and its negative eigenvalues are counted.) After the solve, factor once just above the highest accepted eigenvalue: the count must equal the number of modes found, otherwise a mode, typically one of a close or repeated pair, has been missed. Two factorisations give the number of modes in a frequency band.

### 6. Rigid-Body Modes
An unconstrained model has $\lambda = 0$ modes and singular $K$, so $\sigma = 0$ cannot be factored. Solve instead $(K + \mu M)\phi = (\lambda + \mu) M\phi$ with $\mu > 0$, i.e. $\sigma = -\mu$; $K + \mu M$ is positive definite and the rigid-body modes return as $\lambda \approx 0$ to round-off.

### 7. Normalisation, Sign and Ordering
Scale each vector to $\phi_i^T M\phi_i = 1$. What remains undetermined:
- **Sign.** $-\phi_i$ is an equally valid eigenvector. Which sign a Krylov solver returns depends on the start vector, and `eigsh` draws a random $v_0$ by default.
- **Repeated eigenvalues.** Any $M$-orthonormal basis of the eigenspace is valid; the returned vectors are an arbitrary rotation of it.
- **Near-repeated eigenvalues.** Vectors are well defined but ill conditioned, and the ascending order of the pair can swap under perturbations of the order of the gap.

A deterministic convention: (a) pass a fixed, seeded, generic start vector; (b) sort explicitly by eigenvalue; (c) flip each vector so that its largest-magnitude component is positive, breaking ties by lowest DOF index among components within a tolerance of the maximum; (d) for clusters closer than a relative tolerance, rotate the cluster basis to fixed reference directions (for example maximise the X participation of the first vector) and treat the cluster as one object downstream.

## Assumptions & Valid Domain

- Real symmetric $K$ and $M$ and undamped modes; non-proportional damping or gyroscopic terms give a quadratic eigenproblem that is not covered. Sign and rotation conventions make results reproducible but do not make the individual vectors of a repeated pair physically meaningful.
- Shift-and-invert needs a direct factorisation; fill-in, not the iteration, limits model size.
- The Sturm count is reliable only for a stable factorisation; a shift at or extremely close to an eigenvalue produces a near-zero pivot.
- With a semi-definite $M$ (massless DOFs) the shift-inverted operator is still usable, but start vectors and iterates must be kept out of the null space of $M$.

## Simulation Notes (`printsim` / `kalico`)

- **Default recipe:** `eigsh(K, k, M=M, sigma=σ, which='LM', v0=fixed)` with $\sigma = 0$ for a grounded model and $\sigma = -\mu$ for a free one; request a few more modes than needed so that a pair straddling the cut-off is not split, then sort and apply the sign rule. Avoid `which='SM'`.
- **Start vector:** a seeded random vector is preferable to a vector of ones, which is exactly the rigid-body translation of a free model (example below) and is $M$-orthogonal to the antisymmetric modes of a symmetric one; in exact arithmetic a mode with $\phi_i^T M v_1 = 0$ never enters the Krylov space.
- **Caching and snapshots:** hash eigenvalues to a tolerance, never raw vectors, unless the convention of section 7 has been applied.
- **Mode tracking across design changes** (sensitivities, optimisation) must use shape correlation within clusters, not index; see `references/numerical_methods/adjoint-eigenvalue-sensitivities`.
- Time-step limits of explicit integration use the *largest* eigenvalue, which `which='LA'` without a shift finds using only products with $K$ and solves with $M$ (`references/dynamics/time-integration-newmark-hht-generalized-alpha`).

## Worked Example

Two-DOF axis model of `references/numerical_methods/adjoint-eigenvalue-sensitivities` (values recomputed in Python): $m_1 = 0.1606$ kg, $m_2 = 0.0314$ kg, $k_2 = 265$ N/mm (`assemblies/toolheads/microwaved-bowden-tricorn-v2`, `components/hotends/tricorn-long`), $k_1 = 102$ N/mm (`components/belts/gates-2gt-9mm-ll`, assumed 1.0 m span); $K = \begin{bmatrix} k_1 + k_2 & -k_2 \\ -k_2 & k_2 \end{bmatrix}$, $M = \mathrm{diag}(m_1, m_2)$.
- **Reduction:** $L = \mathrm{diag}(0.40075, 0.17720)\ \text{kg}^{1/2}$; $C_{11} = (k_1 + k_2)/m_1 = 2.2852\times10^6$, $C_{12} = -k_2/\sqrt{m_1 m_2} = -3.7317\times10^6$, $C_{22} = k_2/m_2 = 8.4395\times10^6\ \text{s}^{-2}$. Its eigenvalues $5.2554\times10^5$ and $1.01991\times10^7$ give 115.38 and 508.28 Hz, and $\phi = L^{-T}y$ are mass-normalised: $\pm(2.2570, 2.4069)$, $\pm(-1.0643, 5.1043)$.
- **Shift-and-invert:** with $\sigma = 0$, $\theta = (1.9028\times10^{-6},\ 9.805\times10^{-8})\ \text{s}^2$, ratio $\theta_2/\theta_1 = \lambda_1/\lambda_2 = 0.0515$. Inverse iteration from a vector of ones gives Rayleigh-quotient errors $2.9\times10^{-5}$, $7.7\times10^{-8}$, $2.0\times10^{-10}$, $5.4\times10^{-13}$, a factor $0.0515^2$ per step. A shift at 100 Hz ($\sigma = 3.948\times10^5$) improves the ratio to 0.0133.
- **Lanczos** on $K^{-1}M$ from $v_1 \propto (1, 1)$: $\alpha_1 = 1.90173\times10^{-6}$, so one step already gives $1/\alpha_1 \to 115.41$ Hz (+0.056 % in $\lambda$); $\beta_1 = 4.3825\times10^{-8}$, $\alpha_2 = 9.9112\times10^{-8}$, and the eigenvalues of $T_2$ reproduce both modes with $\beta_2 \approx 10^{-20}$ (invariant subspace).
- **Sturm check**, pivots $d_1 = k_1 + k_2 - \mu m_1$, $d_2 = k_2 - \mu m_2 - k_2^2/d_1$: at 50 Hz $(+3.51\times10^5, +6.19\times10^4)$, no mode below; at 300 Hz $(-2.04\times10^5, +4.98\times10^5)$, one; at 600 Hz $(-1.92\times10^6, -1.45\times10^5)$, two.
- **Rigid-body mode:** with the belt removed ($k_1 = 0$) $\det K = 0$ and the exact eigenvalues are 0 and $k_2(1/m_1 + 1/m_2) = 1.00896\times10^7$ (505.54 Hz). With $\mu = (2\pi\cdot10\ \text{Hz})^2 = 3948\ \text{s}^{-2}$, $K + \mu M$ has condition number $1.4\times10^3$ and eigenvalues 3948 and $1.00935\times10^7$; subtracting $\mu$ returns $-3\times10^{-10}$ and $1.00896\times10^7$. Starting Lanczos from $(1, 1)$, which is exactly the rigid mode $(1,1)/\sqrt{m_1 + m_2}$, gives $\beta_1 \approx 4\times10^{-20}$: the elastic mode is unreachable from that start vector.
- **Sign rules differ:** "largest component positive" gives $\phi_2 = (-1.0643, +5.1043)$, whereas "positive participation $\phi^T M \mathbf{1}$" flips it ($\phi_2^T M\mathbf{1} = -0.0106$; effective masses 0.19189 and 0.00011 kg, total 0.192). Pick one rule and apply it everywhere.
- **`eigsh` reproducibility** (SciPy 1.18.1, default $v_0$, `sigma=0, which='LM'`): on a 300-DOF fixed-free chain three consecutive calls agreed in the four lowest eigenvalues to $8\times10^{-15}$ relative, but modes 3 and 4 came back with flipped sign in the second call and modes 2 and 4 in the third. On a 12×12 grid Laplacian with a double eigenvalue (0.287204 twice) the pair was returned rotated differently on each call (overlap with the first call $\begin{bmatrix} -0.982 & 0.188 \\ -0.188 & -0.982 \end{bmatrix}$, then $\begin{bmatrix} 0.788 & -0.616 \\ -0.616 & -0.788 \end{bmatrix}$); the Sturm count below 0.3 was 3, confirming the pair. With a fixed `v0` repeated calls were bit-identical in both cases.
