---
id: references/thermal/semicrystalline-crystallization-kinetics-shrinkage
schema_version: 1
record_type: reference
domain: thermal
title: Semi-Crystalline Cooling — Avrami / Nakamura / Velisaris–Seferis Crystallization Kinetics, Latent Heat and Crystallization Shrinkage
summary: Isothermal Avrami and non-isothermal Ozawa, Nakamura (integral and differential) and dual-mechanism Velisaris–Seferis crystallization models with published parameter sets for PEEK and CF-PPS, the latent-heat source term for the cooling energy balance, and density-based crystallization shrinkage compared with the purely thermal contraction of amorphous ABS / ASA / PC.
tags:
  - thermal
  - crystallization
  - avrami
  - nakamura
  - semi-crystalline
  - shrinkage
  - warp
  - peek
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "x(t)"
    unit: dimensionless
    description: Relative crystallinity, 0 to 1 (fraction of the attainable crystallinity that has formed)
  - symbol: "X_c, X_{c\\infty}"
    unit: dimensionless
    description: Absolute volume-fraction crystallinity and its attainable maximum, X_c = X_c,inf * x
  - symbol: "n"
    unit: dimensionless
    description: Avrami exponent (nucleation mode plus growth dimensionality, 1 to 4)
  - symbol: "k_{Av}(T)"
    unit: 1/s^n
    description: Isothermal Avrami rate constant
  - symbol: "K(T)"
    unit: 1/s
    description: Nakamura rate constant, K = k_Av^(1/n)
  - symbol: "r"
    unit: K/s
    description: Constant cooling rate (Ozawa analysis)
  - symbol: "c_{1i}, c_{2i}, c_{3i}"
    unit: 1/(s^n*K), K, K^3
    description: Velisaris-Seferis rate parameters of mechanism i
  - symbol: "w_i"
    unit: dimensionless
    description: Weight of crystallization mechanism i (w_1 + w_2 = 1)
  - symbol: "\\Delta H_c"
    unit: J/kg
    description: Heat released per unit mass at the attainable crystallinity (from DSC; not tabulated here)
  - symbol: "\\rho_a, \\rho_c"
    unit: g/cm^3
    description: Densities of the fully amorphous and fully crystalline phases
constants:
  pa666_copolymer_avrami_exponent_ratio: 2
  peek_max_volume_crystallinity_ratio: 0.37
  peek_crystalline_density_g_per_cm3: 1.4006
  peek_amorphous_density_g_per_cm3: 1.2626
  peek_glass_transition_k: 417.15
  peek_equilibrium_melting_temp_k: 662.15
  peek_vs_w1_ratio: 0.676
  peek_vs_n1_ratio: 2.5
  peek_vs_n2_ratio: 1.5
  pa_crystalline_density_g_per_cm3: 1.24
  pa_amorphous_density_g_per_cm3: 1.08
  pet_crystalline_density_g_per_cm3: 1.50
  pet_amorphous_density_g_per_cm3: 1.33
  ipp_crystalline_density_g_per_cm3: 0.95
  ipp_amorphous_density_g_per_cm3: 0.85
related_ids:
  - references/thermal/road-cooling-interlayer-healing
  - references/thermal/hotend-lumped-thermal-model
  - references/thermal/enclosure-chamber-heat-balance
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - materials/victrex-peek-450g
  - materials/generic-pps-cf-annealed
  - materials/polymaker-fiberon-pps-cf10
  - materials/polymaker-fiberon-pa6-cf20
  - materials/generic-pa12-cf15
  - materials/generic-pet-cf15-annealed
  - materials/generic-abs
  - materials/generic-pc
  - references/fluid_cooling/impinging-jet-part-cooling
