---
id: references/materials_mechanics/timing-belt-axial-stiffness-from-construction
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Timing-Belt Axial Stiffness from Cord Construction and Operating Tension
summary: The in-service axial stiffness of a fiberglass-cord timing belt as the tangent of its tensile cords at the operating tension plus the backing rubber, capped by the locked-cord ceiling, and the datasheet check it must pass (Gates Table 6 tension for 0.1 % elongation). Lists what is sourced and what is still assumed.
tags:
  - belt
  - stiffness
  - tensile-cord
  - fiberglass
  - costello
  - gates
  - datasheet-check
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "EA(T)"
    unit: N
    description: Tangent axial stiffness of one belt strand at tension T (force per unit strain)
  - symbol: "EA_{\\text{lock}}"
    unit: N
    description: Locked-cord ceiling N_c E_f A_f cos^3(alpha)
  - symbol: "N_c"
    unit: dimensionless
    description: Number of tensile cords across the width, width / cord pitch
  - symbol: "E_f, A_f"
    unit: "Pa, m^2"
    description: Cord fibre modulus and glass cross-section per cord
  - symbol: "\\alpha"
    unit: rad
    description: Cord lay (helix) angle
  - symbol: "\\beta_0, \\lambda"
    unit: "dimensionless, 1/N"
    description: Costello straightening-toe size and decay rate (set by lay angle, strand radius, radial confinement and compaction clearance)
  - symbol: "E_{\\text{el}}, A_b"
    unit: "Pa, m^2"
    description: Backing elastomer modulus and continuous backing cross-section (width x (total - tooth height) less glass)
constants:
  gates_table6_2mgt_4mm_tension_for_0p1pct_elongation_lb: 2.6
  gates_table6_2mgt_6mm_tension_for_0p1pct_elongation_lb: 3.8
  gates_table6_2mgt_9mm_tension_for_0p1pct_elongation_lb: 5.7
  gates_table6_3mgt_6mm_tension_for_0p1pct_elongation_lb: 6.0
  gates_table6_3mgt_9mm_tension_for_0p1pct_elongation_lb: 8.9
  gates_table6_3mgt_15mm_tension_for_0p1pct_elongation_lb: 16.5
  gates_table6_2mgt_4mm_min_breaking_strength_lb: 85
  gates_table6_3mgt_6mm_min_breaking_strength_lb: 230
  gates_17611t_2m_gt2_avg_tensile_modulus_lb_per_in_per_in: 18000
  gates_17611t_3m_gt2_avg_tensile_modulus_lb_per_in_per_in: 30000
  gates_17611t_narrow_belt_reduction_quarter_to_half_inch_pct: 10
  gates_17611t_narrow_belt_reduction_below_quarter_inch_pct: 18
  table6_2mgt_width_regression_intercept_mm: -0.16
  printsim_model_2gt_6mm_secant_0p1pct_n: 17632
  printsim_model_2gt_6mm_locked_ceiling_n: 26208
  printsim_model_3gt_9mm_secant_0p1pct_n: 39413
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/materials_mechanics/timing-belt-drive-statics
  - materials/e-glass-fiber
  - components/belts/gates-2gt-6mm-ll
  - components/belts/gates-2gt-9mm-ll
  - components/belts/gates-2gt-10mm-ll
  - components/belts/gates-2gt-12mm-ll
  - components/belts/gates-2gt-15mm-ll
  - components/belts/gates-2gt-dual-9mm
  - components/belts/gates-gt3-2mgt-10mm
  - components/belts/gates-gt3-2mgt-12mm
  - components/belts/gates-3gt-9mm
  - components/belts/gates-3gt-12mm
  - components/belts/gates-3gt-15mm
  - components/belts/generic-2gt-6mm-wang2018
