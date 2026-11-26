---
id: references/numerical_methods/multi-objective-pareto-nsga2-bayesian
schema_version: 1
record_type: reference
domain: numerical_methods
title: Multi-Objective Design Optimization (Pareto Dominance, Weighted Sum, Epsilon-Constraint, NSGA-II, Hypervolume, Bayesian Optimization with Expected Improvement)
summary: Pareto dominance and fronts, weighted-sum scalarisation and why it misses non-convex parts of a front, the epsilon-constraint method, NSGA-II (fast non-dominated sort, crowding distance, elitist loop, constrained domination), the hypervolume indicator, and Bayesian optimisation with a Gaussian-process surrogate and the expected-improvement acquisition function.
tags:
  - multi-objective
  - pareto
  - nsga2
  - hypervolume
  - bayesian-optimization
  - gaussian-process
  - expected-improvement
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "x, X, f_i(x), k"
    unit: "design dependent, design dependent, objective dependent, count"
    description: Design vector, feasible design set, objective functions (all written as minimisation) and their number
  - symbol: "w_i, \\varepsilon_i"
    unit: "per objective unit, objective unit"
    description: Scalarisation weights and epsilon-constraint bounds
  - symbol: "N, M, n_p, S_p, d_i"
    unit: "count, count, count, set, dimensionless"
    description: NSGA-II population size and number of objectives (notation of Deb et al.); domination count, dominated set and crowding distance of a member
  - symbol: "r"
    unit: objective units
    description: Hypervolume reference point, dominated by every point being scored
  - symbol: "\\mu_n(x), \\sigma_n(x), f_{\\min}"
    unit: objective unit
    description: Gaussian-process posterior mean and standard deviation after n evaluations, and best (lowest) objective value observed so far
  - symbol: "\\Phi, \\varphi"
    unit: dimensionless
    description: Standard normal cumulative distribution and density
constants:
  pymoo_nsga2_default_population_count: 100
  bayesopt_typical_max_dimension_count: 20
  gp_covariance_diagonal_jitter_ratio: 1.0e-6
related_ids:
  - references/numerical_methods/topology-optimization-simp-oc
  - references/numerical_methods/adjoint-eigenvalue-sensitivities
  - references/electromechanical/stepper-torque-bemf
  - components/motors/ldo-42sth40-1684ac
  - components/motors/ldo-42sth48-2504ac
  - components/motors/ldo-42sth48-2804ah
  - components/motors/ldo-42sth60-2004ah
  - components/motors/ldo-42sth60-3004ac
  - components/motors/moons-ms17hd6p420i-04
  - components/motors/stepperonline-17hs19-2504s
sources:
  - type: paper
    title: Deb, Pratap, Agarwal & Meyarivan (2002) - A Fast and Elitist Multiobjective Genetic Algorithm NSGA-II, IEEE Trans. Evolutionary Computation 6(2), 182-197 (course-hosted copy)
    url: https://www.cse.unr.edu/~sushil/class/gas/papers/nsga2.pdf
    accessed: "2026-11-26"
    notes: Fast non-dominated sort with domination count and dominated set, O(M N^2) against O(M N^3); crowding-distance assignment (boundary points infinite, normalised neighbour differences summed over objectives); crowded-comparison operator; main loop on the combined population of size 2N; binary tournament, SBX and polynomial mutation; constrained-domination definition. Numeric operator settings of the paper's experiments were not legible in the extracted text and are not quoted.
  - type: paper
    title: Multi-objective optimization (Wikipedia)
    url: https://en.wikipedia.org/wiki/Multi-objective_optimization
    accessed: "2026-11-26"
    notes: Problem statement, Pareto dominance (two conditions), Pareto front, ideal and nadir vectors; linear scalarisation finds only supported solutions on the convex hull of the objective set; epsilon-constraint formulation; evolutionary methods do not guarantee Pareto optimality; ParEGO and expected hypervolume improvement as surrogate-based multi-objective methods.
  - type: paper
    title: pymoo documentation - NSGA-II
    url: https://pymoo.org/algorithms/moo/nsga2.html
    accessed: "2026-11-26"
    notes: Front-by-front survival with crowding distance (Manhattan distance in objective space, extreme points infinite) on the split front; binary tournament by rank then crowding distance; NSGA2 class defaults (pop_size 100, SBX crossover, polynomial mutation, rank-and-crowding survival).
  - type: paper
    title: pymoo documentation - Performance indicators
    url: https://pymoo.org/misc/indicators.html
    accessed: "2026-11-26"
    notes: Hypervolume is the area/volume dominated by the solution set with respect to a reference point, needs only that reference point (GD and IGD need a target set) and is maximised.
  - type: paper
    title: P. I. Frazier (2018) - A Tutorial on Bayesian Optimization (arXiv 1807.02811)
    url: https://arxiv.org/abs/1807.02811
    accessed: "2026-11-26"
    notes: Scope (expensive derivative-free objectives, typically d <= 20, continuous domains), Algorithm 1, Gaussian-process posterior eq. (3), power-exponential and Matern kernels, the 1e-6 diagonal jitter, expected-improvement definition eq. (7) and attribution to Mockus and to Jones et al. (EGO). The tutorial is written for maximisation; as read from the extracted PDF text, its printed closed form eq. (8) matches the definition only where the posterior mean does not exceed the incumbent, so the closed form used here was re-derived from eq. (7) and checked by numerical quadrature.
  - type: github
    title: PrintSim - engine/pareto.py and engine/optimizer.py (local checkout)
    url: https://github.com/Jumpybeetroot/printsim
    accessed: "2026-11-26"
    notes: Read for context only (integer-gene hardware design space, pymoo NSGA-II with a NumPy fallback, seeded mutation hill-climb on a scalar score). No numeric value is taken from PrintSim.
