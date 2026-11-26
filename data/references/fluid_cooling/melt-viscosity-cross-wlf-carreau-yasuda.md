---
id: references/fluid_cooling/melt-viscosity-cross-wlf-carreau-yasuda
schema_version: 1
record_type: reference
domain: fluid_cooling
title: Melt Viscosity Beyond the Power Law — Cross-WLF, Carreau–Yasuda, Zero-Shear Plateau, Nozzle Shear Rates & Die Swell
summary: Generalised-Newtonian viscosity models with a zero-shear plateau (Cross, Cross-WLF, Carreau–Yasuda), WLF temperature shift, their power-law limit, apparent wall shear rates in 0.4-1.0 mm nozzles, published PLA/PET-G/ABS parameter sets, and extrudate swell.
tags:
  - rheology
  - viscosity
  - cross-wlf
  - carreau-yasuda
  - shear-rate
  - die-swell
  - extrusion
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\eta(\\dot{\\gamma}, T, p)"
    unit: Pa*s
    description: Shear viscosity as a function of shear rate, temperature and pressure
  - symbol: "\\eta_0, \\eta_\\infty"
    unit: Pa*s
    description: Zero-shear and infinite-shear viscosity plateaus
  - symbol: "\\tau^*"
    unit: Pa
    description: Cross-WLF critical shear stress at the transition to shear thinning
  - symbol: "n"
    unit: dimensionless
    description: Power-law index (slope of the shear-thinning region is n - 1)
  - symbol: "D_1, D_2, D_3, A_1, A_3"
    unit: "Pa*s, K, K/Pa, dimensionless, K"
    description: Cross-WLF temperature and pressure shift coefficients (A_3 is often written A_2 with tilde)
  - symbol: "\\lambda, a"
    unit: "s, dimensionless"
    description: Carreau–Yasuda time constant and transition-sharpness exponent
  - symbol: "\\dot{\\gamma}_{\\text{app}}"
    unit: 1/s
    description: Apparent (Newtonian) wall shear rate 4Q/(pi R^3)
  - symbol: "B"
    unit: dimensionless
    description: Die-swell ratio, free extrudate diameter over nozzle orifice diameter
constants:
  wlf_universal_c1_at_tg_ratio: 17.44
  wlf_universal_c2_at_tg_k: 51.6
  pla_carreau_yasuda_plateau_viscosity_195c_pa_s: 1945
  pla_carreau_yasuda_lambda_195c_s: 0.08
  pla_carreau_yasuda_a_195c_ratio: 1.931
  pla_carreau_yasuda_n_195c_ratio: 0.693
  pla_giesekus_zero_shear_viscosity_205c_pa_s: 2220
  petg_giesekus_zero_shear_viscosity_240c_pa_s: 600
  abs_giesekus_zero_shear_viscosity_240c_pa_s: 43900
  pla_giesekus_relaxation_time_205c_s: 0.209
  petg_giesekus_relaxation_time_240c_s: 0.355
  abs_giesekus_relaxation_time_240c_s: 13.27
related_ids:
  - references/thermal/polymer-extrusion-rheology-graetz
  - references/dynamics/pressure-advance-extruder-flow
  - materials/generic-pla
  - materials/generic-petg
  - materials/generic-abs
  - materials/generic-pc
  - references/thermal/road-cooling-interlayer-healing
  - references/thermal/thermal-properties-vs-temperature-pvt