sources:
  - type: datasheet
    title: Gates Light Power & Precision Drive Design Manual (distributor-hosted copy)
    url: https://www.maxiparts.com.au/Documents/Supplier/Gates/light-power-and-precision-manual.pdf
    sha256: ef9f602173dbaec8483c81e17f4a9c90046ccd5f737c5cb10f1bf41c40912cdc
    accessed: "2026-11-29"
    notes: "Re-opened 2026-11-29, same file hash as earlier records. Table 6 (printed p. 59, PDF p. 61), fiberglass cord long-length belting, tension for 0.1 % elongation: LL2MGT04 2.6 lb, LL2MGT06 3.8 lb, LL2MGT09 5.7 lb, LL3MGT06 6.0 lb, LL3MGT09 8.9 lb, LL3MGT15 16.5 lb; minimum breaking strength 85 / 125 / 190 / 230 / 345 / 640 lb. The same page says long-length belting is spiral cut from a sleeve, so it 'does not have continuous tensile cords', and that tensile modulus and strength equal those of endless belting. Printed p. 63: tensile cords are made in S and Z twist and alternated to cancel tracking force; the cord helix angle decreases with belt length. Printed p. 63-64 (registration): fiberglass is the standard cord; 'Aramid tensile cords used in small synchronous belts generally have only a marginally higher tensile modulus in comparison to fiberglass'; belt tensile modulus data is available from Gates Product Application Engineering. Printed p. 1: fiberglass tensile cords in a neoprene body. No cord count, tex or twist is published."
  - type: datasheet
    title: Gates Synchronous Belt Data Summary, Belt Tensile Properties (form 17611-T, 3/07; copy hosted by MIT CBA)
    url: https://fab.cba.mit.edu/classes/865.21/topics/mechanical_design/reference/BeltTensileProperties.pdf
    accessed: "2026-11-29"
    notes: "Opened 2026-11-29 (2 pages). Average belt tensile modulus per 1 in width on a unit-strain basis: 2M PowerGrip GT2 18,000 lb/in/in, 3M PowerGrip GT2 30,000 lb/in/in, 5M 86,000, 8M 110,000, 14M 121,000; 3M HTD 30,000; MXL 23,000; XL 27,000. Notes: all data for standard neoprene / fiberglass constructions; for widths under 1 in proportion directly for 1/2-1 in, reduce by 10 % for 1/4-1/2 in and by 18 % below 1/4 in (note 4, applied to modulus by note 7); belt elongation = span length x tensile load / tensile modulus. No measurement method (preload, strain range, rate) is stated."
  - type: paper
    title: Wang, Si, Chadha, Allison & Patterson (2018), Nominal Stiffness of GT-2 Rubber-Fiberglass Timing Belts for Dynamic System Modeling and Design, Robotics 7(4), 75
    url: https://doi.org/10.3390/robotics7040075
    accessed: "2026-11-29"
    notes: "Bench tensile tests of a 6 mm GT-2 rubber-fiberglass belt (not Gates-branded), 0.8 mm/s; the tangent-vs-tension curve is in components/belts/generic-2gt-6mm-wang2018 (11.7 kN at 0 N to 22.6 kN at 100 N). Used here only as a comparison and as a lower bound on the locked ceiling."
  - type: paper
    title: "Zhang, Zeng, Jin, Chou, Li & Dong (2023), Experimental Study of the Nonlinear Behaviour of Deep-Sea Mooring Polyester Fibre Ropes, Polish Maritime Research 30(3), 153-162 (doi 10.2478/pomr-2023-0048)"
    url: https://reference-global.com/download/article/10.2478/pomr-2023-0048.pdf
    accessed: "2026-11-29"
    notes: "Analogue only (twisted polyester rope, not a glass-cord belt). Opened 2026-11-29. Section on stiffness definitions: slow loading gives 'static stiffness'; under periodic loading the amorphous phase cannot follow and 'the dynamic stiffness of a rope is approximately 2-3 times greater than its static stiffness' (a polymer viscoelastic mechanism that E-glass lacks). Cyclic tests at tension amplitudes of 10, 15 and 20 % MBS: dynamic stiffness falls as amplitude rises. Tests at three mean tensions: dynamic stiffness rises with mean tension, attributed to 'the twisting angle between the structures decreased with an increase in the mean load' (a construction mechanism a twisted glass cord shares). Empirical form K_rd = alpha + beta T_m + gamma T_A + delta lg(N); the paper reports that all published empirical formulas underestimated the measured dynamic stiffness."
  - type: paper
    title: "Cepon, Manin & Boltezar (2011), Validation of a Flexible Multibody Belt-Drive Model, Strojniski vestnik 57(7-8), 539-546 (doi 10.5545/sv-jme.2010.257)"
    url: https://www.sv-jme.eu/?p=2883
    accessed: "2026-11-29"
    notes: "Opened 2026-11-29. Table 1: 5PK V-ribbed belt, axial stiffness EA 30400 N per rib, viscoelastic damping 4.1 N s per rib, bending stiffness 5.2e-3 N m^2 per rib, identified in Cepon, Manin & Boltezar (2009), J. Sound Vib. 324, 283-296 (not opened). V-ribbed, not a toothed belt; it gives no preload or amplitude dependence."
  - type: paper
    title: "Raoof & Davies (2003), Simple determination of the axial stiffness for large-diameter independent wire rope core or fibre core wire ropes, J. Strain Analysis 38(6), 577-586 (doi 10.1243/030932403770735926); open copy at Loughborough repository, hdl 2134/4753, CC BY-NC-ND"
    url: https://repository.lboro.ac.uk/articles/journal_contribution/Simple_determination_of_the_axial_stiffness_for_largediameter_independent_wire_rope_core_or_fibre_core_wire_ropes/9451025
    accessed: "2026-11-29"
    notes: "Analogue (steel wire rope and spiral strand). Opened 2026-11-29. Introduction (p. 578): under cyclic load perturbations on a mean preload, interwire friction makes the axial stiffness vary between two limits; 'The axial stiffnesses for small axial load changes (cf. the mean axial load) were shown to be significantly larger than for large axial load changes', because for small disturbances 'the helical wires stick together and the axially preloaded cable will effectively behave as a solid rod' (no-slip upper bound; full-slip lower bound with gross interwire slippage). p. 580: the no-slip stiffness is slightly dependent on mean load, the full-slip one independent of it, and both independent of the friction coefficient's magnitude; manufacturers' quoted rope stiffness is 'invariably the full-slip' value because of the large load ranges in shop tests. Table 3: measured no-slip / full-slip ratios 1.146 (40 mm IWRC, Strzemiecki & Hobbs) and 1.049-1.235, mean 1.115 (76 mm IWRC, Kraincanic & Hobbs); Table 1 predicted ratios 1.06-1.17."
  - type: paper
    title: "Miao (2016), Dynamic modulus and strain wave velocity in ballistic fibre strands, J. Materials Science 51, 5939-5947 (doi 10.1007/s10853-016-9895-6)"
    url: https://link.springer.com/article/10.1007/s10853-016-9895-6
    accessed: "2026-11-29"
    notes: "Abstract read on the publisher page 2026-11-29 (full text paywalled). Parallel multifilament yarns: strain-wave (sonic) and quasi-static moduli 'match each other very closely'. Twisted yarns: fibres are compressed against each other, fibre-to-fibre friction 'plays a significant role', and the pulse-method moduli are 'significantly greater' than the quasi-static ones. The parallel-yarn control ties the gap to the twisted structure rather than to fibre viscoelasticity. Ballistic polymer fibres, not glass; no numbers taken from it."
  - type: paper
    title: "Ono & Komatsu (1962), Study on dynamic viscoelastic properties of tire cords (I): behaviors in low amplitude, Sen'i Gakkaishi 18(1), 15-21 (doi 10.2115/fiber.18.15)"
    url: https://www.jstage.jst.go.jp/article/fiber1944/18/1/18_1_15/_article/-char/en
    accessed: "2026-11-29"
    notes: "English abstract read on J-STAGE 2026-11-29 (PDF is a scan, not read). Rayon/synthetic tire cords at 0.30 % elongation amplitude and 1.21 Hz: changing filament oiling (inter-filament friction) had very minor effects on the dynamic viscoelastic properties, while twist count and twisting procedure, i.e. cord structure, governed them ('the properties of tire cords are governed exclusively by the cord structures'). Consistent with Raoof's result that the stick and slip stiffness bounds of a stranded construction do not depend on the friction coefficient's magnitude."
  - type: datasheet
    title: Gates Mectrol, Timing Belt Theory (white paper, steel-cord urethane belts)
    url: https://www.gates.com/content/dam/documents-library/whitepapers/timing-belt-theory-white-paper.pdf
    accessed: "2026-11-29"
    notes: "Opened 2026-11-29. Belt pre-tension section: 'after the initial tensioning and straightening of the belt, there is practically no post-elongation (creep)'. Belt elongation section: 'Tensile tests show that in the tension range timing belts are used, stress is proportional to strain', with specific stiffness c_sp and span stiffness k = c_sp b / L. Tooth loading section: tooth stiffness increases with belt tension over the tooth. Steel-cord urethane only; supports treating those belts' C_spez as a linear in-service stiffness."
