---
id: references/dynamics/belt-tooth-wrap-and-2dof-coupling
schema_version: 1
record_type: reference
domain: dynamics
title: Belt Tooth-Mesh Compliance, Pulley Wrap Bending, 2-DOF Rotor Coupling & Core Shootout
summary: Width-normalized cord crimp, Gerbert/Koyama tooth-flank shear & pulley wrap flexural compliance, 2-DOF rotor-carriage eigenproblem, and Monolith Discord matched-tension 10mm belt core shootout data.
tags:
  - belt
  - stiffness
  - resonance
  - corexy
  - awd
  - aramid
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "q_0"
    unit: N/m
    description: Width-normalized belt line tension T_0 / w
  - symbol: "k_{\\text{tooth}}"
    unit: N/m
    description: Tension-dependent Gerbert tooth-mesh engagement stiffness
  - symbol: "m_{\\text{rot}}, m_{\\text{car}}"
    unit: kg
    description: Reflected motor rotor inertia (J / r^2) and moving carriage + effective belt mass
constants:
  gates_2gt_dynamic_factor_ratio: 1.85
  gates_2gt_tooth_shear_n_per_m_mm: 32934.4
  gates_2gt_seating_floor_s0: 0.76
  gates_2gt_ei_25c_nm2_per_m: 0.0019167
  gates_3gt_tooth_shear_n_per_m_mm: 41378.2
  gates_3gt_seating_floor_s0: 0.32
  gates_3gt_ei_25c_nm2_per_m: 0.0128903
  elatech_at3_tooth_shear_n_per_m_mm: 108743.3
  elatech_at3_seating_floor_s0: 0.05
  elatech_at3_ei_25c_nm2_per_m: 0.0062248
  epdm_dma_small_strain_dynamic_factor_ratio: 1.45
  epdm_dma_120c_modulus_retention_ratio: 0.56
  shootout_gt2_epdm_zv_hz: 113.8
  shootout_gt3_2mgt_zv_hz: 110.6
  shootout_rubber_aramid_zv_hz: 119.4
  shootout_tpu_aramid_zv_hz: 120.4
  shootout_12mm_gt2_epdm_89n_zv_hz: 114.8
  shootout_12mm_gt3_89n_zv_hz: 111.0
  shootout_12mm_gt3_200n_zv_hz: 115.4
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/belt-dynamic-vs-static-stiffness-evidence
  - components/belts/gates-2gt-6mm-ll
  - components/belts/gates-2gt-9mm-ll
  - components/belts/gates-2gt-12mm-ll
  - components/belts/gates-gt3-2mgt-10mm
  - components/belts/gates-gt3-2mgt-12mm
  - components/belts/generic-2gt-6mm-wang2018
  - components/belts/generic-2gt-10mm-rubber-aramid
  - components/belts/generic-2gt-10mm-tpu-aramid
