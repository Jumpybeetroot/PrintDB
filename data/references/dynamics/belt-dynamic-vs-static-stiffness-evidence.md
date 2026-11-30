---
id: references/dynamics/belt-dynamic-vs-static-stiffness-evidence
schema_version: 1
record_type: reference
domain: dynamics
title: Published Evidence on Dynamic vs Static Timing-Belt Stiffness, Temperature, Tooth Compliance & Belt Damping
summary: Literature surveys (2026-11-28, 2026-11-30) of what is actually published on small synchronous belt stiffness and damping at vibration frequencies. Two glass-cord belts give a dynamic-to-static stiffness ratio of about 1.0 (an 8 mm pitch belt measured directly, and a 5 mm pitch Gates GT3 inferred from a resonance); no publication supports the fitted 1.85 factor. A poly-V belt identification gives an axial loss factor rising from about 0.034 at 40 Hz to 0.127 at 150 Hz (0.085 at 100 Hz). No stiffness, bending or damping measurement exists for a 2 mm or 3 mm pitch belt.
tags:
  - belt
  - stiffness
  - dynamic-stiffness
  - temperature
  - tooth-mesh
  - literature-survey
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "EA"
    unit: N
    description: Belt tensile stiffness as force per unit strain (C_spez in Breco / Mulco sheets, tensile_stiffness_n_per_strain in PrintDB)
  - symbol: "\\beta_{\\text{dyn}}"
    unit: dimensionless
    description: Ratio of small-amplitude dynamic belt stiffness to the quasi-static value
  - symbol: "f_R"
    unit: um/N
    description: Belt tooth compliance per tooth in the Ogasawara load-distribution model
  - symbol: "G"
    unit: MPa
    description: Belt tooth shear modulus
  - symbol: "c_A"
    unit: N*s
    description: Kelvin-Voigt axial damping factor of the belt (axial force per unit strain rate), per rib in Čepon et al.
  - symbol: "\\eta"
    unit: dimensionless
    description: Axial loss factor implied by a Kelvin-Voigt belt, eta = c_A * omega / EA
constants:
  jung2022_gt3_5mgt_static_stiffness_n_per_mm: 222
  jung2022_stiffness_identification_frequency_hz: 1.0
  jung2022_fixed_end_resonance_hz: 100
  jung2022_rotor_idler_reflected_mass_kg: 0.583
  jung2022_identified_reflected_mass_kg: 1.116
  jung2022_moving_parts_mass_kg: 0.533
  jung2022_pulley_radius_mm: 28.245
  jung2022_force_amplitude_n: 50
  jung2022_static_predicted_resonance_hz: 98.2
  jung2022_inferred_dynamic_to_static_ratio: 1.04
  cepon2011_5pk_axial_stiffness_per_rib_n: 30400
  cepon2011_5pk_axial_damping_per_rib_n_s: 4.1
  cepon2011_5pk_bending_stiffness_per_rib_n_m2: 5.2e-3
  cepon2011_5pk_rayleigh_alpha_per_s: 2.8
  cepon2011_5pk_rayleigh_beta_s: 1.8e-3
  cepon2011_5pk_mass_per_length_kg_per_m: 0.096
  cepon2011_5pk_rib_count: 5
  cepon2011_inferred_loss_factor_40hz_ratio: 0.034
  cepon2011_inferred_loss_factor_100hz_ratio: 0.085
  cepon2011_inferred_loss_factor_150hz_ratio: 0.127
  manin2003_dynamic_to_static_stiffness_ratio: 1.0
  manin2003_dynamic_static_agreement_ratio: 0.05
  manin2003_hanging_mass_kg: 31.5
  manin2003_preload_n: 309
  manin2003_test_frequency_hz: 34
  manin2003_belt_pitch_mm: 8.0
  ogasawara2011_belt_pitch_mm: 8.0
  ogasawara2011_belt_width_mm: 20.0
  ogasawara2011_tensile_stiffness_25c_n: 320000
  ogasawara2011_tensile_stiffness_100c_n: 304000
  ogasawara2011_tooth_shear_modulus_25c_mpa: 16.0
  ogasawara2011_tooth_shear_modulus_100c_mpa: 4.0
  ogasawara2011_tooth_compliance_um_per_n: 6.0
  breco_at3_classic_stiffness_n_per_mm_width: 10000
  breco_at5_classic_stiffness_n_per_mm_width: 17500
  gates_mectrol_at5hf_stiffness_10mm_n: 101568
  gates_mectrol_at5hf_stiffness_16mm_n: 169279
  gates_mectrol_at5hf_stiffness_25mm_n: 287775
  gates_2m_gt_stock_unit_mass_g_per_m_per_mm: 1.4
  gates_3m_gt_stock_unit_mass_g_per_m_per_mm: 2.8
  gates_3mr_long_length_unit_mass_g_per_m_per_mm: 2.29
  gates_htd_3m_unit_mass_g_per_m_per_mm: 2.4
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/dynamics/belt-thermal-tension-corexy-mismatch
  - components/belts/gates-2gt-6mm-ll
  - components/belts/gates-2gt-9mm-ll
  - components/belts/gates-3gt-9mm
  - components/belts/gates-3gt-12mm
  - components/belts/gates-3gt-15mm
  - components/belts/elatech-at3-10mm
  - components/belts/elatech-at5-16mm
  - components/belts/gates-gt3-2mgt-12mm
  - references/dynamics/belt-pulley-wrap-bending-transition-compliance
  - references/dynamics/component-loss-factors-modal-strain-energy
  - references/dynamics/damping-models-rayleigh-modal-conversions
