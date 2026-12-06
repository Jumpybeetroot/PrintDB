---
id: references/dynamics/capstan-cable-drive-mechanics
schema_version: 1
record_type: reference
domain: dynamics
title: Capstan Cable, Wire-Rope & Two-Stage Reducer Drive Mechanics
summary: First-principles stiffness, traction, bending-fatigue, helical-drum fleet angle, and two-stage speed-reducer equations for wire-rope, braided-fiber, and metal-band capstan drives.
tags:
  - capstan
  - wire-rope
  - tungsten
  - dyneema
  - vectran
  - reducer
  - stiffness
  - traction
  - fatigue
  - printsim
verification: datasheet
updated: "2026-12-05"
used_by:
  - printsim
variables:
  - symbol: "EA"
    unit: N
    description: Effective axial tensile rigidity of cable, wire rope, or metal band
  - symbol: "D_{\\text{eff}}"
    unit: m
    description: Effective pitch diameter at cable centerline (D_drum + d_cable)
  - symbol: "\\mu"
    unit: dimensionless
    description: Coulomb friction coefficient between cable and capstan drum groove
  - symbol: "\\theta_{\\text{wrap}}"
    unit: rad
    description: Total wrap angle on the capstan drum (2*pi*N_turns)
  - symbol: "k_{\\text{capstan}}"
    unit: N/m
    description: Werkmeister-Slocum wrap-arc elastic/micro-slip coupling stiffness per capstan drum
  - symbol: "F_{\\text{slip}}"
    unit: N
    description: Euler-Eytelwein friction capstan maximum tangential drive force before slip
  - symbol: "\\sigma_b"
    unit: Pa
    description: Drucker-Tachau outer-wire bending stress over sheave (E_w * d_w / D)
  - symbol: "\\alpha_{\\text{fleet}}"
    unit: rad
    description: Helical drum fleet angle between drum wrap translation and nearest fairlead/sheave
  - symbol: "N_{\\text{red}}"
    unit: dimensionless
    description: Two-stage capstan speed-reducer transmission ratio (D_out + d_1) / (D_in + d_1)
constants:
  steel_wire_modulus_pa: 193000000000.0
  tungsten_wire_modulus_pa: 405000000000.0
  wire_rope_7x19_min_d_over_d_ratio: 25.0
  wire_rope_7x49_min_d_over_d_ratio: 18.0
  wire_rope_7x7_min_d_over_d_ratio: 35.0
  fiber_braid_min_d_over_d_ratio: 10.0
  grooved_drum_max_fleet_angle_deg: 2.0
  smooth_drum_max_fleet_angle_deg: 1.5
  capstan_v_groove_half_angle_deg: 30.0
  steel_on_aluminum_friction_ratio: 0.18
  steel_on_steel_friction_ratio: 0.16
  uhmwpe_on_aluminum_friction_ratio: 0.10
  vectran_on_aluminum_friction_ratio: 0.18
  tungsten_cte_per_k: 4.5e-06
  stainless_304_cte_per_k: 1.65e-05
  uhmwpe_cte_per_k: -1.2e-05
  vectran_cte_per_k: -4.8e-06
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - components/belts/belt-tech-301ss-10mm
  - components/belts/belt-tech-301ss-12mm
  - components/belts/sava-ss304-7x19-0-8mm
  - components/belts/sava-ss304-7x19-1-2mm
  - components/belts/sava-tungsten-7x19-0-61mm
  - components/belts/sava-tungsten-7x19-0-91mm
  - components/belts/sava-tungsten-7x49-1-2mm
  - components/belts/marlow-dyneema-sk99-1-0mm
  - components/belts/dsm-dyneema-dm20-1-2mm
  - components/belts/kuraray-vectran-lcp-1-0mm
sources:
  - type: paper
    title: Werkmeister & Slocum (2007), Theoretical and experimental determination of capstan drive stiffness, Precision Engineering 31(1), 55-67
    url: https://doi.org/10.1016/j.precisioneng.2006.03.001
    accessed: "2026-12-05"
    notes: Analytical wrap-arc tension decay and micro-slip compliance model for preloaded cable and metal-band capstan drives.
  - type: paper
    title: Townsend & Salisbury (1988), The efficiency limit of belt and cable drives, ASME J. Mechanisms, Transmissions, and Automation in Design 110(3), 303-307
    url: https://doi.org/10.1115/1.3267462
    accessed: "2026-12-05"
    notes: First-principles cable bending-hysteresis and bearing loss efficiency for capstan transmissions.
  - type: paper
    title: Costello (1997), Theory of Wire Rope (2nd ed., Springer)
    url: https://doi.org/10.1007/978-1-4612-1970-5
    accessed: "2026-12-05"
    notes: Helical strand axial stiffness reduction, constructional stretch, and individual-wire flexural rigidity EI for 7x7/7x19 wire ropes.
  - type: datasheet
    title: Carl Stahl Sava Industries Miniature Cable & Pulley Engineering Design Guide
    url: https://www.savacable.com/
    accessed: "2026-12-05"
    notes: Minimum pulley D/d guidelines (25:1 for 7x19, 18:1 for 7x49, 40:1 for 7x7), 7x19 304 SS and miniature tungsten cable specifications, and groove geometry rules.
  - type: datasheet
    title: Marlow Ropes Kiteline Race SK99 & Liros D-Pro Technical Data Sheets
    url: https://www.marlowropes.com/
    accessed: "2026-12-05"
    notes: 12-strand UHMWPE (Dyneema SK78/SK99/DM20) braided line mass, breaking load, and working elastic elongation (0.51% at 10% MBL).