updated: "2026-11-29"
---

## Model

For one belt strand at tension $T$ the cords carry $T_c$ and the backing rubber the rest, at one common strain. The in-service (small-amplitude) axial stiffness is

$$
EA(T) = \min\!\left(EA_{\text{tan}}(T_c),\ EA_{\text{lock}}\right) + E_{\text{el}}(f)\,A_b,
\qquad
EA_{\text{tan}}(T_c) = \frac{EA_{\text{lock}}}{1 + \beta_0\,e^{-\lambda T_c}},
\qquad
EA_{\text{lock}} = N_c E_f A_f \cos^3\alpha
$$

with $\beta_0 = E_f A_f \sin^4\alpha / (k_{r0} r_0^2)$, $\lambda = \tan\alpha\,\sin\alpha / (N_c k_{r0} r_0 \delta_g)$ and $k_{r0} = k_{\text{core}} + c_m E_{\text{el}}$ (the Costello-type surrogate in PrintSim `printsim.fea.belt_micromechanics`). The toe depends on tension per cord, $T_c / N_c$, so a wider belt needs proportionally more tension to straighten. Only the elastomer term $E_{\text{el}}(f)$ is frequency dependent; glass cords are not. Tooth-mesh compliance, pulley-wrap bending and catenary sag act in series and are separate terms.

