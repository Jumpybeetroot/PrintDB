---
schema_version: 1
id: references/dynamics/bolted-joint-microslip-damping
record_type: reference
domain: dynamics
title: "Bolted-Joint Microslip Damping — Measured Energy per Cycle, Power-Law Exponents, Preload Trend and Bolted vs Welded Frames (Orion M4 Beam, Sandia Lap Joints, Irvine Compilation)"
summary: "Measured joint damping: a three-M4-bolt aluminium lap beam whose damping ratio falls from 0.29 % to 0.14 % as bolt torque rises from 0.10 to 0.80 N m (Teloli et al.); Sandia steel/titanium joints where energy dissipated per cycle follows force^2.4 to 2.9 (a jointless bar gives 2.02), damping falls as clamp load rises, and damping drops about 25 % over 28,000 cycles; and, via Irvine (2010), a bolted steel frame near 30 Hz at 2.2-5.3 % (welded twin 1.2-2.2 %) rising with initial deflection, against 3-5 % in steel-building design codes. No data for M3-M6 polymer-to-metal joints or T-slot extrusion joints."
verification: datasheet
updated: "2026-11-30"
used_by:
  - printsim
tags:
  - damping
  - bolted-joint
  - microslip
  - friction-damping
  - iwan-model
  - preload
  - strain-energy-damping
  - printsim
related_ids:
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - references/materials_mechanics/rough-contact-stiffness-bolted-printed-joints
  - references/dynamics/friction-stribeck-lugre-stick-slip
