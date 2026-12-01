---
id: references/dynamics/axially-moving-belt-span-flapping
schema_version: 1
record_type: reference
domain: dynamics
title: Sideways Flapping of a Moving Belt Span (Axially Moving String and Beam)
summary: "A free belt span between two pulleys flaps sideways like a string under tension, modified by belt speed and bending stiffness. With sine shapes, w = sum q_m sin(m pi x / l), the axially moving string with bending gives q_m'' + (4v/l) G q' + (2v'/l) G q + omega_m^2 q = forcing, omega_m^2 = (T/mu - v^2)(m pi/l)^2 + (EI/mu)(m pi/l)^4, G_mn = 2mn/(m^2 - n^2) for m+n odd; the fundamental of the moving string is f1 = (1/2l) c (1 - v^2/c^2), c = sqrt(T/mu). Wickert & Mote (1990) set out the gyroscopic theory of axially moving continua; Kong & Parker (2004) add belt bending stiffness and belt-pulley coupling. Used by PrintSim's time-domain belt drive simulator (2026-11-30)."
tags:
  - belt
  - span
  - transverse-vibration
  - axially-moving
  - gyroscopic
  - string
  - galerkin
  - corexy
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "w(x, t)"
    unit: m
    description: Sideways displacement of the span from its straight chord, x along the span from its upstream end
  - symbol: "l"
    unit: m
    description: Straight (tangent-to-tangent) span length
  - symbol: "T"
    unit: N
    description: Span tension
  - symbol: "\\mu"
    unit: kg/m
    description: Belt mass per length
  - symbol: "EI"
    unit: N*m^2
    description: Belt flexural rigidity (PrintSim uses its Tet10 value, 1.15e-5 N*m^2 for 6 mm 2GT; not measured)
  - symbol: "v"
    unit: m/s
    description: Belt speed through the span (transport speed)
  - symbol: "c"
    unit: m/s
    description: Transverse wave speed sqrt(T / mu)
  - symbol: "q_m"
    unit: m
    description: Amplitude of the m-th sine shape sin(m pi x / l)
  - symbol: "G_{mn}"
    unit: "1"
    description: Gyroscopic coupling integral of phi_m phi_n', 2mn/(m^2 - n^2) when m + n is odd, else 0
  - symbol: "a_0, a_l"
    unit: m/s^2
    description: Sideways accelerations of the span's two ends (e.g. an X-run span carried in Y by the toolhead and gantry)
constants:
  check_belt_speed_over_wave_speed_ratio: 0.5
  galerkin_8_shapes_vs_moving_string_f1_error_pct: 0.023
  galerkin_16_shapes_vs_moving_string_f1_error_pct: 0.003
  string_mode_check_tolerance_pct: 0.5
  exudyn_ancf_cable_crosscheck_max_difference_pct: 0.11
  printsim_flap_cutoff_hz: 1500
  gt2_6mm_182mm_span_at_9n_f1_hz: 90.35
  real_speed_shift_below_pct: 0.2
related_ids:
  - references/dynamics/belt-pulley-wrap-bending-transition-compliance
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/ancf-belt-sheave-contact-crosscheck
  - references/kinematics/corexy-motion
  - components/belts/gates-2gt-6mm-ll
sources:
  - type: paper
    title: "Wickert & Mote (1990), Classical Vibration Analysis of Axially Moving Continua, Journal of Applied Mechanics 57(3), 738-744 (doi 10.1115/1.2897085)"
    url: https://doi.org/10.1115/1.2897085
    accessed: "2026-11-30"
    notes: "Bibliographic details and abstract from Crossref (api.crossref.org/works/10.1115/1.2897085), read 2026-11-30; the full text was not opened. Abstract: axially moving continua (magnetic tapes, band saws) see a Coriolis acceleration that makes them gyroscopic; the traveling string and traveling beam are cast in a state-space form with one symmetric and one skew-symmetric operator, giving a modal analysis and Green's function method with exact closed-form responses, and the critical transport speed for divergence. The frequency formula f1 = (1/2l) c (1 - v^2/c^2) in this record is derived from the two travelling waves c + v and c - v, not quoted from the paper."
  - type: paper
    title: "Kong & Parker (2004), Coupled Belt-Pulley Vibration in Serpentine Drives With Belt Bending Stiffness, Journal of Applied Mechanics 71(1), 109-119 (doi 10.1115/1.1641064)"
    url: https://doi.org/10.1115/1.1641064
    accessed: "2026-11-30"
    notes: "Bibliographic details and abstract from Crossref (api.crossref.org/works/10.1115/1.1641064), read 2026-11-30; the full text was not opened. Abstract: natural frequencies and modes of serpentine belt drives with the belt modelled as a moving beam with bending stiffness; bending stiffness couples belt and pulley vibration in a way moving-string models do not capture, and the coupling changes the dynamics when it is strong. Used here for the mechanism only: PrintSim keeps the bending term in each span but treats pulleys as rigid rotors."
  - type: github
    title: "PrintSim fea/belt_drive_sim.py span_flap_frequencies_hz and tests/test_belt_drive_sim.py"
    url: https://github.com/Jumpybeetroot/PrintSim/blob/main/tests/test_belt_drive_sim.py
    accessed: "2026-11-30"
    notes: "The same Galerkin matrices the time integration uses are solved as a first-order eigenproblem. Checks: string modes with bending match (n/2l) sqrt(T/mu) sqrt(1 + (EI/T)(n pi/l)^2) within 0.5 %; at an artificial v = 0.5c the fundamental matches (1/2l) c (1 - v^2/c^2) to 0.023 % with 8 shapes and 0.003 % with 16 (T 20 N, mu 8.3 g/m, l 350 mm); a seeded span in the full drive model rings at its string frequency within 2 %."
  - type: github
    title: "PrintSim scripts/crosscheck_belt_sim_exudyn.py: span flapping vs an Exudyn ANCF cable"
    url: https://github.com/Jumpybeetroot/PrintSim/blob/main/scripts/crosscheck_belt_sim_exudyn.py
    accessed: "2026-11-30"
    notes: "Independent geometrically nonlinear check: first flapping frequency within 0.11 % of the sine-shape model at 9 and 40 N on 182 and 390 mm spans of 6 mm GT2 (see references/dynamics/ancf-belt-sheave-contact-crosscheck)."