updated: "2026-11-26"
---

## Overview

Printer design trades conflicting goals: acceleration against rigidity, mass and cost. There is then no single best design but a set of non-dominated compromises, and the job of the optimiser is to expose that set. `printsim` explores a discrete hardware design space with NSGA-II and also offers a scalar-score search. This reference gives the definitions and algorithms behind both and the surrogate-based alternative for expensive evaluations. Zitzler & Thiele's hypervolume papers, Jones et al. (1998) and Mockus were not opened.

## Governing Equations

### 1. Problem and Pareto Dominance
$$
\min_{x \in X}\ \big(f_1(x), \dots, f_k(x)\big), \qquad k \ge 2
$$
(maximised quantities enter with a minus sign). Design $a$ **dominates** $b$, written $a \prec b$, when
$$
f_i(a) \le f_i(b)\ \ \forall i \qquad \text{and} \qquad f_j(a) < f_j(b)\ \text{for at least one } j
$$
A design is Pareto optimal if no feasible design dominates it; the image of all such designs is the Pareto front. The ideal point $z^*$ (per-objective minima over the front) and the nadir point $z^{\text{nad}}$ (per-objective maxima over the front) bound it and give the usual normalisation $\tilde f_i = (f_i - z_i^*)/(z_i^{\text{nad}} - z_i^*)$.

### 2. Weighted-Sum Scalarisation
$$
\min_{x \in X}\ \sum_{i=1}^{k} w_i f_i(x), \qquad w_i > 0
$$
Each weight vector yields one point. A minimiser lies where a hyperplane with normal $w$ supports the attainable objective set, so only *supported* points (on the convex hull of that set) can ever be returned: where the front is non-convex no choice of weights reaches it. Weights also carry the units and scales of the objectives, so normalise first.

### 3. ε-Constraint Method
Minimise one objective, $\min_{x \in X} f_j(x)$, subject to $f_i(x) \le \varepsilon_i$ for all $i \ne j$. Sweeping the bounds $\varepsilon_i$ traces the front including its non-convex parts, at the price of one constrained solve per point.

