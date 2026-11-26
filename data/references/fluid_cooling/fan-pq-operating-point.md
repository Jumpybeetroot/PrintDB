---
id: references/fluid_cooling/fan-pq-operating-point
schema_version: 1
record_type: reference
domain: fluid_cooling
title: Cooling Fan P-Q Curve, Duct Impedance & Fan Affinity Laws
summary: Operating point intersection between a blower P-Q curve and quadratic nozzle duct resistance, series/parallel stacking, and RPM affinity scaling.
tags:
  - fan
  - blower
  - airflow
  - static-pressure
  - cooling
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "Q"
    unit: m^3/s
    description: Volumetric airflow rate (1 CFM = 4.719474e-4 m^3/s)
  - symbol: "\\Delta P"
    unit: Pa
    description: Static pressure rise across the fan (1 mmH2O = 9.80665 Pa)
  - symbol: "R_{\\text{duct}}"
    unit: Pa/(m^3/s)^2
    description: Turbulent duct hydraulic resistance coefficient
  - symbol: "N"
    unit: RPM
    description: Fan impeller rotational speed
  - symbol: "P_{\\text{shaft}}"
    unit: W
    description: Aerodynamic shaft power
  - symbol: "A_{\\text{nozzle}}"
    unit: m^2
    description: Effective exit cross-sectional area of the part-cooling duct outlets
  - symbol: "\\rho_{\\text{air}}"
    unit: kg/m^3
    description: Air density (approx 1.204 kg/m^3 at 20 C, 1.06 kg/m^3 inside a 60 C chamber)
constants:
  air_density_20c_kg_per_m3: 1.204
  air_density_60c_kg_per_m3: 1.06
  cfm_to_m3_per_s: 0.0004719474
  mmh2o_to_pa: 9.80665
related_ids:
  - components/fans/gdstime-gdb5015-24v-dual-ball
  - references/thermal/hotend-lumped-thermal-model
  - references/fluid_cooling/duct-pressure-loss-system-curve
sources:
  - type: paper
    title: ASHRAE Handbook — Fundamentals & HVAC Systems and Equipment (Fans)
    url: https://www.ashrae.org/
    accessed: "2026-11-26"
    notes: Handbook pointer only (publisher homepage); not opened in the 2026-11-26 audit.
  - type: paper
    title: Fluid Mechanics (Frank M. White) — Turbomachinery & Duct Loss Coefficients
    url: https://www.mheducation.com/
    accessed: "2026-11-26"
    notes: Textbook pointer only (publisher homepage); not opened in the 2026-11-26 audit.
  - type: paper
    title: Turner (1996), All You Need to Know About Fans, Electronics Cooling
    url: https://www.electronics-cooling.com/1996/05/all-you-need-to-know-about-fans/
    accessed: "2026-11-26"
    notes: "Openly readable source added 2026-11-26 covering the fan-curve / system-resistance operating point, the fan laws for speed, diameter and density, and series and parallel fan combinations. Re-read 2026-11-26 for the equation audit: system curve dP = K rho G^N with N from 1 (laminar) to 2 (turbulent); fan laws G = K_q N D^3, P = K_p rho N^2 D^2, power = K_HP rho N^3 D^5 (the density row of Table 1 as rendered on the web page shows exponents 2 and 5 on the density ratio, which contradicts these equations and is read as a transcription error); a fan is a constant-volume machine (volumetric flow independent of density, mass flow proportional to it); multi-fan curves are built by scaling the flow axis (parallel) or pressure axis (series) by the number of fans, the delivered gain being a doubling only at free delivery or shut-off respectively. It does not give the linear P-Q approximation of section 3 or any loss-coefficient value."
updated: "2026-11-26"
---

## Overview

A 3D printer cooling fan never delivers both its rated free-air CFM ($Q_{\max}$ at $\Delta P = 0$) and its maximum static pressure ($\Delta P_{\max}$ at $Q = 0$) simultaneously. Actual delivered airflow is fixed by the intersection of the fan's P–Q performance curve and the part-cooling duct's pressure-drop curve.

## Governing Equations

### 1. Quadratic Duct System Curve
For turbulent flow through compact 3D-printed cooling ducts (bends, area contractions, and nozzle exit loss $K_{\text{loss}}$):
$$
\Delta P_{\text{sys}}(Q) = R_{\text{duct}}\,Q^2, \qquad R_{\text{duct}} = \frac{\rho_{\text{air}}\,K_{\text{loss}}}{2\,A_{\text{nozzle}}^2}
$$
This is the fully turbulent case of the general system curve $\Delta P = K \rho\,Q^N$ (Turner 1996), where $N$ runs from 1 for laminar to 2 for turbulent flow. How $K_{\text{loss}}$ is assembled from friction and minor-loss coefficients is covered in `references/fluid_cooling/duct-pressure-loss-system-curve`.

### 2. Operating Point & Exit Jet Velocity
The steady operating point $(Q^*, \Delta P^*)$ solves:
$$
\Delta P_{\text{fan}}(Q^*) = R_{\text{duct}}\,(Q^*)^2
$$

Average exit jet velocity at the cooling duct outlet is $v_{\text{exit}} = Q^* / A_{\text{nozzle}}$.