sources:
  - type: paper
    title: Avrami equation (JMAK transformation kinetics)
    url: https://en.wikipedia.org/wiki/Avrami_equation
    accessed: "2026-11-26"
    notes: Y = 1 - exp(-K t^n); linearised ln(-ln(1-Y)) = ln K + n ln t; n = 4 for sporadic nucleation with 3-D growth, 3 for pre-existing nuclei; K = (pi/3) N' G'^3 in the simple model.
  - type: paper
    title: Pourali & Peterson, A tale of two polyamides — comparing the crystallization kinetics of a hot-melt adhesive and a PA 6/66 copolymer (NSF public-access manuscript)
    url: https://par.nsf.gov/servlets/purl/10351197
    accessed: "2026-11-26"
    notes: Eqs. 1-7 — Avrami, Ozawa, Nakamura integral form, K = k_Av^(1/n), Patel-Spruiell differential form; fast-scanning-calorimetry Avrami exponents 1.6-2.2 for a printable PA 6/66 (n = 2 adopted); half-time relation k_Av = ln 2 / t_0.5^n.
  - type: paper
    title: Anderegg (2018), In-Situ Monitoring and Simulations of the Non-Isothermal Crystallization of FFF Printed Materials, MS thesis, Virginia Tech
    url: https://vtechworks.lib.vt.edu/bitstreams/6abb52e5-5b20-4247-abc7-93424b9f7379/download
    accessed: "2026-11-26"
    notes: Eqs. 2.23-2.37 model review; Eqs. 4.9-4.12 dual-mechanism Nakamura implementation; Table 4.3 PEEK parameters (fit to Ketaspire 820 DSC plus Velisaris & Seferis quench data); Eq. 4.23 crystallization shrinkage; Table 4.2 PEEK Tg.
  - type: paper
    title: Nagaraj & Maiaru (2024), Process modeling of the Fused Filament Fabrication of semi-crystalline thermoplastics, AIAA SciTech 2024-1793 (NSF public-access copy)
    url: https://par.nsf.gov/servlets/purl/10613614
    accessed: "2026-11-26"
    notes: Eqs. 2-3 modified Velisaris-Seferis model after Brenken; Table 1 kinetics parameters for 50 % CF-PPS; Table 2 h = 30 W/m2K, emissivity 0.97.
  - type: paper
    title: Crystallization of polymers (degree of crystallinity and phase densities table)
    url: https://en.wikipedia.org/wiki/Crystallization_of_polymers
    accessed: "2026-11-26"
    notes: rho_c / rho_a in g/cm3 — nylon PA6 and PA66 1.24 / 1.08 (35-45 % crystalline), PET 1.50 / 1.33 (30-40 %), isotactic PP 0.95 / 0.85 (70-80 %); density rise on crystallization up to about 15 %.
updated: "2026-11-26"
---

## Overview

Amorphous filaments (ABS, ASA, PC) simply vitrify at $T_g$. Semi-crystalline ones (PA, PP, PET-class, PPS, PEEK) additionally order into denser crystals somewhere between $T_m$ and $T_g$, at a rate that peaks roughly midway and depends strongly on thermal history. That transformation releases latent heat, adds a volumetric shrinkage step on top of thermal contraction, and removes the chain mobility that interlayer healing needs. Predicting it requires a kinetics law integrated along each road's $T(t)$ from `references/thermal/road-cooling-interlayer-healing`.

## Governing Equations

### 1. Isothermal — Avrami
$$
x(t) = 1 - \exp\!\left(-k_{Av}(T)\,t^{\,n}\right), \qquad \ln\!\bigl[-\ln(1 - x)\bigr] = \ln k_{Av} + n\ln t, \qquad k_{Av} = \frac{\ln 2}{t_{0.5}^{\,n}}
$$

### 2. Constant Cooling Rate — Ozawa
$$
x(T) = 1 - \exp\!\left(-\frac{k_{Oz}(T)}{r^{\,m}}\right)
$$
Useful for reducing DSC scans; not applicable to the non-constant cooling of a printed road.