sources:
  - type: paper
    title: "Manin, Michon, Comble & Dufour (2003), Détermination expérimentale des caractéristiques mécaniques de courroies de transmission, Revue des Composites et des Matériaux Avancés 13(3), 317-326 (doi 10.3166/rcma.13.317-326)"
    url: https://oatao.univ-toulouse.fr/3312/1/Michon_3312.pdf
    accessed: "2026-11-28"
    notes: "Section 2.2 (PDF p. 8-9 including the cover sheet). Glass-fibre-cord rubber automotive timing belt, 8 mm pitch. Longitudinal stiffness from the free decay of a mass hung on a belt strip and struck with an impulse hammer (31.5 kg on 50 pitches, about 309 N preload, about 34 Hz, ambient temperature) is stated to match the static pull-test stiffness within 5 %: 'Les valeurs de raideurs déterminées sont semblables à celles de la méthode statique à 5% près'. The agreement holds after the authors remove clamp compliance; a reader's estimate from Fig. 6 puts the uncorrected dynamic value near 0.6 of the static one. The paper tabulates no dynamic values and measures no dependence on frequency, amplitude or temperature. The 34 Hz and 309 N figures are derived from the stated mass, not printed. Text read 2026-11-28 by an automated research run with three independent re-reads; the same paper is mirrored at https://core.ac.uk/download/12041505.pdf."
  - type: paper
    title: "Ogasawara, Ueda & Kagotani (2011), Influence of Temperature on Transmission Efficiency in Synchronous Belt Drives, JSME Mechanical Engineering Congress 2011, paper S111051 (doi 10.1299/jsmemecj.2011._S111051-1)"
    url: https://www.jstage.jst.go.jp/article/jsmemecj/2011/0/2011__S111051-1/_pdf/-char/en
    accessed: "2026-11-28"
    notes: "Chloroprene rubber belt with glass-fibre cord, circular-arc teeth, 20 mm wide, 8 mm pitch, 100 teeth, on 32-tooth S45C pulleys. Table 1 (p. 4), 'Numerical values used in load distribution': belt elongation factor SE 320 kN at 25 C to 304 kN at 100 C, belt tooth compliance f_R 6 um/N, tooth shear modulus G 16 MPa to 4 MPa, friction coefficient 0.35. Fig. 5 gives the temperature curves; intermediate percentages quoted in this record are graph readings. Quasi-static tests at 1000-2000 N shaft load with 150 mm of span heated. Four-page conference paper, scanned PDF read 2026-11-28 by an automated research run with three independent re-reads."
  - type: datasheet
    title: Gates Light Power & Precision Drive Design Manual (17183, 1/2015; distributor-hosted copy)
    url: https://www.maxiparts.com.au/Documents/Supplier/Gates/light-power-and-precision-manual.pdf
    sha256: ef9f602173dbaec8483c81e17f4a9c90046ccd5f737c5cb10f1bf41c40912cdc
    accessed: "2026-11-28"
    notes: "Printed p. 14: GT3 belts have helically wound fiberglass tension members in a neoprene body with nylon tooth facing; no cord tex, strand count, cord diameter or cord pitch is given anywhere in the text layer. Printed p. 59, Table 6: tension for 0.1 % elongation (2MGT 4 / 6 / 9 mm 2.6 / 3.8 / 5.7 lb; 3MGT 6 / 9 / 15 mm 6.0 / 8.9 / 16.5 lb; HTD 3M 6 / 9 / 15 mm 7.0 / 10.5 / 19.5 lb), with no static or dynamic label. Printed p. 64: tooth deflection is to be found by experiment on a prototype drive. Printed p. 65: higher installation tension increases belt tensile modulus (qualitative). A full-text search found no dynamic stiffness figure and no modulus-versus-temperature data, only the 85 C service limit."
  - type: datasheet
    title: Gates Belt Tensile Properties sheet, form 17611-T (3/07)
    url: https://fab.cba.mit.edu/classes/865.21/topics/mechanical_design/reference/BeltTensileProperties.pdf
    accessed: "2026-11-28"
    notes: "Average belt tensile modulus per 1 in width on a unit-strain basis: 2M PowerGrip GT2 18,000 lbf, 3M PowerGrip GT2 and 3M HTD 30,000 lbf, 5M 86,000 lbf. Notes 4 and 7: scale by width, then reduce 10 % for 1/4-1/2 in and 18 % below 1/4 in. Neoprene / fiberglass construction only. No test frequency, strain rate, pretension or temperature is stated. Course-mirror copy of a Gates / SDP-SI sheet."
  - type: datasheet
    title: Gates Sonic Tension Meter belt mass constants card (form 17898-B, 10/2015)
    url: https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/Seiffert_Industrial_508C_Belt_Mass_Constants.pdf
    accessed: "2026-11-28"
    notes: "Units are g/m per mm of width. PowerGrip GT2/GT3 2M 1.4, 3M 2.8, 5M 4.1; Twin Power 3M 2.8; PowerGrip HTD 3M 2.4; Gates Mectrol long-length steel-cord polyurethane T5 2.2, AT5 3.2. No AT3, T2.5 or polyurethane HTD-3M entry. Nominal constants for the tension meter, not weighings. Distributor-hosted copy."
  - type: datasheet
    title: Gates Sonic Tension Meter 550C Manual (EMEA) — belt unit weights
    url: https://www.gates.com/content/dam/documents-library/operating-manuals/sonic-tension-meter-manual-emea.pdf
    accessed: "2026-11-28"
    notes: "p. 9: PowerGrip GT3 2MGT 1.4 g/m per mm width, stated to apply to standard stock belts only. Long Length PowerGrip GT 3MR glass-fibre belting 2.29 g/m per mm width against 2.8 for stock 3MGT. No long-length 2 mm entry."
  - type: datasheet
    title: BRECOclassic AT3 CLA timing belt data sheet (Roth Ingenieurbuero copy)
    url: https://www.roth-ing.de/fileadmin/user_upload/Datenblaetter/ENG/timing_belts/AT3_Classic.pdf
    archive_url: http://web.archive.org/web/20241106012639/https://www.roth-ing.de/fileadmin/user_upload/Datenblaetter/ENG/timing_belts/AT3_Classic.pdf
    accessed: "2026-11-28"
    notes: "Page 1 table 'Admissible tensile force of the belt Fadm / belt weight', steel tension member in TPU, widths 10 / 20 / 25 / 35 mm: specific elasticity C_spez 10.0e4 / 20.0e4 / 25.0e4 / 35.0e4 N; belt weight 0.022 / 0.044 / 0.054 / 0.066 kg/m; admissible tensile force 400 / 800 / 1000 / 1600 N open length. Page 2: minimum 22 pulley teeth without contraflexure, 30 with. No strand layout, cord diameter, test condition or static / dynamic label. The original URL now redirects to the site homepage; the archive copy is the readable one."
  - type: datasheet
    title: BRECOclassic AT5 CLA timing belt data sheet (Roth Ingenieurbuero copy)
    url: https://www.roth-ing.de/fileadmin/user_upload/Datenblaetter/ENG/timing_belts/AT5_Classic.pdf
    archive_url: http://web.archive.org/web/20241106004457/https://www.roth-ing.de/fileadmin/user_upload/Datenblaetter/ENG/timing_belts/AT5_Classic.pdf
    accessed: "2026-11-28"
    notes: "Page 1, steel tension member in TPU, widths 16 / 25 / 32 / 50 / 75 mm: C_spez 0.28e6 / 0.44e6 / 0.56e6 / 0.875e6 / 1.31e6 N; belt weight 0.052 / 0.082 / 0.105 / 0.164 / 0.245 kg/m; admissible tensile force 1120 / 1750 / 2240 / 3500 / 5250 N open length. Page 2: minimum 18 pulley teeth without contraflexure, 25 with. No strand layout or test condition. Archive copy is the readable one."
  - type: datasheet
    title: Gates Mectrol AT5HF SUPER FLEX belt data sheet
    url: https://gates.com/content/dam/documents-library/data-sheets/at5hf-flex-belt-data-sheet.pdf
    accessed: "2026-11-28"
    notes: "High-flex steel cord, truly endless polyurethane belt. 'Specific Belt Stiffness' 101,568 / 169,279 / 287,775 / 372,415 / 592,478 / 897,181 N at 10 / 16 / 25 / 32 / 50 / 75 mm width. No test condition or static / dynamic label."
  - type: paper
    title: "US Patent 5,798,456, Predicting behavior of synchronous flexible webs"
    url: https://patents.google.com/patent/US5798456
    accessed: "2026-11-28"
    notes: "Describes the static force-deflection curve of a synchronous belt as nonlinear, with low stiffness at low initial tension. Stiffness is taken from a static tensile test; the shaker resonance test is used only for damping. No numeric stiffness, frequency or temperature values."
  - type: paper
    title: Wang, Si, Chadha, Allison & Patterson (2018), Nominal Stiffness of GT-2 Rubber-Fiberglass Timing Belts for Dynamic System Modeling and Design, Robotics 7(4), 75 (doi 10.3390/robotics7040075)
    url: https://www.mdpi.com/2218-6581/7/4/75
    accessed: "2026-11-28"
    notes: "Quasi-static pull to rupture at a nominal 0.8 mm/s on a hand-cranked stand; no dynamic test. Contains no dynamic-to-static ratio."
  - type: paper
    title: "Jung & Ramos (2022), A Large Force Haptic Interface with Modular Linear Actuators, arXiv:2203.03516"
    url: https://arxiv.org/pdf/2203.03516
    sha256: 87c40b822b86f40b06bbe786895e205db53bf7bc83ca92794627c8b9780e4acc
    accessed: "2026-11-30"
    notes: "Table I (p. 3): timing belt 'Gates PowerGrip GT3 5MGT, Glass fiber reinforced'; motor Turnigy 9235-100KV, pulley radius 28.245 mm; CFRP rod 1219 mm long, 158 g. Belt width, free span length and pretension are not stated. p. 3: 'The total linear inertia of the moving parts that includes the rod, timing belt, and belt tensioner is 0.533 kg.' Sec. IV (p. 5-6): reflected mass identified from a chirp test at zero motor current, m = 1.116 kg, Fstatic = 5.26 N, aviscous = 7.52 N s/m; 'The rotor and idler pulley reflected inertia were estimated as 0.583 kg by subtracting the inertia of the rod.' Frequency response (p. 6, Fig. 9): end-effector fixed to a solid frame, sinusoidal force command of 50 N; 'cutoff frequency near 30 Hz, and shows resonance around 100 Hz.' p. 7: 'the longitudinal stiffness of the timing belt was identified to 222 N/mm by fitting a linear spring model to the measured data at low frequency (1 Hz, Fig. 11).' The paper gives no belt damping and no frequency dependence of stiffness. The 98.2 Hz static prediction and the 1.04 ratio are PrintDB arithmetic, not the authors'. Text read 2026-11-30 from the arXiv PDF (pypdf text extraction)."
  - type: paper
    title: "Čepon, Manin & Boltežar (2011), Validation of a Flexible Multibody Belt-Drive Model, Strojniški vestnik - Journal of Mechanical Engineering 57(7-8), 539-546 (doi 10.5545/sv-jme.2010.257)"
    url: https://doi.org/10.5545/sv-jme.2010.257
    sha256: c2003309fe0164f7235d9db9144d82eeaa455b2d7034427cd22d59b3c09bcf1a
    accessed: "2026-11-30"
    notes: "Table 1 'Two-pulley belt-drive parameters' (p. 541): V-ribbed belt with five ribs and a K-rib section (5PK, Fig. 2); pulley radius 0.05 m, belt length 1.2 m, pulley inertia 0.013 kg m^2, centre distance 0.45 m, 'Density of the belt material' 0.096 kg/m, axial stiffness EA 30400 N/rib, 'Viscoelastic damping factor' cA 4.1 Ns/rib, bending stiffness EI 5.2e-3 Nm2/rib, Rayleigh alpha 2.8 1/s, Rayleigh beta 1.8e-3 s. The text says these belt properties are 'given in [15] and [16]': Čepon, Manin & Boltežar, Introduction of damping into the flexible multibody belt-drive model, J. Sound Vib. 324 (2009) 283-296, and Mech. Mach. Theory 45 (2010) 1424-1433 (not opened). Cord material, identification frequency, amplitude and tension are not stated in this paper; the drive tests used initial tensions T0 = 310 N and 411 N. The loss factors in this record (eta = 2 pi f cA / EA) assume a Kelvin-Voigt belt and are PrintDB arithmetic. Full-text PDF from the journal site, read 2026-11-30 (pypdf text extraction)."
