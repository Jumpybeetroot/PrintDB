---
id: references/thermal/enclosure-chamber-heat-balance
schema_version: 1
record_type: reference
domain: thermal
title: Enclosure / Heated Chamber Heat Balance — Panel U-Values, Air-Exchange Loss, Passive Chamber Temperature and Heater Sizing
summary: Single-node chamber energy balance coupling bed, hotend and motor heat inputs to panel transmission (film + conduction resistances) and ventilation losses, giving closed forms for passive steady-state chamber temperature, active heater power for a target temperature, and the warm-up time constant.
tags:
  - thermal
  - enclosure
  - chamber
  - u-value
  - air-exchange
  - heater-sizing
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "T_c, T_\\infty"
    unit: degC
    description: Well-mixed chamber air temperature and room temperature outside the enclosure
  - symbol: "U"
    unit: W/(m^2*K)
    description: Panel thermal transmittance, reciprocal of the summed inner-film, conduction and outer-film resistances
  - symbol: "R_{si}, R_{se}"
    unit: m^2*K/W
    description: Inner and outer surface (film) resistances, 1/(h_conv + h_rad)
  - symbol: "A_j, t_j, k_j"
    unit: m^2, m, W/(m*K)
    description: Area, thickness and conductivity of panel j
  - symbol: "G_{\\text{bed}}"
    unit: W/K
    description: Bed-to-chamber loss conductance from the heated-bed thermal model
  - symbol: "\\dot{Q}_{\\text{int}}"
    unit: W
    description: Chamber-temperature-independent internal gains (hotend, steppers, fans, electronics inside the envelope)
  - symbol: "\\dot{V}"
    unit: m^3/s
    description: Volumetric air exchange with the room (leakage plus exhaust / filter flow that is not recirculated)
  - symbol: "C_c"
    unit: J/K
    description: Effective chamber heat capacity (air + panels + frame and gantry mass that follows chamber temperature)
  - symbol: "\\dot{Q}_{\\text{htr}}"
    unit: W
    description: Active chamber heater power
constants:
  surface_resistance_inside_m2k_per_w: 0.13
  surface_resistance_outside_building_m2k_per_w: 0.04
  single_glazing_u_value_w_per_m2k: 5.7
  air_325k_density_kg_per_m3: 1.086
  air_325k_specific_heat_j_per_kgk: 1006.3
  air_300k_density_kg_per_m3: 1.177
  air_300k_specific_heat_j_per_kgk: 1004.9
related_ids:
  - references/thermal/heated-bed-thermal-model
  - references/thermal/heat-break-heatsink-conduction-fin
  - references/thermal/road-cooling-interlayer-healing
  - references/thermal/hotend-lumped-thermal-model
  - references/fluid_cooling/fan-pq-operating-point
  - references/materials_mechanics/bolted-enclosure-panels-mitc4
  - materials/acrylic-pmma-sheet
  - materials/polycarbonate-sheet
  - materials/acm-dibond-panel
  - materials/generic-abs
  - references/fluid_cooling/enclosure-filtration-cadr-decay
  - references/electromechanical/stepper-driver-power-dissipation
  - references/materials_mechanics/thermal-expansion-mixed-material-frame
sources:
  - type: paper
    title: Thermal transmittance (U-value definition, layer-resistance calculation, surface resistances)
    url: https://en.wikipedia.org/wiki/Thermal_transmittance
    accessed: "2026-11-26"
    notes: Phi = A U (T1 - T2); U = 1 / (sum of surface and layer insulances), layer insulance = thickness / conductivity; example table uses 0.13 m^2K/W inside and 0.04 m^2K/W outside; single glazing listed at 5.7 W/(m^2 K) (page flags that list as needing citation).
  - type: paper
    title: Nusselt number — Churchill & Chu vertical-wall natural convection correlation
    url: https://en.wikipedia.org/wiki/Nusselt_number
    accessed: "2026-11-26"
    notes: Nu_L = {0.825 + 0.387 Ra^(1/6) / [1 + (0.492/Pr)^(9/16)]^(8/27)}^2 for Ra < 1e12, L = plate height.
  - type: paper
    title: Stefan-Boltzmann law
    url: https://en.wikipedia.org/wiki/Stefan%E2%80%93Boltzmann_law
    accessed: "2026-11-26"
  - type: datasheet
    title: Engineering ToolBox — Dry air properties at atmospheric pressure
    url: https://www.engineeringtoolbox.com/dry-air-properties-d_973.html
    accessed: "2026-11-26"
    notes: 300 K — cp 1.0049 kJ/(kg K), rho 1.177 kg/m^3, nu 1.568e-5 m^2/s, k 0.02624 W/(m K), Pr 0.707, alpha 22.18e-6 m^2/s; 325 K — cp 1.0063, rho 1.086.
  - type: datasheet
    title: Engineering ToolBox — Emissivity coefficients of materials
    url: https://www.engineeringtoolbox.com/emissivity-coefficients-d_447.html
    accessed: "2026-11-26"
    notes: Plastics 0.90-0.97; commercial aluminium sheet 0.09 (relevant to bare ACM skins).
