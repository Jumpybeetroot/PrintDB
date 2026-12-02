---
schema_version: 1
id: references/materials_mechanics/newmark-composite-beam-rail
record_type: reference
domain: materials_mechanics
title: "Newmark Composite Beam-Rail Shear-Lag & Hollow-Tube Internal Insert Mounting (CF, Ti, Al)"
summary: "Newmark (1951) partial-interaction composite beam bending with bolted linear rails, transformed-section opposite-face backer sandwiches, and 3D Tet10 continuum FEA calibration across 2020 aluminum, Carbonara CF, titanium (20x20x1.2), and aluminum (20x20x2.0) hollow square X-beams with bare, printed PET-CF, and machined Al 6061 inserts."
verification: measured
updated: "2026-12-01"
used_by:
  - printsim
related_ids:
  - components/profiles/carbonara-20x20-cf-xbeam
  - components/profiles/misumi-hfs5-2020
  - components/profiles/ti-tube-20x20x1-2
  - components/profiles/ti-tube-20x20x2
  - components/profiles/al-tube-20x20x2
  - components/profiles/al-tube-20x20x3
  - materials/carbon-fiber-torsional-45-high-tg
  - references/materials_mechanics/gantry-beam-deflection
  - references/materials_mechanics/hertzian-linear-rail-contact
tags:
  - composite-beam
  - newmark
  - carbon-fiber
  - carbonara
  - titanium
  - aluminum
  - hollow-tube
  - linear-rail
  - fea
  - printsim
variables:
  - symbol: "k_s"
    description: "Interfacial bolt-line shear stiffness per fastener pitch spacing"
    unit: "N/m"
  - symbol: "\\gamma_{\\text{Newmark}}"
    description: "Composite shear-lag efficiency (0 = uncoupled sum of EI, 1 = fully bonded Steiner section)"
    unit: "dimensionless"
  - symbol: "k_{rx,\\text{seat}}"
    description: "Local beam-wall / T-slot flange rail-seat roll stiffness under carriage moment"
    unit: "N*m/rad"
  - symbol: "\\eta_{\\text{end,bend}}"
    description: "Hollow-tube bare M5 end-clamp bending stiffness retention vs internal end-insert baseline"
    unit: "dimensionless"
  - symbol: "\\eta_{\\text{end,tor}}"
    description: "Hollow-tube bare M5 end-clamp torsional stiffness retention vs internal end-insert baseline"
    unit: "dimensionless"
constants:
  ks_2020_al_n_per_m: 26000000.0
  ks_carbonara_2wall_n_per_m: 27300000.0
  ks_cf_1wall_1p8mm_n_per_m: 7790000.0
  seat_krx_2020_al_nm_per_rad: 5204.0
  seat_krx_carbonara_2wall_nm_per_rad: 6136.0
  seat_krx_cf_1wall_unilateral_nm_per_rad: 1575.0
  seat_krx_cf_1wall_bilateral_nm_per_rad: 3483.0
  seat_krad_ti_1p2_bare_n_per_um: 103.8
  seat_krad_ti_1p2_2wall_petcf_n_per_um: 307.3
  seat_krx_ti_1p2_bare_nm_per_rad: 7080.0
  seat_krx_ti_1p2_2wall_petcf_nm_per_rad: 11911.0
  seat_krad_al_2p0_bare_n_per_um: 203.8
  seat_krad_al_2p0_2wall_petcf_n_per_um: 392.2
  seat_krx_al_2p0_bare_nm_per_rad: 11612.0
  seat_krx_al_2p0_2wall_petcf_nm_per_rad: 15217.0
  end_clamp_eta_bend_ti_1p2_ratio: 0.895
  end_clamp_eta_tor_ti_1p2_ratio: 0.786
  end_clamp_eta_bend_al_2p0_ratio: 0.916
  end_clamp_eta_tor_al_2p0_ratio: 0.877
  gj_ti_1p2_bare_nm2: 387.6
  gj_ti_1p2_2wall_petcf_nm2: 420.1
  gj_al_2p0_bare_nm2: 370.5
  gj_al_2p0_2wall_petcf_nm2: 390.4
  carbonara_2wall_damping_delta_ratio: 0.006
  polymer_insert_xbeam_loss_factor: 0.012
