---
id: references/thermal/thermal-properties-vs-temperature-pvt
schema_version: 1
record_type: reference
domain: thermal
title: Temperature-Dependent Thermal Properties for Simulation — Shomate Heat Capacity of Hotend Metals, Polymer c_p / k / Diffusivity Fits and the Two-Domain Tait pvT Equation
summary: Functional forms and sourced coefficients for c_p(T) of aluminium, copper and titanium (NIST Shomate), conductivity-versus-temperature points for the pure metals, two-domain Tait specific volume with a published coefficient set for extruded ABS, and the temperature-dependent c_p, k and diffusivity data found for ABS, PC, PEEK and CF-PPS, with guidance on how they supersede the single-point values in data/materials.
tags:
  - thermal
  - material-properties
  - specific-heat
  - thermal-conductivity
  - pvt
  - tait-equation
  - shomate
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "C_p^{\\circ}(T)"
    unit: J/(mol*K)
    description: Molar heat capacity from the Shomate polynomial, t = T[K]/1000
  - symbol: "M"
    unit: g/mol
    description: Molar mass used to convert molar to specific heat, c_p = 1000 * Cp / M in J/(kg*K)
  - symbol: "v(T, p)"
    unit: m^3/kg
    description: Specific volume (reciprocal density) at temperature T [K] and gauge pressure p [Pa]
  - symbol: "v_0(T), B(T)"
    unit: m^3/kg, Pa
    description: Zero-pressure specific volume and Tait pressure-sensitivity function
  - symbol: "b_1 \\ldots b_9"
    unit: m^3/kg, m^3/(kg*K), Pa, 1/K, K, K/Pa, m^3/kg, 1/K, 1/Pa
    description: Two-domain Tait coefficients (b1-b4 have separate melt m and solid s values)
  - symbol: "T_t(p)"
    unit: K
    description: Pressure-dependent transition temperature separating solid and melt domains
  - symbol: "\\beta_T"
    unit: 1/Pa
    description: Isothermal compressibility, -(1/v) dv/dp
  - symbol: "\\bar{c}_p"
    unit: J/(kg*K)
    description: Enthalpy-mean specific heat between two temperatures
constants:
  tait_universal_constant_ratio: 0.0894
  abs_tait_b1_m3_per_kg: 0.0009829
  abs_tait_b2_melt_m3_per_kg_k: 6.504e-07
  abs_tait_b2_solid_m3_per_kg_k: 3.061e-07
  abs_tait_b3_melt_pa: 303600000.0
  abs_tait_b3_solid_pa: 241941000.0
  abs_tait_b4_melt_per_k: 0.00249
  abs_tait_b4_solid_per_k: 0.004001
  abs_tait_b5_k: 376.75
  abs_tait_b6_k_per_pa: 2.377e-07
  aluminum_molar_mass_g_per_mol: 26.9815386
  copper_molar_mass_g_per_mol: 63.546
  titanium_molar_mass_g_per_mol: 47.867
  aluminum_pure_conductivity_127c_w_per_m_k: 240
  aluminum_pure_conductivity_327c_w_per_m_k: 232
  copper_pure_conductivity_127c_w_per_m_k: 392
  copper_pure_conductivity_327c_w_per_m_k: 383
  titanium_pure_conductivity_127c_w_per_m_k: 20.4
  titanium_pure_conductivity_327c_w_per_m_k: 19.4
  pc_diffusivity_alpha0_mm2_per_s: 0.16
  pc_diffusivity_slope_per_c: 0.0013
  peek_cp_intercept_j_per_kgk: 1068.85
  peek_cp_slope_j_per_kgk2: 1.72
  peek_conductivity_below_250c_w_per_m_k: 0.219
related_ids:
  - references/thermal/hotend-lumped-thermal-model
  - references/thermal/polymer-extrusion-rheology-graetz
  - references/thermal/heater-control-pid-autotune-mpc
  - references/dynamics/pressure-advance-extruder-flow
  - materials/aluminum-6061-t6
  - materials/copper-c110
  - materials/brass-c360
  - materials/hardened-tool-steel
  - materials/titanium-grade5-ti6al4v
  - materials/stainless-steel-304
  - materials/generic-abs
  - materials/generic-pla
  - materials/generic-pc
  - materials/victrex-peek-450g
  - materials/generic-pps-cf-annealed
  - references/fluid_cooling/melt-viscosity-cross-wlf-carreau-yasuda
