---
id: references/thermal/heated-bed-thermal-model
schema_version: 1
record_type: reference
domain: thermal
title: Heated Bed Thermal Model — Warm-Up Transient, Natural Convection & Radiation Losses, Edge Roll-Off and Surface-Stack Resistance
summary: Lumped and through-thickness transient model of a metal bed plate with an underside heater, horizontal-plate natural-convection correlations plus grey-body radiation for the loss conductance, fin-type edge temperature roll-off beyond the heater footprint, series resistance of the PEI / steel / magnet stack, and closed-form heater sizing for a target temperature and warm-up time.
tags:
  - thermal
  - heated-bed
  - natural-convection
  - radiation
  - warm-up
  - heater-sizing
  - printsim
verification: calculated
used_by:
  - printsim
  - kalico
variables:
  - symbol: "C_{\\text{bed}}"
    unit: J/K
    description: Lumped heat capacity of plate plus attached sheets (sum of rho * V * c_p)
  - symbol: "G"
    unit: W/K
    description: Total loss conductance from both faces to ambient (convection + linearised radiation) times area
  - symbol: "h_{\\text{top}}, h_{\\text{bot}}"
    unit: W/(m^2*K)
    description: Natural-convection coefficients of the upward-facing and downward-facing hot surfaces
  - symbol: "h_r"
    unit: W/(m^2*K)
    description: Linearised radiation coefficient eps * sigma * (Ts^4 - Tinf^4) / (Ts - Tinf)
  - symbol: "L_c"
    unit: m
    description: Horizontal-plate characteristic length, surface area divided by perimeter
  - symbol: "\\text{Ra}_L"
    unit: dimensionless
    description: Rayleigh number g * beta * (Ts - Tinf) * L_c^3 / (nu * alpha_air), properties at film temperature
  - symbol: "P"
    unit: W
    description: Heater electrical power delivered to the plate
  - symbol: "t_p, k_p"
    unit: m, W/(m*K)
    description: Plate thickness and thermal conductivity
  - symbol: "m"
    unit: 1/m
    description: Fin parameter of the unheated plate margin, sqrt((h_top,tot + h_bot,tot) / (k_p * t_p))
  - symbol: "R''_{\\text{stack}}"
    unit: m^2*K/W
    description: Area-specific series resistance of layers above the plate (sum of thickness / conductivity plus contact terms)
constants:
  stefan_boltzmann_w_per_m2_k4: 5.670374419e-08
  nu_hot_top_laminar_coeff_ratio: 0.54
  nu_hot_top_turbulent_coeff_ratio: 0.15
  nu_hot_bottom_coeff_ratio: 0.27
  air_350k_kinematic_viscosity_m2_per_s: 2.056e-05
  air_350k_thermal_conductivity_w_per_m_k: 0.03003
  air_350k_thermal_diffusivity_m2_per_s: 2.95e-05
  air_350k_prandtl_ratio: 0.697
  emissivity_plastics_low_ratio: 0.9
  emissivity_plastics_high_ratio: 0.97
  emissivity_aluminum_anodized_ratio: 0.77
  emissivity_aluminum_commercial_sheet_ratio: 0.09
related_ids:
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - references/thermal/enclosure-chamber-heat-balance
  - references/thermal/heater-control-pid-autotune-mpc
  - references/thermal/hotend-lumped-thermal-model
  - materials/alcoa-mic6-cast-aluminum
  - materials/vista-atp5-cast-aluminum
  - materials/aluminum-6061-t6
  - materials/stratasys-ultem-9085-pei
  - materials/stainless-steel-304
  - references/kinematics/bed-mesh-skew-twist-compensation
  - references/electromechanical/heater-power-electronics