updated: "2026-11-30"
---

## Overview

PrintSim multiplies the catalogue belt stiffness of Gates neoprene / fiberglass belts by a dynamic factor of 1.85 (see `references/dynamics/belt-tooth-wrap-and-2dof-coupling`). That factor is a fit to resonance measurements on one CoreXY testbed. This record holds the result of a literature survey run on 2026-11-28 that looked for published measurements able to confirm or replace it, together with the catalogue stiffness, mass, temperature and tooth-compliance data the survey turned up.

The first survey read 20 sources. A second one on 2026-11-30 added a 5 mm pitch Gates GT3 actuator and a poly-V belt identification, both checked against the original PDFs. Conclusions about what does not exist are limited to the sources read.

## Dynamic versus static stiffness

- **One direct comparison exists, and it gives a ratio of about 1.0.** Manin et al. (2003) measured an 8 mm pitch glass-cord rubber automotive belt by free decay of a hanging mass (about 34 Hz, about 309 N preload, ambient) and found the stiffness within 5 % of the static pull test once clamp compliance was removed.
- **A second, weaker datapoint on a Gates GT3 belt also gives about 1.0.** Jung & Ramos (2022) built a linear actuator on a Gates PowerGrip GT3 5MGT glass-fibre belt. They identified a longitudinal belt stiffness of 222 N/mm at 1 Hz. With the end-effector fixed, the force response resonates "around 100 Hz", and the rotor plus idler pulley reflect 0.583 kg. If that resonance is the 0.583 kg mass on the 222 N/mm belt, static stiffness alone predicts $\sqrt{222\,000/0.583}/2\pi = 98.2$ Hz, a dynamic-to-static ratio of $(100/98.2)^2 = 1.04$. Reading "around 100 Hz" as ±10 % widens it to 0.84-1.25. The lumped-mass reading of the resonance, the ratio and the range are PrintDB inferences. Belt width, span length and pretension are not stated, and the frequency is read from a figure.
- **No source gives a ratio for 2GT, 3GT, AT3, AT5 or HTD-3M** at 20-300 Hz, and none reports dependence on frequency, amplitude or temperature.
- **Pretension dependence is stated only qualitatively.** Gates says higher installation tension raises tensile modulus; US 5,798,456 says the static curve is soft at low tension.
- **Consequence.** The 1.85 factor is an empirical system calibration, not a measured belt property. Neither glass-cord datapoint shows stiffening near 34-100 Hz. It may be absorbing pretension nonlinearity (the Gates Table 6 value is taken at 0.1 % elongation, about 17-25 N on a 6-9 mm belt), tooth-mesh compliance, idler or pulley-mesh compliance, or frame compliance modelled elsewhere, rather than a frequency effect. This reading is an inference, not a finding of any source.