sources:
  - type: datasheet
    title: NIST Chemistry WebBook — Aluminum, condensed-phase thermochemistry (Shomate coefficients, Chase 1998)
    url: https://webbook.nist.gov/cgi/cbook.cgi?ID=C7429905&Mask=2
    accessed: "2026-11-26"
    notes: Solid 298-933 K — A 28.08920, B -5.414849, C 8.560423, D 3.427370, E -0.277375; molecular weight 26.9815386.
  - type: datasheet
    title: NIST Chemistry WebBook — Copper, condensed-phase thermochemistry (Shomate coefficients, Chase 1998)
    url: https://webbook.nist.gov/cgi/cbook.cgi?ID=C7440508&Mask=2
    accessed: "2026-11-26"
    notes: Solid 298-1358 K — A 17.72891, B 28.09870, C -31.25289, D 13.97243, E 0.068611; molecular weight 63.546.
  - type: datasheet
    title: NIST Chemistry WebBook — Titanium, condensed-phase thermochemistry (Shomate coefficients, Chase 1998)
    url: https://webbook.nist.gov/cgi/cbook.cgi?ID=C7440326&Mask=2
    accessed: "2026-11-26"
    notes: Alpha phase 298-700 K — A 22.61942, B 18.98795, C -18.18735, D 7.080792, E -0.143457; molecular weight 47.867.
  - type: datasheet
    title: NIST Cryogenic Material Properties — 6061-T6 Aluminum
    url: https://trc.nist.gov/cryogenics/materials/6061%20Aluminum/6061_T6Aluminum_rev.htm
    accessed: "2026-11-26"
    notes: log10 y = sum a_i (log10 T)^i fits for k (0.5 % fit error) and c_p (5 %), valid only up to 300 K.
  - type: datasheet
    title: Engineering ToolBox — Thermal conductivity of metals and alloys versus temperature
    url: https://www.engineeringtoolbox.com/thermal-conductivity-metals-d_858.html
    accessed: "2026-11-26"
    notes: Pure Al 236 / 240 / 232 W/(m K) at 0 / 127 / 327 C; pure Cu 401 / 392 / 383; Ti 22.4 / 20.4 / 19.4; single 20 C points — 304 stainless 14.4, cartridge brass 120, yellow brass 111, ETP copper 390 (0-25 C). No 6061, CuCrZr, tool-steel or Ti-6Al-4V temperature series.
  - type: github
    title: mechmat — principal/twodomaintaitpvt.py (two-domain Tait implementation citing Osswald 2006)
    url: https://mechmat.readthedocs.io/en/latest/_modules/mechmat/principal/twodomaintaitpvt.html
    accessed: "2026-11-26"
    notes: Text-readable statement of v0 = b1 + b2 (T - b5), B = b3 exp(-b4 (T - b5)), Tt = b5 + b6 p, vt = b7 exp(b8 (T - b5) - b9 p) below Tt else 0, v = v0 (1 - C ln(1 + p/B)) + vt, C = 0.0894.
  - type: paper
    title: Autodesk Moldflow help — 2-domain Tait pvT model
    url: https://help.autodesk.com/cloudhelp/2015/ENU/MoldflowComm/files/GUID-E21B0B8A-EAC4-4905-ABDA-8EB1A924F43A.htm
    accessed: "2026-11-26"
    notes: Confirms C = 0.0894, T in K and p in Pa; equations are images on the page (not machine-readable).
  - type: paper
    title: Kazmer & Peterson, Compressibility in Fused Deposition Modeling (NSF public-access copy)
    url: https://par.nsf.gov/servlets/purl/10341316
    accessed: "2026-11-26"
    notes: "Table 2 'PVT coefficients for extruded ABS [5]', solid and melt columns, b5 = 376.75 K, b6 = 2.377e-7 K/Pa. Its ref. [5] (Kazmer, Colon, Peterson & Kim 2021, https://par.nsf.gov/servlets/purl/10274466) states the set is the Autodesk/Moldflow generic-ABS set; only the melt-domain b3 and b4 were re-fitted on Hatchbox ABS filament."
  - type: paper
    title: Li, Sun, Bellehumeur & Gu (2002), Investigation of Bond Formation in FDM Process
    url: https://utw10945.utweb.utexas.edu/Manuscripts/2002/2002-45-Li.pdf
    accessed: "2026-11-26"
    notes: ABS P400 between 50 and 250 C — k 0.15-0.19 W/(m K), C 1400-2400 J/(kg K) (citing Rodriguez); density 1050 kg/m3.
  - type: paper
    title: D'Amico & Peterson, Bead parameterization of desktop and room-scale material extrusion additive manufacturing (NSF public-access manuscript)
    url: https://par.nsf.gov/servlets/purl/10161269
    accessed: "2026-11-26"
    notes: Section 2.2 — over 25-230 C ABS density falls by about 80 kg/m3 (7-8 %) and c_p rises by about 0.8 J/(g K), mostly at Tg.
  - type: paper
    title: McIlroy & Olmsted (2017), arXiv 1703.09295, Table A.1
    url: https://arxiv.org/pdf/1703.09295
    accessed: "2026-11-26"
    notes: Polycarbonate thermal diffusivity alpha(T) = alpha0 (1 - B T), alpha0 = 0.16 mm2/s, B = 1.3e-3 per C.
  - type: paper
    title: Anderegg (2018), MS thesis, Virginia Tech, Table 4.2 (PEEK properties)
    url: https://vtechworks.lib.vt.edu/bitstreams/6abb52e5-5b20-4247-abc7-93424b9f7379/download
    accessed: "2026-11-26"
    notes: c_p = 1068.85 + 1.72 T J/(kg K); k = 0.219 W/(m K) below 250 C and 0.1 + 0.00024 T above; CTE = -220.2 + 0.75 T um/(m K); density 1.2626 g/cm3. Units of T not stated; kelvin inferred (see Assumptions).
  - type: paper
    title: Nagaraj & Maiaru (2024), AIAA SciTech 2024-1793, Table 3 (CF-PPS specific heat versus temperature)
    url: https://par.nsf.gov/servlets/purl/10613614
    accessed: "2026-11-26"
    notes: 50 % CF-PPS, density 1.2623 g/cm3; c_p 0.9215 / 0.9746 / 1.1285 / 1.2726 / 1.4120 / 1.5401 J/(g K) at 23 / 50 / 100 / 150 / 200 / 250 C.
  - type: github
    title: Kalico docs/MPC.md — filament density and specific heat ranges
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/docs/MPC.md
    accessed: "2026-11-26"
    notes: Community-curated c_p ranges in J/(g K) — PLA 1.8-2.2, PETG 1.7-2.2, ABS 1.25-2.4, ASA 1.3-2.1, PA 2-2.5, PC 1.1-1.9, TPU 1.5-2.
