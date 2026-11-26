---
id: references/thermal/heat-break-heatsink-conduction-fin
schema_version: 1
record_type: reference
domain: thermal
title: Heat Break Conduction, Heat-Sink Fin Efficiency & Heat-Creep Onset
summary: Series thermal-resistance model of a hotend cold side — 1-D conduction through thin-wall titanium / stainless / bimetal heat-break necks, fin efficiency and forced-convection resistance of the heat sink, the resulting cold-side temperature versus chamber temperature, and a glass-transition-length criterion for heat creep.
tags:
  - thermal
  - hotend
  - heat-break
  - heatsink
  - fin-efficiency
  - heat-creep
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "R_{hb}"
    unit: K/W
    description: Conduction resistance of the heat-break neck, L / (k * A_wall); parallel paths combine as reciprocals
  - symbol: "R_{hs}"
    unit: K/W
    description: Heat-sink-to-air resistance, 1 / (eta_o * h * A_total)
  - symbol: "A_{\\text{wall}}"
    unit: m^2
    description: Annular wall cross-section of the neck, pi/4 * (OD^2 - ID^2)
  - symbol: "T_h, T_c, T_{\\text{air}}"
    unit: degC
    description: Heater-block temperature, cold-side (heat-sink bore) temperature, and cooling-air (chamber) temperature
  - symbol: "\\dot{Q}_{hb}"
    unit: W
    description: Parasitic heat flow from block to heat sink through the heat break
  - symbol: "m"
    unit: 1/m
    description: Fin parameter sqrt(h P / (k A_c)); sqrt(2 h / (k t)) for a thin plate fin of thickness t
  - symbol: "\\eta_f"
    unit: dimensionless
    description: Fin efficiency, actual fin heat flow divided by that of an isothermal fin at base temperature
  - symbol: "\\ell_g"
    unit: m
    description: Length of bore between the glass-transition isotherm and the hot end of the neck
  - symbol: "\\text{Pe}"
    unit: dimensionless
    description: Filament axial Peclet number v_f * L / alpha_f
constants:
  nu_flat_plate_laminar_avg_coeff_ratio: 0.664
  nu_tube_laminar_const_wall_temp_ratio: 3.66
  air_300k_kinematic_viscosity_m2_per_s: 1.568e-05
  air_300k_thermal_conductivity_w_per_m_k: 0.02624
  air_300k_prandtl_ratio: 0.707
  mk8_glass_transition_volume_with_heat_break_mm3: 25.2
  mk8_glass_transition_volume_without_heat_break_mm3: 119.4
related_ids:
  - references/thermal/hotend-lumped-thermal-model
  - references/thermal/polymer-extrusion-rheology-graetz
  - references/thermal/enclosure-chamber-heat-balance
  - references/thermal/thermal-properties-vs-temperature-pvt
  - references/fluid_cooling/fan-pq-operating-point
  - materials/titanium-grade5-ti6al4v
  - materials/stainless-steel-304
  - materials/copper-c110
  - materials/aluminum-6061-t6
  - materials/generic-pla
  - components/hotends/e3d-v6-groove
  - components/hotends/slice-mosquito
  - components/fans/gdstime-gda3010-24v-dual-ball
  - references/fluid_cooling/duct-pressure-loss-system-curve
  - references/fluid_cooling/filament-drive-buckling-bowden-friction
sources:
  - type: paper
    title: Fin (extended surface) — fin equation, tip-condition solutions, efficiency and effectiveness
    url: https://en.wikipedia.org/wiki/Fin_(extended_surface)
    accessed: "2026-11-26"
    notes: m^2 = hP/(k Ac); adiabatic tip Q = sqrt(hPkAc) theta_b tanh(mL); efficiency = Q / (h A_f theta_b); effectiveness = Q / (h A_c,b theta_b).
  - type: paper
    title: Nusselt number — forced-convection correlations (laminar flat plate, laminar tube)
    url: https://en.wikipedia.org/wiki/Nusselt_number
    accessed: "2026-11-26"
    notes: Average laminar flat plate Nu_L = 0.664 Re_L^(1/2) Pr^(1/3) for Pr > 0.6; fully developed laminar tube Nu_D = 3.66 (uniform wall temperature).
  - type: datasheet
    title: Engineering ToolBox — Dry air properties at atmospheric pressure
    url: https://www.engineeringtoolbox.com/dry-air-properties-d_973.html
    accessed: "2026-11-26"
    notes: 300 K row — nu 1.568e-5 m^2/s, k 0.02624 W/(m K), Pr 0.707.
  - type: paper
    title: Gutierrez Arias et al. (2021), Thermal Analysis by Finite Elements of Hotends for 3D Printing by Fused Filament Fabrication, Periodica Polytechnica Mech. Eng. 65(2) 129-133
    url: https://pp.bme.hu/me/article/download/16203/9034
    accessed: "2026-11-26"
    notes: Defines the "glass transition volume" (bore volume between the Tg and minimum-melt isotherms) as a hotend metric; Table 2 FE results for an MK8 hotend, 25.2 mm^3 with a heat break versus 119.4 mm^3 without (ABS, 40 W, 245 C).
