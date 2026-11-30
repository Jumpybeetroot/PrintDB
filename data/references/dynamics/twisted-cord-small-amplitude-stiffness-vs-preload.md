---
id: references/dynamics/twisted-cord-small-amplitude-stiffness-vs-preload
schema_version: 1
record_type: reference
domain: dynamics
title: Small-Amplitude Stiffness of Twisted Cords and Timing Belts vs Static Preload
summary: "Published evidence (2026-11-29 search) on whether the small-vibration axial stiffness of a twisted tensile cord, and of a timing belt, depends on the static preload. No small-amplitude test of a glass-cord timing belt at several preloads exists. The closest analogue is Fujino et al. (1955): in twisted rayon tire cords the dynamic modulus rises about 37-58 % between roughly 4 % and 15 % of breaking load, and an amplitude-dependent friction term matters only at the low preload."
tags:
  - belt
  - tensile-cord
  - dynamic-stiffness
  - preload
  - tire-cord
  - literature-survey
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "E_1"
    unit: Pa
    description: Fujino's Hookean (amplitude-independent) dynamic tensile modulus of the cord, from free-decay pendulum period
  - symbol: "E_2"
    unit: Pa
    description: Fujino's non-Hookean modulus, the amplitude-dependent stiffness term that the authors tie to inter-fibre friction
  - symbol: "W"
    unit: N
    description: Static (dead-weight) tension on the cord during the dynamic test
  - symbol: "k_p"
    unit: N/m
    description: Merghache's longitudinal stiffness of one belt pitch (30-pitch strand stiffness x 30)
  - symbol: "EA"
    unit: N
    description: Axial stiffness of the belt strand, k_p x pitch
constants:
  fujino1955_test_frequency_hz: 0.6
  fujino1955_dynamic_max_strain_pct: 0.2
  fujino1955_frequency_sweep_dynamic_strain_pct: 0.1
  fujino1955_cord_ply_twist_turns_per_inch_count: 8
  fujino1955_cord_static_tensions_n: [4.90, 9.81, 19.61]
  fujino1955_cord_8tpi_dynamic_modulus_mpa: [8400, 9700, 11500]
  fujino1955_cord_10tpi_dynamic_modulus_mpa: [7400, 8700, 10400]
  fujino1955_cord_12tpi_dynamic_modulus_mpa: [5700, 7000, 9000]
  fujino1955_cord_14tpi_dynamic_modulus_mpa: [5000, 5900, 7800]
  fujino1955_cord_8tpi_modulus_rise_2000g_vs_500g_ratio: 1.37
  fujino1955_cord_14tpi_modulus_rise_2000g_vs_500g_ratio: 1.56
  fujino1955_tow_static_tensions_n: [2.94, 4.90, 9.81]
  fujino1955_tow_untwisted_dynamic_modulus_mpa: [17700, 19300, 19800]
  fujino1955_tow_14tpi_dynamic_modulus_mpa: [9200, 9900, 10800]
  fujino1955_tow_breaking_elongation_pct: [7.4, 8.6]
  merghache2016_at10_pitch_mm: 10
  merghache2016_gauge_length_mm: 300
  merghache2016_at10_16mm_stiffness_per_pitch_n_per_mm: 87100
  merghache2016_at10_20mm_stiffness_per_pitch_n_per_mm: 93700
  merghache2016_at10_16mm_ea_n: 871000
  merghache2016_at10_20mm_ea_n: 937000
  merghache2016_at10_16mm_first_step_stiffness_per_pitch_n_per_mm: 77000
  merghache2016_at10_20mm_first_step_stiffness_per_pitch_n_per_mm: 70800
  merghache2016_first_step_load_n: [98, 112]
  merghache2016_first_step_strain_pct: [0.012, 0.018]
  merghache2016_at10_16mm_first_step_to_global_ratio: 0.88
  merghache2016_at10_20mm_first_step_to_global_ratio: 0.76
  wang2018_gt2_6mm_tangent_rise_50n_vs_25n_ratio: 1.18
  wang2018_gt2_6mm_tangent_rise_100n_vs_50n_ratio: 1.22
related_ids:
  - references/dynamics/belt-dynamic-vs-static-stiffness-evidence
  - references/dynamics/belt-stiffness-resonance
  - components/belts/generic-2gt-6mm-wang2018
  - components/belts/gates-2gt-6mm-ll