sources:
  - type: paper
    title: "Newmark, Siess & Viest (1951), Tests and Analysis of Composite Beams with Incomplete Interaction, Proc. Soc. Exp. Stress Anal. 9(1)"
    url: "https://scholar.google.com/scholar?q=Newmark+Siess+Viest+1951+Composite+Beams+Incomplete+Interaction"
    accessed: "2026-11-26"
    notes: "Not opened: no DOI or stable library record was found for this proceedings paper (Crossref search 2026-11-26), so the search URL is left in place. The same solution is reproduced in more detail by the same authors in Illinois Bulletin 396 (next entry), which cites this paper as Proceedings of the Society for Experimental Stress Analysis, Vol. 9, No. 1, 1951."
  - type: paper
    title: "Siess, Viest & Newmark (1952), Studies of Slab and Beam Highway Bridges, Part III — Small-Scale Tests of Shear Connectors and Composite T-Beams, Univ. of Illinois Eng. Exp. Station Bulletin 396 (Appendix — Analysis of Composite T-Beams with Incomplete Interaction)"
    url: "https://www.ideals.illinois.edu/items/4898"
    accessed: "2026-11-26"
    notes: "Added 2026-11-26 (open access, handle 2142/4513; appendix read). Gives Newmark's notation 1/EA = 1/(E_s A_s) + 1/(E_b A_b), sum EI = E_s I_s + E_b I_b, complete-interaction stiffness EI = sum EI + EA z^2, the governing equation (11a) for the interface force F with connector modulus k at spacing s, and the dimensionless parameter C = (s/k) pi^2 EA sum EI / (L^2 EI) (Eq. 13). Supports the E_eff A* definition, the gamma = 0 and gamma = 1 limits, and — by solving Eq. (11a) for a sinusoidal moment — the gamma expression of section 1."
  - type: paper
    title: "Huber & Deix (2021), Comparison of Calculation Methods of Elastic Bonding — Limits of the Gamma Method Using an Example of a Wood-Concrete Composite Floor with Single Loads, Materials 14(23), 7211 (doi 10.3390/ma14237211)"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8658441/"
    accessed: "2026-11-26"
    notes: "Added 2026-11-26 (open access). Section 3.4, Eqs. (21)-(25): Eurocode 5 gamma method, gamma = 1 / (1 + pi^2 E_1 A_1 e' / (l^2 K)) with fastener spacing e' and slip modulus K, and I_eff built from gamma E_1 A_1 a_1^2 + E_2 A_2 a_2^2; states that the gamma value follows from the differential-equation solution for a sinusoidal load and that the method is only exact or satisfactorily accurate for symmetric sinusoidal-type loading. Algebraically identical to the two-part form of section 1."
  - type: measurement
    title: "Carbonara High-Tg Torsion Bench Test (The_Adeo, 100 C & 110 C) & HVFDesigns Controlled Klipper ADXL Swap"
    url: "https://github.com/Brazuka-1/Carbonara_CF_tube"
    accessed: "2026-11-26"
  - type: cad
    title: "PrintSim 3D Tet10 Continuum FEA Benchmark for Hollow Ti, Al, and CF X-Beams (Gmsh + scikit-fem, 29k–50k P2 Tets)"
    url: "https://github.com/Jumpybeetroot/printsim"
    accessed: "2026-12-01"
    notes: "10-case 3D Tet10 (P2) continuum FEA on 380 mm hollow square tubes (Ti-6Al-4V 20x20x1.2, Al 6061-T6 20x20x2.0, Carbonara CF 20x20x1.8) with MGN12R rail, 0.25 mm inter-bolt gap, M5 washer-footprint end-clamp tests, and unilateral compression-only roll lift-off check."
---

## Overview

Bolting a hardened steel linear rail (`MGN12R`, $E \approx 205\ \text{GPa}$) to an aluminum 2020 extrusion or a hollow square tube (carbon fiber, titanium, or aluminum) creates a **partially composite beam**. Real M3 bolts at 25 mm pitch have finite interfacial shear stiffness $k_s$, so composite bending stiffness lies between the uncoupled sum ($EI_1 + EI_2$) and the fully bonded Steiner parallel-axis theorem limit.

## Governing Equations

### 1. Newmark Partial-Interaction Efficiency ($\gamma$)
For a simply-supported composite beam of span $L$ with fastener shear stiffness per unit length $K = k_s / s_{\text{pitch}}$:
$$
\gamma = \frac{1}{1 + \dfrac{\pi^2 E_{\text{eff}} A^*}{K L^2}}, \qquad \frac{1}{E_{\text{eff}} A^*} = \frac{1}{E_1 A_1} + \frac{1}{E_2 A_2}
$$
$$
(EI)_{\text{comp}} = E_1 I_1 + E_2 I_2 + \gamma \, E_{\text{eff}} A^* d_{12}^2
$$
Here $d_{12}$ is the distance between the centroids of the two parts. Checked 2026-11-26: this is the exact solution of Newmark's interface-force equation $F'' - \dfrac{K\,\overline{EI}}{E_{\text{eff}}A^*\,\Sigma EI}\,F = -\dfrac{K\,M\,d_{12}}{\Sigma EI}$ (with $\Sigma EI = E_1 I_1 + E_2 I_2$, $\overline{EI} = \Sigma EI + E_{\text{eff}}A^* d_{12}^2$) for a sinusoidal bending moment on a simply-supported span, and it is algebraically identical to the two-part Eurocode 5 Annex B "gamma method". For single point loads or eccentric load positions the single-$\gamma$ form is only an approximation (Huber & Deix 2021).

### 2. 3D Tet10 Continuum FEA Calibration Results

