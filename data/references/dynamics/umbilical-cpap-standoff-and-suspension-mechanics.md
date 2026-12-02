---
schema_version: 1
id: references/dynamics/umbilical-cpap-standoff-and-suspension-mechanics
record_type: reference
domain: dynamics
title: "Umbilical Harnesses, Corrugated CPAP Hoses, Overhead Suspensions & Toolhead Board Standoff Mechanics"
summary: "Structural beam, bending-fatigue, sliding rear-grommet, PUG/PG7 gland clamping, overhead suspension inertia offload & tether pull, integrated strain-relief cantilever flex, and multi-standoff PCB mounting mechanics for 3D printer toolheads."
verification: calculated
updated: "2026-12-01"
used_by:
  - printsim
related_ids:
  - references/dynamics/toolhead-board-umbilical-and-issue-dynamics
  - references/fluid_cooling/blower-types-specific-speed-compressibility
  - components/boards/ldo-nitehawk-36
  - components/boards/btt-ebb36-v1-2
  - components/boards/btt-ebb42-v1-2
  - components/fans/ws7040-24-v200-cpap
  - materials/aluminum-6061-t6
tags:
  - umbilical
  - cpap-hose
  - pug-gland
  - pg7-gland
  - strain-relief
  - suspension
  - nitinol
  - piano-wire
  - toolhead-board
  - standoffs
  - printsim
variables:
  - symbol: "EI"
    description: "Effective flexural rigidity of umbilical sheath, CPAP hose, or support spine"
    unit: "N*m^2"
  - symbol: "\\mu"
    description: "Conduit linear mass density"
    unit: "kg/m"
  - symbol: "R_{\\text{bend}}"
    description: "Local bend radius of the routed conduit"
    unit: "m"
  - symbol: "\\sigma_{\\text{vm}}"
    description: "Outer-fiber Von Mises bending and shear stress in conduit jacket or bellows wall"
    unit: "MPa"
  - symbol: "k_{\\text{slide}}"
    description: "Axial sliding compliance of the rear bulkhead grommet pass-through"
    unit: "N/m"
  - symbol: "T_{\\text{susp}}"
    description: "Upward mid-span tension applied by an overhead retractor, bungee, or flex boom"
    unit: "N"
constants:
  badge_retractor_moving_mass_factor: 0.62
  badge_retractor_stiffness_n_per_m: 28.0
  badge_retractor_tension_n: 0.85
  badge_retractor_whip_damping_factor: 0.35
  bungee_cord_moving_mass_factor: 0.64
  bungee_cord_stiffness_n_per_m: 38.0
  bungee_cord_tension_n: 0.65
  bungee_cord_whip_damping_factor: 0.30
  can_umbilical_linear_mass_kg_per_m: 0.032
  can_umbilical_min_bend_radius_mm: 24.0
  can_umbilical_outer_diameter_mm: 5.5
  can_umbilical_sheath_ei_nm2: 0.0018
  can_umbilical_whip_damping_ratio: 0.004
  cpap_15mm_hose_ei_nm2: 0.012
  cpap_15mm_linear_mass_kg_per_m: 0.062
  cpap_15mm_min_bend_radius_mm: 45.0
  cpap_15mm_outer_diameter_mm: 19.0
  cpap_15mm_wall_thickness_mm: 0.55
  cpap_18mm_hose_ei_nm2: 0.022
  cpap_18mm_linear_mass_kg_per_m: 0.088
  cpap_18mm_min_bend_radius_mm: 55.0
  cpap_18mm_outer_diameter_mm: 23.0
  flex_boom_moving_mass_factor: 0.58
  flex_boom_stiffness_n_per_m: 55.0
  flex_boom_tension_n: 1.1
  flex_boom_whip_damping_factor: 0.38
  nema14_36mm_standoff_half_pitch_mm: 21.925
  nema17_42mm_standoff_half_pitch_mm: 15.5
  nitinol_1_2mm_support_ei_delta_nm2: 0.0085
  nitinol_wire_moving_mass_factor: 0.82
  nitinol_wire_whip_damping_factor: 0.55
  pg7_gland_moving_mass_factor: 0.88
  pg7_gland_stiffness_bonus_n_per_mm: 16.0
  pg7_gland_whip_damping_factor: 0.68
  piano_wire_1_5mm_support_ei_delta_nm2: 0.024
  piano_wire_moving_mass_factor: 0.80
  piano_wire_whip_damping_factor: 0.50
  pug_gland_moving_mass_factor: 0.90
  pug_gland_stiffness_bonus_n_per_mm: 10.0
  pug_gland_whip_damping_factor: 0.72
  rear_grommet_axial_slide_stiffness_n_per_m: 45.0
  standard_loom_linear_mass_kg_per_m: 0.068
  standard_loom_min_bend_radius_mm: 35.0
  standard_loom_outer_diameter_mm: 8.5
  standard_loom_sheath_ei_nm2: 0.0055
  usb_umbilical_linear_mass_kg_per_m: 0.048
  usb_umbilical_min_bend_radius_mm: 32.0
  usb_umbilical_outer_diameter_mm: 7.0
  usb_umbilical_sheath_ei_nm2: 0.0045
  usb_umbilical_whip_damping_ratio: 0.005
