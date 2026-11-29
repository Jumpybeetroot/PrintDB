---
id: references/dynamics/component-loss-factors-modal-strain-energy
schema_version: 1
record_type: reference
domain: dynamics
title: Component Loss Factors for Modal Strain Energy Damping of 3D Printer Structures
summary: Cited room-temperature loss factors (eta = tan delta, ~2 zeta) of the parts of a 3D printer - aluminium, steel, copper, brass, carbon/epoxy, printed ABS / PA / PET-CF, PMMA and aluminium-composite panels, EPDM belt elastomer - and the modal strain energy rule that turns them into a damping ratio per mode. Lists which parts (bolted-joint slip, rail-carriage contact, belt cords, TPU, polycarbonate, printed polymers at chamber temperature) have no openable source.
tags:
  - damping
  - loss-factor
  - tan-delta
  - modal-strain-energy
  - dma
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\eta_e"
    unit: dimensionless
    description: Loss factor of component e (energy dissipated per radian of a cycle over peak stored strain energy; tan delta for a viscoelastic material)
  - symbol: "U_e"
    unit: J
    description: Strain energy stored in component e in the mode shape, 1/2 u_e^T K_e u_e
  - symbol: "\\eta_r"
    unit: dimensionless
    description: Loss factor of mode r
  - symbol: "\\zeta_r"
    unit: dimensionless
    description: Equivalent viscous damping ratio of mode r at resonance
constants:
  aluminium_loss_factor_ratio: 0.0001
  steel_loss_factor_ratio: 0.0002
  copper_loss_factor_ratio: 0.002
  brass_loss_factor_ratio: 0.001
  cfrp_ud_loss_factor_ratio: 0.002
  cfrp_laminate_loss_factor_ratio: 0.0036
  abs_printed_loss_factor_ratio: 0.06
  abs_printed_low_loss_factor_ratio: 0.0114
  linear_guide_loss_factor_ratio: 0.031
  linear_guide_low_loss_factor_ratio: 0.006
  pa_cf_printed_loss_factor_ratio: 0.0625
  pet_cf_printed_loss_factor_ratio: 0.009
  pmma_sheet_loss_factor_ratio: 0.03
  acm_sheet_loss_factor_ratio: 0.0057
  belt_elastomer_epdm_loss_factor_ratio: 0.07
  glass_fibre_intrinsic_loss_factor_ratio: 0.0011
  aramid_fibre_intrinsic_loss_factor_ratio: 0.015
  belt_elastomer_epdm_hot_loss_factor_ratio: 0.05
  sorbothane_50_duro_5hz_loss_factor_ratio: 0.57
  sorbothane_50_duro_50hz_loss_factor_ratio: 0.65
  low_damping_rubber_loss_factor_ratio: 0.05
related_ids:
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/materials_mechanics/extrusion-cavity-fillings-composite-damping
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/benchtop-isolator-feet-stiffness
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - references/materials_mechanics/hertzian-linear-rail-contact
  - references/materials_mechanics/bolted-enclosure-panels-mitc4
  - references/dynamics/linear-ball-guide-damping-ratio
  - references/materials_mechanics/aluminium-thermoelastic-zener-damping
  - references/materials_mechanics/fdm-polymer-dma-loss-factor
  - references/materials_mechanics/cfrp-laminate-flexural-loss-factor
  - references/dynamics/bolted-joint-microslip-damping
  - references/dynamics/elastomer-loss-factor-frequency-temperature
  - materials/aluminum-6063-t5
  - materials/steel-4140
  - materials/generic-abs
  - materials/generic-pa12-cf15
  - materials/generic-pet-cf15-annealed
  - materials/acrylic-pmma-sheet
  - materials/acm-dibond-panel