#### A. Carbonara CF & HFS5-2020 Aluminum Extrusion (268k-DOF Orthotropic Tet10)
Reproducible multi-material Tet10 P2 continuum FEA (`PrintSim scripts/calibrate_xbeam_3d_fea.py`, `1.10%` mesh convergence) established mounting parameters:
- **Carbonara 20x20 CF with Two-Wall Clamped Internal Inserts** (`7 mm` 100%-infill annealed PET-CF/PC-CF inserts every `25 mm` + `31 mm` M5 end inserts + M3x28 Grade 5 Ti bolts): $k_s = 27.3\ \text{MN/m}$, local rail-seat roll stiffness $k_{rx,\text{seat}} = 6{,}136\ \text{N}\cdot\text{m/rad}$ (**beating HFS5-2020 Al** at $5{,}204\ \text{N}\cdot\text{m/rad}$), `+14%` closed-box corner torsion transfer, and strain-energy-weighted polymer-insert loss factor $\eta_{\text{ins}} = 0.012$ on the X-beam.
- **Bare Single-Wall CF (1.8 mm wall, no internal inserts)**: $k_s = 7.79\ \text{MN/m}$, hollow-end crush knockdowns ($\eta_{\text{end,bend}} = 0.829$, $\eta_{\text{end,tor}} = 0.671$ at 25 °C, degrading further near epoxy $T_g$). Re-testing with **unilateral compression-only contact** under roll moment (tension edge lifts off) lowers local roll-seat stiffness by **−55%** from $3{,}483 \to 1{,}575\ \text{N}\cdot\text{m/rad}$ (and radial from $62.7 \to 29.6\ \text{N}/\mu\text{m}$).
- **HFS5-2020 Aluminum Extrusion**: $k_s = 26.0\ \text{MN/m}$, $k_{rx,\text{seat}} = 5{,}204\ \text{N}\cdot\text{m/rad}$.

#### B. Hollow Titanium (`20x20x1.2`) & Aluminum (`20x20x2.0`) Square Tubes (2026-12-01 Tet10 FEA)
Isotropic hollow metal tubes behave markedly differently from orthotropic CF laminates and must not inherit CF end-crush or `+14%` closed-box torsion boosts:
- **Titanium Ti-6Al-4V 20x20x1.2 mm + MGN12R**:
  - M5 washer-footprint end-clamp retention (bare vs. internal end inserts + M5 standoffs): $\eta_{\text{end,bend}} = \mathbf{0.895}$, $\eta_{\text{end,tor}} = \mathbf{0.786}$.
  - Global diaphragm torsion $GJ$: $387.6 \to 420.1\ \text{N}\cdot\text{m}^2$ (`+8.4%` total including rail bolt coupling; `~+4%` anti-lozenging box boost).
  - Local rail-seat stiffness: radial $103.8 \to 307.3\ \text{N}/\mu\text{m}$ (`3.0x`), roll $7{,}080 \to 11{,}911\ \text{N}\cdot\text{m/rad}$ (`1.68x`).
- **Aluminum 6061-T6 20x20x2.0 mm + MGN12R**:
  - M5 washer-footprint end-clamp retention: $\eta_{\text{end,bend}} = \mathbf{0.916}$, $\eta_{\text{end,tor}} = \mathbf{0.877}$.
  - Global diaphragm torsion $GJ$: $370.5 \to 390.4\ \text{N}\cdot\text{m}^2$ (`+5.4%` total; `~+4%` anti-lozenging box boost).
  - Local rail-seat stiffness: radial $203.8 \to 392.2\ \text{N}/\mu\text{m}$ (`1.92x`), roll $11{,}612 \to 15{,}217\ \text{N}\cdot\text{m/rad}$ (`1.31x`).
- **Printed PET-CF vs. Machined Al 6061 Inserts (`metal_inserts`)**: Printed PET-CF inserts inside metal tubes still soften with `pet_cf_printed` $E(T)$ in heated chambers (`75–100 °C`), whereas machined 6061-T6 aluminum internal nut-bars + M5 end-plugs (`14 + 48·L` g ≈ 32 g on a 300 mm gantry) eliminate high-temp creep and maximize local rail-seat roll/radial stiffness at a ~21 g moving-mass trade-off.

### 3. Empirical Validation (Carbonara Bench & ADXL)
- **Thermal Torsion Bench (`The_Adeo`, 20 cm tube, 10.0 N·m off-axis load)**: `+2.4 deg` at ambient, `+2.4 deg` after 10 hours at `100 C` (`100%` retention), and `+2.6 deg` after 2 hours at `110 C` (`92.3%` retention; `125 C` onset $T_g$).
- **Controlled ADXL345 Swap (`HVFDesigns`, 2020 + milled joints -> Carbonara)**: Y-axis $\omega_0 = 61.2 \to 65.8\ \text{Hz}$ (`+7.5%`), $\zeta = 0.044 \to 0.063$ (`+43%`); X-axis $\omega_0 = 84.2 \to 88.8\ \text{Hz}$ (`+5.5%`), $\zeta = 0.034 \to 0.041$ (`+21%`).
