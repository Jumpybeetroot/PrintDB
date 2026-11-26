---
id: references/thermal/hotend-lumped-thermal-model
schema_version: 1
record_type: reference
domain: thermal
title: Hotend Lumped Thermal Model, Melt Power & Thermistor Equations
summary: First-order lumped thermal capacitance ODE with filament extrusion load (used by Kalico MPC and printsim) plus Beta and Steinhart-Hart NTC thermistor equations.
tags:
  - thermal
  - hotend
  - mpc
  - pid
  - thermistor
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "C_{\\text{th}}"
    unit: J/K
    description: Effective hotend block thermal heat capacity (mass * specific heat)
  - symbol: "R_{\\text{th}}"
    unit: K/W
    description: Steady-state thermal resistance to ambient (inverse of ambient transfer coefficient h_amb)
  - symbol: "P_{\\text{heater}}"
    unit: W
    description: Instantaneous electrical heater power (duty_cycle * P_max)
  - symbol: "\\dot{V}_f"
    unit: m^3/s
    description: Volumetric filament extrusion flow rate (mm^3/s * 1e-9)
  - symbol: "\\rho_f, c_{p,f}"
    unit: kg/m^3, J/(kg*K)
    description: Filament density and specific heat capacity
  - symbol: "T, T_{\\text{amb}}, T_{\\text{in}}"
    unit: K
    description: Hotend temperature, ambient/chamber temperature, and entering filament temperature
  - symbol: "R(T)"
    unit: ohm
    description: NTC thermistor resistance at absolute temperature T (Kelvin)
constants:
  celsius_to_kelvin_offset: 273.15
related_ids:
  - references/thermal/heater-control-pid-autotune-mpc
  - references/thermal/thermal-properties-vs-temperature-pvt
  - components/hotends/e3d-revo-voron
  - components/sensors/atc-semitec-104nt-4
  - materials/generic-abs
  - materials/aluminum-6061-t6
  - references/fluid_cooling/fan-pq-operating-point
sources:
  - type: paper
    title: Fundamentals of Heat and Mass Transfer (Incropera & DeWitt) — Lumped Capacitance Method
    url: https://www.wiley.com/
    accessed: "2026-11-26"
    notes: Textbook pointer only (publisher homepage); not opened in the 2026-11-26 audit. The lumped-capacitance and Biot-number content was checked against the open textbook listed next.
  - type: paper
    title: Lienhard & Lienhard (2024), A Heat Transfer Textbook, 6th ed. (v6.00) — section 1.3, lumped-capacity solution
    url: https://ahtt.mit.edu/wp-content/uploads/2024/04/AHTTv600.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Eq. 1.19-1.23 (printed pp. 21-22): d/dt[rho c V (T - T_ref)] = -h A (T - T_inf), solution (T - T_inf)/(T_i - T_inf) = exp(-t/T) with time constant rho c V / (h A) = m c / (h A); Bi = h L / k_b << 1 as the validity condition, accurate within about 3 % for Bi up to roughly 0.1 (printed pp. 22-24). Supports the single-node energy balance form and section 3."
  - type: paper
    title: Thermistor (Wikipedia) — B-parameter equation; Steinhart–Hart equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Thermistor
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. 1/T = 1/T_0 + (1/B) ln(R/R_0) with T_0 = 298.15 K and R_0 the resistance at T_0; the companion page https://en.wikipedia.org/wiki/Steinhart%E2%80%93Hart_equation gives 1/T = A + B ln R + C (ln R)^3 with T in kelvin and the three-point solution for the coefficients. Supports section 4."
  - type: github
    title: Klipper klippy/extras/thermistor.py — Steinhart-Hart and beta coefficient setup
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/thermistor.py
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. setup_coefficients solves c1, c2, c3 from three (temperature, resistance) points; setup_coefficients_beta sets c3 = 0, c2 = 1/beta, c1 = 1/T1 - c2 ln(r1); calc_temp evaluates 1/T = c1 + c2 ln r + c3 (ln r)^3 with a 273.15 K offset. The Kalico main-branch copy (https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/thermistor.py) was fetched the same day and uses the same formulas."
  - type: github
    title: Kalico Model Predictive Control (MPC) Thermal Model Documentation
    url: https://docs.kalico.gg/MPC.html
    accessed: "2026-11-26"
  - type: github
    title: Kalico klippy/extras/control_mpc.py (main) — fan breakpoint interpolation and filament loss terms
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/control_mpc.py
    accessed: "2026-11-26"
    notes: "ambient_transfer = below*(1-frac) + frac*above over the fan_ambient_transfer list; expected_filament_transfer uses block-ambient delta, loss_filament uses block minus filament_temp()."
  - type: paper
    title: Li, Sun, Bellehumeur & Gu (2002), Investigation of Bond Formation in FDM Process, Solid Freeform Fabrication Symposium
    url: https://utw10945.utweb.utexas.edu/Manuscripts/2002/2002-45-Li.pdf
    accessed: "2026-11-26"
    notes: ABS P400 specific heat 1400 to 2400 J/(kg K) and conductivity 0.15 to 0.19 W/(m K) over 50 to 250 C.
updated: "2026-11-26"
---

## Overview

A hotend heater block responds to heater power, ambient convective/radiative cooling (including part-cooling fan spillover), and cold filament entering the meltzone. This lumped-capacitance formulation directly underpins **Kalico's MPC** (Model Predictive Control) heater controller and `printsim` thermal simulations.

## Governing Equations

### 1. Lumped Thermal Energy Balance (Kalico MPC Form)
$$
C_{\text{th}}\frac{dT}{dt} = P_{\text{heater}}(t) - h_{\text{amb}}(u_{\text{fan}})\,(T - T_{\text{amb}}) - \dot{m}_f\,c_{p,f}\,(T - T_{\text{in}})
$$