sources:
  - type: paper
    title: "T. Irvine, Damping Properties of Materials, Rev D (2010), Tables 2 and 7, reproducing L. Cremer, M. Heckl, Structure-Borne Sound (Springer, 1988)"
    url: http://www.vibrationdata.com/tutorials_alt/damping.pdf
    accessed: "2026-11-28"
    notes: "~20 C. Flexural loss factor aluminium ~1e-4 (longitudinal 0.3-10e-5); steel longitudinal 0.2-3e-4; iron flexural 2-6e-4; polycrystalline copper ~2e-3; brass flexural < 1e-3; Plexiglas 2-4e-2. Cremer & Heckl itself was not opened (secondary reproduction)."
  - type: paper
    title: "B. J. Deaner, M. S. Allen, M. J. Starr, D. J. Segalman, Investigation of Modal Iwan Models for Structures with Bolted Joints, ASME IDETC2013-13257"
    url: https://www.osti.gov/servlets/purl/1078918
    accessed: "2026-11-28"
    notes: "Table 2: monolithic 304 SS beam, free-free, mode 1 zeta 0.010 % (0.016 % with bungees) -> eta ~2e-4 (upper bound on material damping, includes support loss). Table 3: bolted two-beam structure, mode 1 zeta 1.2 / 0.29 / 0.16 % at 1.13 / 3.39 / 5.65 N m bolt torque (whole-structure values, not a joint-element loss factor)."
  - type: paper
    title: "H. Sol, H. Rahier, J. Gu, Prediction and Measurement of the Damping Ratios of Laminated Polymer Composite Plates, Materials 13(15):3370 (2020)"
    url: https://doi.org/10.3390/ma13153370
    accessed: "2026-11-28"
    notes: "Tables 6 and 8, impulse excitation 87-490 Hz: carbon/epoxy ply tan delta E1 0.00074, E2 0.00744, G12 0.0102; (0/-45/45/-45/0)s laminate modes zeta 0.10-0.18 % (eta 0.002-0.0036). Test temperature not stated."
  - type: paper
    title: "J. Struz et al., Wear and Dynamic Mechanical Analysis (DMA) of Samples Produced via Fused Deposition Modelling, Polymers 16(21):3018 (2024)"
    url: https://doi.org/10.3390/polym16213018
    accessed: "2026-11-28"
    notes: "Table 9 and Section 3.2, 3-point bending at 3 Hz (Table 6), 2 C/min, 100 % rectilinear infill, 0.3 mm layers, values over 20-40 C: ABS 0.055-0.065, ASA ~0.03 (constant to slightly increasing up to 60 C), PETG ~0.02 (constant to ~45 C), PLA ~0.03, PA 0.05-0.075."
  - type: paper
    title: "D. Economides, M. Islam, K. Baxevanakis, Polymers 16(23):3336 (2024) - DMA of printed PETG-CF"
    url: https://doi.org/10.3390/polym16233336
    accessed: "2026-11-28"
    notes: "3-point bending, isothermal 22-25 C, frequency sweep 1-100 Hz, 100 % infill: tan delta 0.0082 longitudinal, ~0.0098 latitudinal. Used as the proxy for printed PET-CF (no PET-CF source found)."
  - type: paper
    title: "R. Ciganas, A. Kalinauskis, A. Cigane, Polymers 18(5):563 (2026) - DMA of printed PA12-CF15"
    url: https://doi.org/10.3390/polym18050563
    accessed: "2026-11-28"
    notes: "Tensile DMA per ISO 6721, 1 C/min, 23-120 C: tan delta peak at ~55 C at 1 Hz (no magnitude reported). A 50-60 C chamber therefore sits on the glass transition of as-printed PA12-CF."
  - type: paper
    title: "J. Kruzelak et al., Materials 16(16):5596 (2023) - EPDM vulcanizates"
    url: https://doi.org/10.3390/ma16165596
    accessed: "2026-11-28"
    notes: "Tables 3-4, tensile DMA at 10 Hz: loss factor tan delta 0.06-0.08 at 20 C (unfilled 0.06-0.07), 0.03-0.07 at 50 C. A second EPDM compound (Sowinska et al., Polymers 12(6):1220, 2020, 5 Hz) gives 0.17-0.21 at 25 C: compound and filler change EPDM damping about threefold."
  - type: paper
    title: "F. Pelisson, M. Fily, P. Butaud, V. Placet, M. Ouisse, New insights into the damping behavior of inorganic, synthetic and plant single fibres using vibration method under vacuum conditions (Institut FEMTO-ST, 2025, author version)"
    url: https://publiweb.femto-st.fr/tntnet/entries/21925/documents/author/data
    accessed: "2026-11-29"
    notes: "Cantilevered single fibre in a resin drop, first bending mode, free decay filmed at up to 1700 fps, vacuum 5e-3 mbar (air damping removed). Intrinsic loss factor: glass 0.11 %, basalt 0.15 %, carbon 0.18 %, flax 0.66 %, hemp 0.93 %, nettle 1.1 %, PA11 and regenerated cellulose 1.3 %, aramid (DuPont Kevlar 29) 1.5 % (Fig. 10, Sec. 3). At ambient pressure the apparent values are much higher."
  - type: paper
    title: "F. Pelisson, M. Ouisse, V. Placet, P. Butaud, Single fibre damping: insight, advances and challenges, Comptes Rendus Mecanique 353 (2025) 1405-1423"
    url: https://doi.org/10.5802/crmeca.341
    accessed: "2026-11-29"
    notes: "Review, Table 1 and Sec. 4: Kevlar 1.2-1.8 % by torsional pendulum (1994); Stauff et al. glass fibre loss factor 14.8 % at ambient falling to ~0.8 % at 0.09 Pa; damping of one fibre type varies strongly with method."
  - type: datasheet
    title: "3A Composites, DIBOND product guide (EN), technical data - acoustical properties"
    url: https://www.display.3acomposites.com/files/downloads/products/en/aluminium-composite-sheets/EN_DIBOND_ProductGuide.pdf
    accessed: "2026-11-28"
    notes: "Loss factor (d) 0.0048 / 0.0057 / 0.0072 / 0.0102 for 2 / 3 / 4 / 6 mm panels (method, frequency, temperature not stated)."
  - type: datasheet
    title: "Sorbothane Inc., Data Sheet 101, Material Properties of Sorbothane (effective 8/17/21)"
    url: https://www.sorbothane.com/wp-content/uploads/101-sorbothane-material-properties.pdf
    accessed: "2026-11-28"
    notes: "50 Shore 00: tangent delta 0.57 / 0.62 / 0.64 / 0.65 at 5 / 15 / 30 / 50 Hz (10-20 % strain); 30 duro 0.72-0.80; 70 duro 0.28-0.37."
  - type: paper
    title: "J. C. Snowdon, Vibration Isolation: Use and Characterization, NBS Handbook 128 (1979), pp. 12 and 47"
    url: https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook128.pdf
    accessed: "2026-11-28"
    notes: "Damping factor ~0.1 or less for low-damping rubbers (~0.05 for natural rubber, neoprene, SBR); ~1.0 for high-damping rubbers."