updated: "2026-11-26"
---

## Overview

`data/materials/*.yaml` stores one room-temperature value each for `density_g_per_cm3`, `specific_heat_j_per_kgk`, `thermal_conductivity_w_per_mk` and `cte_um_per_mk`. Over a hotend's 25–300 °C span those quantities move by 5–15 % for metals and by up to 70 % for polymer $c_p$, with a density drop of about 10 % from solid filament to melt. This record collects the functional forms a simulator should use instead, the coefficient sets that could be traced to an opened source, and an explicit list of what could not be found.

## Governing Equations

### 1. Metals — Shomate Heat Capacity
$$
C_p^{\circ}(T) = A + Bt + Ct^2 + Dt^3 + \frac{E}{t^2}, \quad t = \frac{T}{1000\ \text{K}}; \qquad c_p = \frac{1000\,C_p^{\circ}}{M}
$$

| Element (phase, range) | A | B | C | D | E | M [g/mol] |
|---|---|---|---|---|---|---|
| Al (solid, 298–933 K) | 28.08920 | −5.414849 | 8.560423 | 3.427370 | −0.277375 | 26.9815386 |
| Cu (solid, 298–1358 K) | 17.72891 | 28.09870 | −31.25289 | 13.97243 | 0.068611 | 63.546 |
| Ti (α, 298–700 K) | 22.61942 | 18.98795 | −18.18735 | 7.080792 | −0.143457 | 47.867 |