### 4. NSGA-II
**Fast non-dominated sort.** For every member $p$ compute the domination count $n_p$ (how many members dominate $p$) and the set $S_p$ it dominates, $O(MN^2)$ comparisons. Members with $n_p = 0$ form front $F_1$; removing them (decrementing $n_q$ for $q \in S_p$) exposes $F_2$, and so on. **Crowding distance** within a front, per objective $m$ sorted in ascending order:
$$
d_{\text{first}} = d_{\text{last}} = \infty, \qquad d_i \mathrel{+}= \frac{f_m^{(i+1)} - f_m^{(i-1)}}{f_m^{\max} - f_m^{\min}}
$$
Here $f_m^{\max} - f_m^{\min}$ is the range of objective $m$ (taken over the front being processed in the worked example below and in PrintSim's fallback implementation). **Crowded comparison.** $i$ is preferred to $j$ if $\text{rank}_i < \text{rank}_j$, or the ranks are equal and $d_i > d_j$. **Main loop.** Parents $P_t$ and offspring $Q_t$ (each $N$) are merged into $R_t$ of size $2N$ and sorted. $P_{t+1}$ is filled front by front; the first front that does not fit is truncated by descending crowding distance. $Q_{t+1}$ is produced by binary tournament (crowded comparison), crossover and mutation. Because parents compete with offspring the scheme is elitist: a design that is still non-dominated is lost only to crowding truncation. **Constraints.** $a$ constrained-dominates $b$ if $a$ is feasible and $b$ is not; or both are infeasible and $a$ has the smaller total violation; or both are feasible and $a \prec b$.

### 5. Hypervolume Indicator
For an approximation set $A$ and a reference point $r$ dominated by all of $A$:
$$
HV(A; r) = \operatorname{vol}\Big(\bigcup_{a \in A}\ [a_1, r_1] \times \dots \times [a_k, r_k]\Big)
$$
For $k = 2$, with the non-dominated points sorted by ascending $f_1$ and $a_2^{(0)} \equiv r_2$:
$$
HV = \sum_{i} \big(r_1 - a_1^{(i)}\big)\big(a_2^{(i-1)} - a_2^{(i)}\big)
$$
Larger is better. It needs no knowledge of the true front, and a dominated point contributes nothing; its value depends on $r$ and on objective scaling.

### 6. Bayesian Optimisation (Gaussian Process + Expected Improvement)
For an expensive scalar objective, model $f$ as a Gaussian process with prior mean $\mu_0$ and kernel $\Sigma_0$. After noise-free evaluations $y = f(x_{1:n})$, with $K = \Sigma_0(x_{1:n}, x_{1:n})$ and $\kappa(x) = \Sigma_0(x_{1:n}, x)$:
$$
\mu_n(x) = \mu_0(x) + \kappa(x)^T K^{-1}\big(y - \mu_0(x_{1:n})\big), \qquad \sigma_n^2(x) = \Sigma_0(x, x) - \kappa(x)^T K^{-1}\kappa(x)
$$
Common kernels are the Gaussian $\Sigma_0(x, x') = \alpha_0\exp\!\big(-\sum_i \alpha_i (x_i - x_i')^2\big)$ and the Matérn family. Expected improvement for minimisation:
$$
EI_n(x) = \mathbb{E}\big[\max(f_{\min} - f(x),\, 0)\big] = (f_{\min} - \mu_n)\,\Phi(z) + \sigma_n\,\varphi(z), \qquad z = \frac{f_{\min} - \mu_n(x)}{\sigma_n(x)}
$$
and $EI_n = 0$ where $\sigma_n = 0$ (already-evaluated points). The loop: evaluate a space-filling initial design; fit the process; evaluate $f$ at $\arg\max EI_n$; repeat until the budget is spent. Multi-objective variants scalarise the objectives with varying weights (ParEGO) or use the expected hypervolume improvement over the current front as acquisition.

## Assumptions & Valid Domain

- Dominance depends only on the ordering of each objective; weighted sums, crowding distance and hypervolume depend on scaling, normalisation range or reference point.
- NSGA-II is a population heuristic: the returned set is non-dominated among evaluated designs, with no guarantee of Pareto optimality. Results depend on seed, population size and generations.
- Dominance compares like with like only if every candidate's objectives are evaluated under the same reference conditions (same load case, same acceleration, same temperature).
- Bayesian optimisation as described targets continuous domains of fewer than about 20 dimensions and evaluations costing minutes to hours; catalogue (categorical) variables and thousands of cheap evaluations are outside that domain.
- The expected-improvement closed form assumes noise-free observations and a Gaussian posterior; with noisy objectives $f_{\min}$ is itself uncertain.

## Simulation Notes (`printsim` / `kalico`)