## Catalogue tensile stiffness

Every figure below is a catalogue value with no stated test method, frequency, pretension or temperature. Treating them as quasi-static follows from their defining formula or the 0.1 % elongation convention.

| Belt | EA per mm width | Printed values |
|---|---|---|
| Gates 2MGT GT3, fiberglass | 2.8-3.15 kN | 4 / 6 / 9 mm: 11.6 / 16.9 / 25.4 kN (Table 6) |
| Gates 3MGT GT3, fiberglass | 4.4-5.25 kN | 6 / 9 / 15 mm: 26.7 / 39.6 / 73.4 kN (Table 6) |
| Gates HTD 3M, fiberglass | 5.2-5.8 kN | 6 / 9 / 15 mm: 31.1 / 46.7 / 86.7 kN (Table 6) |
| BRECOclassic AT3 CLA, steel | 10.0 kN | 10 / 20 / 25 / 35 mm: 100 / 200 / 250 / 350 kN |
| BRECOclassic AT5 CLA, steel | 17.5 kN | 16 / 25 / 32 / 50 mm: 280 / 440 / 560 / 875 kN |
| Gates Mectrol AT5HF, steel | 10.2-12.0 kN | 10 / 16 / 25 mm: 101.6 / 169.3 / 287.8 kN |

The Gates kN values are converted from pounds at 4.4482 N/lb. BRECOclassic is the economy line; its values should not be assumed for BRECOFLEX or Synchroflex. No stiffness sheet was retrieved for Elatech, ContiTech Synchroflex, steel-cord HTD-3M, or AT3 narrower than 10 mm.