sources:
  - type: paper
    title: Nusselt number — empirical correlations (free convection from horizontal plates after Incropera & DeWitt; Churchill & Chu vertical wall)
    url: https://en.wikipedia.org/wiki/Nusselt_number
    accessed: "2026-11-26"
    notes: Hot surface facing up Nu = 0.54 Ra^(1/4) for 1e4 <= Ra <= 1e7 and 0.15 Ra^(1/3) for 1e7 <= Ra <= 1e11; hot surface facing down Nu = 0.27 Ra^(1/4) for 1e5 <= Ra <= 1e10; L = As / P. Secondary source quoting Incropera & DeWitt p. 577.
  - type: paper
    title: Fin (extended surface) — uniform cross-section fin solutions
    url: https://en.wikipedia.org/wiki/Fin_(extended_surface)
    accessed: "2026-11-26"
    notes: m^2 = hP/(k Ac); adiabatic-tip profile theta/theta_b = cosh m(L-x) / cosh mL.
  - type: paper
    title: Stefan-Boltzmann law (constant and grey-body exitance)
    url: https://en.wikipedia.org/wiki/Stefan%E2%80%93Boltzmann_law
    accessed: "2026-11-26"
    notes: sigma = 5.670374419e-8 W m^-2 K^-4 (exact under the 2019 SI); M = eps sigma T^4.
  - type: datasheet
    title: Engineering ToolBox — Dry air properties at atmospheric pressure
    url: https://www.engineeringtoolbox.com/dry-air-properties-d_973.html
    accessed: "2026-11-26"
    notes: 350 K row — nu 2.056e-5 m^2/s, k 0.03003 W/(m K), Pr 0.697, alpha 29.50e-6 m^2/s; 300 K row — nu 1.568e-5, k 0.02624, Pr 0.707.
  - type: datasheet
    title: Engineering ToolBox — Emissivity coefficients of materials
    url: https://www.engineeringtoolbox.com/emissivity-coefficients-d_447.html
    accessed: "2026-11-26"
    notes: Plastics 0.90-0.97, anodized aluminium 0.77, commercial aluminium sheet 0.09, hard rubber 0.91-0.94; values quoted at about 300 K.
  - type: product_page
    title: RepRap wiki — Heated Bed (community power figures)
    url: https://reprap.org/wiki/Heated_Bed
    accessed: "2026-11-26"
    notes: Community-reported check point — a 220 x 230 x 4.6 mm aluminium bed needs about 150 W to hold 125 C uninsulated in a cool room.
updated: "2026-11-26"
---

## Overview

A printer bed is a thin, highly conductive plate heated from below by a silicone or PCB heater and cooled from both faces by natural convection and radiation. Because the plate Biot number is of order $10^{-3}$ it is isothermal through its thickness, so warm-up is a single-capacity problem; lateral non-uniformity only appears where the plate extends beyond the heater footprint or where the plate is a poor conductor (PCB beds). The surface the part actually touches is cooler than the plate thermistor by the heat flux times the sheet-stack resistance. Plate bow and mount mechanics are covered separately in `references/materials_mechanics/heated-bed-plate-thermal-warp`.

## Governing Equations

### 1. Lumped Warm-Up
$$
C_{\text{bed}}\frac{dT}{dt} = P - G\,(T - T_\infty), \qquad G = A\,\bigl[(h_{\text{top}} + h_{r,\text{top}}) + (h_{\text{bot}} + h_{r,\text{bot}})\bigr]
$$
$$
T(t) = T_\infty + \frac{P}{G}\left(1 - e^{-t/\tau}\right), \quad \tau = \frac{C_{\text{bed}}}{G}, \qquad t_{\text{warm}} = -\tau\,\ln\!\left(1 - \frac{G\,\Delta T}{P}\right)
$$
A target rise $\Delta T$ is reachable only if $P > G\,\Delta T = P_{\text{hold}}$. For $P \gg P_{\text{hold}}$ the warm-up time tends to the loss-free value $C_{\text{bed}}\Delta T / P$.