where mass flow rate is $\dot{m}_f = \rho_f\,\dot{V}_f$ and $h_{\text{amb}} = 1 / R_{\text{th}}$ rises with part-cooling fan duty $u_{\text{fan}} \in [0, 1]$. Kalico does not assume a linear law: `fan_ambient_transfer` is a list of $N$ conductances $h_0 \dots h_{N-1}$ (W/K) at evenly spaced fan speeds from 0 to 1, and `control_mpc.py` interpolates linearly between the two neighbouring breakpoints:
$$
h_{\text{amb}}(u_{\text{fan}}) = (1 - f)\,h_k + f\,h_{k+1}, \qquad k = \lfloor u_{\text{fan}}(N-1) \rfloor, \quad f = u_{\text{fan}}(N-1) - k
$$
`MPC_CALIBRATE` measures three breakpoints by default. A single slope $h_0 + \Delta h_{\text{fan}}\,u_{\text{fan}}$ is the two-breakpoint special case; without a configured cooling fan the constant `ambient_transfer` is used.

In Kalico's implementation the filament term differs between the two steps of the controller: the model-prediction step uses $(T_{\text{block}} - T_{\text{amb}})$ for the filament loss, while the power-output step uses $(T_{\text{block}} - T_{\text{fil}})$, where $T_{\text{fil}}$ is the ambient estimate, a sensor reading, or a fixed value according to `filament_temperature_source`.

### 2. Filament Melt Power Requirement
Ignoring latent heat of fusion (amorphous polymers like ABS/PETG have negligible crystallinity; semi-crystalline polymers like PLA/PA/PP add $\dot{m}_f \Delta H_m$):
$$
P_{\text{melt}} = \rho_f\,\dot{V}_f\,\bigl(c_{p,f}(T_{\text{print}} - T_{\text{in}}) + \Delta H_m\bigr)
$$

### 3. Lumped-Capacitance Validity (Biot Number)
$$
\text{Bi} = \frac{h_{\text{conv}} L_c}{k_{\text{block}}} < 0.1
$$
For aluminum or copper heater blocks ($k \ge 167\ \text{W/(m}\cdot\text{K)}$), $\text{Bi} \ll 0.01$, validating the single-node block model (while the polymer filament inside the meltzone itself has high $\text{Bi}$ and requires a finite meltzone residence time for high volumetric flow).

### 4. NTC Thermistor Equations (Beta & Steinhart–Hart)
**Beta approximation** (2-parameter, around $T_0 = 298.15\ \text{K}$):
$$
\frac{1}{T} = \frac{1}{T_0} + \frac{1}{\beta}\ln\!\left(\frac{R(T)}{R_{25}}\right)
$$

**Steinhart–Hart equation** (Klipper/Kalico solve the three coefficients from three configured temperature/resistance points, which PrintDB's `__rt.csv` curves can supply):
$$
\frac{1}{T} = c_1 + c_2 \ln R + c_3 (\ln R)^3
$$

## Assumptions & Valid Domain

- Single-node lumped model captures heater-block bulk temperature dynamics accurately; sensor thermal lag ($\tau_{\text{sensor}} \approx 0.5\text{–}2\ \text{s}$) can be added as a first-order lag filter in `printsim` for PID/MPC tuning validation.
- $c_{p,f}$ is treated as constant. Polymer specific heat rises with temperature: Li et al. (2002) report 1400–2400 J/(kg·K) for ABS P400 over 50–250 °C, so a room-temperature $c_{p,f}$ underestimates $P_{\text{melt}}$. See `references/thermal/thermal-properties-vs-temperature-pvt`.
- Ceramic PTC heaters (such as the E3D Revo HeaterCore) exhibit higher cold-start power that tapers near operating temperature compared to constant-resistance nichrome cartridges.

## Simulation Notes (`printsim` / `kalico`)

- Pull `density_g_per_cm3` and `specific_heat_j_per_kgk` from `data/materials/<filament>.yaml` via `.to_si()` to compute exact $P_{\text{melt}}$ feedforward in Kalico MPC (`filament_density`, `filament_heat_capacity`).
- Fit Steinhart–Hart $(c_1, c_2, c_3)$ directly from `components/sensors/atc-semitec-104nt-4`'s `rt` curve CSV.

## Worked Example

Printing `materials/generic-abs` ($\rho_f = 1040\ \text{kg/m}^3$, $c_{p,f} = 1400\ \text{J/(kg}\cdot\text{K)}$) at $\dot{V}_f = 20\ \text{mm}^3/\text{s} = 2.0 \times 10^{-8}\ \text{m}^3/\text{s}$ from $T_{\text{in}} = 45^\circ\text{C}$ to $T_{\text{print}} = 245^\circ\text{C}$ ($\Delta T = 200\ \text{K}$):
- $\dot{m}_f = 1040 \times 2.0 \times 10^{-8} = 2.08 \times 10^{-5}\ \text{kg/s}$ ($0.0208\ \text{g/s}$).
- $P_{\text{melt}} = 2.08 \times 10^{-5} \times 1400 \times 200 \approx 5.82\ \text{W}$ of steady heater power consumed purely by heating the plastic, leaving $\sim 34\ \text{W}$ margin on a 40 W `components/hotends/e3d-revo-voron` minus ambient losses. This uses the room-temperature $c_{p,f}$; with the 1900 J/(kg·K) mid-range value from Li et al. the same flow needs $2.08 \times 10^{-5} \times 1900 \times 200 \approx 7.9\ \text{W}$.