updated: "2026-11-30"
---

## Result

A free belt span of length `l` under tension `T` flaps sideways. Write the flap as sine shapes on the span chord,
`w(x, t) = Σ q_m(t) sin(mπx/l)`. Projecting the axially moving string with bending onto those shapes gives, for each `m`:

  `q̈_m + (4v/l) Σ_n G_mn q̇_n + (2v̇/l) Σ_n G_mn q_n + ω_m² q_m = −(2/(mπ)) (a_0 + (−1)^(m+1) a_l)`

  `ω_m² = (T/μ − v²)(mπ/l)² + (EI/μ)(mπ/l)⁴`,   `G_mn = 2mn/(m² − n²)` for `m + n` odd, else 0.

What the terms are:
- `v` is the belt speed through the span. The `G` terms are the gyroscopic (Coriolis) coupling that Wickert & Mote (1990) describe for axially moving continua.
- `a_0` and `a_l` are the sideways accelerations of the span's ends. A span whose ends are both carried sideways (e.g. a CoreXY X-run between the carriage clamp and the XY-joint idler when the gantry accelerates in Y) is driven in its odd shapes.
- A bowed span uses `ΔL = (π²/(4l)) Σ m² q_m²` more belt. That feeds back into the span's stretch and tension (the same length coupling as Beikmann, Perkins & Ulsoy 1996), and keeps the energy of the coupled system consistent with the `T/μ` term above.

**Limits to check against.**
- At `v = 0` the shapes decouple: `f_m = (m/(2l)) √(T/μ) √(1 + (EI/T)(mπ/l)²)`.
- For the moving string (`EI = 0`), the two travelling waves run at `c + v` and `c − v`, `c = √(T/μ)`, so `f_1 = (1/(2l)) c (1 − v²/c²)`.
- The span loses stiffness (divergence) at `v = c`.

## How PrintSim uses it

PrintSim's time-domain belt drive simulator (`fea/belt_drive_sim.py`, 2026-11-30) gives every free span these shapes:
- **Shape count:** up to 8 shapes, dropping those above 1.5 kHz.
- **Tension:** each span's own tension, taken from its stretch.
- **Belt speed:** `v` is the mean of the belt speeds at the span's two ends.
- **End accelerations:** `a_0` and `a_l` come from the toolhead and gantry accelerations, projected on the span normal.

Span length changes during a move are treated as slow: the shapes follow the current length. That is a first-order approximation at belt speeds (≤ 1 m/s) far below the 30–110 m/s transverse wave speed of printer belts. At those speeds the `v²/c²` frequency shift is under 0.2 %, so belt speed mainly enters through the gyroscopic coupling.

Example: a 182 mm X-run clamp span of 6 mm GT2 (μ = 8.3 g/m) at 9 N has `f_1 = 90.35 Hz`, inside the input-shaper band.

## Limits

- **In-plane only.** The flapping is in the belt plane (the belt's soft direction on an on-edge CoreXY belt). Out-of-plane motion is not modelled.
- **Pulleys are rigid rotors.** The belt-pulley coupling Kong & Parker (2004) find with bending stiffness (pulley rotation and span flapping exchanging energy through the wraps) is not modelled beyond the rotors' inertia.
- **`EI` is unmeasured.** It is the Tet10 estimate. At printer tensions it changes `f_1` by well under 1 %, but it matters for slack spans.
- **Parametric excitation needs a seed.** The span only responds parametrically (tension fluctuating at twice its frequency) if it already has some sideways motion, for example from end motion or a seed.