sources:
  - type: paper
    title: "Fujino, Kawai & Horino (1955), Experimental Study on the Internal Friction of Tire Cords, Journal of the Textile Machinery Society of Japan 1(1), 9-17 (doi 10.4188/jte1955.1.9)"
    url: https://www.jstage.jst.go.jp/article/jte1955/1/1/1_1_9/_article
    sha256: 36bbd4e0d7caf73db89a61ee27f3c13c7ede10560180f46d8b932c56b3cf57f7
    accessed: "2026-11-29"
    notes: "English full text, scanned PDF (https://www.jstage.jst.go.jp/article/jte1955/1/1/1_1_9/_pdf/-char/en), read page by page 2026-11-29. Method (p. 12, Fig. 5): free-decay torsion pendulum loading a horizontal cord strip held by dead weights W, about 0.6 Hz, maximum dynamic strain 0.2 %; E1 and the viscosity coefficient from period and log decrement (Eqs. 10-11). Fig. 8 (p. 13): viscose rayon cord 1650 d/2, ply twist 8/in, 30 C 65 % RH, cord twist 8-14/in at W = 500 / 1000 / 2000 g; E1 read from the figure (right axis, linear, about +/-0.2 GPa): 8/in 8.4 / 9.7 / 11.5 GPa, 10/in 7.4 / 8.7 / 10.4, 12/in 5.7 / 7.0 / 9.0, 14/in 5.0 / 5.9 / 7.8. The text says E1 and the viscosity coefficient both fall monotonically with more twist and with lower static tension. Fig. 7 (p. 13): rayon tow 1650 d, 720 filaments, ply twist 0-14/in at W = 300 / 500 / 1000 g; E1 read from the figure: untwisted 17.7 / 19.3 / 19.8 GPa, 14/in 9.2 / 9.9 / 10.8 GPa. Table 2 (p. 15): tow breaking strength 4.0-4.2 g/den and elongation 7.4-8.6 %, so 300 / 500 / 1000 g is about 4 / 7 / 14 % of the tow's breaking load; the cord's breaking load is not given (about 4 / 8 / 15 % for 500 / 1000 / 2000 g if the cord kept 4 g/den, an assumption). p. 12: with an untwisted tow there is hardly any amplitude dependence below about 0.2 % strain; with a twisted tow or commercial cord, period and decrement both decrease slightly as amplitude decreases, so smaller vibrations are stiffer. p. 15 (Figs. 10-13, E2 in Fig. 11): at low static tension (300 g) and moderate twist (1.5-6/in) the finishing-oil content changes the friction-related terms E2 and the viscosities markedly, and the effect fades at higher tension or twist; the authors put it down to friction from mutual movement of the twisted fibres. Figs. 2-4 (p. 11): at 1 kg/cord static tension and 0.10 % dynamic strain, E1 of cotton, rayon and nylon cords is roughly constant from about 50 to 500 Hz (figure reading). Rayon is a viscoelastic polymer; glass is not, so only the twist-related part transfers to a glass cord."
  - type: paper
    title: "Merghache, Ghernaout & Kara (2016), Mesure de la raideur d'une courroie dentee de type Binder Magnetic AT10, Recueil de Mecanique 1(2), 71-78 (doi 10.5281/zenodo.1134950), CC BY-NC 4.0"
    url: https://zenodo.org/records/1134950
    sha256: 7c233667447d066d9872fcca80f8cff7b02e63de3aeccc6c4e5397198ececa2c
    accessed: "2026-11-29"
    notes: "Full text (French) read 2026-11-29 from the PDF on the record. Section 3.1: static step-load tensile test on an AT10 belt (10 mm pitch; body and cord materials not stated), pneumatic cylinder, two micrometric gauges on pads 30 pitches apart, loads in steps up to about 100 kg with the gauges re-zeroed after each step; pitch stiffness = 30 x strand stiffness. Tab. 1 (16 mm) and Tab. 2 (20 mm), four tests each, list Max / Min pairs for load, elongation, force and stiffness; the paper does not define the columns, but the Min stiffness equals the first-step force (98-112 N) over the first-step elongation (35-54 um, 0.012-0.018 % strain) x 30 to within about 5 %. Min stiffness, mean of four tests: 7.70e7 N/m per pitch (16 mm) and 7.08e7 (20 mm); Max: 9.11e7 and 9.52e7. Tab. 3 global pitch stiffness: 8.71e7 N/m (16 mm), 9.37e7 (20 mm), so EA = 8.71e5 N and 9.37e5 N. p. 75: the authors state that stiffness rises with load and credit the cords' elongation. Weak evidence: the 20 mm belt is only 7.6 % stiffer than the 16 mm one, one table entry reads 3.41 um where about 341 um is meant, and re-zeroing after each step can bias the first step. p. 73 cites Dance (1992, INSA Lyon thesis: belt longitudinal stiffness linear under precise measurement), Atouf (1992, INSA Lyon thesis: cord stiffness very weakly non-linear, speckle on two HTD pitches) and Debbabi (1990, Paris VI thesis: dynamic modulus sensitive mainly to frequency, amplitude and above all internal temperature); none of the three was found online."
  - type: paper
    title: "Wang, Si, Chadha, Allison & Patterson (2018), Nominal Stiffness of GT-2 Rubber-Fiberglass Timing Belts for Dynamic System Modeling and Design, Robotics 7(4), 75 (doi 10.3390/robotics7040075)"
    url: https://doi.org/10.3390/robotics7040075
    accessed: "2026-11-29"
    notes: "Not re-read; the ratios are computed from the full-cubic tangent already held in components/belts/generic-2gt-6mm-wang2018 (0.8 mm/s first pull, 620 N break): EA about 15.6 kN at 25 N, 18.5 kN at 50 N and 22.6 kN at 100 N (linear interpolation between the record's 20 / 40 / 60 / 100 N points). 25 / 50 / 100 N is about 4 / 8 / 16 % of breaking load, the same range as Fujino's cord tensions."