### 3. Arbitrary Thermal History — Nakamura
$$
x(t) = 1 - \exp\!\left[-\left(\int_0^t K\bigl(T(t')\bigr)\,dt'\right)^{n}\right], \qquad K(T) = k_{Av}(T)^{1/n}
$$
Differential (Patel–Spruiell) form for coupling to a thermal solver:
$$
\frac{dx}{dt} = n\,K(T)\,(1 - x)\,\bigl[-\ln(1 - x)\bigr]^{\frac{n-1}{n}}
$$
(start from a small seed $x_0 > 0$, since $dx/dt = 0$ at $x = 0$; integrating $I = \int K\,dt$ and evaluating $x = 1 - e^{-I^n}$ avoids the issue).

### 4. Dual-Mechanism Velisaris–Seferis Rate Law
$$
\frac{X_c}{X_{c\infty}} = w_1F_1 + w_2F_2, \qquad k_i(T) = c_{1i}\,T\,\exp\!\left[-\frac{c_{2i}}{T - T_g + T_{\text{add},i}} - \frac{c_{3i}}{T\,(T_{m,i} - T)^2}\right]
$$
with $T$ in kelvin and $T_{\text{add}} = 51.6$ K in the original form. Two integration conventions are in use and **parameters are not interchangeable between them**:
$$
\text{Nakamura (Anderegg):}\; F_i = 1 - \exp\!\bigl(-I_i^{\,n_i}\bigr),\; \dot I_i = k_i(T)^{1/n_i}; \qquad \text{Kamal–Chu (Velisaris–Seferis, Brenken):}\; F_i = 1 - \exp\!\left(-\int_0^t k_i(T)\,n_i\,t'^{\,n_i - 1}\,dt'\right)
$$

| Parameter | PEEK mech. 1 | PEEK mech. 2 | CF-PPS mech. 1 | CF-PPS mech. 2 |
|---|---|---|---|---|
| Convention | Nakamura | Nakamura | Kamal–Chu | Kamal–Chu |
| $w_i$ | 0.676 | 0.324 | 0.765 | 0.235 |
| $n_i$ | 2.5 | 1.5 | 3 | 2 |
| $c_{1i}$ [s$^{-n}$K$^{-1}$] | 24.9 | 1.26e9 | 1.16e11 | 4.733e13 |
| $c_{2i}$ [K] | 574 | 4457 | 1.19e4 | 1.045e3 |
| $c_{3i}$ [K³] | 8.29e7 | 7.25e7 | 3.27e7 | 2.387e8 |
| $T_{m,i}$ [K] | 662.15 | 662.15 | 577.51 | 599.74 |
| $T_{\text{add},i}$ [K] | 51.6 | 51.6 | 218.70 | 1.07 |

PEEK: Anderegg Table 4.3 ($T_g = 417.15$ K, $X_{c\infty} = 0.37$). CF-PPS: Nagaraj & Maiaru Table 1 for a 50 % carbon-fibre pellet-extrusion PPS (after Brenken).

### 5. Latent Heat in the Cooling Balance
$$
\rho c_p \frac{\partial T}{\partial t} = \nabla\!\cdot(k\nabla T) + \rho\,\Delta H_c\,\frac{dx}{dt}
$$
The release slows cooling through the crystallization window; on the melting side the same enthalpy appears as the $\Delta H_m$ term of the melt-power equation in `references/thermal/hotend-lumped-thermal-model`.

### 6. Crystallization Shrinkage
With rule-of-mixtures density $\rho = \rho_a + (\rho_c - \rho_a)X_c$, the free linear dimension of a road after cooling by $\Delta T$ and crystallizing to $X_c$ is
$$
\frac{L}{L_{\text{dep}}} = (1 + \text{CTE}\,\Delta T)\left[1 + \left(\frac{\rho_c}{\rho_a} - 1\right)X_c\right]^{-1/3}
$$
($\Delta T < 0$ on cooling). The bracket is the extra step amorphous polymers do not have.

## Assumptions & Valid Domain

- Avrami-family models assume random nucleation, constant growth rate at fixed $T$ and no impingement beyond the exponential correction; they overpredict at high conversion and ignore secondary crystallization unless a second mechanism is added.
- Nakamura's isokinetic assumption (nucleation and growth share one temperature dependence) is what allows a single $K(T)$; no induction time is included. Flow-induced crystallization from nozzle shear, which accelerates kinetics, is not represented.
- The PEEK set is a thesis-level fit to one grade and reuses Velisaris & Seferis's mechanism-2 constants; the CF-PPS set is for a 50 % fibre large-format material, and the fetched paper does not state its $T_g$ (results are insensitive to it for $T_g$ = 85–100 °C because $T_{\text{add},1}$ dominates). Treat both as templates for the functional form and as order-of-magnitude kinetics for filament grades.
- No latent-heat values are tabulated: no trustworthy open table of 100 %-crystalline heats of fusion could be opened. Take $\Delta H_c$ from a DSC cooling scan of the actual filament.
- Free-shrinkage formula; real warp depends on constraint, modulus development and relaxation (see `references/materials_mechanics/mahieux-reifsnider-polymer-temp`).

## Simulation Notes (`printsim` / `kalico`)

- Integrate $I_i$ per road alongside the cooling model; $X_c$ then feeds (a) the latent-heat source, (b) shrinkage strain, and (c) the crystallinity knock-down on healing in `references/thermal/road-cooling-interlayer-healing`.
- Material records carry `glass_transition_c` and `melt_temp_c` but no kinetics or phase-density fields; the constants above are the only crystallization data in PrintDB.
- Chamber/bed temperature controls where a road dwells relative to the rate maximum: holding above $T_g$ lets crystallization complete uniformly (less differential shrinkage between layers), while cold surroundings quench the outside of each road.

## Worked Example

**Kinetics sanity check (PEEK set, Nakamura convention).** Isothermal half-times from the table: 3.5 s at 160 °C, 1.6 s at 200 °C, 1.9 s at 230 °C, 13 s at 280 °C, 108 s at 300 °C, 623 s at 310 °C — the expected bell-shaped rate with a maximum between $T_g$ and $T_m$. Constant cooling from 360 °C: at 15 / 30 / 45 °C/min the relative crystallinity reaches 0.93 / 0.81 / 0.76 with the half-conversion point at 290 / 285 / 282 °C; at 100 K/s it is 0.18 and at 1000 K/s effectively zero.

**Printed road.** 0.5 × 0.3 mm PEEK road, $T_0 = 400$ °C, $h = 62\ \text{W/(m}^2\text{K)}$ (Anderegg's value), $\rho = 1262.6$, $c_p \approx 1900$: $\lambda = 62 \times 1.6\times10^{-3}/(1262.6 \times 1900 \times 1.5\times10^{-7}) = 0.276\ \text{s}^{-1}$ (initial cooling rate ≈ 90 K/s into 70 °C air). Integrating the table along $T(t) = T_\infty + (T_0 - T_\infty)e^{-\lambda t}$ gives relative crystallinity after 15 s of 0.59 for $T_\infty = 25$ °C and 0.67–0.68 for $T_\infty = 70\text{–}200$ °C, i.e. $X_c \approx 0.22\text{–}0.25$: mechanism 1 completes while the high-temperature mechanism 2 is skipped entirely. (A road quenched by contact with a cold substrate cools faster than this lumped estimate and will be less crystalline.)

**Shrinkage comparison.** Crystallization step alone, $1 - [1 + (\rho_c/\rho_a - 1)X_c]^{-1/3}$: PEEK at $X_c = 0.37$ → 1.31 % linear (3.9 % volumetric); PA at 0.40 → 1.9 %; PET at 0.35 → 1.4 %; isotactic PP at 0.75 → 2.8 %. For comparison the *entire* thermal contraction of amorphous `materials/generic-abs` from $T_g$ to room temperature is $90\times10^{-6} \times 80 = 0.72\ \%$ and of `materials/generic-pc` $67.5\times10^{-6} \times 122 = 0.82\ \%$. The crystallization step alone is thus roughly two to four times ABS's whole $T_g$-to-room contraction, before the semi-crystalline polymer's own thermal contraction is added — the first-order reason PA/PP/PET-class and PEEK warp more than ABS/ASA/PC at equal stiffness.
