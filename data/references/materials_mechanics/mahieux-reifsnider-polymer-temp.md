---
id: references/materials_mechanics/mahieux-reifsnider-polymer-temp
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Mahieux-Reifsnider Temperature-Dependent Polymer Modulus & Heated-Chamber Creep
summary: Smooth Weibull glass-transition stiffness retention E(T) and G(T) for printed polymers and carbon-fiber epoxy matrices, plus sustained-load AWD belt tension creep limits.
tags:
  - polymer
  - temperature
  - creep
  - hdt
  - chamber
  - printsim
verification: unverified
used_by:
  - printsim
variables:
  - symbol: "E(T)"
    unit: Pa
    description: Effective elastic modulus at chamber temperature T (in Kelvin)
  - symbol: "T_g"
    unit: K
    description: Polymer or epoxy matrix glass-transition temperature
  - symbol: "m"
    unit: dimensionless
    description: Weibull transition steepness exponent (Mahieux-Reifsnider parameter)
constants:
  abs_creep_limit_n: 35.0
  pa12_cf_creep_limit_n: 65.0
  pet_cf_creep_limit_n: 85.0
  ppa_cf_creep_limit_n: 120.0
  pps_cf_creep_limit_n: 140.0
related_ids:
  - materials/generic-abs
  - materials/generic-pa12-cf15
  - materials/generic-pet-cf15-annealed
  - materials/generic-ppa-cf-annealed
  - materials/generic-pps-cf-annealed
  - materials/carbon-fiber-torsional-45-high-tg