- **Discrete hardware genes:** `printsim` encodes each design as integers indexing catalogues (frame profile, bracing, panels, beam, belts, motors, ...) and runs pymoo NSGA-II with rounding repair. Put the exactly encoded baseline design in the initial population: elitism then removes it only if it is dominated or crowded out, and every comparison against it is like for like. pymoo's own default population is 100; smaller populations trade front resolution for run time. Fix the random seed and deduplicate designs before sorting; duplicates waste population slots and distort the crowding distances of their neighbours.
- **A scalar composite score** (weighted sum) or a hill-climb on it returns one supported point per weight set and cannot see unsupported compromises (example below); use it for a quick single recommendation, not to map trade-offs.
- **Convergence monitor:** hypervolume of the first front per generation, with a fixed reference point and fixed normalisation.
- **When one evaluation takes minutes** (a full FEA), a surrogate-based search over the continuous parameters fits the stated domain of Bayesian optimisation, with NSGA-II kept for cheap catalogue sweeps. Where gradients are available (`references/numerical_methods/adjoint-eigenvalue-sensitivities`), ε-constraint problems can be solved with a gradient-based optimiser instead.

## Worked Example

Seven NEMA 17 motor records as candidates, minimising rotor inertia $J$ and maximising holding torque $T$ (values from the records, checked in Python). The example illustrates the algorithms only; holding torque is not torque at speed (`references/electromechanical/stepper-torque-bemf`). Candidates $(J\ \text{g·cm}^2,\ T\ \text{N·m})$: A `components/motors/ldo-42sth40-1684ac` (53.0, 0.45); F `components/motors/stepperonline-17hs19-2504s` (68.0, 0.60); C `components/motors/moons-ms17hd6p420i-04` (82.0, 0.67); B `components/motors/ldo-42sth48-2504ac` (84.5, 0.55); G `components/motors/ldo-42sth48-2804ah` (84.5, 0.42); D `components/motors/ldo-42sth60-2004ah` (102.0, 0.83); E `components/motors/ldo-42sth60-3004ac` (102.0, 0.90).
- **Non-dominated sort:** domination counts are 0 for A, F, C, E, 1 for D (dominated by E, which has the same inertia and more torque), 2 for B (by F and C) and 4 for G (by A, F, C and B). Fronts: $F_1 = \{A, F, C, E\}$, $F_2 = \{B, D\}$, $F_3 = \{G\}$.
- **Crowding distance in $F_1$** (ranges 49 g·cm² and 0.45 N·m): A and E infinite; F $= 29/49 + 0.22/0.45 = 1.081$; C $= 34/49 + 0.30/0.45 = 1.361$. If one member had to go, F would be dropped.
- **Weighted sum** on objectives normalised to $[0, 1]$, weight $w$ on inertia and $1 - w$ on torque: E wins for $w < 0.474$, F for $0.474 < w < 0.505$, A above. C is never selected although it is Pareto optimal: the chord from F to E passes through $T = 0.724$ N·m at $J = 82$, above C's 0.67, so C lies in a non-convex part of the front.
- **ε-constraint:** maximise $T$ subject to $J \le 85$ g·cm² returns C; with $J \le 70$ it returns F.
- **Hypervolume** with reference point $r = (130\ \text{g·cm}^2,\ 0.40\ \text{N·m})$: $77 \times 0.05 + 62 \times 0.15 + 48 \times 0.07 + 28 \times 0.23 = 22.95$ g·cm²·N·m, 59.6 % of the $77 \times 0.50$ box between the ideal point and $r$. Exclusive contributions: A 0.75, F 2.10, C 1.40, E 6.44; B, D and G add nothing.
- **Expected improvement** (separate one-variable toy, objective in arbitrary units): observations $f(0) = 0.30$, $f(1) = 0.20$, prior mean 0.25, Gaussian kernel with $\alpha_0 = 0.05^2$, $\alpha_1 = 2$, so $f_{\min} = 0.20$ and the two points correlate by $e^{-2} = 0.135$. At $x = 0.5$ both cross-correlations are $e^{-0.5} = 0.607$, giving $\mu = 0.250$, $\sigma = 0.05\sqrt{1 - 2(0.607)^2/1.135} = 0.0297$, $z = -1.69$, $EI = 5.6\times10^{-4}$. At $x = 1.5$: $\mu = 0.2156$, $\sigma = 0.0396$, $z = -0.39$, $EI = 9.2\times10^{-3}$; at $x = 2$: $EI = 5.4\times10^{-3}$; far from the data ($\mu = 0.25$, $\sigma = 0.05$, $z = -1$): $4.2\times10^{-3}$; at the sampled points $EI = 0$. The next evaluation among these goes to $x = 1.5$, just beyond the better observation. Each value matches numerical integration of the definition.