### 3. Linear P–Q Approximation (When Only Endpoint Specs Are Known)
When a full `__pq.csv` curve is unavailable and only $(Q_{\max}, \Delta P_{\max})$ are listed:
$$
\Delta P_{\text{fan}}(Q) \approx \Delta P_{\max}\left(1 - \frac{Q}{Q_{\max}}\right)
$$
*(Note: Centrifugal blowers like 5015s often have a flatter or slightly humped mid-curve; prefer digitized `__pq.csv` curves when available.)* The straight line is a modelling shortcut of this reference, not a relation taken from a cited source.

### 4. Fan Affinity Laws (PWM / Speed Scaling & Chamber Density)
For a fixed duct geometry at constant air density:
$$
\frac{Q_2}{Q_1} = \frac{N_2}{N_1}, \qquad \frac{\Delta P_2}{\Delta P_1} = \left(\frac{N_2}{N_1}\right)^2, \qquad \frac{P_2}{P_1} = \left(\frac{N_2}{N_1}\right)^3
$$

When chamber temperature rises (e.g., $20^\circ\text{C} \to 60^\circ\text{C}$), volumetric flow $Q$ stays nearly constant at fixed RPM, while static pressure and mass flow rate scale linearly with air density $\rho_{\text{air}}$ ($\approx -12\%$ cooling mass flow at $60^\circ\text{C}$).

### 5. Dual-Fan Configurations
- **Parallel fans (e.g., dual 5015 blowers feeding one plenum):** Airflow doubles at fixed $\Delta P$, $Q_{\text{par}}(\Delta P) = 2\,Q_{\text{single}}(\Delta P)$ (helps most in low-impedance ducts).
- **Series fans:** Static pressure doubles at fixed $Q$, $\Delta P_{\text{ser}}(Q) = 2\,\Delta P_{\text{single}}(Q)$ (helps most in very restrictive narrow ducts).

These are the ideal combined-curve constructions. At the actual operating point the gain is smaller: Turner (1996) notes that parallel fans double the flow only at free delivery and series fans double the pressure only at shut-off.

## Assumptions & Valid Domain

- Assumes incompressible flow ($\text{Ma} \ll 0.3$) and fully turbulent duct losses ($\Delta P \propto Q^2$). At 5015-class flow rates short printed ducts can be laminar or transitional (see the worked example in `references/fluid_cooling/duct-pressure-loss-system-curve`), in which case the exponent lies between 1 and 2.
- Small axial fans suffer severe stall dips in high-resistance part-cooling ducts; centrifugal blowers (5015, 4020) maintain far higher static pressure per gram.

## Simulation Notes (`printsim` / `kalico`)

- Always convert YAML `max_airflow_cfm` and `max_static_pressure_pa` via `.to_si()` before computing $R_{\text{duct}}$ or exit jet momentum flux $\dot{m} v_{\text{exit}} = \rho_{\text{air}} Q^2 / A_{\text{nozzle}}$.
- Use `curves.pq` interpolation when present; fall back to the linear endpoint estimate only with an explicit uncertainty flag.

## Worked Example

For `components/fans/gdstime-gdb5015-24v-dual-ball` ($Q_{\max} = 5.36\ \text{CFM} = 2.53 \times 10^{-3}\ \text{m}^3/\text{s}$, $\Delta P_{\max} = 301.4\ \text{Pa}$, linear P–Q approximation) feeding a duct with $A_{\text{nozzle}} = 40\ \text{mm}^2 = 4 \times 10^{-5}\ \text{m}^2$ and $K_{\text{loss}} = 2.5$ at $20^\circ\text{C}$:
- $R_{\text{duct}} = \frac{1.204 \times 2.5}{2 \times (4 \times 10^{-5})^2} = 9.41 \times 10^8\ \text{Pa}/(\text{m}^3/\text{s})^2$.
- Solving $301.4(1 - Q / 0.00253) = 9.41 \times 10^8\,Q^2$ gives $Q^* \approx 5.06 \times 10^{-4}\ \text{m}^3/\text{s}$ ($1.07\ \text{CFM}$) at $\Delta P^* \approx 241\ \text{Pa}$, yielding $v_{\text{exit}} \approx 12.7\ \text{m/s}$. The fan delivers only 20 % of its free-air flow while using 80 % of its shut-off pressure — illustrating why static pressure matters far more than free-air CFM on restrictive part-cooling ducts.
- $K_{\text{loss}} = 2.5$ is an assumed, illustrative value, not a measured or sourced one. The summed friction and minor-loss estimate for a comparable duct in `references/fluid_cooling/duct-pressure-loss-system-curve` gives $K_{\text{loss}} \approx 1.1\text{–}1.5$; with $K_{\text{loss}} = 1.19$ the same solve gives $Q^* \approx 6.98 \times 10^{-4}\ \text{m}^3/\text{s}$ ($1.48\ \text{CFM}$), $\Delta P^* \approx 218\ \text{Pa}$ and $v_{\text{exit}} \approx 17.5\ \text{m/s}$. Prefer a measured $(Q, \Delta P)$ pair when one exists.
- The fan record's shut-off pressure was corrected from 47.1 Pa to 301.4 Pa on 2026-11-26 and is `community_reported` (a reseller listing, not a manufacturer curve). With the old value this example gave $Q^* \approx 2.14 \times 10^{-4}\ \text{m}^3/\text{s}$, $43.1\ \text{Pa}$ and $5.35\ \text{m/s}$; results scale strongly with this one input.