updated: "2026-11-26"
---

## Overview

The heat break is a deliberately poor conductor between the heater block and the heat sink. Its job is to make the temperature fall from print temperature to below the filament's glass transition over the shortest possible length, so the solid filament can act as a piston. The heat sink's job is to dump the heat that still leaks through. Both are captured by two resistances in series; the heater-block side of the leak is already part of $h_{\text{amb}}$ in `references/thermal/hotend-lumped-thermal-model`.

## Governing Equations

### 1. Heat-Break Neck Conduction
For a thin-wall tube of length $L$, bore $d_i$, outer diameter $d_o$ and conductivity $k$:
$$
R_{hb} = \frac{L}{k\,A_{\text{wall}}}, \quad A_{\text{wall}} = \frac{\pi}{4}(d_o^2 - d_i^2), \qquad \dot{Q}_{hb} = \frac{T_h - T_c}{R_{hb}}
$$
A bimetallic break (thin steel or titanium tube pressed into copper ends) has $R_{hb} \approx L_{\text{neck}}/(k_{\text{tube}} A_{\text{tube}})$: the copper sections contribute negligible resistance, which is the point — they spread the hot and cold zones isothermally and confine the whole gradient to the short thin neck. Parallel paths (support screws, the filament itself, a PTFE liner) add as $1/R = \sum 1/R_i$.

### 2. Heat-Sink Fins
For a fin of uniform section with an insulated tip:
$$
m = \sqrt{\frac{hP}{kA_c}} \;\Bigl(= \sqrt{\tfrac{2h}{kt}} \text{ for a plate fin}\Bigr), \qquad \eta_f = \frac{\tanh(mL_f)}{mL_f}
$$
Overall surface efficiency and sink resistance for fin area $A_f$ and total wetted area $A_t$:
$$
\eta_o = 1 - \frac{A_f}{A_t}(1 - \eta_f), \qquad R_{hs} = \frac{1}{\eta_o\,h\,A_t}
$$

### 3. Fan-Side Convection Coefficient
Order-of-magnitude estimate treating each fin face as a laminar flat plate of streamwise length $L_p$ in approach velocity $v$:
$$
\text{Nu}_L = 0.664\,\text{Re}_L^{1/2}\,\text{Pr}^{1/3}, \quad \text{Re}_L = \frac{vL_p}{\nu}, \quad h = \frac{\text{Nu}_L\,k_{\text{air}}}{L_p}
$$
For closely spaced fins where the boundary layers merge, the flat-plate form no longer applies and a fully developed laminar-duct limit must be used instead ($\text{Nu}_D = 3.66$ for a circular duct at uniform wall temperature; the value for a parallel-plate gap is higher and is not given in the source used here).

### 4. Cold-Side Temperature
$$
T_c = T_{\text{air}} + (T_h - T_{\text{air}})\,\frac{R_{hs}}{R_{hb} + R_{hs}}, \qquad R_{hs}^{\max} = R_{hb}\,\frac{T_c^{\lim} - T_{\text{air}}}{T_h - T_c^{\lim}}
$$
The second form gives the largest admissible sink resistance for a cold-side limit $T_c^{\lim}$ (e.g. $T_g$ minus a margin).

### 5. Heat-Creep Criterion
With a linear wall-temperature profile along the neck, the bore length above the glass transition is
$$
\ell_g = L\,\frac{T_h - T_g}{T_h - T_c} \quad (T_c < T_g), \qquad \ell_g \to L + \text{(part of the heat-sink bore)} \quad (T_c \ge T_g)
$$
Heat creep begins when $T_c$ approaches $T_g$: the rubbery plug then extends into the constant-bore cold section, where it swells against the wall and cannot be pushed or retracted cleanly. The equivalent volumetric metric, bore area times the length between the $T_g$ and melt isotherms, is the "glass transition volume" of Gutiérrez Arias et al.