## Temperature

The only measurement found is Ogasawara et al. (2011), quasi-static, on an 8 mm pitch chloroprene glass-cord belt.

- **Cord tensile stiffness:** 320 kN at 25 °C to 304 kN at 100 °C, about 2-4 % lower at 50-70 °C (graph reading).
- **Tooth shear modulus:** 16 MPa at 25 °C to 4 MPa at 100 °C, about 25-40 % lower at 50-70 °C (graph reading).

By material class this suggests free-span stiffness of a neoprene / fiberglass belt barely changes at chamber temperature while tooth-mesh stiffness drops substantially. Nothing was found for 2GT or 3GT specifically, for polyurethane steel-cord belts, or for dynamic stiffness.

## Tooth-mesh stiffness

No measured tooth-mesh stiffness for 2 mm or 3 mm pitch was found. Gates recommends prototype experiment. The only number is the Ogasawara model input of 6 µm/N per tooth for a 20 mm wide, 8 mm pitch belt, about 167 N/mm per tooth or about 8.3 N/mm per tooth per mm width if the value applies to the full width. Use it as an order-of-magnitude analogue only.

## Linear mass

Manufacturer nominal values, not weighings: Gates 2M GT 1.4, 3M GT 2.8 and HTD 3M 2.4 g/m per mm width for stock belts; long-length 3MR glass-fibre belting 2.29 g/m per mm width; BRECOclassic AT3 22 g/m at 10 mm; BRECOclassic AT5 52 g/m at 16 mm. Open-ended belting may be lighter than the stock constants: the long-length 3 mm value is 18 % below stock, and a scale-weighed 10 mm 2GT belt in PrintDB is 12.36 g/m against a nominal 14.0 g/m.