constants:
  orion_m4_beam_natural_frequency_0p10nm_hz: 1714.0
  orion_m4_beam_half_power_bandwidth_0p10nm_hz: 9.90
  orion_m4_beam_damping_ratio_0p10nm_ratio: 0.00289
  orion_m4_beam_natural_frequency_0p20nm_hz: 1735.0
  orion_m4_beam_half_power_bandwidth_0p20nm_hz: 8.43
  orion_m4_beam_damping_ratio_0p20nm_ratio: 0.00243
  orion_m4_beam_natural_frequency_0p30nm_hz: 1749.0
  orion_m4_beam_half_power_bandwidth_0p30nm_hz: 5.18
  orion_m4_beam_damping_ratio_0p30nm_ratio: 0.00148
  orion_m4_beam_natural_frequency_0p80nm_hz: 1754.0
  orion_m4_beam_half_power_bandwidth_0p80nm_hz: 4.97
  orion_m4_beam_damping_ratio_0p80nm_ratio: 0.00142
  orion_m4_beam_excitation_force_n: 0.010
  sandia_bolted_lap_bolt_torque_nm: 9.6
  sandia_bolted_lap_clamp_force_n: 7560.0
  sandia_bolted_lap_resonance_hz: 275.0
  sandia_bolted_lap_energy_per_cycle_267n_nm: 4.30e-6
  sandia_bolted_lap_energy_per_cycle_534n_nm: 2.21e-5
  sandia_bolted_lap_energy_per_cycle_801n_nm: 5.88e-5
  sandia_bolted_lap_energy_per_cycle_1068n_nm: 1.204e-4
  sandia_bolted_lap_energy_per_cycle_1423n_nm: 2.533e-4
  sandia_bolted_lap_energy_force_exponent_ratio: 2.429
  sandia_bolted_lap_energy_force_exponent_ringdown_ratio: 2.41
  sandia_jointless_bar_energy_force_exponent_ratio: 2.02
  sandia_bolted_lap_damping_ratio_fresh_ratio: 0.004
  sandia_bolted_lap_damping_ratio_after_28000_cycles_ratio: 0.003
  sandia_bolted_lap_reassembly_scatter_min_pct: 20.0
  sandia_bolted_lap_reassembly_scatter_max_pct: 30.0
  sandia_flat_interface_energy_per_cycle_5338n_clamp_534n_nm: 1.51e-5
  sandia_flat_interface_energy_per_cycle_5338n_clamp_801n_nm: 4.14e-5
  sandia_flat_interface_energy_per_cycle_5338n_clamp_1068n_nm: 9.41e-5
  sandia_flat_interface_energy_per_cycle_5338n_clamp_1423n_nm: 2.35e-4
  sandia_flat_interface_energy_force_exponent_8896n_clamp_ratio: 2.56
  sandia_flat_interface_energy_force_exponent_7117n_clamp_ratio: 2.66
  sandia_flat_interface_energy_force_exponent_5338n_clamp_ratio: 2.74
  sandia_flat_interface_energy_force_exponent_3559n_clamp_ratio: 2.86
  sandia_flat_interface_damping_force_exponent_8896n_clamp_ratio: 0.59
  sandia_flat_interface_damping_force_exponent_7117n_clamp_ratio: 0.66
  sandia_flat_interface_damping_force_exponent_5338n_clamp_ratio: 0.73
  sandia_flat_interface_damping_force_exponent_3559n_clamp_ratio: 0.83
  iwan_bolted_leg_slip_force_n: 2242.0
  iwan_bolted_leg_phi_max_mm: 0.01852
  iwan_bolted_leg_chi_ratio: -0.58
  iwan_bolted_leg_beta_ratio: 10.0
  asoor2010_bolted_frame_damping_12p5kg_ratio: 0.022
  asoor2010_bolted_frame_damping_25kg_ratio: 0.033
  asoor2010_bolted_frame_damping_37p5kg_ratio: 0.038
  asoor2010_bolted_frame_damping_50kg_ratio: 0.041
  asoor2010_bolted_frame_damping_62p5kg_ratio: 0.047
  asoor2010_bolted_frame_damping_75kg_ratio: 0.053
  asoor2010_bolted_frame_damping_mean_ratio: 0.039
  asoor2010_welded_frame_damping_12p5kg_ratio: 0.012
  asoor2010_welded_frame_damping_75kg_ratio: 0.022
  asoor2010_welded_frame_damping_mean_ratio: 0.015
  asoor2010_welded_frame_fundamental_hz: 30
  hartwigsen2003_jointed_frame_fundamental_hz: 24.3
  hartwigsen2003_jointed_frame_damping_ratio: 0.0004
  hartwigsen2003_monolithic_frame_fundamental_hz: 24.6
  hartwigsen2003_monolithic_frame_damping_ratio: 0.0012
  hartwigsen2003_jointed_beam_fundamental_hz: 132
  hartwigsen2003_monolithic_beam_fundamental_hz: 139
  nrc_rg161_welded_or_friction_bolted_steel_damping_ratio: 0.03
  nrc_rg161_bearing_bolted_steel_damping_ratio: 0.05
  asnzs1170_welded_steel_wind_damping_ratio: 0.02
  asnzs1170_bolted_steel_wind_damping_ratio: 0.05
variables:
  - symbol: "E_{cyc}"
    unit: J
    description: "Energy dissipated per vibration cycle in the joint (constants use the canonical N*m suffix; 1 N*m = 1 J)"
  - symbol: "F"
    unit: N
    description: "Peak tangential (shear) force amplitude across the joint"
  - symbol: "n"
    unit: dimensionless
    description: "Power-law exponent in E_cyc = k F^n (2 = linear damping, 3 = Mindlin/Goodman microslip limit)"
  - symbol: "\\zeta"
    unit: dimensionless
    description: "Equivalent viscous damping ratio of the test system, 1/(2Q)"
  - symbol: "\\chi, \\beta, F_S, \\phi_{max}"
    unit: mixed
    description: "Segalman four-parameter Iwan model: power-law exponent parameter (n = 3 + chi), shape ratio, macroslip force, and slip displacement at macroslip"