The datasheet value is a secant from zero tension with the quasi-static elastomer:
$EA_{0.1\%} = F(\varepsilon = 0.001) / 0.001$, where $\varepsilon(T_c) = (T_c/EA_{\text{lock}})\,[1 + \beta_0 (1 - e^{-\lambda T_c})/(\lambda T_c)]$.

The tangent at working tension is higher than this secant because the secant includes the straightening toe. That ratio follows from the cord model; it is not a fitted dynamic factor. Using the secant as the base and then multiplying by the toe again counts the toe twice.

## Width scaling from Table 6

Table 6 tension for 0.1 % elongation per mm of width: 2MGT 4 / 6 / 9 mm = 0.650 / 0.633 / 0.633 lb/mm (regression intercept -0.16 mm, i.e. no cord-free edge band); 3MGT 6 / 9 mm = 1.000 / 0.989 lb/mm, but 15 mm = 1.100 lb/mm. The Data Summary 17611-T rule says the same thing in another form: belts wider than 1/2 in carry the full unit-strain modulus, narrower ones 10 % (1/4-1/2 in) or 18 % (below 1/4 in) less. The two documents disagree with each other in detail: at 6 mm the rule gives 15.5 kN where Table 6 gives 16.9 kN, and at 3M 9 mm the rule gives 42.5 kN where Table 6 gives 39.6 kN.

## Datasheet reproduction (PrintSim, 2026-11-29)

| Belt | Gates 0.1 % secant (N) | Model secant (N) | Gap | Locked ceiling (N) |
|---|---|---|---|---|
| 2MGT 4 mm (Table 6) | 11 565 | 11 754 | +1.6 % | 17 472 |
| 2MGT 6 mm (Table 6) | 16 903 | 17 632 | +4.3 % | 26 208 |
| 2MGT 9 mm (Table 6) | 25 355 | 26 447 | +4.3 % | 39 312 |
| 3MGT 6 mm (Table 6) | 26 689 | 26 275 | -1.6 % | 38 824 |
| 3MGT 9 mm (Table 6) | 39 589 | 39 413 | -0.4 % | 58 235 |
| 3MGT 15 mm (Table 6) | 73 396 | 65 689 | -10.5 % | 97 059 |

Belts up to 1/2 in reproduce within +4.3 / -1.6 %. The 15 mm row does not: Gates rates belts wider than 1/2 in about 11 % stiffer per mm, which a construction with the same cords per mm cannot give. The cause is not known (a different cord in wide belts, or a rating convention).