## Belt damping and bending stiffness (poly-V analogue)

The only belt damping and bending identification found is for an automotive V-ribbed belt, not a timing belt. Čepon, Manin & Boltežar (2011, Table 1) use, per rib of a 5PK belt: axial stiffness $EA = 30\,400$ N, Kelvin-Voigt axial damping $c_A = 4.1$ N·s, bending stiffness $EI = 5.2\times10^{-3}$ N·m², and Rayleigh coefficients $\alpha = 2.8$ s⁻¹, $\beta = 1.8\times10^{-3}$ s. The values come from their 2009 J. Sound Vib. identification, which was not opened. The cord material is not stated.

For a Kelvin-Voigt belt the axial loss factor grows in proportion to frequency:
$$
\eta(f) = \frac{2\pi f\,c_A}{EA}
$$

| Frequency | 40 Hz | 100 Hz | 150 Hz |
|---|---|---|---|
| $\eta$ (PrintDB arithmetic) | 0.034 | 0.085 | 0.127 |

- The 100 Hz value is close to PrintSim's constant fibreglass-cord belt loss factor of 0.088 (an assumed value, twice the old belt damping ratio 0.044). The source implies strong frequency dependence that a constant value does not capture. This is an order-of-magnitude check only.
- The Rayleigh pair does not extrapolate: $\beta$ alone gives $\zeta = \beta\omega/2 = 0.57$ at 100 Hz (PrintDB arithmetic). It was fitted to the span modes of that rig.
- A poly-V rib is far thicker than a GT2 belt, so the $EI$ value does not test a GT2 bending stiffness. It does confirm the method: fit span natural frequency against tension and take $EI$ from the intercept.