sources:
  - title: "BTT EBB36 / EBB42 v1.2 Hardware Manual & Mounting Dimensions (NEMA14 43.85 mm / NEMA17 31x31 mm)"
    type: datasheet
    url: "https://github.com/bigtreetech/EBB"
    accessed: "2026-12-01"
    notes: "NEMA14 36 mm round stepper rear bolt spacing 43.85 mm (+/-21.925 mm, 2x M3); NEMA17 42 mm square bolt spacing 31.0x31.0 mm (+/-15.5 mm, 4x M3)."
  - title: "LDO Nitehawk-36 Documentation — Braided USB+24V Umbilical Cable & PUG Strain Relief"
    type: datasheet
    url: "https://docs.ldomotors.com/en/Toolboard/nitehawk-36"
    accessed: "2026-12-01"
    notes: "Overmolded braided USB + 24V umbilical (~7.0 mm OD, ~48 g/m, ~28 g moving mass) with top-entry strain relief and PUG / Nitinol wire support."
  - title: "ASTM A228 Music Spring Quality Steel Wire & Superelastic NiTi (Nitinol) Elastic Modulus Reference"
    type: paper
    url: "https://www.matweb.com/"
    accessed: "2026-12-01"
    notes: "ASTM A228 spring steel E ~ 207 GPa (1.5 mm wire I = 2.48e-13 m^4 -> EI ~ 0.024-0.051 N*m^2 with braided-sleeve slip); austenite NiTi E ~ 75 GPa (1.2 mm wire EI ~ 0.0076-0.0085 N*m^2)."
  - title: "Voron StealthBurner CW2 & Parametric Umbilical Gland (PUG) / PG7 Cable Gland CAD Datums"
    type: cad
    url: "https://github.com/VoronDesign/Voron-Stealthburner"
    accessed: "2026-12-01"
    notes: "CW2 integrated rear strain-relief tower sits at [-0.6, 13.4, 107.3] mm from Port-0 (-8.4 mm Y shift on StealthBurner Tap); PUG printed collet adds ~10 N/mm root clamping stiffness, threaded PG7 gland with spiral boot adds ~16 N/mm."
---

# Umbilical Harnesses, Corrugated CPAP Hoses, Overhead Suspensions & Toolhead Board Standoff Mechanics

## 1. Conduit Mechanical Properties

| Conduit Type | OD (mm) | Linear Mass $\mu$ (kg/m) | Flexural Rigidity $EI$ ($\text{N}\cdot\text{m}^2$) | Min Bend Radius (mm) | Viscoelastic $\zeta$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `can_umbilical` (4-wire silicone CAN) | 5.5 | 0.032 | 0.0018 | 24 | 0.004 |
| `usb_umbilical` (braided USB + 24V) | 7.0 | 0.048 | 0.0045 | 32 | 0.005 |
| `standard` (multi-conductor loom) | 8.5 | 0.068 | 0.0055 | 35 | 0.005 |
| `cpap_15mm` (15 mm ID HT bellows) | 19.0 | 0.062 | 0.0120 | 45 | 0.005 |
| `cpap_18mm` (18 mm ID std bellows) | 23.0 | 0.088 | 0.0220 | 55 | 0.007 |

## 2. Thin-Wall Jacket / Bellows Bending Stress & Sliding Rear Grommet