sources:
  - type: paper
    title: "Teloli, Butaud, Chevallier & da Silva, Good practices for designing and experimental testing of dynamically excited jointed structures: The Orion beam, Mech. Syst. Signal Process. 163 (2022) 108172; dataset article Data in Brief 39 (2021) 107627, doi:10.1016/j.dib.2021.107627"
    url: "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8633856/"
    accessed: "2026-11-28"
    notes: "Two duraluminium beams 200 x 30 x 2 mm (2790 kg/m^3, E = 73 GPa), three M4 bolts with washers, 12 x 12 mm contact patches; centre bolt always 0.80 N m, outer bolts varied. Natural frequency and half-power bandwidth from Table 4 of the companion MSSP paper, read from the author preprint, at 10 mN excitation. Damping ratio = bandwidth / (2 fn) was computed during the source check, not stated by the authors. Temperature not stated. Raw data: Mendeley Data doi:10.17632/p4fg6snh3r.1."
  - type: paper
    title: "D. L. Gregory, B. R. Resor, R. G. Coleman & D. O. Smallwood, Experimental Investigations of an Inclined Lap-Type Bolted Joint, Sandia report SAND2003-1193, April 2003"
    url: "https://www.osti.gov/servlets/purl/810683"
    accessed: "2026-11-29"
    notes: "Single-bolt inclined lap joint, titanium on stainless steel, torque 85 in-lb (9.6 N m), computed clamp about 1700 lbf (7.6 kN), bolt size not stated, sine at resonance 269-278 Hz. Table 4 (p.23): energy per cycle 3.805e-5 / 1.956e-4 / 5.207e-4 / 1.066e-3 / 2.242e-3 in-lb at 60 / 120 / 180 / 240 / 320 lbf by Q at resonance; hysteresis-loop methods up to 12 % lower. Fig. 10: exponent 2.429 (SD 0.052) over nine reassemblies; Figs. 48, 51: ring-down 2.41 (SD 0.057); Fig. 50: solid leg 2.02. Fig. 18 (p.17): damping ratio about 0.4 % falling to 0.3 % over 28,000 cycles at 120 lbf, restored by reassembly. Reassembly scatter 20-30 %. Temperature not stated."
  - type: paper
    title: "D. O. Smallwood, D. L. Gregory & R. G. Coleman, Damping Investigations of a Simplified Frictional Shear Joint, Sandia report SAND2000-1929C, 71st Shock and Vibration Symposium, November 2000"
    url: "https://www.osti.gov/servlets/purl/769057"
    accessed: "2026-11-29"
    notes: "Bolt-free flat 4340 steel friction interface (about 32 micro-inch rms) clamped by rollers, 330-340 Hz. Table 1 (p.10): energy per cycle 1.34e-4 / 3.66e-4 / 8.33e-4 / 2.08e-3 in-lb at 120 / 180 / 240 / 320 lbf with 1200 lbf normal force; three methods agree within 4 %. Fig. 7: energy exponent 2.56 / 2.66 / 2.74 / 2.86 at 2000 / 1600 / 1200 / 800 lbf normal force, solid bar 2.02. Fig. 6: slope of damping ratio versus force 0.59 / 0.66 / 0.73 / 0.83 at the same loads. Graph-read damping ratios (about 0.17-0.35 % at 60 lbf, 0.45-1.1 % at 240-320 lbf, solid bar about 0.023 %) are not stored as constants."
  - type: paper
    title: "D. J. Segalman, A Four-Parameter Iwan Model for Lap-Type Joints, Sandia report SAND2002-3828, November 2002"
    url: "https://digital.library.unt.edu/ark:/67531/metadc734906/m2/1/high_res_d/805877.pdf"
    accessed: "2026-11-29"
    notes: "p.10, Eq. 12: dissipation exponent for lap joints lies between 2.0 and 3.0. Fig. 7 (p.22): fit to the bolted leg gives 3 + chi = 2.42 with F_S = 504 lbf, phi_max = 7.29e-4 in, chi = -0.58, beta = 10. F_S was assumed, not fitted."
  - type: paper
    title: "T. Irvine, The Damping Characteristics of Bolted and Welded Joints, Vibrationdata tutorial, June 25, 2010"
    url: "https://www.vibrationdata.com/tutorials2/bolted_joint_damping.pdf"
    sha256: dfe087733c1eb8090d543fd5e3db7a881c81d32c86c4a54af02113d9679897a3
    accessed: "2026-11-30"
    notes: "A compilation; every value is second-hand. Table 1 (p.2), US NRC Regulatory Guide 1.61 (March 2007), steel buildings, operating-basis earthquake: welded steel or bolted steel with friction connections 3 %, bolted steel with bearing connections 5 %. Table 2 (p.3), AS/NZS 1170.2:2002, steel buildings, wind: welded 2 %, bolted 5 %. Sandia beam test (p.3, from Hartwigsen et al., Experimental study of non-linear effects in a typical shear lap joint configuration, J. Sound Vib. 2003): low-carbon steel beams 20.25 x 1 x 0.25 in, free-free on 6 ft nylon cords, impulse hammer; fundamental 132 Hz jointed, 139 Hz monolithic. Table 3 (p.6), Sandia frame with welded corners and one cut leg rejoined by bolted lap plates (monolithic twin has the plates welded): jointed 24.3 Hz, 0.04 %; monolithic 24.6 Hz, 0.12 %. Table 5 (p.7), from A. Asoor & M. Pashaei, Experimental Study on the Effects of Type of Joint on Damping, World Applied Sciences Journal 8(5), 2010: two identical frames, one welded and one bolted; initial static load 12.5 / 25 / 37.5 / 50 / 62.5 / 75 kg hung on a wire rope that was cut to start a ring-down; welded 1.2 / 1.3 / 1.3 / 1.4 / 1.9 / 2.2 % (mean 1.5 %), bolted 2.2 / 3.3 / 3.8 / 4.1 / 4.7 / 5.3 % (mean 3.9 %). Irvine says the source did not state the material ('presumably steel') or the bolted joint type, and that a time history shows the welded frame near 30 Hz. Text read 2026-11-30 from the PDF (pypdf text extraction)."