The moving filament carries its own cold front downstream. Axial conduction in the filament against the feed is confined to a length $\alpha_f / v_f$, i.e. negligible when
$$
\text{Pe} = \frac{v_f L}{\alpha_f} \gg 1
$$
so creep is an idle / slow-print / long-retraction problem: at $\text{Pe} \gg 1$ the filament in the neck is colder than the wall, at $v_f = 0$ it equilibrates to the wall profile.

## Assumptions & Valid Domain

- 1-D steady conduction; contact resistances at the threads or press fits are neglected (they add to $R_{hb}$ and so are conservative for heat creep, but they also add to the block-to-nozzle path).
- The flat-plate $h$ ignores fan swirl, bypass around the sink, and the fan operating point; get the real flow from `references/fluid_cooling/fan-pq-operating-point`. Treat $R_{hs}$ as ±50 % until measured.
- Aluminium heat-sink fins at hotend scale have $mL_f \approx 0.2$ and $\eta_f \approx 0.99$; the sink is limited by $hA$, not by fin conduction. Fin efficiency only matters for printed, stainless or very thin fins.
- Conductivities are the single room-temperature values in the material records; their variation over 25–250 °C is not modelled here (see `references/thermal/thermal-properties-vs-temperature-pvt` for what is and is not available).
- Geometry in the worked example is illustrative, not a measurement of any product.

## Simulation Notes (`printsim` / `kalico`)

- $\dot{Q}_{hb}$ is a component of the hotend's `ambient_transfer`; a lower-conductivity break reduces holding power one-for-one.
- Use chamber temperature from `references/thermal/enclosure-chamber-heat-balance` as $T_{\text{air}}$. The cold-side margin $T_g - T_c$ is the quantity to flag: it shrinks degree-for-degree as the chamber warms, which is why PLA jams in heated enclosures regardless of heat-break material.
- For retraction modelling, the softened length $\ell_g$ bounds the retraction distance that keeps molten or rubbery polymer out of the cold bore.

## Worked Example

Illustrative neck: $d_i = 2.0$ mm, $d_o = 2.8$ mm, $L = 2.0$ mm → $A_{\text{wall}} = 3.016\ \text{mm}^2$; $T_h = 250$ °C.

- $R_{hb}$: `materials/titanium-grade5-ti6al4v` ($k = 6.7$) → 99.0 K/W; `materials/stainless-steel-304` ($k = 16.2$) → 40.9 K/W; solid `materials/copper-c110` ($k = 385$) would be 1.7 K/W. A bimetal steel tube thinned to $d_o = 2.3$ mm (1.013 mm²) gives 121.9 K/W. The filament core ($k \approx 0.2$, 1.75 mm) is a 4160 K/W parallel path — negligible.
- Heat sink: 3 m/s over $L_p = 22$ mm fins, 300 K air: $\text{Re}_L = 4209$, $\text{Nu}_L = 38.4$, $h = 45.8\ \text{W/(m}^2\text{K)}$. Aluminium fins $t = 1$ mm, $L_f = 8$ mm: $m = 23.4\ \text{m}^{-1}$, $mL_f = 0.187$, $\eta_f = 0.988$. With 52.8 cm² of fin area (eight annular fins, 22 mm OD on an 8 mm core, both faces): $R_{hs} = 1/(0.988 \times 45.8 \times 5.28\times10^{-3}) = 4.19\ \text{K/W}$.
- Cold side: in 25 °C air, Ti → $T_c = 34$ °C ($\dot{Q}_{hb} = 2.2$ W); stainless → 46 °C (5.0 W). In a 45 °C chamber: 53 °C / 64 °C. In a 60 °C chamber: 68 °C / 78 °C — above PLA's $T_g = 60$ °C (`materials/generic-pla`) with either material, because $T_c$ can never be below $T_{\text{air}}$.
- Sink requirement for $T_c \le 50$ °C: titanium needs $R_{hs} \le 12.4$ K/W in 25 °C air but $\le 2.5$ K/W at 45 °C; stainless needs $\le 5.1$ and $\le 1.0$ K/W respectively.
- Softened length with the Ti break at 25 °C air, PLA: $\ell_g = 2.0 \times (250 - 60)/(250 - 34) = 1.76$ mm, entirely inside the neck.
- Péclet number in the 2 mm neck for PLA ($\alpha_f = 0.13/(1240 \times 1800) = 5.8\times10^{-8}\ \text{m}^2/\text{s}$): 1 mm³/s ($v_f = 0.42$ mm/s) → Pe = 14; 20 mm³/s → Pe = 286. Axial back-conduction through the filament matters only near standstill.