## Not found

- Fibreglass cord tex, strand count or cord pitch for any Gates belt.
- Steel strand layout for any polyurethane belt.
- Any stiffness, mass or cord data from Elatech or ContiTech Synchroflex.
- Any dynamic stiffness, bending stiffness or span damping measurement on a 2 mm or 3 mm pitch belt.

Unread leads from the 2026-11-30 survey (paywalled or bot-blocked, no values taken from them):

- Long, Zhao, Shangguan & Zhu (2020), Modeling and validation of dynamic performances of timing belt driving systems, Mech. Syst. Signal Process. 144, 106910 (doi 10.1016/j.ymssp.2020.106910). The abstract says longitudinal dynamic stiffness depends on belt length, pretension, excitation amplitude and frequency, that damping depends on frequency, and that bending stiffness was measured. This is the most promising unread source.
- Čepon, Manin & Boltežar (2009), J. Sound Vib. 324, 283-296: belt damping against tension and span length.
- Manin, Besson, Michon, Dufour (2008), longitudinal stiffness and damping of multi-ribbed belts by mass ring-down (HAL hal-00506170).
- Pislaru (2001), University of Huddersfield PhD thesis (eprints.hud.ac.uk/4616): a search snippet lists belt-drive resonances of 79-92 Hz on a CNC machine and a belt stiffness estimate.

## Simulation Notes

- Keep `dynamic_stiffening_ratio` labelled as a fitted calibration. A direct measurement of 6-12 mm 2GT stiffness at 10-90 N pretension and 20-300 Hz would settle whether it is a frequency effect or a pretension effect.
- A chamber-temperature model should reduce tooth-mesh stiffness far more than cord stiffness.
- A belt loss factor proportional to frequency, $\eta \approx 0.085\,(f/100\ \text{Hz})$, matches the only identified belt damping and agrees with the present 0.088 near 100 Hz. Test it against the shaper benchmark before adopting it.
