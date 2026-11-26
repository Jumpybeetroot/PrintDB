---
id: references/fluid_cooling/duct-pressure-loss-system-curve
schema_version: 1
record_type: reference
domain: fluid_cooling
title: Duct & Nozzle Pressure Losses — Darcy–Weisbach Friction, Minor Losses & Building the System-Curve Constant
summary: Hydraulic diameter, laminar and turbulent Darcy friction factors, minor-loss coefficients for bends, entrances, contractions, expansions and exits, and how to assemble them into the K_loss / R_duct constant used by the fan operating-point model.
tags:
  - duct
  - pressure-drop
  - friction-factor
  - minor-loss
  - airflow
  - cooling
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "D_H"
    unit: m
    description: Hydraulic diameter 4A/P of a duct section (A = flow area, P = wetted perimeter)
  - symbol: "f_D"
    unit: dimensionless
    description: Darcy friction factor (four times the Fanning factor)
  - symbol: "\\xi_j"
    unit: dimensionless
    description: Minor-loss coefficient of fitting j, referenced to the local mean velocity unless stated otherwise
  - symbol: "\\varepsilon"
    unit: m
    description: Equivalent sand-grain wall roughness height
  - symbol: "v_i, A_i, L_i"
    unit: "m/s, m^2, m"
    description: Mean velocity, flow area, and length of duct section i
  - symbol: "K_{\\text{loss}}"
    unit: dimensionless
    description: Total loss coefficient referenced to the outlet (nozzle) area, as used in fan-pq-operating-point
  - symbol: "R_{\\text{duct}}"
    unit: Pa/(m^3/s)^2
    description: Quadratic system-curve resistance
constants:
  laminar_friction_circular_re_product_ratio: 64
  laminar_turbulent_transition_lower_reynolds_ratio: 2300
  laminar_turbulent_transition_upper_reynolds_ratio: 4000
  blasius_coefficient_ratio: 0.3164
  blasius_max_reynolds_ratio: 100000
  bend_90_sharp_loss_ratio: 1.3
  bend_90_rounded_radius_below_1d_loss_ratio: 0.5
  bend_90_rounded_radius_above_1d_loss_ratio: 0.25
  bend_45_sharp_loss_ratio: 0.5
  bend_45_rounded_radius_below_1d_loss_ratio: 0.2
  bend_45_rounded_radius_above_1d_loss_ratio: 0.05
  duct_discharge_to_room_loss_ratio: 1.0
  room_to_duct_entrance_loss_ratio: 0.35
  tapered_enlargement_below_8deg_factor_ratio: 0.15
  roughness_flexible_duct_wires_exposed_mm: 3.0
  roughness_flexible_duct_wires_covered_mm: 0.9
  roughness_smooth_plastic_duct_mm: 0.05
related_ids:
  - references/fluid_cooling/fan-pq-operating-point
  - components/fans/gdstime-gdb5015-24v-dual-ball
  - references/thermal/heat-break-heatsink-conduction-fin
sources:
  - type: paper
    title: Darcy–Weisbach equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Darcy%E2%80%93Weisbach_equation
    accessed: "2026-11-26"
    notes: Pressure-loss form with hydraulic diameter, laminar f_D = 64/Re, Reynolds number definition.
  - type: paper
    title: Darcy friction factor formulae (Wikipedia)
    url: https://en.wikipedia.org/wiki/Darcy_friction_factor_formulae
    accessed: "2026-11-26"
    notes: Transition band Re 2300-4000, Blasius f = 0.3164 Re^-0.25 (smooth, valid to Re = 1e5), Colebrook–White, Haaland and Swamee–Jain explicit forms.
  - type: paper
    title: Hydraulic diameter (Wikipedia)
    url: https://en.wikipedia.org/wiki/Hydraulic_diameter
    accessed: "2026-11-26"
    notes: D_H = 4A/P; rectangular duct 2ab/(a+b); wide slot limit 2a; annulus D_out - D_in.
  - type: paper
    title: Borda–Carnot equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Borda%E2%80%93Carnot_equation
    accessed: "2026-11-26"
    notes: Sudden-expansion loss (1 - A1/A2)^2 on upstream velocity; sudden contraction via Weisbach contraction coefficient mu = 0.63 + 0.37 (A2/A1)^3.
  - type: paper
    title: Engineering ToolBox — Air Ducts, Minor Loss Coefficient Diagrams
    url: https://www.engineeringtoolbox.com/minor-loss-air-ducts-fittings-d_208.html
    accessed: "2026-11-26"
    notes: Tabulated minor-loss coefficients for air-duct bends, entrance, discharge, tapered and abrupt enlargements, and grilles (all bend, entrance and discharge values in constants).
  - type: paper
    title: Friction loss (Wikipedia) — surface roughness table for air ducts
    url: https://en.wikipedia.org/wiki/Friction_loss
    accessed: "2026-11-26"
    notes: Roughness 3.0 mm (flexible duct, wires exposed), 0.9 mm (wires covered), 0.05 mm (PVC/stainless/aluminium duct). HVAC values, not measured on printed parts.
  - type: paper
    title: Shepard et al. (2020), Impact of Print Parameters on Pressure Drop in Turbulent Flow Through 3-D Printed Pipes, ASME FEDSM2020-20252 (abstract record)
    url: https://researchonline.stthomas.edu/esploro/outputs/conferenceProceeding/IMPACT-OF-PRINT-PARAMETERS-ON-PRESSURE/991015164200403691
    accessed: "2026-11-26"
    notes: Only the abstract was accessible. It establishes that layer orientation and layer thickness (0.254-0.330 mm, 5 mm ID ABS pipes, Re up to 62000) change turbulent pressure drop; no roughness numbers are taken from it.