updated: "2026-11-29"
---

## Question

PrintSim's cord-construction belt model gives shaper frequencies that are too low on slack belts: mean signed error −9.0 % below 15 N, −3.4 % at 15–50 N and −0.4 % at 50 N and above (77 measured axes). One explanation is that small vibrations about a low preload see a stiffer cord than the slow loading curve, because friction locks the twisted filaments together. This record holds what the literature says about that. On a 6 mm GT2 belt (Gates 6 mm minimum break 556 N; Wang specimens 620 N), 5–15 N is about 1–3 % of breaking load and 50–100 N about 8–18 %.

## Findings

1. **No direct measurement exists.** Two independent searches on 2026-11-29 found no small-amplitude (dynamic or storage) stiffness of any toothed belt measured at several preloads. Earlier, a 20-source survey (`references/dynamics/belt-dynamic-vs-static-stiffness-evidence`) found one direct dynamic-versus-static comparison, at a single high preload. The newer static tests (Merghache 2016; Childs et al. 1997, 1998; Parker 1992) report single stiffness values at high load, or say only that the initial response is soft.
2. **In twisted cords the small-amplitude modulus itself rises with preload.** In Fujino et al. (1955), rayon cord at 0.6 Hz and 0.2 % strain amplitude has a dynamic modulus E1 that rises 37 % (8 turns/in) to 56–58 % (12–14 turns/in) between 500 and 2000 g, about 4 % and 15 % of breaking load. Untwisted tow rises only 12 % over 4–14 %, which is the fibre's own share. So most of the rise comes from the twisted structure, the part a glass cord shares. Per doubling of preload the cord gains 15–19 % at 8 turns/in and 18–32 % at 12–14 turns/in. Over the same 4–16 % range the slow-pull tangent of a GT2 belt (Wang 2018) gains 18–22 % per doubling.
3. **The friction (amplitude) effect is a low-preload effect.** In Fujino's twisted cords, smaller vibrations are slightly stiffer and less damped; untwisted tow shows no such effect. The friction-related terms depend strongly on inter-fibre lubrication at 300 g (about 4 % of breaking load), and that dependence fades at higher tension or twist. Elsewhere: Raoof & Davies (2003) measured stick/slip stiffness ratios of 1.05–1.24 in steel rope at large preloads, and Miao (2016) found that only twisted yarns have dynamic moduli above their static ones. Both are in `references/materials_mechanics/timing-belt-axial-stiffness-from-construction` on the PrintDB belt branch.
4. **Frequency is not the variable.** Fujino's E1 is roughly flat from 50 to 500 Hz at 1 kg/cord. Taken with Manin et al. (2003), dynamic ≈ static at 309 N, this points to preload and amplitude, not frequency, as the variables.
5. **Belt-level static evidence is weak but agrees.** In Merghache's AT10 belts, the stiffness over the first ~100 N step, at 0.012–0.018 % strain, is 12–24 % below the global value. The authors credit the cords; the data quality is low (see source notes).

## What this does and does not settle

- **Supported (moderate confidence).** A twisted cord's small-amplitude stiffness depends on preload. The friction contribution is largest at low preload, roughly 4 % of breaking load and below, and fades by about 14 %. This matches the pattern of the PrintSim error: large below 15 N, absent at 50 N and above.
- **Not supported.** That small vibrations at low preload see a cord close to its locked ceiling. In the one quantitative analogue, the small-amplitude modulus keeps rising with preload up to at least 15 % of breaking load, at a per-doubling rate equal to or above that of the GT2 slow-pull tangent over that range. So a dynamic toe persists.
- **Unknown.** The ratio of small-amplitude stiffness to slow-curve tangent for a glass cord, at 1–3 % of breaking load and 0.005–0.05 % strain. No source covers that range: Fujino starts at about 4 % of breaking load and uses 0.2 % amplitude, which is 4–40 times larger than printer vibration. Any stiffening factor for 5–15 N therefore stays an assumption until it is measured. The test that settles it is still a small-amplitude stiffness test of 6 mm and 9 mm Gates strands at 5–90 N, beside a slow pull of the same strands.

## Looked for, not read

- **ASTM papers (bot check blocked automated access).** Zorowski & Smith, Dynamic Moduli of Continuous Filament Yarns (doi 10.1520/STP36951S, 1979), and Kwon, Sharma & Prevorsek, Viscoelastic Properties of Tire Cords (doi 10.1520/STP36954S, 1979). Abstracts not read.
- **Patents (not used).** US 6,488,065 B1 (Bridgestone) gives PET and PEN cord dynamic modulus at 200 g and 1500 g static load, 10 Hz, ±50 g, 25 °C. Its Table 1 is garbled on Google Patents and the column mapping is uncertain, so no values are taken from it. US 7,270,164 B2 (Sumitomo): Table 1 not verified.
- **Paywalled or not online.** Dalgarno, Day, Childs & Moore (1998), Composites B 29, 217–222, on stiffness loss of synchronous belts. The Dancé, Atouf and Debbabi theses cited by Merghache.