---

## Overview

Bolted joints dissipate energy by microslip at the edge of the clamped contact. The measured signature is that energy per cycle grows faster than the square of the force amplitude, so the joint's equivalent loss factor rises with amplitude and falls with preload. A single constant loss factor per joint is valid only at a stated amplitude and preload.

The Orion, Sandia report and Iwan constants passed a three-vote source check in deep-research runs on 2026-11-28 and 2026-11-29. The frame and design-code constants were added on 2026-11-30 from one read of the Irvine (2010) compilation, so they are second-hand. Imperial values were converted with 1 lbf = 4.44822 N and 1 in-lb = 0.112985 N m.

## Governing Equations

$$
E_{cyc} = k\,F^{\,n}, \quad 2 < n \le 3; \qquad \eta_{joint} = \frac{E_{cyc}}{2\pi\,U_{max}} \;\propto\; F^{\,n-2} \ \ \text{if } U_{max}\propto F^2
$$

The second relation is an inference (stored energy quadratic in force), not a statement from the Sandia reports. In Segalman's four-parameter Iwan model $n = 3 + \chi$.

## Measured Values

Orion beam, three M4 bolts, aluminium to aluminium, about 1.7 kHz, 10 mN excitation:

| Outer-bolt torque (N m) | fn (Hz) | Half-power bandwidth (Hz) | Damping ratio | Loss factor |
|---|---|---|---|---|
| 0.10 | 1714 | 9.90 | 0.29 % | 0.58 % |
| 0.20 | 1735 | 8.43 | 0.24 % | 0.49 % |
| 0.30 | 1749 | 5.18 | 0.15 % | 0.30 % |
| 0.80 | 1754 | 4.97 | 0.14 % | 0.28 % |