sources:
  - type: paper
    title: Wang, Si, Chadha, Allison & Patterson (2018), Nominal Stiffness of GT-2 Rubber-Fiberglass Timing Belts for Dynamic System Modeling and Design, Robotics 7(4), 75
    url: https://doi.org/10.3390/robotics7040075
    accessed: "2026-11-26"
    notes: "Title and DOI corrected 2026-11-26 from DOI registry metadata (previously a search URL with a paraphrased title). Full text read 2026-11-26 (open access): it reports quasi-static tensile tests of 400 mm and 760 mm GT-2 rubber-fiberglass belts with cubic / quadratic / linear stress-strain fits (Table 1) and models span stiffness as k = C_sp b / L. It contains no dynamic-to-static stiffness factor and no tooth shear or tooth-mesh stiffness, so neither gates_2gt_dynamic_factor_ratio nor gates_2gt_tooth_shear_n_per_m_mm can be traced to it. Its reference 26 is Gerbert et al. (1978), below."
  - type: paper
    title: Gerbert, Jonsson, Persson & Stensson (1978), Load Distribution in Timing Belts, ASME Journal of Mechanical Design 100(2), 208-215
    url: https://doi.org/10.1115/1.3453902
    accessed: "2026-11-26"
    notes: "Replaces (2026-11-26) the former combined entry 'Gerbert (1972/1981) & Koyama (1979), Synchronous Belt Tooth Load Distribution and Flexural Wrap Mechanics', which pointed at a Scholar search. Bibliographic details and DOI taken from Crossref; no Gerbert synchronous-belt tooth-load paper dated 1972 or 1981 was found in Crossref. Closed access — only the registered abstract was read: tooth load and belt tension distribute exponentially along the wrap, governed by the ratio of tooth spring constant to cord spring constant, with the tooth spring constant found by test and by FEM for a steel-cord urethane belt and a glass-cord neoprene belt. No numeric tooth stiffness could be checked."
  - type: paper
    title: Koyama, Kagotani, Shibata & Hoshiro (1979), A Study on Strength of Toothed Belt (2nd Report, Influence of Pitch Difference on Load Distribution), Bulletin of the JSME 22(169), 982-987
    url: https://doi.org/10.1299/jsme1958.22.982
    accessed: "2026-11-26"
    notes: "Added 2026-11-26 (open access on J-STAGE, full text read; DOI and details from Crossref). Tooth-by-tooth load distribution with belt/pulley pitch difference, tooth deflection modelled by an experimentally fitted tooth compliance f(K), plus land friction and cord modulus. Numerical study uses a 19 mm wide belt with tooth compliance varied parametrically from 0.01 to 0.10 mm/kgf (Fig. 11). It does not treat Gates 2GT belts and does not give the 55000 N/m per mm tooth-shear constant. Re-read 2026-11-26: fitted tooth compliance for the 345L075 L-section belts (9.525 mm pitch, 19 mm wide) is 0.03 mm/kgf (polychloroprene) and 0.018 mm/kgf (polyurethane), i.e. 327 and 545 N/mm per tooth, or 17.2 and 28.7 N/mm per tooth per mm of width; compliance is nonlinear in deflection and load concentrates on the first and last meshing teeth. Scaled crudely to a 6 mm 2GT belt with 10 teeth in mesh this gives about 1.0-1.7 kN/mm per pulley, so mesh compliance is a few percent of span compliance."
  - type: paper
    title: "ABS Guidance Notes on the Application of Fiber Rope for Offshore Mooring (2011): dynamic vs quasi-static rope stiffness"
    url: https://www.bsee.gov/sites/bsee.gov/files/tap-technical-assessment-program//661aa.pdf
    accessed: "2026-11-26"
    notes: "Physical analogy only (polyester rope, not glass cord). Dynamic stiffness is 2 to 3 times quasi-static and follows Krd = alpha + beta x mean load + gamma x amplitude + delta x log10(period), with Krd = EA / break strength: it rises linearly with mean load, falls with cyclic amplitude and depends weakly on frequency (lower / upper preliminary-design coefficients alpha 20.3 / 26.0, beta 0.22 / 0.28 per %MBS, gamma -0.33 / -0.42, delta -0.76 / -0.97). ABS attributes it to the amorphous polymer phase, which glass fibre lacks. No measured dynamic-to-static ratio for a glass- or aramid-cord timing belt was found in a 2026-11-26 search, and no paper identifying GT2 belt stiffness in place on a printer or stage reports it against the datasheet value."
  - type: measurement
    title: Monolith Discord Matched-Tension 10mm & 12mm Belt Core Shootout (CloakedWayne — Road to 50k)
    accessed: "2026-11-27"
  - type: paper
    title: Ling et al. (2020), Dynamic Mechanical Properties of EPDM/CSM Timing Belt Compound, IOP Conf. Ser. Mater. Sci. Eng. 770:012029
    url: https://doi.org/10.1088/1757-899X/770/1/012029
    accessed: "2026-11-27"
    notes: "NETZSCH DMA 20-140 C: Tg=56 C, tan delta = 0.060-0.080 across 20-130 C, storage modulus E' drops 44% from ~24.8 MPa (25 C) to ~13.8 MPa (120 C, ~56% retention)."
  - type: paper
    title: Merghache & Hamdi (2021), Experimental and Numerical Study of AT10 Steel-Cord Polyurethane Timing Belt Stiffness and Tooth Compliance
    url: https://doi.org/10.21203/rs.3.rs-389844/v1
    accessed: "2026-11-27"
    notes: "Demonstrates low-load steel-cord stiffening (0-400 N) and radial-load-dependent tangential tooth stiffness k_tooth(Q_y, u)."
  - type: paper
    title: Costello (1997), Theory of Wire Rope (2nd ed., Springer) & Beikmann, Perkins & Ulsoy (1996), Nonlinear Coupled Longitudinal-Transverse Belt Drive Dynamics
    url: https://doi.org/10.1007/978-1-4612-1970-5
    accessed: "2026-11-27"
    notes: "Helical-cord crimp straightening micromechanics and 1:1 / 2:1 parametric longitudinal-transverse span whip coupling."
  - type: cad
    title: PrintSim 3D Tet10 Single-Pitch Timing-Belt Continuum FEA Calibration (data/touchstones/belt_pitch_cell_fea.json)
    url: https://github.com/Jumpybeetroot/printsim/blob/main/data/touchstones/belt_pitch_cell_fea.json
    accessed: "2026-11-27"
    notes: "Conformal Gmsh Tet10 + scikit-fem single-pitch unit-cell FEA for 2GT, 3GT, and AT3 profiles (<1.6% mesh convergence, 1.4e-12% analytical bar EI match)."
updated: "2026-11-30"
---

## Overview

Beyond simple $k = EA / L$ linear-spring theory, real 3D printer belt resonance exhibits tension sensitivity (low-tension drop-off from cord crimp, pulley wrap fillet curvature, and tooth-flank seating) and 2-DOF coupling between reflected motor rotor inertia $m_{\text{rot}} = J_{\text{rotor}} / r_p^2$ and moving carriage mass $m_{\text{car}}$.