sources:
  - type: paper
    title: Hubmann et al. (2023), Enhancing High-Pressure Capillary Rheometer Viscosity Data Calculation with the Propagation of Uncertainties for Subsequent Cross-WLF Parameter Fitting, Polymers 15(14), 3147
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10385220/
    accessed: "2026-11-26"
    notes: Eq. 2 (Cross-WLF with pressure term), Table 1 (parameter meanings, Moldflow bounds, common practice A_3 = 51.6 K and D_2 = T_g), Table 6 (fit for polycarbonate Lexan OQ1028 used only as an equation check).
  - type: paper
    title: Bakrani Balani et al. (2023), An Investigation of the Influence of Viscosity and Printing Parameters on the Extrudate Geometry in the Material Extrusion Process, Polymers 15(9), 2202
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10181141/
    accessed: "2026-11-26"
    notes: Eq. 1 (Carreau–Yasuda), Table 1 (Prusa PLA at 195 C, fitted to parallel-plate complex viscosity via Cox–Merz), Eqs. 2-3 (power-law velocity and shear-rate profiles in the nozzle). Table 1 as printed assigns 1945 Pa*s to the infinite-shear viscosity and 0 Pa*s to the terminal (zero-shear) viscosity; the labels are read here as swapped.
  - type: paper
    title: Schuller, Fanzio & Galindo-Rosales, Assessing nozzle flow dynamics in Fused Filament Fabrication through the parametric map alpha-lambda (arXiv 2311.05158)
    url: https://ar5iv.labs.arxiv.org/html/2311.05158
    accessed: "2026-11-26"
    notes: Table 1 (working temperatures PET-G 240, PLA 205, ABS 240 C), Table 2 (viscosity-weighted average Giesekus zero-shear viscosity, relaxation time and mobility factor per material; units not printed in the table), expected die-swell ordering.
  - type: paper
    title: De Rosa, Tammaro & D'Avino (2023), Experimental and Numerical Investigation of the Die Swell in 3D Printing Processes, Micromachines 14(2), 329
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9959141/
    accessed: "2026-11-26"
    notes: Die-swell ratio definition D/D_die; PLA through a 0.6 mm die at 160-200 C; swell rises with extrusion speed and falls with temperature. Values are given only graphically.
  - type: paper
    title: Williams–Landel–Ferry equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Williams%E2%80%93Landel%E2%80%93Ferry_equation
    accessed: "2026-11-26"
    notes: log10(a_T) = -C1 (T - Tr)/(C2 + T - Tr); universal constants C1 = 17.44, C2 = 51.6 K when Tr = Tg.
  - type: paper
    title: Cross fluid and Carreau fluid (Wikipedia)
    url: https://en.wikipedia.org/wiki/Cross_fluid
    accessed: "2026-11-26"
    notes: General Cross form with infinite-shear plateau; the Carreau model (https://en.wikipedia.org/wiki/Carreau_fluid) is the a = 2 case of Carreau–Yasuda.
  - type: paper
    title: Die swell (Wikipedia)
    url: https://en.wikipedia.org/wiki/Die_swell
    accessed: "2026-11-26"
    notes: Extrudate swell (Barus effect) as partial elastic recovery; a longer die and slower flow give the melt time to relax and reduce swell.
updated: "2026-11-26"
---

## Overview

The power-law model used in `references/dynamics/pressure-advance-extruder-flow` and `references/thermal/polymer-extrusion-rheology-graetz` has no low-shear limit: it predicts infinite viscosity at rest. Real melts have a Newtonian plateau $\eta_0$ at low shear rate and shear-thin above a critical stress. Cross-type and Carreau-type models capture both regimes with one expression and reduce to the power law at high shear, which matters in the melt chamber, during slow moves, and for ooze, where shear rates are orders of magnitude below those in the orifice.

## Governing Equations

### 1. Cross and Cross-WLF
The general Cross model is $\eta = \eta_\infty + (\eta_0 - \eta_\infty)/[1 + (m\dot{\gamma})^{q}]$. The injection-moulding form sets $\eta_\infty = 0$, $m = \eta_0/\tau^*$, $q = 1 - n$, and makes $\eta_0$ a WLF function of temperature and pressure:
$$
\eta(\dot{\gamma}, T, p) = \frac{\eta_0(T, p)}{1 + \left(\dfrac{\eta_0\,\dot{\gamma}}{\tau^*}\right)^{1-n}}, \qquad
\eta_0(T, p) = D_1 \exp\!\left[-\frac{A_1\,(T - D_2 - D_3\,p)}{A_3 + T - D_2}\right]
$$
$D_2$ is a reference temperature, usually set to $T_g$, at which $\eta_0 = D_1$; $A_3$ is commonly fixed at $51.6\ \text{K}$.

### 2. Power-Law Limit (derived)
For $\eta_0\dot{\gamma}/\tau^* \gg 1$ the Cross-WLF form becomes $\eta \approx K\,\dot{\gamma}^{\,n-1}$ with
$$
K(T) = \eta_0(T)^{\,n}\,(\tau^*)^{1-n}
$$
which gives the consistency index used by the existing power-law files and shows that $K$ shifts with temperature as $\eta_0^{\,n}$, i.e. more weakly than the zero-shear viscosity.

### 3. WLF Temperature Shift
$$
\log_{10} a_T = \frac{-C_1\,(T - T_r)}{C_2 + (T - T_r)}, \qquad \eta_0(T) = a_T\,\eta_0(T_r)
$$
With $T_r = T_g$ many polymers share $C_1 \approx 17.44$, $C_2 \approx 51.6\ \text{K}$. The exponential in Section 1 is the same law in natural-log form ($A_1 = C_1 \ln 10$ for the universal constants).

### 4. Carreau–Yasuda
$$
\eta(\dot{\gamma}) = \eta_\infty + (\eta_0 - \eta_\infty)\left[1 + (\lambda\dot{\gamma})^{a}\right]^{\frac{n-1}{a}}
$$
$a = 2$ recovers the Carreau model. The plateau ends near $\dot{\gamma} \approx 1/\lambda$.

### 5. Shear Rate in the Nozzle
For a power-law fluid in a capillary of radius $R$ with mean velocity $\bar{V} = Q/\pi R^2$:
$$
\dot{\gamma}(r) = \frac{3n + 1}{n}\,\frac{\bar{V}}{R}\left(\frac{r}{R}\right)^{1/n}, \qquad
\dot{\gamma}_{\text{app}} = \frac{4Q}{\pi R^3} = \frac{32\,Q}{\pi d_n^3}, \qquad \dot{\gamma}_w = \frac{3n+1}{4n}\,\dot{\gamma}_{\text{app}}
$$
Shear rate is zero on the axis and maximal at the wall, so a nozzle always samples the whole viscosity curve.

### 6. Extrudate (Die) Swell
$$
B = \frac{D_{\text{extrudate}}}{d_n} > 1
$$
Elastic recovery of the melt on leaving the orifice. Measured on PLA, $B$ increases with extrusion speed and decreases with temperature; a longer land gives the melt more time to relax and reduces it.

## Published Parameter Sets

| Material | Model | Parameters | Temperature | Source |
| :--- | :--- | :--- | :--- | :--- |
| PLA (Prusa filament) | Carreau–Yasuda | plateau 1945 ± 16 Pa·s, $\lambda$ = 0.08 ± 0.02 s, $a$ = 1.931 ± 0.5, $n$ = 0.693 ± 0.2 | 195 °C | Bakrani Balani 2023, Table 1 |
| PLA | Giesekus (averaged modes) | $\eta_0$ = 2220, $\lambda$ = 0.209 | 205 °C | Schuller et al., Table 2 |
| PET-G | Giesekus (averaged modes) | $\eta_0$ = 600, $\lambda$ = 0.355 | 240 °C | Schuller et al., Table 2 |
| ABS | Giesekus (averaged modes) | $\eta_0$ = 43 900, $\lambda$ = 13.27 | 240 °C | Schuller et al., Table 2 |

No Cross-WLF coefficient set ($D_1$, $A_1$, $\tau^*$, $n$) for PLA, ABS or PET-G could be opened in a primary source for this file, so none is listed.

## Assumptions & Valid Domain

- Generalised-Newtonian models describe shear viscosity only. They predict neither die swell nor the entry pressure loss in the converging section, both of which come from melt elasticity.
- Parameters are grade-, moisture- and degradation-specific. The PLA Carreau–Yasuda fit comes from oscillatory data up to 100 Hz mapped with the Cox–Merz rule, so using it at nozzle shear rates of thousands per second is an extrapolation; its $n = 0.693$ is therefore not comparable with the capillary-range index 0.36 stored in the Graetz file.
- The Giesekus table gives mode-averaged values whose units are not printed in the source table (Pa·s and s are implied by the text).
- The universal WLF constants are only a rough default shared approximately across polymers; they are not a fit to any filament. PLA is printed about 135 K above $T_g$, and fitted constants (or the Arrhenius shift of the Graetz file) should replace them whenever data exist.

## Simulation Notes (`printsim` / `kalico`)

- Use a plateau model wherever shear rate can approach zero (melt chamber, retraction, ooze, start-up); keep the cheaper power law for the orifice at printing flow rates, with $K$ from Section 2 so both agree at high shear.
- Shear rate scales as $1/d_n^3$ at fixed flow: moving from a 0.4 mm to a 0.8 mm nozzle divides $\dot{\gamma}_{\text{app}}$ by 8, pushing the melt back toward its plateau and weakening the shear-thinning relief that the power law assumes.
- Die swell does not change deposited volume (mass is conserved), but it sets the free strand diameter relevant to bridging and to first contact with the previous layer.

## Worked Example

Apparent wall shear rates $\dot{\gamma}_{\text{app}} = 32Q/(\pi d_n^3)$ in s⁻¹:

| $Q$ (mm³/s) | 0.4 mm | 0.6 mm | 0.8 mm | 1.0 mm |
| :--- | :--- | :--- | :--- | :--- |
| 5 | 796 | 236 | 99 | 51 |
| 10 | 1592 | 472 | 199 | 102 |
| 20 | 3183 | 943 | 398 | 204 |
| 40 | 6366 | 1886 | 796 | 407 |

- PLA at 195 °C, 0.4 mm nozzle, $Q = 10\ \text{mm}^3/\text{s}$, Carreau–Yasuda with $\eta_0 = 1945$, $\eta_\infty = 0$: $(\lambda\dot{\gamma})^a = (0.08 \times 1592)^{1.931} = 1.16\times10^{4}$; exponent $(0.693 - 1)/1.931 = -0.159$; $\eta = 1945 \times (1 + 1.16\times10^{4})^{-0.159} \approx 439\ \text{Pa·s}$. Through a 1.0 mm nozzle at the same flow ($102\ \text{s}^{-1}$) the same melt is at $1019\ \text{Pa·s}$.
- Universal-WLF sensitivity for PLA ($T_g = 60\ ^\circ\text{C}$ from `materials/generic-pla`): $\log_{10} a_T = -12.62$ at 195 °C and $-13.08$ at 215 °C, so $\eta_0$ falls by a factor $10^{-0.467} = 0.34$ for a 20 K increase (indicative only, see caveat above).
- Equation check with the polycarbonate fit of Hubmann et al. ($D_1 = 6.0\times10^{11}\ \text{Pa·s}$, $A_1 = 30.0$, $D_2 = 413.15\ \text{K}$, $A_3 = 51.6\ \text{K}$, $\tau^* = 1.1\times10^{6}\ \text{Pa}$, $n = 0$, $p = 0$) at 300 °C: $\eta_0 = 6.0\times10^{11}\exp(-30 \times 160/211.6) = 84\ \text{Pa·s}$, and at $1000\ \text{s}^{-1}$ $\eta = 84/(1 + 84 \times 1000/1.1\times10^{6}) = 78\ \text{Pa·s}$.