Sandia energy per cycle:

| Specimen | Clamp (N) | Force amplitude (N) | Energy per cycle (J) |
|---|---|---|---|
| Titanium/stainless bolted lap, SAND2003-1193 Table 4 | 7560 | 267 / 534 / 801 / 1068 / 1423 | 4.30e-6 / 2.21e-5 / 5.88e-5 / 1.204e-4 / 2.533e-4 |
| 4340 steel flat interface, SAND2000-1929C Table 1 | 5338 | 534 / 801 / 1068 / 1423 | 1.51e-5 / 4.14e-5 / 9.41e-5 / 2.35e-4 |

Whole-frame damping, fundamental mode, via Irvine (2010):

| Structure | fn (Hz) | Damping ratio | Conditions |
|---|---|---|---|
| Bolted frame (Asoor & Pashaei) | not stated | 2.2 / 3.3 / 3.8 / 4.1 / 4.7 / 5.3 % (mean 3.9 %) | Ring-down from an initial static load of 12.5 / 25 / 37.5 / 50 / 62.5 / 75 kg; material and bolt type not stated |
| Welded twin frame | about 30 | 1.2 / 1.3 / 1.3 / 1.4 / 1.9 / 2.2 % (mean 1.5 %) | Same loads |
| Sandia frame, bolted lap splice, welded corners | 24.3 | 0.04 % | Free-free, impulse hammer |
| Sandia frame, monolithic | 24.6 | 0.12 % | Same |

The Sandia frame damps less with its bolted splice than without it, as tabulated. Irvine quotes the original authors' conclusion that the welded corners did not show much microslip.

Design-code damping ratios for steel buildings, for analysis when no measurement exists: welded or friction-bolted 3 % and bearing-bolted 5 % (US NRC RG 1.61, earthquake); welded 2 % and bolted 5 % (AS/NZS 1170.2, wind).

## Assumptions & Valid Domain

- **Not printer hardware:** the Sandia specimens are steel and titanium at 3.6-8.9 kN clamp load and 220-340 Hz with force amplitudes of 267 N and up. Printer joints see a few newtons at 1-3 kN clamp load. Use the exponents and trends, not the absolute energies.
- **System values:** every damping ratio here is for the whole test structure (beam or mass on a jointed leg) and includes material and rig losses. None is a per-joint loss factor.
- **Orion:** one geometry at 1.7 kHz, preload given as torque not tension, alloy is 2xxx duraluminium, and the ratios were derived from a preprint table.
- **History:** a run-in joint damps about 25 % less than a freshly assembled one, and reassembly scatter is 20-30 %.
- **Frames:** the Asoor & Pashaei frames are probably steel, their excitation is a large initial deflection, and their joint type is unknown. The design-code values are building guidance, not tests.
- **None found:** M3-M6 polymer-to-metal joints, T-slot extrusion joints (L-brackets, blind joints, gussets, corner cubes), any printer-frame damping measurement, or temperature dependence.
- Rule of thumb, not checked: a 2024 review (Wang et al., Friction 12, doi:10.1007/s40544-023-0809-8, Sec. 3.1) states that energy per cycle in a bolted joint is independent of frequency.

## Simulation Notes (`printsim`)

- Model joint damping as amplitude dependent, with the equivalent loss factor rising roughly as force^0.4 to ^0.9 and falling with preload. A constant value needs a stated reference amplitude.
- The Orion numbers bound the low-amplitude damping an aluminium M4 lap joint adds to a beam: about 0.15 percentage points of damping ratio between loose and tight.
- PrintSim's assumed frame base damping ratio of 0.039 equals the mean of the bolted Asoor & Pashaei frame, but that mean comes from large initial deflections. At the smallest load the same frame gave 2.2 %, and shaper-test excitation is small, so treat 0.039 as an upper bound rather than a typical value. This is an inference.