## What is sourced and what is assumed

Sourced: E-glass filament modulus 76.0 GPa and density 2.58 g/cm^3 (materials/e-glass-fiber; other handbooks give 72-73 GPa); no cord-free edge (Table 6 width proportionality); neoprene body and S/Z twist cords (Gates manual).

Assumed, no published source: glass area per cord (2GT 0.0529 mm^2, about 137 tex; 3GT 0.0955 mm^2, about 246 tex), cord pitch across the width (0.82 / 1.00 mm), lay angle 16 deg, strand helix radius, core transverse stiffness, matrix confinement factor 14 and radial compaction clearance 5.8e-7 m, the quasi-static elastomer modulus (12 MPa from a Shore estimate), and the shaper-band elastomer modulus ratio 1.45. Their product reproduces the Table 6 secant per mm, so the check above tests consistency, not each value separately. The lay angle matters most: it sets both the ceiling (cos^3) and the toe size (sin^4).

## Comparison with a bench tensile test (not a fit)

Wang et al. (2018) measured a 6 mm GT-2 belt (not Gates) at 0.8 mm/s. With the quasi-static elastomer, the model tangent is stiffer at every tension: 13.8 vs 11.7 kN at 0 N, 18.6 vs 13.5 kN at 10 N, 25.3 vs 17.5 kN at 40 N, 26.2 vs 21.8 kN at 89 N, and 26.2 vs 22.6 kN at 100 N. The model's toe ends at about 20 N, while the measured tangent keeps rising to 100 N and beyond. Fibre recruitment and cord waviness over the tooth pitch are toe mechanisms the helical-strand surrogate does not include.

## Small-amplitude stiffness at low preload: what the literature says (2026-11-29)

PrintSim's shaper benchmark under-predicts machines run below 15 N by about 10 % while machines at 50 N and above are unbiased. In the model that gap comes mostly from the straightening toe. The question is whether small vibrations about a preload go through the toe the way a slow first pull does. No source found measures this for a 2 mm or 3 mm pitch belt. A parallel 20-source survey on 2026-11-28 reached the same conclusion (one direct static-vs-dynamic comparison exists, Manin et al. 2003, on an 8 mm pitch glass-cord belt at about 309 N, where the two agree within 5 %; at that preload the toe is gone, so it does not discriminate). Three analogues point the same way:

- **Steel wire rope and spiral strand** (Raoof & Davies 2003, citing Raoof & Hobbs and measurements by Strzemiecki & Hobbs and Kraincanic & Hobbs). Small load changes about a mean load give a stiffer "no-slip" response, because friction makes the helical wires act as a solid rod. Large load ranges give the "full-slip" stiffness that manufacturers quote. The measured ratio is 1.05-1.24.
- **Twisted versus parallel fibre yarns** (Miao 2016). Strain-wave moduli exceed quasi-static ones only in twisted yarns, and this is attributed to fibre-to-fibre friction. In parallel yarns the two agree.
- **Twisted polyester rope** (Zhang et al. 2023). Cyclic stiffness rises with mean tension, attributed to the strand twist angle closing, and falls with load amplitude. Part of that is polymer viscoelasticity, which glass lacks.

A fourth source, on tire cords (Ono & Komatsu 1962), shows that at low amplitude the cord's twist structure, not the inter-filament friction coefficient, governs its dynamic properties. That agrees with Raoof's statement that the two stiffness bounds do not depend on the friction coefficient's magnitude.

So a twisted, RFL-bonded glass cord would be expected to be stiffer under small vibrations than its slow loading curve, and the gap would be largest where the slow curve is still in its toe. None of these sources gives the size of that effect for a 2-3 mm pitch belt at 5-20 N. The slip threshold also depends on the ratio of load amplitude to mean load, which is not small at printer belt tensions. The question stays open, but the direction now rests on measured analogues rather than on a guess.

## What would settle it

1. A small-amplitude dynamic stiffness test (about 40-150 Hz, around 10-90 N preload) on a Gates 6 mm and 9 mm 2MGT strand. That tests the tangent and the elastomer factor directly.
2. A polished cross-section of the same belts to count cords and measure cord diameter.
3. Unravelling a cord to measure its twist (lay angle).