## Key Physics Components
1. **Decomposed Belt Modulus:** $EA_{\text{dyn}} = EA_{\text{static}} \times \beta_{\text{dyn}}$ (Gates 2GT / 3GT neoprene-fiberglass uses $\beta_{\text{dyn}} = 1.85$, supported range 1.6–2.0, anchored to controlled same-machine measurements on a 300 mm AWD CoreXY testbed with 10 mm Gates EPDM belts at 89 N: AWD vs 2WD on one day, 178.6 / 114.4 Hz vs 129.0 / 83.2 Hz, and a stepper-current sweep, Y ZV 97.4 → 111.6 Hz from 1 A to 2.8 A).
2. **First-Principles Cord Micromechanics & 3D Tet10 Pitch-Cell FEA (2026-11-27):** Replaces empirical toe/tooth heuristics with Costello helical-cord straightening (matching Wang et al. 2018 0–100 N tangent $EA(T)$ from `11.7 → 22.6 kN`), conformal 3D Tet10 single-pitch FEA tooth-mesh shear & composite ABD bending (`2GT`: `k_t=32,934 N/(m·mm)`, `s0=0.76`, `EI=0.001917 N·m²/m`; `3GT`: `k_t=41,378`, `s0=0.32`, `EI=0.01289`; `AT3`: `k_t=108,743`, `s0=0.05`, `EI=0.006225`), Ling et al. (2020) filled-EPDM DMA (`1.45×` small-strain dynamic factor at 40–150 Hz, `56%` storage modulus retention at 120 °C, $\tan\delta \approx 0.06\text{–}0.08$), and coupled nonlinear harmonic-balance shaker dynamics (unilateral slack-branch unloading + Beikmann–Perkins–Ulsoy 1:1 & 2:1 whip).
3. **2-DOF Rotor–Carriage Eigenproblem:** Coupling electromagnetic motor holding stiffness $k_{\text{em}} = p T_{\text{hold}} / r_p^2$ to $m_{\text{rot}}$ and belt/bracket stiffness $k_{\text{belt}}$ to $m_{\text{car}} + m_{\text{belt,eff}}$ accurately separates 2WD vs. AWD drive resonance and strain-energy shares.

## Source Traceability (2026-11-27 update)

- `gates_2gt_dynamic_factor_ratio: 1.85` is calibrated against controlled same-machine AWD/2WD + stepper-current sweep measurements (supported range `1.6–2.0×`). No published measurement supports it: a 2026-11-28 literature survey found one direct dynamic-versus-static comparison (Manin et al. 2003, 8 mm pitch glass-cord belt, about 34 Hz), which gives a ratio of about 1.0. A 2026-11-30 survey added a weaker Gates GT3 5MGT datapoint (Jung & Ramos 2022: 222 N/mm at 1 Hz and a resonance near 100 Hz, an inferred ratio of about 1.04). The factor is therefore a system calibration rather than a measured belt property (`references/dynamics/belt-dynamic-vs-static-stiffness-evidence`).
- `gates_2gt_tooth_shear_n_per_m_mm: 32934.4`, `gates_3gt_tooth_shear_n_per_m_mm: 41378.2`, `elatech_at3_tooth_shear_n_per_m_mm: 108743.3`, and the corresponding `s0` seating floors and `EI` flexural rigidities come directly from PrintSim's conformal 3D Tet10 single-pitch continuum FEA (`belt_pitch_cell_fea.json`, replacing the earlier unsourced `55,000 N/(m·mm)` heuristic).
- Matched-tension 10 mm and 12 mm belt shootout data (`89 N` and `200 N`) remain community-reported measurements (`CloakedWayne`).

## Empirical 10 mm & 12 mm Belt Core Shootout (`CloakedWayne`, Matched Tension)
| Belt Construction | 150 mm Pluck (Hz) | Measured ZV Shaper (Hz) | Notes |
| :--- | :---: | :---: | :--- |
| **Gates GT2 EPDM 10 mm (Fiberglass, 89 N)** | 283 | **113.8** | Baseline thermally stable 110 °C EPDM body |
| **Gates GT3 2MGT 10 mm (89 N)** | 257 | **110.6** | Softer elastomer lowers in-place stiffness (-2.8% ZV) |
| **Rubber + Aramid (Kevlar) 2GT 10 mm (89 N)** | 266 | **119.4** | ~+5% higher resonance than fiberglass at matched tension |
| **TPU + Aramid (Kevlar) 2GT 10 mm (89 N)** | 277 | **120.4** | Highest ambient frequency, but loses tension at 60–70 °C chamber temps |
| **Gates GT2 EPDM 12 mm (89 N)** | — | **114.8** | MZV 117.4 Hz on Monolith 300 AWD Y-axis |
| **Gates GT3 2MGT 12 mm (89 N → 200 N)** | — | **111.0 → 115.4** | MZV `111.4 → 117.8 Hz` (+5.75% over 2.25× tension) |
| **Steel-Core 2GT** | — | — | Avoided on 20T pulleys/idlers due to rapid reverse-bend wire fatigue |