updated: "2026-11-26"
---

## Overview

`references/fluid_cooling/fan-pq-operating-point` collapses a part-cooling duct into one number, $K_{\text{loss}}$, inside $R_{\text{duct}} = \rho K_{\text{loss}} / (2 A_{\text{nozzle}}^2)$. This file shows how to build that number from duct geometry: wall friction in each straight section (Darcy–Weisbach) plus a minor-loss coefficient for every bend, area change, and the final discharge.

## Governing Equations

### 1. Hydraulic Diameter and Reynolds Number
$$
D_H = \frac{4A}{P}, \qquad D_H^{\text{rect}} = \frac{2ab}{a + b}, \qquad \text{Re} = \frac{v\,D_H}{\nu}
$$
A slot much wider than its gap $a$ tends to $D_H = 2a$.

### 2. Darcy–Weisbach Wall Friction
$$
\Delta p_f = f_D\,\frac{L}{D_H}\,\frac{\rho v^2}{2}
$$
- Laminar ($\text{Re} \lesssim 2300$, circular tube): $f_D = 64/\text{Re}$, independent of roughness, so $\Delta p_f \propto v$.
- Transition ($2300 < \text{Re} < 4000$): $f_D$ is poorly defined.
- Turbulent, smooth wall, $\text{Re} < 10^5$ (Blasius): $f_D = 0.3164\,\text{Re}^{-1/4}$.
- Turbulent, rough wall (Colebrook–White, implicit) and its explicit Haaland approximation:
$$
\frac{1}{\sqrt{f_D}} = -2\log_{10}\!\left(\frac{\varepsilon}{3.7\,D_H} + \frac{2.51}{\text{Re}\sqrt{f_D}}\right), \qquad \frac{1}{\sqrt{f_D}} \approx -1.8\log_{10}\!\left[\left(\frac{\varepsilon/D_H}{3.7}\right)^{1.11} + \frac{6.9}{\text{Re}}\right]
$$

### 3. Minor (Fitting) Losses
$$
\Delta p_m = \xi\,\frac{\rho v^2}{2}
$$
Tabulated air-duct values: 90° sharp bend 1.3; 90° rounded bend 0.5 (radius/diameter < 1) or 0.25 (> 1); 45° sharp 0.5; discharge from duct to room 1.0; entrance from room to duct 0.35; tapered reduction approximately 0.

### 4. Area Changes (Borda–Carnot)
Sudden expansion from $A_1$ to $A_2$, referenced to the upstream velocity $v_1$; a taper below about 8° recovers most of it:
$$
\xi_{\text{exp}} = \left(1 - \frac{A_1}{A_2}\right)^2, \qquad \xi_{\text{exp, taper}<8^\circ} \approx 0.15\left(1 - \frac{A_1}{A_2}\right)^2
$$
Sharp-edged sudden contraction from $A_1$ to $A_2$, referenced to the downstream velocity $v_2$, with Weisbach's contraction coefficient $\mu$:
$$
\xi_{\text{con}} = \left(\frac{1}{\mu} - 1\right)^2, \qquad \mu = 0.63 + 0.37\left(\frac{A_2}{A_1}\right)^3
$$

### 5. Assembling the System Curve
With the same volumetric flow $Q$ through every section ($v_i = Q/A_i$), summing sections and re-referencing each to the outlet area gives
$$
\Delta P_{\text{sys}} = \frac{\rho\,Q^2}{2}\sum_i \frac{1}{A_i^2}\left(f_{D,i}\frac{L_i}{D_{H,i}} + \sum_j \xi_{ij}\right)
\;\;\Rightarrow\;\;
K_{\text{loss}} = \sum_i \left(\frac{A_{\text{nozzle}}}{A_i}\right)^2\left(f_{D,i}\frac{L_i}{D_{H,i}} + \sum_j \xi_{ij}\right)
$$
and $R_{\text{duct}} = \rho K_{\text{loss}} / (2 A_{\text{nozzle}}^2)$. The $(A_{\text{nozzle}}/A_i)^2$ weighting means losses in the wide upstream plenum barely count; the outlet throat and discharge dominate.