updated: "2026-11-29"
---

## Overview

For a structure assembled from parts of different damping, the loss factor of a mode is the average of the part loss factors weighted by how much of the mode's strain energy each part stores (modal strain energy method). This record holds the part loss factors PrintSim uses for that average (`printsim.fea.modal_damping`), each from a source that was opened, and lists the parts for which no openable source exists.

## Governing Equations

For mode shape $\phi_r$ of the assembled FE model with element stiffness blocks $K_e$:
$$
U_{e,r} = \tfrac12\,\phi_{r,e}^T K_e\,\phi_{r,e}, \qquad
\eta_r = \frac{\sum_e \eta_e\,U_{e,r}}{\sum_e U_{e,r}}, \qquad
\zeta_r = \frac{\eta_r}{2}
$$
Springs in series carry one force, so their strain energies are in proportion to their compliances; for a belt drive with cord, tooth-mesh and idler compliances $c_i$, $\eta = \sum_i \eta_i c_i / \sum_i c_i$. The method is the first-order perturbation of the complex eigenvalue of $K^* = \sum_e K_e(1 + i\eta_e)$: $\mathrm{Im}\,\lambda_r^* / \mathrm{Re}\,\lambda_r^* = \eta_r + O(\eta^2)$. A uniform $\eta$ gives the same $\zeta = \eta/2$ for every mode. (Method: Ungar & Kerwin, J. Acoust. Soc. Am. 34(7):954, 1962; Johnson & Kienholz, AIAA J. 20(9):1284, 1982 - named for the method only, not opened, no values taken.)

## Values (room temperature unless stated)

