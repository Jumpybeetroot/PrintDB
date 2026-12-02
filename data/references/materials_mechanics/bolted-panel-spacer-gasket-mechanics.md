---
schema_version: 1
id: references/materials_mechanics/bolted-panel-spacer-gasket-mechanics
record_type: reference
domain: materials_mechanics
title: Frame-to-Panel Structural Spacer, Soft Gasket & Bolt Standoff Mechanics
verification: calculated
updated: "2026-12-01"
used_by:
  - printsim
tags:
  - panels
  - gasket
  - spacer
  - standoff
  - bolted-joint
  - damping
  - gent-lindley
  - huth
  - printsim
summary: >
  Analytical and FEA interface mechanics for structural enclosure panels spaced off T-slot extrusions
  via cranked-down soft gaskets (EPDM foam, PU foam, 60A silicone, rubberized cork), continuous rigid
  strips (Alu, G10/FR4, steel, brass, POM, printed), or discrete M5 cylindrical bolt standoffs.
related_ids:
  - materials/g10-fr4-sheet
  - materials/acetal-pom-delrin
  - materials/epdm-closed-cell-foam
  - materials/pu-foam-gasket
  - materials/silicone-rubber-60a
  - materials/rubberized-cork-gasket
  - references/materials_mechanics/bolted-joint-preload-stiffness
sources:
  - title: Gent, A. N. & Lindley, P. B. (1959) — Compression of Bonded Rubber Blocks (Proc. IMechE 173)
    type: paper
    url: https://doi.org/10.1243/PIME_PROC_1959_173_022_02
    accessed: "2026-12-01"
    notes: "Confined elastomer normal modulus E_conf = E_0 * (1 + 2 * k_shape * S^2) with shape factor S = w / (2 * t_eff)."
  - title: Huth, H. (1986) — Influence of Fastener Flexibility on the Prediction of Load Transfer and Fatigue Life (ASTM STP 927)
    type: paper
    url: https://www.astm.org/stp927-eb.html
    accessed: "2026-12-01"
    notes: "Single-shear bolted fastener flexibility and two-interface series compliance for continuous spacer strips and standoffs."
  - title: ASTM D1056 (Closed-Cell EPDM), Rogers PORON 4701-30 (PU Foam), ASTM F104 F225000 (Nitrile-Bonded Cork)
    type: datasheet
    url: https://www.astm.org/d1056-20.html
    accessed: "2026-12-01"
    notes: "Material compression limits, densification ratios, shear/normal moduli, and viscoelastic loss factors."
constants:
  pu_foam_max_compression_ratio: 0.75
  epdm_foam_max_compression_ratio: 0.65
  rubberized_cork_max_compression_ratio: 0.40
  silicone_60a_max_compression_ratio: 0.35
  pu_foam_loss_factor: 0.34
  epdm_foam_loss_factor: 0.30
  rubberized_cork_loss_factor: 0.26
  silicone_60a_loss_factor: 0.22
  m5_standoff_od_mm: 10.0
  m5_standoff_id_mm: 5.2
  panel_bolt_pitch_mm: 85.0
  continuous_strip_newmark_gamma_base: 0.30
variables:
  - symbol: t_eff
    description: Effective compressed gap between extrusion outer face and panel inner face
    unit: m
  - symbol: S
    description: Gent-Lindley strip shape factor w_strip / (2 * t_eff)
    unit: dimensionless
  - symbol: E_conf
    description: Confined compressive modulus under bolted clamping
    unit: Pa
  - symbol: eta_loss
    description: Viscoelastic interface loss factor for modal damping
    unit: dimensionless
---

## Overview

When structural enclosure panels are spaced off T-slot aluminum extrusions, three distinct physical regimes govern perimeter stiffness, eccentric composite action, modal damping, and thermal isolation (`src/printsim/fea/shell_mitc4.py:bolted_panel_spacer_mechanics`):

1. **Cranked-Down Soft Gaskets (`soft_gasket`)**: Effective gap $t_{\text{eff}} = \max(t_{\text{nom}}(1 - \epsilon_{\text{eff}}),\, 0.25\text{ mm})$ with material-specific compression caps (PU foam 75%, EPDM foam 65%, rubberized cork 40%, solid 60A silicone 35%). Normal and rotational clamping follow Gent–Lindley shape-factor confinement $E_{\text{conf}} = E_0 \cdot f_{\text{dens}} \cdot (1 + 2 k_{\text{shape}} S^2)$. In-plane shear combines elastomer strip shear with Timoshenko clamped-guided M5 bolt-shank bending in series with Huth bearing and clearance-hole micro-slip, adding viscoelastic interface damping ($\eta = 0.22\text{--}0.34$).
2. **Continuous Rigid Spacer Strips (`continuous_strip`)**: Full-width strips (Alu 6061, G10/FR4, steel, brass, Acetal/POM, printed ABS/PA12-CF) carry two bolted faying interfaces in series, through-thickness $E_z / G_{xz}$ (orthotropic G10/FR4 $E_z \approx 0.425 E$), widened VDI 2230 pressure cones, and conservative Newmark partial-composite extrusion stiffening ($\gamma = 0.30\,\eta_{\text{clamp}}$).
3. **Discrete Bolt Standoffs (`bolt_standoffs`)**: Cylindrical M5 standoffs (10 mm OD, 5.2 mm ID at 85 mm pitch) act as short Timoshenko stub columns in parallel with M5 bolt shanks and in series with two discrete contact interfaces, with narrow rocking fulcrum ($0.35\,d_{\text{od}}$), higher local annular bending stress, minimal mass, and an open perimeter thermal air gap.

In all active modes, MITC4 shell nodes shift outward to $d_c = \tfrac{1}{2}b_{\text{frame}} + t_{\text{eff}} + \tfrac{1}{2}t_{\text{panel}}$, engaging the exact eccentric parallel-axis Steiner lever-arm in `fastener_spring_matrices()`.