## Assumptions & Valid Domain

- Incompressible, steady, fully developed flow in each section. Printed ducts are only a few hydraulic diameters long, so entry-length effects add friction that these fully developed factors do not capture.
- $K_{\text{loss}}$ is a true constant only when every $f_D$ is Reynolds-independent (fully rough turbulent flow). In laminar sections $f_D \propto 1/\text{Re}$, so the system curve acquires a term linear in $Q$ and $K_{\text{loss}}$ drifts with fan speed.
- $f_D = 64/\text{Re}$ is the circular-tube value; other cross-sections have different laminar constants, which were not sourced here.
- Minor-loss tables come from HVAC-scale fittings at high Reynolds number. Closely spaced bends and contractions interact, so summing isolated coefficients is approximate.
- No equivalent roughness for FFF-printed duct walls is given: the one study located (Shepard et al.) was accessible only as an abstract. Treat $\varepsilon$ as an input with layer height as its natural length scale, and note that it only matters once a section is turbulent.

## Simulation Notes (`printsim` / `kalico`)

- Compute $\text{Re}$ per section at the solved $Q^*$ and re-evaluate $f_D$; iterate the operating-point solve two or three times because $K_{\text{loss}}$ depends weakly on $Q$.
- The discharge loss $\xi = 1.0$ on the outlet area is the kinetic energy of the cooling jet itself: it is the useful part of the fan's pressure, and it sets the floor $K_{\text{loss}} \ge 1$.
- When a measured $(Q, \Delta P)$ pair for a duct exists, back out $K_{\text{loss}}$ from it and prefer it over a summed estimate.

## Worked Example

Hypothetical 5015 duct at the operating flow of the fan example in `references/fluid_cooling/fan-pq-operating-point`, $Q = 5.06\times10^{-4}\ \text{m}^3/\text{s}$, air at $300\ \text{K}$ ($\rho = 1.177\ \text{kg/m}^3$, $\nu = 1.568\times10^{-5}\ \text{m}^2/\text{s}$). Section 1: $12 \times 18\ \text{mm}$ channel, $30\ \text{mm}$ long, one sharp 90° bend. Smooth taper to section 2: $2 \times 20\ \text{mm}$ outlet slot ($A_{\text{nozzle}} = 40\ \text{mm}^2$), $10\ \text{mm}$ land, discharging to the room.
- Section 1: $D_H = 14.4\ \text{mm}$, $v = 2.34\ \text{m/s}$, $\text{Re} = 2150$ (laminar, close to the transition band), $f_D = 64/2150 = 0.0297$, $f_D L/D_H = 0.062$; with the bend $0.062 + 1.3 = 1.362$; re-referenced $\times (40/216)^2 = 0.0343$ gives $0.047$.
- Section 2: $D_H = 3.64\ \text{mm}$, $v = 12.7\ \text{m/s}$, $\text{Re} = 2935$ (transitional, between 2300 and 4000), so $f_D$ is bracketed by the laminar value $64/2935 = 0.0218$ and the Blasius value $0.3164/2935^{0.25} = 0.0430$: $f_D L/D_H = 0.060\text{–}0.118$; with discharge $1.060\text{–}1.118$.
- $K_{\text{loss}} = 0.047 + 0 + (1.060\text{–}1.118) = 1.11\text{–}1.16$, $R_{\text{duct}} = 1.177 \times K_{\text{loss}} / (2 \times (4\times10^{-5})^2) = (4.07\text{–}4.28)\times10^{8}\ \text{Pa/(m}^3/\text{s)}^2$, i.e. $\Delta P_{\text{sys}} = 104\text{–}110\ \text{Pa}$ at this $Q$. At a throttled flow of $2.1\times10^{-4}\ \text{m}^3/\text{s}$ both sections are laminar (Re 906 and 1235) and the same sum gives $K_{\text{loss}} = 1.19$.
- Had the taper been a sharp-edged step, $\mu = 0.63 + 0.37(40/216)^3 = 0.632$ and $\xi_{\text{con}} = (1/0.632 - 1)^2 = 0.34$ would be added, raising $K_{\text{loss}}$ to $1.45\text{–}1.50$.

At 5015-class flows the feed channel is laminar and the outlet slot is laminar to transitional, so this duct is not in the fully rough regime where a pure $Q^2$ law applies, and the summed $K_{\text{loss}} \approx 1.1\text{–}1.5$ is well below the $2.5$ assumed in the fan example. Developing flow, bend–contraction interaction and the nozzle obstructing the outlet are all absent from the sum and could plausibly account for the gap, but that is an inference: close it by measurement rather than by tuning tabulated coefficients.
