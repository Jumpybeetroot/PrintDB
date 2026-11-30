---
id: references/dynamics/belt-pulley-wrap-bending-transition-compliance
schema_version: 1
record_type: reference
domain: dynamics
title: Axial Compliance of a Belt's Bending Transition Onto a Pulley
summary: "A belt with flexural rigidity EI under tension T leaves a pulley sqrt(EI/T) before the string tangent point (Kong & Parker 2005: bending stiffness moves the departure points and reduces the wrap angles). Linearised on a frictionless pulley of cord-line radius R, the belt path exceeds the string path by lam^3/(12 R^2), so each belt-pulley transition adds an axial compliance EI^1.5 / (8 R^2 T^2.5). Derived and checked numerically for PrintSim on 2026-11-29; PrintSim had used 3/8, three times this."
tags:
  - belt
  - pulley
  - bending-stiffness
  - elastica
  - axial-compliance
  - tension
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "EI"
    unit: N*m^2
    description: Flexural rigidity of the belt section (PrintSim uses its Tet10 ABD value, 1.15e-5 N*m^2 for 6 mm 2GT; not measured)
  - symbol: "T"
    unit: N
    description: Belt tension in the span
  - symbol: "R"
    unit: m
    description: Radius the cords run on at the pulley (pitch radius on a toothed pulley; idler radius plus back-to-cord distance on a smooth back-side idler)
  - symbol: "\\lambda"
    unit: m
    description: Bending boundary-layer length sqrt(EI / T); the belt lifts off this far before the string tangent point
  - symbol: "\\Delta L"
    unit: m
    description: Belt path length minus string path length for one transition, lambda^3 / (12 R^2)
  - symbol: "c"
    unit: m/N
    description: Axial compliance added by one transition, -d(Delta L)/dT = EI^1.5 / (8 R^2 T^2.5)
constants:
  transition_compliance_coefficient_ratio: 0.125
  transition_path_excess_coefficient_ratio: 0.08333
  printsim_former_coefficient_ratio: 0.375
  liftoff_distance_over_lambda_ratio: 1.0
  numerical_check_path_excess_agreement_pct: 0.3
  numerical_check_compliance_agreement_pct: 1.0
  gates_2mgt_pitch_line_differential_mm: 0.254
  gates_3mgt_pitch_line_differential_mm: 0.381
  gt2_back_face_to_cord_mm: 0.376
  gt2_6mm_on_20t_validity_tension_n: 0.3
related_ids:
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/twisted-cord-small-amplitude-stiffness-vs-preload
  - components/belts/gates-2gt-6mm-ll
sources:
  - type: paper
    title: "Kong & Parker (2005), Steady Mechanics of Belt-Pulley Systems, Journal of Applied Mechanics 72(1), 25-34 (doi 10.1115/1.1827251)"
    url: https://doi.org/10.1115/1.1827251
    accessed: "2026-11-29"
    notes: "Bibliographic details and abstract from Crossref (api.crossref.org/works/10.1115/1.1827251), read 2026-11-29; the full text was not opened. Abstract: a two-pulley belt drive with the belt modelled as a moving Euler-Bernoulli beam with bending stiffness; including bending stiffness gives non-uniform span tension and speed and alters the belt departure points from the pulley; bending stiffness reduces the wrap angles and increases the span tensions. Used here for the mechanism only. The closed-form compliance below is the static, small sqrt(EI/T)/R limit of that beam model, derived for PrintSim, not quoted from the paper."
  - type: github
    title: "PrintSim tests/test_belt_wrap_transition.py: independent numerical check of the transition path excess and compliance"
    url: https://github.com/Jumpybeetroot/PrintSim/blob/main/tests/test_belt_wrap_transition.py
    accessed: "2026-11-29"
    notes: "The free span from a trial lift-off point x0 on the pulley (w = -x^2/2R) to a pinned anchor is solved exactly (w = A + Bx + C exp(-(x-x0)/lam) + E exp((x-D)/lam)); x0 is found by minimising the potential energy 1/2 EI int w''^2 + 1/2 T int w'^2 under non-penetration. The unconstrained energy keeps falling for x0 < -lam (dPi/dx0 = T (x0 + lam)^2 / (2 R^2)), but there the span curves tighter than the pulley and would pass inside it, so the optimum is x0 = -lam with curvature continuous. Path excess agrees with lam^3/(12 R^2) within 0.3 % at 6-60 N (EI 1.15e-5 N*m^2, R 6.37 mm), and its T-derivative with EI^1.5/(8 R^2 T^2.5) within 1 % at 6.2-89 N."
updated: "2026-11-29"
---

## Result

At a pulley, a belt with bending stiffness cannot jump from the pulley's curvature `1/R` to the straight span. With `λ = √(EI/T)`, the linearised beam-under-tension solution on a frictionless pulley is:

- the belt lifts off a distance `λ` before the string tangent point;
- in the span, the deflection relative to the string line is `w = λ²/(2R) − (λ²/R) e^{−(x+λ)/λ}`, with curvature continuous at lift-off and a concentrated contact force `√(EI·T)/R` there;
- the span line ends up offset outward by `λ²/(2R)`.

The belt path is longer than the string path (belt on the pulley up to the tangent point, then straight) by

  `ΔL = ∫ (w'²/2)_belt − ∫ (w'²/2)_string = λ³/(4R²) − λ³/(6R²) = λ³/(12R²)`.

`ΔL` shrinks as `T` rises. For a fixed belt length, a tension rise therefore lets the span chord lengthen by `−dΔL/dT` per unit tension. That is an axial compliance in series with the cord stretch:

  `c = EI^1.5 / (8 R² T^2.5)` per transition.

## How PrintSim uses it

PrintSim (`fea/belt_micromechanics.py` `wrap_transition_compliance_m_per_n`, since 2026-11-29) sums `c` over every belt-pulley transition in a branch:

- two per idler the belt wraps by 15° or more;
- one onto the drive pulley;
- none at the straight carriage clamp.

Each transition uses that pulley's cord-line radius:

- **toothed pulley:** the pitch radius;
- **smooth back-side idler:** the idler radius plus `h − h_tooth − PLD`. For 2GT that is 0.376 mm, from Gates 2MGT PLD 0.254 mm, 1.38 mm total height and 0.75 mm tooth height.

Before that, PrintSim had used `3/8` instead of `1/8`. That is the free-span integral `λ³/(4R²)` with the string's own arc over the lift-off length not subtracted, so the term was three times too large. PrintSim also counted a transition at the clamp and used one averaged radius for every pulley.

## Limits

- **Valid range.** The result needs `λ ≪ R`, that is `T ≫ EI/R²`: about 0.3 N for 6 mm 2GT on a 20T pulley. PrintSim keeps a numerical floor, `T + 0.85 EI/R²` in place of `T`, which has no source. It lowers the term by about 6 % at 9 N.
- **Static, frictionless, continuous contact.** The model assumes free sliding or a free-rotating pulley. It ignores tooth discreteness: on a 2 mm pitch belt, `λ ≈ 1 mm` at 9 N is comparable to the pitch.
- **EI is not measured.** The term scales as `EI^1.5`, and no published flexural rigidity for a GT2 or similar timing belt was found. 71 % of PrintSim's Tet10 value comes from cord bending through an assumed inter-filament bond.
  - The elastomer alone gives 0.29× that EI, about 0.16× the term.
  - Fully bonded cords give about 13×.
  - A cantilever or short-span pluck test of a 6 mm GT2 strip would settle it.