updated: "2026-11-30"
---

## Overview

Chamber temperature sets warp, interlayer healing time and the ambient seen by every other thermal model in the database. With the air well mixed by gantry motion and fans, the enclosure reduces to one node: heat arrives from the bed (the dominant passive source), hotend, motors and any chamber heater, and leaves through the panels and with exchanged air. The balance is linear in $T_c$, so the passive temperature and the heater power for a target are closed-form.

## Governing Equations

### 1. Panel Transmittance
$$
U_j = \frac{1}{R_{si} + \dfrac{t_j}{k_j} + R_{se}}, \qquad R_s = \frac{1}{h_{\text{conv}} + h_{\text{rad}}}, \qquad (UA) = \sum_j U_j A_j
$$
For multilayer panels (sheet + foam + foil) add each layer's $t/k$ in series. The outer-face film can be computed rather than assumed, using Churchill–Chu natural convection on the panel height plus linearised radiation $h_{\text{rad}} = \varepsilon\sigma(T_s^4 - T_\infty^4)/(T_s - T_\infty)$.

### 2. Air-Exchange Loss
$$
\dot{Q}_{\text{vent}} = \rho_{\text{air}}\,c_{p,\text{air}}\,\dot{V}\,(T_c - T_\infty)
$$
Only air that leaves the envelope and is replaced by room air counts. A recirculating carbon/HEPA filter ($\dot{V}$ returned to the chamber) contributes no vent loss and adds its fan's electrical power to $\dot{Q}_{\text{int}}$.

### 3. Chamber Energy Balance
$$
C_c\frac{dT_c}{dt} = G_{\text{bed}}\,(T_{\text{bed}} - T_c) + \dot{Q}_{\text{int}} + \dot{Q}_{\text{htr}} - \bigl[(UA) + \rho c_p \dot{V}\bigr](T_c - T_\infty)
$$

### 4. Steady State and Heater Sizing
Let $G_{\text{loss}} = (UA) + \rho c_p \dot{V}$. The passive ($\dot{Q}_{\text{htr}} = 0$) chamber temperature is
$$
T_c^{\text{passive}} = \frac{G_{\text{bed}}\,T_{\text{bed}} + G_{\text{loss}}\,T_\infty + \dot{Q}_{\text{int}}}{G_{\text{bed}} + G_{\text{loss}}}
$$
and the heater power to hold a target $T_c^{*}$ is
$$
\dot{Q}_{\text{htr}} = G_{\text{loss}}\,(T_c^{*} - T_\infty) - G_{\text{bed}}\,(T_{\text{bed}} - T_c^{*}) - \dot{Q}_{\text{int}}
$$
(a negative result means the passive sources already exceed the target and the chamber must be vented).

### 5. Warm-Up
$$
T_c(t) = T_c^{\infty} + \bigl(T_c(0) - T_c^{\infty}\bigr)e^{-t/\tau_c}, \qquad \tau_c = \frac{C_c}{G_{\text{bed}} + G_{\text{loss}}}
$$

## Assumptions & Valid Domain