| Component | eta | Source |
|---|---|---|
| Aluminium (wrought, cast, sheet) | 1e-4 | Cremer & Heckl via Irvine 2010, Table 2 (generic aluminium; no alloy-specific value found) |
| Steel | 2e-4 | Deaner et al. 2013 Table 2 (304 SS beam, mode 1); within Cremer & Heckl 0.2-3e-4 |
| Copper (polycrystalline) | 2e-3 | Cremer & Heckl via Irvine 2010 |
| Brass | 1e-3 (upper bound "< 1e-3") | Cremer & Heckl via Irvine 2010 |
| Carbon/epoxy, fibre-dominated tube | 2e-3 | Sol et al. 2020 (laminate modes eta 0.002-0.0036, lower end) |
| Carbon/epoxy laminate, twill, +/-45 | 3.6e-3 | Sol et al. 2020 (upper end) |
| Printed ABS | 0.06 (low bound 0.0114) | Struz et al. 2024 (0.055-0.065, 3 Hz); He, Ning & Khan, Polymers 15(2):257 (2023) Table 4: 0.0114-0.0120 at 1 Hz, unreconciled (`references/materials_mechanics/fdm-polymer-dma-loss-factor`) |
| Printed PA (unfilled), proxy for PA12-CF | 0.0625 | Struz et al. 2024 (0.05-0.075) |
| Printed PETG-CF, proxy for PET-CF | 0.009 | Economides et al. 2024 (0.0082-0.0098) |
| Recirculating-ball rail carriage contact (extrapolated) | 0.031 (range 0.006-0.031) | Imai & Noguchi, J. JSPE 87(8):704 (2021): dry size-25 guide zeta 0.3-1.55 %, lower with preload, higher with oil (`references/dynamics/linear-ball-guide-damping-ratio`) |
| Aluminium sheet in bending | max(1e-4, Zener thermoelastic) | `references/materials_mechanics/aluminium-thermoelastic-zener-damping` (NASA TM-104626 check within 4.4 %) |
| PMMA sheet | 0.03 | Cremer & Heckl via Irvine 2010 (2-4e-2) |
| ACM / Dibond panel | 0.0048-0.0102 by thickness (0.0057 at 3 mm) | 3A Composites product guide |
| Glass fibre, intrinsic (single fibre, vacuum) | 0.0011 | Pelisson et al. 2025 |
| Aramid fibre (Kevlar 29), intrinsic | 0.015 | Pelisson et al. 2025 |
| EPDM belt elastomer | 0.07 at 20 C, 0.05 at 50 C | Kruzelak et al. 2023 (10 Hz) |
| Sorbothane 50 duro | 0.57-0.65 (5-50 Hz) | Sorbothane Data Sheet 101 |
| Low-damping rubber (NR, neoprene, SBR) | ~0.05 | Snowdon, NBS Handbook 128 |

## Assumptions & Valid Domain

- Values are for low strain amplitude and roughly 1-100 Hz. Metal values are generic handbook numbers (one value per metal, not per alloy). Polymer DMA was run at 3 Hz (Struz) or 1-100 Hz (Economides); tan delta varies slowly with frequency in the glassy region.
- **No openable source (PrintSim marks these "assumed" and keeps its previous value):** joint-element loss factor of bolted joints and panel fasteners (every value found - NASA SP-8050 zeta 3-10 % at launch amplitudes, Deaner et al. 0.16-1.2 % - is a whole-structure modal damping, and Deaner and NASA CR-1596 report little friction damping at low amplitude); linear profile-rail carriage contact at miniature size with grease (the size-25 dry measurement is extrapolated); a cord-level loss factor of twisted, RFL-bonded belt cords and any measured longitudinal damping of a timing-belt span (only intrinsic single-fibre values exist: glass 0.0011, aramid 0.015, Pelisson et al. 2025 - lower bounds for a cord, which adds filament friction and adhesive hysteresis); TPU / cast PU; polycarbonate sheet; polychloroprene at room temperature; PPA-CF, PPS-CF, PC/PBT-GF, titanium; every printed polymer at a 50-60 C chamber temperature (only the trend is known: PETG and PLA rise above ~45 C, PA12-CF peaks near 55 C, ABS/ASA stay near their room-temperature values to 60 C).
- Where joint compliance is folded into beam end-fixity (frame corner joints) or into a condensed superelement (bolted printed assemblies), the joint's energy cannot be separated from the parts it joins, so its slip loss is not represented by a joint loss factor.

## Simulation Notes (`printsim`)

- `printsim.fea.modal_damping` reads these constants (`<component>_loss_factor_ratio`) with identical code fallbacks, weights them by the per-element strain energy of the shared `GlobalSystem` blocks (beams, MITC4 shells, fastener springs by bay, Craig-Bampton superelements) under the X/Y inertial load patterns, and adds the belt (cord / tooth / idler series shares) and gantry-bracket body material in series.
- Measured damping is a held-out check only; none of these values was adjusted toward printer measurements.

## Worked Example

Two springs in series, $k_1 = 2\times10^5$ N/m aluminium-like ($\eta_1 = 0.002$) and $k_2 = 5\times10^4$ N/m rubber-like ($\eta_2 = 0.10$): energy shares $c_1/(c_1 + c_2) = 0.2$ and $0.8$, so $\eta = 0.2\cdot0.002 + 0.8\cdot0.10 = 0.0804$, $\zeta = 0.0402$ (`tests/test_modal_damping.py`).