For dilute alloys (6061, C110, CuCrZr, Ti-6Al-4V) the base-element curve scaled to match the record's room-temperature `specific_heat_j_per_kgk` is a reasonable approximation for $c_p$; it is **not** valid for conductivity, which alloying changes strongly.

### 2. Metals — Conductivity
No closed form is given. Pure-element points: Al 236 / 240 / 232, Cu 401 / 392 / 383, Ti 22.4 / 20.4 / 19.4 W/(m·K) at 0 / 127 / 327 °C — i.e. nearly flat (±3 %) for Al and Cu across the hotend range. For 6061-T6 the NIST cryogenic fit $\log_{10} k = \sum_i a_i (\log_{10} T)^i$ ends at 300 K and must not be extrapolated.

### 3. Polymers — Two-Domain Tait pvT
$$
v(T, p) = v_0(T)\left[1 - C\ln\!\left(1 + \frac{p}{B(T)}\right)\right] + v_t(T, p), \qquad C = 0.0894
$$
$$
v_0 = b_1 + b_2\,(T - b_5), \qquad B = b_3\,e^{-b_4 (T - b_5)}, \qquad T_t(p) = b_5 + b_6\,p
$$
using $(b_{1m}, b_{2m}, b_{3m}, b_{4m})$ for $T > T_t$ and $(b_{1s}, b_{2s}, b_{3s}, b_{4s})$ otherwise; $v_t = b_7\exp[b_8(T - b_5) - b_9 p]$ for $T \le T_t$ (semi-crystalline polymers) and zero above. Derived quantities:
$$
\rho = \frac{1}{v}, \qquad \beta_T = -\frac{1}{v}\frac{\partial v}{\partial p} = \frac{C\,v_0}{v\,(B + p)} \;(v_t = 0), \qquad \alpha_V\big|_{p=0} = \frac{b_2}{v_0}
$$

Extruded ABS (Kazmer & Peterson): $b_1 = 9.829\times10^{-4}$ m³/kg (both domains); $b_2 = 3.061\times10^{-7}$ (solid) / $6.504\times10^{-7}$ (melt) m³/(kg·K); $b_3 = 2.41941\times10^{8}$ / $3.036\times10^{8}$ Pa; $b_4 = 4.001\times10^{-3}$ / $2.490\times10^{-3}$ K⁻¹; $b_5 = 376.75$ K; $b_6 = 2.377\times10^{-7}$ K/Pa; amorphous, so $v_t = 0$.

### 4. Polymers — $c_p(T)$, $k(T)$, $\alpha(T)$
Forms found in use: linear $c_p = c_0 + c_1 T$ (PEEK: $1068.85 + 1.72\,T$ J/(kg·K)); piecewise-constant/linear $k$ (PEEK: 0.219 below 250 °C, $0.1 + 0.00024\,T$ above); linear diffusivity $\alpha = \alpha_0(1 - BT)$ (PC: $\alpha_0 = 0.16$ mm²/s, $B = 1.3\times10^{-3}$ °C⁻¹, $T$ in °C); tabulated $c_p$ (50 % CF-PPS: 0.92 → 1.54 J/(g·K) from 23 to 250 °C). For ABS only ranges were found: $k$ 0.15–0.19 W/(m·K) and $c_p$ 1400–2400 J/(kg·K) between 50 and 250 °C, with most of the $c_p$ rise occurring as a step at $T_g$.

Whatever the form, energy calculations should use the enthalpy-mean value
$$
\bar{c}_p = \frac{1}{T_2 - T_1}\int_{T_1}^{T_2} c_p(T)\,dT \;(+\; \Delta H_m/(T_2 - T_1) \text{ for semi-crystalline polymers})
$$

## Assumptions & Valid Domain