### 2. Loss Coefficients (Horizontal Hot Plate)
With $L_c = A/P_{\text{perim}}$ and $\text{Ra}_L = g\beta\,(T_s - T_\infty)L_c^3/(\nu\alpha)$, $\beta = 1/T_{\text{film}}$:
$$
\text{Nu}_{\text{top}} = \begin{cases} 0.54\,\text{Ra}_L^{1/4}, & 10^4 \le \text{Ra}_L \le 10^7 \\ 0.15\,\text{Ra}_L^{1/3}, & 10^7 \le \text{Ra}_L \le 10^{11} \end{cases}
\qquad
\text{Nu}_{\text{bot}} = 0.27\,\text{Ra}_L^{1/4}, \quad 10^5 \le \text{Ra}_L \le 10^{10}
$$
$$
h = \frac{\text{Nu}\,k_{\text{air}}}{L_c}, \qquad h_r = \frac{\varepsilon\,\sigma\,(T_s^4 - T_\infty^4)}{T_s - T_\infty}
$$
(absolute temperatures in $h_r$). For vertical surfaces such as bed-edge faces or enclosure panels use Churchill–Chu, $\text{Nu}_L = \bigl\{0.825 + 0.387\,\text{Ra}_L^{1/6}/[1 + (0.492/\text{Pr})^{9/16}]^{8/27}\bigr\}^2$ with $L$ the height.

### 3. Through-Thickness Response
Diffusion time and steady gradient across the plate:
$$
\tau_z = \frac{t_p^2}{\alpha_p}, \quad \alpha_p = \frac{k_p}{\rho c_p}; \qquad \Delta T_z \approx \frac{q''\,t_p}{k_p}
$$
where $q''$ is the flux crossing the plate (the top-face loss flux at steady state; up to $P/A$ in the first instants of warm-up). This $\Delta T_z$ is the input to the thermal-bow formula of the plate-warp reference.

### 4. Edge Roll-Off Beyond the Heater
An unheated margin of width $w$ behaves as a fin fed from the heated zone with an insulated tip:
$$
\frac{T(x) - T_\infty}{T_b - T_\infty} = \frac{\cosh m(w - x)}{\cosh m w}, \qquad m = \sqrt{\frac{h_{\text{top,tot}} + h_{\text{bot,tot}}}{k_p\,t_p}}
$$
so the edge sits at $1/\cosh(mw)$ of the heated-zone excess temperature. $1/m$ is the lateral length over which the plate can even out heater non-uniformity.

### 5. Surface Stack
$$
T_{\text{surface}} = T_{\text{plate}} - q''_{\text{top}}\,R''_{\text{stack}}, \qquad R''_{\text{stack}} = \sum_i \frac{t_i}{k_i} + \sum_j R''_{c,j}
$$
with $q''_{\text{top}} = (h_{\text{top}} + h_{r,\text{top}})(T_{\text{surface}} - T_\infty)$ (iterate, or use $T_{\text{plate}}$ for a first pass).

## Assumptions & Valid Domain

- Still air. A part-cooling fan or chamber circulation fan raises $h_{\text{top}}$ well above the natural-convection value; treat these correlations as the lower bound on loss.
- $G$ is temperature dependent ($h \propto \Delta T^{1/4}$, $h_r$ rising with $T^3$); evaluating it at the target temperature and holding it constant overestimates loss during warm-up, so the closed-form $t_{\text{warm}}$ is slightly conservative.
- Emissivity dominates the result: a PEI- or paint-covered face radiates about as much as it convects, while bare mill-finish aluminium ($\varepsilon \approx 0.09$) radiates almost nothing. Underside insulation is modelled by replacing $(h_{\text{bot}} + h_{r,\text{bot}})$ with $[1/(h_{\text{bot}} + h_{r,\text{bot}}) + t_{\text{ins}}/k_{\text{ins}}]^{-1}$.
- The fin estimate assumes the heater holds its footprint isothermal; real mats have a cooler unheated border of their own.
- No conductivity is tabulated here for flexible magnet sheet or for interface contact resistance: no trustworthy source was found. They are frequently the largest terms in $R''_{\text{stack}}$ and should be measured (surface thermocouple vs. bed thermistor at a known steady power).
- Printed parts covering the bed replace the top-face loss with conduction into the part; this model is for the empty or sparsely covered plate.