For braided cables and thin-wall corrugated CPAP hoses, solid-rod section modulus $I/r_o = \frac{\pi}{4} r_o^3$ severely underpredicts outer-fiber stress. Using thin-wall section modulus $Z_{\text{wall}} = \pi r_o^2 t_{\text{wall}}$ ($t_{\text{wall}} \approx 0.55\text{ mm}$ for corrugated CPAP bellows, $1.1\text{ mm}$ for braided cable jackets) plus static arch curvature stress gives:

$$\sigma_{\text{axial+bend}} = \frac{|N|}{A_{\text{wall}}} + \frac{M_{\max}}{Z_{\text{wall}}} + E_{\text{wall}} \frac{r_{\text{fiber}}}{R_{\text{bend}}}$$

At the bulkhead grommet (node $N-1$), transverse DOFs are fixed to the frame ($k_{\perp} \approx 2\times 10^5\text{ N/m}$) while the axial DOF along the gland axis slides smoothly ($k_{\text{slide}} \approx 45\text{ N/m}$) so cable travel extends/retracts without artificial axial membrane locking.

## 3. Compliant Flex Strain-Relief Mast, Integrated CAD Towers & PUG/PG7 Glands

Both standalone slotted-flex board-mount masts (~30 mm tall) and integrated printed CAD strain-relief towers (e.g., Voron CW2 rear tower at `[-0.6, 13.4, 107.3] mm` from Port-0, or `-8.4 mm` Y on StealthBurner Tap) deform transversely under cable pull with the Euler-Bernoulli cantilever shape function:

$$\phi(u) = \frac{1}{2} u^2 (3 - u), \quad u \in [0, 1]$$

- **PUG (Parametric Umbilical Gland)**: Printed hex collet & tapered strain relief at toolhead exit and frame bulkhead; boosts root clamping stiffness by $+10\text{ N/mm}$, enforces $\ge 72^\circ$ launch elevation, and reduces gravity sag to $0.55\times$.
- **PG7 Cable Gland**: Threaded nylon/brass hex gland with ribbed flexible spiral boot; boosts root clamping stiffness by $+16\text{ N/mm}$, enforces $\ge 78^\circ$ launch elevation, and reduces gravity sag to $0.42\times$.

## 4. Overhead Suspension Inertia Offload, Gravity-Overcoming Pull & Input Shaper Impact

| Support / Suspension | Moving Mass Factor | Parasitic Whip $\zeta$ Factor | Tension $T$ (N) | Vertical $k_z$ (N/m) |
| :--- | :---: | :---: | :---: | :---: |
| `none` (unsupported loop) | 1.00 | 1.00 | — | — |
| `pug` / `pg7_gland` | 0.90 / 0.88 | 0.72 / 0.68 | — | — |
| `nitinol_wire` / `piano_wire` | 0.82 / 0.80 | 0.55 / 0.50 | — | — |
| `badge_retractor` | 0.62 | 0.35 | 0.85 | 28.0 |
| `bungee_cord` | 0.64 | 0.30 | 0.65 | 38.0 |
| `flex_boom` | 0.58 | 0.38 | 1.10 | 55.0 |

Because overhead suspensions carry ~36–42% of the mid-span umbilical inertia on the stationary frame and suppress uncontrolled whip broadening, they strictly **raise** effective axis resonance frequency and **improve** Klipper input-shaper max acceleration compared to an unsupported floppy loop. Active upward/lateral tension ($0.65\text{–}1.10\text{ N}$) overcomes cable gravity ($0.25\text{–}0.45\text{ N}$) and pulls the mid-span cable toward the (user-movable, including tall-topper) mount anchor within the cable's physical reach length.

## 5. Toolhead Board Multi-Standoff Mounts

- **36 mm NEMA14 boards** (`generic_board_36`, EBB36, Nitehawk-36): 2× M3 standoffs at $x = \pm 21.925\text{ mm}$.
- **42 mm NEMA17 boards** (`generic_board_42`, EBB42): 4× M3 standoffs at $(x, z) = (\pm 15.5, \pm 15.5)\text{ mm}$.
- Printed ABS/ASA standoffs experience chamber-temperature modulus softening and orthotropic layer knockdown, whereas 5.5 mm AF brass / 6061-T6 hex standoffs maintain high pitch/flap stiffness and lower stress.