- Shomate coefficients are for pure elements at standard pressure; phase and range limits are as tabulated (titanium has a second α-range set above 700 K, not needed for hotends).
- **Not found in any source that could be opened:** conductivity-versus-temperature for 6061, CuCrZr, C360 brass, hardened tool steel and Ti-6Al-4V above room temperature; $c_p(T)$ curves for PLA, PETG, PA and TPU; Tait coefficients for any filament polymer other than ABS. The material records' single-point values remain the only data for these.
- Anderegg's PEEK fits do not state the unit of $T$. Kelvin is inferred because only then is $k$ continuous at 250 °C (0.1 + 0.00024 × 523 = 0.226 vs 0.219) and the CTE fit positive in the solid range; with kelvin, $c_p(298\ \text{K}) = 1582$ J/(kg·K), noticeably above common room-temperature PEEK datasheet values, so use that fit only above $T_g$ where it reaches ≈ 2200 J/(kg·K) at 400 °C (matching `materials/victrex-peek-450g`).
- The ABS Tait set is not a measurement of one filament: Kazmer & Peterson take it from Kazmer et al. (2021, Additive Manufacturing 46, 102106), where it is the Autodesk/Moldflow generic-ABS set with only the melt-domain $b_{3m}$ and $b_{4m}$ re-fitted on one extruded Hatchbox ABS filament. Pigments and rubber content shift $b_5$ ($\approx T_g$) and the melt expansivity.
- pvT data are quasi-equilibrium; at FFF cooling rates the glass forms at a higher $T_t$ and freezes in a slightly larger specific volume.

## Simulation Notes (`printsim` / `kalico`)

- **Heater block capacity**: evaluate $c_p$ at operating temperature, not 25 °C — MPC's calibrated `block_heat_capacity` already reflects the hot value, so a simulator seeded from the material record will under-predict it.
- **Melt power / MPC feed-forward**: `filament_heat_capacity` should be the enthalpy-mean $\bar c_p$ between inlet and print temperature. That is why Kalico's recommended ranges extend well above room-temperature datasheet values.
- **Volumetric flow**: the extruder meters *solid* volume. Melt leaves the nozzle at $v(T_{\text{print}}, p)$, so volumetric flow at the nozzle is larger than filament feed volume by $v_{\text{melt}}/v_{\text{solid}}$; the road returns to solid density on cooling, which is the source of volumetric shrinkage.
- **Pressure advance**: $\beta_T$ of the melt volume in the hotend is the compressibility term of `references/dynamics/pressure-advance-extruder-flow`.

## Worked Example

**Heater-block $c_p$.** Aluminium: $t = 0.29815 \Rightarrow C_p^{\circ} = 24.21$ J/(mol·K), $c_p = 897$ J/(kg·K) (record value 896); at 250 °C $c_p = 1003$ J/(kg·K), +12 %. Copper: 385 → 411 J/(kg·K) (+7 %). Titanium: 527 → 586 J/(kg·K) (+11 %).

**ABS density and compressibility (Tait).** $T_t(0) = 376.75$ K = 103.6 °C. At 25 °C, 0 Pa: $v = 9.829\times10^{-4} + 3.061\times10^{-7}(298.15 - 376.75) = 9.588\times10^{-4}$ m³/kg, $\rho = 1043$ kg/m³ (record: 1040). At 230 °C, 0 Pa: $v = 9.829\times10^{-4} + 6.504\times10^{-7} \times 126.4 = 1.0651\times10^{-3}$, $\rho = 939$ kg/m³; $B = 3.036\times10^{8}\,e^{-0.00249 \times 126.4} = 221.6$ MPa. At 230 °C and 20 MPa: $v = 1.0651\times10^{-3}\,[1 - 0.0894\ln(1 + 20/221.6)] = 1.0569\times10^{-3}$, $\rho = 946$ kg/m³. Melt compressibility $\beta_T = 0.0894/221.6\ \text{MPa} = 4.03\times10^{-10}$ Pa⁻¹ (bulk modulus 2.48 GPa) at zero pressure, $3.73\times10^{-10}$ at 20 MPa. Solid-to-melt volume ratio $v_{230}/v_{25} = 1.111$; cooling back gives 10.0 % volumetric (3.4 % linear, unconstrained) shrinkage. Solid volumetric expansivity $b_{2s}/b_1 = 3.11\times10^{-4}$ K⁻¹, i.e. 104 µm/(m·K) linear versus the record's 90.

**Melt-power sensitivity.** The hotend reference's example (ABS, 20 mm³/s, 45 → 245 °C) gives 5.82 W with $c_p = 1400$. With the mid-range $\bar c_p = 1900$ J/(kg·K) implied by the 1400–2400 span it is $1040 \times 2.0\times10^{-8} \times 1900 \times 200 = 7.90$ W — 36 % more feed-forward power.