## Simulation Notes (`printsim` / `kalico`)

- Build $C_{\text{bed}}$ from `density_g_per_cm3` and `specific_heat_j_per_kgk` of the plate material record via `.to_si()`; add the heater mat and sheets if their masses are known.
- $C_{\text{bed}}$ and $G$ map directly onto Kalico MPC's `block_heat_capacity` and `ambient_transfer` for an (experimental) MPC bed, and $\tau = C_{\text{bed}}/G$ sets the scale of the PID relay-test period in `references/thermal/heater-control-pid-autotune-mpc`.
- Feed the bed loss $G\,(T_{\text{bed}} - T_{\text{chamber}})$ into the chamber balance as the main passive heat source.

## Worked Example

350 × 350 × 8 mm `materials/alcoa-mic6-cast-aluminum` plate ($\rho = 2800$, $c_p = 900$, $k_p = 142$) held at 110 °C in 25 °C still air, both faces $\varepsilon = 0.9$ (PEI above, silicone mat below), air properties from the 350 K row.

- $A = 0.1225\ \text{m}^2$, $L_c = 0.0875\ \text{m}$, $T_{\text{film}} = 340.65\ \text{K}$, $\text{Ra}_L = 9.807 \times 85 \times 0.0875^3 / (340.65 \times 2.056\times10^{-5} \times 2.95\times10^{-5}) = 2.70 \times 10^6$.
- $\text{Nu}_{\text{top}} = 0.54\,\text{Ra}^{1/4} = 21.9 \Rightarrow h_{\text{top}} = 7.51$; $\text{Nu}_{\text{bot}} = 10.9 \Rightarrow h_{\text{bot}} = 3.76$; $h_r = 0.9\,\sigma\,(383.15^4 - 298.15^4)/85 = 8.19\ \text{W/(m}^2\text{K)}$.
- $G = 0.1225 \times (7.51 + 8.19 + 3.76 + 8.19) = 3.39\ \text{W/K}$, so $P_{\text{hold}} = 3.39 \times 85 = 288\ \text{W}$ (164 W from the top face alone, $q''_{\text{top}} = 1335\ \text{W/m}^2$).
- $C_{\text{bed}} = 0.1225 \times 0.008 \times 2800 \times 900 = 2470\ \text{J/K}$, $\tau = 729\ \text{s}$. Warm-up: 500 W (0.41 W/cm²) → 625 s; 750 W (0.61 W/cm²) → 353 s; 1000 W (0.82 W/cm²) → 248 s (loss-free limits 420 / 280 / 210 s).
- Through thickness: $\alpha_p = 5.63\times10^{-5}\ \text{m}^2/\text{s}$, $\tau_z = 1.1\ \text{s}$, steady $\Delta T_z = 1335 \times 0.008/142 = 0.075\ \text{K}$; $\text{Bi} = 15.7 \times 0.008/142 = 9\times10^{-4}$.
- Edge: $m = \sqrt{27.66/(142 \times 0.008)} = 4.93\ \text{m}^{-1}$; a 25 mm unheated margin sits at $1/\cosh(0.123) = 0.992$ of the excess, i.e. 0.64 K low (2.5 K for 50 mm). The same margin on a 1.6 mm FR4 PCB bed ($k = 0.30$, $m = 240\ \text{m}^{-1}$, decay length 4 mm) would be essentially at ambient.
- Stack: a 0.2 mm PEI film ($k = 0.21$) adds $9.5\times10^{-4}\ \text{m}^2\text{K/W}$ → 1.3 K below the plate at $q''_{\text{top}}$; a 0.5 mm stainless spring-steel sheet ($k = 16.2$, `materials/stainless-steel-304`) adds only 0.04 K.
- Cross-check against the community figure: the same model for a 220 × 230 mm plate at 125 °C in 20 °C air gives 162 W with both faces at $\varepsilon = 0.9$ and 121 W with a bare-aluminium underside ($\varepsilon = 0.09$), bracketing the RepRap wiki's "about 150 W".