sources:
  - type: paper
    title: "Mahieux & Reifsnider (2001), Property modeling across transition temperatures in polymers: a robust stiffness-temperature model, Polymer 42(7), 3281-3291"
    url: https://doi.org/10.1016/S0032-3861(00)00614-5
    accessed: "2026-11-26"
    notes: "Full title and pages confirmed against Crossref 2026-11-26. The article is closed access and was not opened; the equation form was checked against the first author's open dissertation (next entry), on which the paper is based."
  - type: paper
    title: Mahieux (1999), A Systematic Stiffness-Temperature Model for Polymers and Applications to the Prediction of Composite Behavior (Ph.D. dissertation, Virginia Tech)
    url: https://vtechworks.lib.vt.edu/items/6eead707-4515-449e-8311-689334ace8d4
    accessed: "2026-11-26"
    notes: "Added 2026-11-26 (open access, handle 10919/26479; PDF read). Equation 51: E = (E_1 - E_3) exp(-(T/T_2)^m_2) + E_3 exp(-(T/T_3)^m_3); Equation 52 adds a beta-transition term (E_1 - E_2) exp(-(T/T_1)^m_1). T_i are transition temperatures in kelvin, E_i the instantaneous moduli at the start of each plateau, m_i Weibull moduli. Supports the single-transition form used in this file (flow term held at E_3)."
  - type: datasheet
    title: Bambu Lab ABS Technical Data Sheet V3.0
    url: https://store.bblcdn.com/s7/default/23b4cf2b83d5470bb96d19970b5f3ae8/Bambu_ABS_Technical_Data_Sheet_V3.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26 (replaces the former single bambulab.com homepage entry). Young's modulus (X-Y) 2200 +/- 190 MPa, bending modulus (X-Y) 1880 +/- 110 MPa, HDT 84 C at 1.8 MPa and 87 C at 0.45 MPa (ISO 75); specimens annealed and dried at 80 C for 12 h."
  - type: datasheet
    title: Bambu Lab ASA Technical Data Sheet V3.0
    url: https://store.bblcdn.com/ad7b08230c164e72856cffbe06bb7dc9.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus (X-Y) 2450 +/- 270 MPa, bending modulus (X-Y) 1920 +/- 130 MPa, HDT 92 C at 1.8 MPa and 100 C at 0.45 MPa."
  - type: datasheet
    title: Bambu Lab PET-CF Technical Data Sheet V3.0
    url: https://store.bblcdn.com/9690d6226f024acab2ba0dd52dabb654.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus (X-Y) 4730 +/- 260 MPa, bending modulus (X-Y) 5320 +/- 270 MPa, HDT 182 C at 1.8 MPa and 205 C at 0.45 MPa, Tg 75 C; specimens annealed and dried at 80 C for 12 h."
  - type: datasheet
    title: Bambu Lab PPA-CF Technical Data Sheet V1.0
    url: https://store.bblcdn.com/05b0e4ca5ee14a4cb378cfa48df24f91.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus (X-Y) 11800 +/- 670 MPa, bending modulus (X-Y) 9860 +/- 480 MPa, HDT 196 C at 1.8 MPa and 227 C at 0.45 MPa, Tg 85 C; specimens not annealed."
  - type: datasheet
    title: Bambu Lab PPS-CF Technical Data Sheet V1.0
    url: https://store.bblcdn.com/26f4f40359484040a8660c9150a90fc0.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus (X-Y) 8230 +/- 270 MPa, bending modulus (X-Y) 7160 +/- 280 MPa, HDT 235 C at 1.8 MPa and 264 C at 0.45 MPa, Tg 100 C; specimens not annealed."
  - type: datasheet
    title: Polymaker Fiberon PA12-CF10 Technical Data Sheet V1.1
    url: https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PA12-CF10_V1.1_EN.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus (X-Y) 3311.2 +/- 134.9 MPa dry and 3131.7 +/- 124.2 MPa wet (2.92 % moisture), HDT 105 C at 1.8 MPa and 131 C at 0.45 MPa, Tg 55 C; specimens annealed at 100 C for 16 h. This is a 10 % CF grade, not the PA12-CF15 of the table."
  - type: datasheet
    title: Polymaker Fiberon PET-CF17 Technical Data Sheet V1.0
    url: https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PET-CF17_V1.0_EN.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus (X-Y) 5481.0 +/- 223.7 MPa, bending modulus (X-Y) 4744.4 +/- 136.3 MPa, HDT 105 C at 1.8 MPa and 147.5 C at 0.45 MPa, Tg 79.3 C; specimens annealed at 120 C for 10 h."
  - type: datasheet
    title: Polymaker Fiberon PPS-CF10 Technical Data Sheet V1.1
    url: https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PPS-CF10_V1.1_EN.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus (X-Y) 5446.7 +/- 149.0 MPa, bending modulus (X-Y) 4646.9 +/- 136.9 MPa, HDT 133 C at 1.8 MPa and 252.5 C at 0.45 MPa, Tg 97.7 C; specimens annealed at 125 C for 16 h."
  - type: datasheet
    title: Siraya Tech Fibreheart PET-CF TDS (PET + 15 % carbon fiber)
    url: https://siraya.tech/pages/siraya-tech-fibreheart-pet-cf-tds
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus X-Y 5950 MPa unannealed / 6700 MPa annealed, bending modulus 5600 / 5900 MPa, HDT at 1.80 MPa 76.6 / 118 C, HDT at 0.45 MPa 86.7 / 176 C, Tg 80 C."
  - type: datasheet
    title: Siraya Tech Fibreheart PPA-CF Core TDS
    url: https://siraya.tech/pages/siraya-tech-fibreheart-ppa-cf-core-tds
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Young's modulus 9300 MPa unannealed / 10220 MPa annealed, bending modulus 8700 / 9510 MPa, HDT at 1.80 MPa 84 / 126 C, HDT at 0.45 MPa 97 / 199 C, Tg 80 C."
updated: "2026-11-26"
---

## Overview

Enclosed 3D printers operating at $55\text{–}90\ ^\circ\text{C}$ chamber temperatures soften both **3D-printed structural mounts** (XY-joints, motor mounts, toolhead carriages) and **standard-epoxy carbon-fiber tubes** ($T_g \approx 75\text{–}80\ ^\circ\text{C}$).

## Governing Equation

### Mahieux–Reifsnider Modulus Retention
Across the glass transition $T_g$ (absolute Kelvin), the glassy modulus $E_g$ decays smoothly toward the rubbery plateau $E_r$:
$$
E(T) = E_r + (E_g - E_r)\exp\!\left[-\left(\frac{T}{T_g}\right)^m\right]
$$
This is the single-transition reduction of the published model. Mahieux's two-term form is $E = (E_1 - E_3)\exp[-(T/T_2)^{m_2}] + E_3\exp[-(T/T_3)^{m_3}]$ (glass transition $T_2$, flow temperature $T_3$; a third term $(E_1 - E_2)\exp[-(T/T_1)^{m_1}]$ adds the beta transition). With $E_g = E_1$, $E_r = E_3$, $T_g = T_2$, $m = m_2$ and the flow factor $\exp[-(T/T_3)^{m_3}] \approx 1$ (i.e. $T$ well below the flow temperature) it becomes the equation above. Note $E(T_g) = E_r + 0.368\,(E_g - E_r)$.
Matrix-dominated shear modulus $G(T)$ in carbon-fiber laminates drops more sharply than fiber-dominated axial modulus $E_1(T)$ as the epoxy approaches $T_g$.