---

# Capstan Cable, Wire-Rope & Two-Stage Reducer Drive Mechanics

## 1. Effective Pitch Diameter & Kinematic Scaling
A cable of nominal outer diameter $d$ wound on a capstan drum of groove-root diameter $D_{\text{drum}}$ runs on centerline pitch diameter
$$D_{\text{eff}} = D_{\text{drum}} + d, \qquad R_{\text{eff}} = \frac{D_{\text{eff}}}{2}.$$

For a **two-stage capstan speed reducer** coupling a motor-shaft input pinion ($D_1$) to a driven output drum ($D_2$) via a stage-1 cable of diameter $d_1$:
$$N_{\text{red}} = \frac{D_2 + d_1}{D_1 + d_1}, \qquad R_{\text{eff,motor}} = \frac{R_{\text{drive}}}{N_{\text{red}}}.$$

## 2. Euler–Eytelwein Capstan Traction & Clamp Relief
For a symmetrically preloaded loop at static tension $T_0$ transmitting drive force $F = T_{\text{tight}} - T_{\text{slack}}$ over friction wrap angle $\theta = 2\pi N_{\text{turns}}$ with effective friction $\mu_{\text{eff}}$ ($\mu_{\text{eff}} = \mu / \sin(\beta/2)$ in a V-groove of included angle $\beta$):
- **Friction-wrapped capstan slip limit** ($T_{\text{tight}}/T_{\text{slack}} \le e^{\mu_{\text{eff}}\theta}$):
  $$F_{\text{slip}} = 2 T_0 \frac{e^{\mu_{\text{eff}}\theta} - 1}{e^{\mu_{\text{eff}}\theta} + 1} = 2 T_0 \tanh\!\left(\frac{\mu_{\text{eff}}\theta}{2}\right).$$
- **Pinned / clamped capstan drum**: macro-slip is prevented mechanically; dead wraps ($\theta_{\text{dead}}$) reduce the residual load seen by the anchor screw/pin to
  $$T_{\text{clamp}} = T_{\text{tight}}\,e^{-\mu_{\text{eff}}\theta_{\text{dead}}}.$$

## 3. Werkmeister–Slocum (2007) Wrap-Arc Compliance
Unlike rubber timing belts (Gerbert tooth shear), capstan cables have zero elastomer tooth compliance but exhibit elastic extension along the wrapped contact arc as tension decays exponentially by $e^{-\mu_{\text{eff}}\phi}$ into the drum:
$$C_{\text{wrap}} = \int_0^{\theta_{\text{wrap}}} \frac{e^{-\mu_{\text{eff}}\phi}}{EA}\,R_{\text{eff}}\,d\phi = \frac{R_{\text{eff}}}{\mu_{\text{eff}}\,EA}\left(1 - e^{-\mu_{\text{eff}}\theta_{\text{wrap}}}\right), \qquad k_{\text{capstan}} = \frac{1}{C_{\text{wrap}}}.$$
Limits: as $\mu_{\text{eff}} \to 0$, $C_{\text{wrap}} \to R_{\text{eff}}\theta_{\text{wrap}}/EA$; as $\mu_{\text{eff}} \to \infty$ (rigid clamp at tangent), $k_{\text{capstan}} \to \infty$.

## 4. Bending Fatigue & Helical Drum Fleet Angle
- **Outer-wire bending stress** over a sheave or drum of diameter $D$:
  $$\sigma_b = E_w \frac{d_w}{D}$$
  with outer filament diameter $d_w \approx d/15$ (7x19), $d/25$ (7x49), $d/9$ (7x7).
- **Helical drum axial travel & fleet angle** over linear stroke $S$ with groove pitch $p_g \ge 1.15\,d$:
  $$\Delta z_{\text{drum}} = \frac{S}{\pi D_{\text{eff}}}\,p_g, \qquad \alpha_{\text{fleet}} = \arctan\!\left(\frac{\Delta z_{\text{drum}}/2}{L_{\text{lead}}}\right).$$
  Keep $\alpha_{\text{fleet}} \le 2.0^\circ$ on grooved drums ($\le 1.5^\circ$ smooth) unless using a translating drum.

## 5. Two-Stage Capstan Reducer Stiffness & Inertia
With $n_c \in \{1, 2\}$ opposing stage-1 cable spans of free length $L_1$, axial stiffness $EA_1$, and pinion/drum wrap compliances $C_{w1}, C_{w2}$:
$$K_{\theta,\text{stage1}} = \frac{n_c\,R_{2,\text{eff}}^2}{L_1 / EA_1 + C_{w1} + C_{w2}}, \qquad k_{\text{reducer,lin}} = \frac{K_{\theta,\text{stage1}}}{R_{\text{drive}}^2}.$$
Reflected rotational inertia at the linear axis:
$$m_{\text{rot}} = \frac{J_{\text{rotor}} + J_{\text{pinion}}}{(R_{\text{drive}}/N_{\text{red}})^2} + \frac{J_{\text{stage2\_drum}} + J_{\text{drive\_drum}}}{R_{\text{drive}}^2}.$$