- **Film resistances dominate.** For 3–6 mm plastic sheet, $t/k \approx 0.015\text{–}0.03\ \text{m}^2\text{K/W}$ against film resistances of order $0.1$ each, so panel material and thickness change $U$ by only a few percent; adding a low-conductivity layer or a second skin with an air gap is what moves $U$.
- The tabulated 0.04 m²K/W outside resistance is a building-exterior (wind-exposed) value. A printer stands in still room air, where the outer film is close to the inside value; the worked example therefore uses 0.13 on both faces and checks it with Churchill–Chu. Using 0.13 / 0.04 instead gives $U \approx 5.4$ rather than $3.6\ \text{W/(m}^2\text{K)}$ for 3 mm acrylic.
- Low-emissivity skins (bare aluminium ACM, foil tape) cut the radiative half of the film coefficient and can outperform thicker plastic.
- $G_{\text{bed}}$ from `references/thermal/heated-bed-thermal-model` falls somewhat as the chamber warms ($h \propto \Delta T^{1/4}$); iterate if more accuracy is needed. A part covering the bed, or forced circulation over it, changes $G_{\text{bed}}$ substantially.
- Single mixed node: stratification (hot under the lid, cool at the floor) and the floor panel's reduced convection are ignored. Frame members that bridge inside to outside add parallel conduction paths not captured by $(UA)$.
- $C_c$ is not well defined a priori: air is negligible, panels respond in minutes, and frame/gantry mass follows more slowly. Fit $\tau_c$ from a logged warm-up when possible.

## Simulation Notes (`printsim` / `kalico`)

- Take `thermal_conductivity_w_per_mk` for each panel from its material record via `.to_si()`; because the films dominate, uncertainty in sandwich-panel (ACM) through-thickness conductivity has little effect on $U$.
- $T_c$ is the $T_{\text{amb}}$ of the hotend lumped model, the ambient of the heat-sink balance in `references/thermal/heat-break-heatsink-conduction-fin`, and the envelope temperature in road-cooling and healing calculations.
- Fan P–Q operating points (`references/fluid_cooling/fan-pq-operating-point`) supply $\dot{V}$ for exhaust-type filters; density in $\dot{Q}_{\text{vent}}$ should be evaluated at chamber temperature.
- Motor and electronics derating must use $T_c$, not room temperature.

## Worked Example

0.5 m cube enclosure ($A = 1.5\ \text{m}^2$, $V = 0.125\ \text{m}^3$), all six faces 3 mm `materials/acrylic-pmma-sheet` ($k = 0.19$), room at 25 °C, 350 mm bed at 110 °C with $G_{\text{bed}} = 3.39\ \text{W/K}$ (heated-bed reference example), $\dot{Q}_{\text{int}} = 55\ \text{W}$ (hotend ≈ 35 W plus motors/fans, assumed).

- Outer-film check: 0.5 m tall face at 40 °C in 25 °C air (300 K properties): $\text{Ra}_L = 1.73\times10^8$, Churchill–Chu $\text{Nu} = 71.9$, $h_{\text{conv}} = 3.77$, $h_{\text{rad}} (\varepsilon = 0.9) = 5.83$, so $R_{se} = 1/9.61 = 0.104\ \text{m}^2\text{K/W}$ — consistent with using 0.13.
- $U = 1/(0.13 + 0.003/0.19 + 0.13) = 3.63\ \text{W/(m}^2\text{K)}$ (6 mm acrylic: 3.43; 3 mm polycarbonate: 3.64; 3 mm ACM: 3.73, using the data sheet resistance $R = 0.0080\ \text{m}^2\text{K/W}$ from `materials/acm-dibond-panel`). $(UA) = 5.44\ \text{W/K}$.
- Sealed: $T_c^{\text{passive}} = (3.39 \times 110 + 5.44 \times 25 + 55)/(3.39 + 5.44) = 63.9\ ^\circ\text{C}$; the bed supplies 156 W and the panels shed 211 W.
- With 5 m³/h exchanged ($\rho c_p \dot{V} = 1.086 \times 1006.3 \times 5/3600 = 1.52\ \text{W/K}$): $T_c = 58.2\ ^\circ\text{C}$. With 20 m³/h (6.07 W/K): $T_c = 48.0\ ^\circ\text{C}$, and 140 W leaves with the air.
- Active heater, sealed: $T_c^{*} = 70\ ^\circ\text{C} \Rightarrow \dot{Q}_{\text{htr}} = 5.44 \times 45 - 3.39 \times 40 - 55 = 54\ \text{W}$; $80\ ^\circ\text{C} \Rightarrow 142\ \text{W}$.
- Time constant: air 137 J/K, panels $1.5 \times 0.003 \times 1190 \times 1470 = 7872\ \text{J/K}$; with no frame mass $\tau_c = 8008/8.83 = 907\ \text{s}$ (15 min); adding 5 kg of aluminium that tracks chamber temperature gives 1414 s (24 min).