## Empirical Structural Polymer Creep & HDT Benchmarks
| Polymer | Modulus (GPa) | HDT (°C) | Sustained Belt Creep Limit (N) | Heated-Chamber AWD Notes |
| :--- | :---: | :---: | :---: | :--- |
| **ABS / ASA** | 2.1–2.2 | 88–95 | 35–45 | Suitable for 2WD 6 mm belts; creeps under high AWD tension |
| **PA12-CF15 (Conditioned)** | 6.2 | 135–160 | 65 | Moisture absorption lowers modulus ~30–40%; creeps under ~20 lbf AWD |
| **PET-CF15 (Annealed)** | 5.2–6.2 | 110–185 | 75–85 | Very low moisture uptake and strong sustained-load creep resistance |
| **PPA-CF (Annealed)** | 10.8 | 196–220 | 105–120 | High-stiffness AWD motor & idler mount standard |
| **PPS-CF (Annealed)** | 9.2 | 250–252 | 115–140 | Best 70–100 °C chamber creep resistance |

### TDS Cross-Check (2026-11-26)

This record is marked `verification: unverified` (previously `datasheet`) because the `*_creep_limit_n` constants have no traceable source and several table values could not be confirmed against a vendor sheet; the individual confirmed values are listed below.

The table was compared with the vendor data sheets now listed in `sources` (values there are printed-specimen, X-Y orientation). Numbers not found in any opened sheet are flagged **unconfirmed**; none were changed.

- **ABS / ASA:** modulus 2.2 GPa confirmed (Bambu ABS Young's modulus 2200 MPa); 2.1 GPa unconfirmed (Bambu ASA gives 2450 MPa). HDT 88–95 °C unconfirmed as stated: Bambu ABS lists 84 °C (1.8 MPa) / 87 °C (0.45 MPa), Bambu ASA 92 / 100 °C.
- **PA12-CF15:** modulus 6.2 GPa and HDT 135–160 °C unconfirmed. The only PA12-CF sheet opened (Polymaker Fiberon PA12-CF10, a 10 % CF grade) lists 3.31 GPa dry / 3.13 GPa wet and HDT 105 °C (1.8 MPa) / 131 °C (0.45 MPa). The "~30–40 %" moisture knock-down is also unconfirmed: that sheet shows about 5 % (3311 → 3132 MPa at 2.92 % moisture).
- **PET-CF15:** the 5.2–6.2 GPa range is bracketed by vendor Young's moduli (Bambu 4.73, Fiberon PET-CF17 5.48, Siraya 5.95 unannealed / 6.70 annealed GPa) but neither endpoint is a TDS value (unconfirmed endpoints). HDT 110–185 °C likewise: Siraya annealed 118 °C (1.8 MPa) / 176 °C (0.45 MPa), Fiberon 105 / 147.5 °C, Bambu 182 / 205 °C.
- **PPA-CF:** modulus 10.8 GPa unconfirmed (Bambu 11.8 GPa unannealed; Siraya PPA-CF Core 10.22 GPa annealed). HDT 196 °C confirmed (Bambu, 1.8 MPa, unannealed specimens); 220 °C unconfirmed (Bambu 227 °C and Siraya Core annealed 199 °C at 0.45 MPa).
- **PPS-CF:** modulus 9.2 GPa unconfirmed (Bambu 8.23 GPa; Fiberon PPS-CF10 5.45 GPa). HDT 252 °C confirmed (Fiberon PPS-CF10, 252.5 °C at 0.45 MPa, annealed 125 °C / 16 h); 250 °C unconfirmed (Bambu lists 235 °C at 1.8 MPa / 264 °C at 0.45 MPa).
- **Sustained belt creep limits (all rows, and the `*_creep_limit_n` constants):** unsourced. No opened vendor sheet states a belt-tension creep limit; these are project modelling values. No MyTechFun test page was located for any number in the table.
- The $T_g \approx 75\text{–}80\ ^\circ\text{C}$ quoted in the Overview for standard-epoxy carbon-fiber tubes is likewise unsourced.
