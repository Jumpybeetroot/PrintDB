---
id: references/electromechanical/heater-power-electronics
schema_version: 1
record_type: reference
domain: electromechanical
title: Heater Power Electronics — Resistive Load, PWM Duty, Switch Losses, Mains Beds and Wiring Voltage Drop
summary: Resistive heater power versus supply voltage and element temperature coefficient, PWM duty to average power and RMS current as driven by Klipper/Kalico, MOSFET and solid-state-relay dissipation, AC bed heater sizing, and copper wiring voltage drop including toolhead-board supply droop.
tags:
  - heater
  - heated-bed
  - hotend
  - pwm
  - mosfet
  - ssr
  - mains
  - wiring
  - voltage-drop
  - toolhead-board
  - printsim
  - kalico
verification: calculated
used_by:
  - printsim
  - kalico
variables:
  - symbol: "V_s"
    unit: V
    description: Supply voltage at the heater terminals (DC, or RMS for mains)
  - symbol: "R_h(T)"
    unit: ohm
    description: Heater element resistance at element temperature T
  - symbol: "C_t(T)"
    unit: dimensionless
    description: Temperature factor of resistivity of the element alloy relative to 20 C
  - symbol: "D"
    unit: dimensionless
    description: PWM duty cycle 0..1 (Klipper heater output, capped by max_power)
  - symbol: "P_{\\text{avg}}, P_{\\max}"
    unit: W
    description: Cycle-averaged and full-on heater power
  - symbol: "I_{\\text{RMS}}"
    unit: A
    description: RMS current in heater and wiring over a PWM cycle
  - symbol: "R_{DS(on)}"
    unit: ohm
    description: MOSFET on-resistance of the low-side heater switch
  - symbol: "V_{\\text{on}}"
    unit: V
    description: Output-ON voltage drop of a triac/thyristor solid-state relay
  - symbol: "r', L"
    unit: ohm/m, m
    description: Conductor resistance per metre and one-way cable length
  - symbol: "p''"
    unit: W/cm^2
    description: Bed heater areal power density
constants:
  kanthal_a1_resistivity_20c_ohm_mm2_per_m: 1.45
  kanthal_a1_temp_factor_400c: 1.00
  kanthal_a1_temp_factor_800c: 1.03
  kanthal_a1_temp_factor_1400c: 1.05
  klipper_heater_pwm_cycle_time_default_s: 0.100
  klipper_heater_max_heat_time_s: 3.0
  klipper_heater_max_power_default: 1.0
  ssr_output_on_voltage_drop_example_v: 1.6
  fet_ron_ratio_150c_vs_25c: 2.0
  awg18_resistance_ohm_per_km: 20.9
  awg20_resistance_ohm_per_km: 33.2
  awg22_resistance_ohm_per_km: 52.7
  awg24_resistance_ohm_per_km: 84.2
  awg18_chassis_wiring_max_current_a: 16
  awg20_chassis_wiring_max_current_a: 11
  awg22_chassis_wiring_max_current_a: 7
  awg24_chassis_wiring_max_current_a: 3.5
  bed_heater_power_density_community_w_per_cm2: 0.4
related_ids:
  - references/thermal/hotend-lumped-thermal-model
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - components/hotends/e3d-revo-voron
  - components/boards/btt-ebb36-v1-2
  - components/boards/btt-octopus-pro-v1-1-h723
  - materials/aluminum-6061-t6
  - references/thermal/heater-control-pid-autotune-mpc
  - references/thermal/heated-bed-thermal-model
sources:
  - type: github
    title: Klipper klippy/extras/heaters.py — Heater PWM output (pwm_cycle_time, max_power, MAX_HEAT_TIME)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/heaters.py
    accessed: "2026-11-26"
    notes: pwm_cycle_time default 0.100 s (max = sensor report interval), max_power default 1.0, MAX_HEAT_TIME = 3.0 s passed to setup_max_duration, PWM updates below 5 % of max_power change are skipped.
  - type: github
    title: Klipper docs/Config_Reference.md — [extruder] / [heater_bed] max_power and pwm_cycle_time
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
    notes: max_power limits the fraction of time the pin may be enabled over extended periods; software PWM cycle of 0.100 s.
  - type: github
    title: Kalico docs/MPC.md — heater_power parameter
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/docs/MPC.md
    accessed: "2026-11-26"
    notes: heater_power is the nameplate heater power in watts; for PTC (non-linear) heaters the power at the expected printing temperature is recommended. Kalico heaters.py keeps the same 0.100 s pwm_cycle_time default and MAX_HEAT_TIME = 3.0.
  - type: datasheet
    title: Kanthal A-1 resistance heating wire material datasheet
    url: https://www.kanthal.com/en/products/material-datasheets/wire/resistance-heating-wire-and-resistance-wire/kanthal-a-1/
    accessed: "2026-11-26"
    notes: Resistivity 1.45 ohm*mm^2/m at 20 C; temperature factor Ct = 1.00 up to 400 C, 1.01 at 500 C, 1.03 at 800 C, 1.05 at 1400 C.
  - type: paper
    title: TI Application Report SLVA504A — Calculating Power Dissipation for a H-Bridge or Half Bridge Driver
    url: https://www.ti.com/lit/pdf/slva504
    accessed: "2026-11-26"
    notes: FET conduction loss P = RON * IL^2 (eq. 1); switching loss proportional to PWM frequency (eq. 2); RON roughly doubles from 25 C to 150 C.
  - type: paper
    title: Omron Technical Guide for Solid State Relays (CSM_SSR_TG_E_4_1) — Heat Radiation Designing
    url: https://assets.omron.com/m/555f081775fbc9ef/original/echnical-Guide-for-Solid-State-Relays.pdf
    accessed: "2026-11-26"
    notes: Heating value P = output-ON voltage drop * carry current, example 1.6 V * 8 A = 12.8 W; MOSFET-output SSRs use I^2 * on-resistance; zero-cross function turns the SSR on at or near 0 V of the AC load voltage.
  - type: paper
    title: HyperPhysics (Georgia State University) — Common Wire Gauges table
    url: https://hyperphysics.gsu.edu/hbase/Tables/wirega.html
    accessed: "2026-11-26"
    notes: Copper at 20 C, ohm per 1000 m and maximum current for chassis wiring by AWG; the page notes the limit for power transmission is lower.
  - type: product_page
    title: Duet3D forum thread — Bed heater recommendation (community discussion)
    url: https://forum.duet3d.com/topic/16125/bed-heater-recommendation
    accessed: "2026-11-26"
    notes: Forum members cite 0.4 W/cm^2 as the commonly recommended bed power density (0.3-0.5 W/cm^2 discussed) and recommend a physical thermal cutout. Community-reported, not a manufacturer specification.
updated: "2026-11-26"
---

## Overview

Hotend cartridges and bed heaters are plain resistors switched on and off by the controller. Their delivered power therefore depends on the square of the voltage that actually reaches the element, on the PWM duty the firmware commands, and on losses in the switch and wiring. These quantities set the $P_{\text{heater}}$ input of `references/thermal/hotend-lumped-thermal-model` and decide whether a MOSFET, a wire gauge or a toolhead-board connector runs within its rating. Content here is first-principles circuit analysis combined with cited component data, hence `verification: calculated`.

## Governing Equations

### 1. Resistive Heater Power and Voltage Sensitivity
$$
P_{\max} = \frac{V_s^2}{R_h(T)}, \qquad R_h(T) = R_{20}\,C_t(T), \qquad \frac{\Delta P}{P} \approx 2\,\frac{\Delta V_s}{V_s}
$$
For FeCrAl resistance alloy $C_t$ stays within 1.00–1.05 from room temperature to 1400 °C, so a wire-wound element is a constant resistance to within a few percent and supply voltage dominates the power error. PTC ceramic heaters (noted in the hotend thermal reference) do not follow this and need a measured $R(T)$.

### 2. PWM Duty to Average Power and RMS Current
For on/off switching of a resistive load with duty $D$ (derivation):
$$
P_{\text{avg}} = D\,\frac{V_s^2}{R_h}, \qquad I_{\text{RMS}} = \sqrt{D}\,\frac{V_s}{R_h}, \qquad I_{\text{avg}} = D\,\frac{V_s}{R_h}
$$
Wiring and switch heating follow $I_{\text{RMS}}^2 \propto D$. Klipper drives heaters with software PWM at `pwm_cycle_time` (default 0.100 s) and limits $D$ to `max_power`.

### 3. MOSFET Switch Loss
$$
P_{\text{FET}} = D\,I_{\text{on}}^2\,R_{DS(on)}(T_J), \qquad I_{\text{on}} = \frac{V_s}{R_h}
$$
Switching loss scales with PWM frequency and is negligible at 10 Hz. $R_{DS(on)}$ roughly doubles between 25 °C and 150 °C junction temperature.

### 4. Solid-State Relay Loss (AC Mains Bed)
$$
P_{\text{SSR}} = V_{\text{on}}\,I_{\text{load}} \quad (\text{triac/thyristor output}), \qquad P_{\text{SSR}} = I_{\text{load}}^2\,R_{\text{on}} \quad (\text{MOSFET output})
$$
A zero-cross SSR switches only at mains zero crossings, so one Klipper PWM period contains $N_{hc} = 2 f_{\text{mains}}\,t_{\text{cycle}}$ half-cycles and the delivered power is quantised in steps of $P_{\max}/N_{hc}$ (derivation).

### 5. Bed Heater Sizing
$$
P_{\text{bed}} = p''\,A_{\text{bed}}, \qquad I_{\text{mains}} = \frac{P_{\text{bed}}}{V_{\text{RMS}}}, \qquad R_h = \frac{V_{\text{RMS}}^2}{P_{\text{bed}}}, \qquad t_{\text{heat}} \gtrsim \frac{m\,c_p\,\Delta T}{P_{\text{bed}}}
$$
The lower bound on heat-up time ignores losses. The only areal-density figure found is a community rule of about $0.4\ \text{W/cm}^2$.

### 6. Wiring Voltage Drop and Toolhead-Board Droop
$$
\Delta V = I\,(2L\,r'), \qquad P_{\text{wire}} = I_{\text{RMS}}^2\,(2L\,r'), \qquad \frac{P_h}{P_{h,\text{nom}}} = \left(\frac{V_s - \Delta V}{V_s}\right)^2
$$
On a CAN or USB toolhead board all loads share one supply pair, so $I$ is the sum of heater, fan, extruder-driver and logic currents and the board voltage steps down by $\Delta V$ each time the heater switches on.

## Assumptions & Valid Domain

- Purely resistive loads; cable and element inductance are irrelevant at 10 Hz PWM.
- $r'$ values are for copper at 20 °C; copper resistance rises about 0.39 %/K (see `references/electromechanical/stepper-driver-power-dissipation`), so wiring inside a hot chamber or drag chain drops more.
- The chassis-wiring current limits in `constants` are single-conductor, free-air handbook figures quoted by the source, which itself warns that power-transmission limits are lower. They are not ratings for bundled wires, drag chains or connectors; use the cable and connector manufacturer's data for a design decision.
- The 0.4 W/cm² figure is forum consensus, not a standard. Higher densities shorten heat-up and raise thermal gradients in the plate (see `references/materials_mechanics/heated-bed-plate-thermal-warp`).
- Mains-voltage wiring requires fusing, protective earth and an independent thermal cutout; none of the equations here address electrical safety.

## Simulation Notes (`printsim` / `kalico`)

- Feed $P_{\text{heater}} = D\,(V_s - \Delta V)^2/R_h$ into the thermal model rather than $D \times$ nameplate power; PID and MPC calibrations absorb a constant error but not a load-dependent one.
- Kalico MPC's `heater_power` is documented as the nameplate heater power in watts (for PTC heaters, the output at printing temperature); scale it with §1 and §6 when the supply is off-nominal or the heater hangs off a long, thin toolhead cable.
- Klipper's MCU enforces a maximum on-duration (`MAX_HEAT_TIME` = 3 s) between host updates, and the host skips PWM updates smaller than 5 % of `max_power` unless the periodic refresh is due — duty therefore changes in steps.
- With a 50 Hz zero-cross SSR and the default 0.100 s cycle there are only 10 half-cycles per period (12 at 60 Hz), a 10 % power granularity that the bed's thermal mass filters.

## Worked Example

**Hotend on a toolhead board.** `components/hotends/e3d-revo-voron` (40 W at 24 V) on `components/boards/btt-ebb36-v1-2`, fed through 2 m of cable, with 0.5 A of other loads:
- $R_h = 24^2/40 = 14.4\ \Omega$, $I_{\text{on}} = 1.667\ \text{A}$; a ±5 % supply gives 36.1–44.1 W.
- 20 AWG ($33.2\ \Omega/\text{km}$): loop resistance $2 \times 2 \times 0.0332 = 0.133\ \Omega$, $\Delta V = 2.167 \times 0.133 = 0.29\ \text{V}$, heater power $40 \times (23.71/24)^2 = 39.0\ \text{W}$ (−2.4 %), wire loss 0.62 W.
- 24 AWG ($84.2\ \Omega/\text{km}$): loop $0.337\ \Omega$, $\Delta V = 0.73\ \text{V}$, heater power 37.6 W (−6.0 %), wire loss 1.58 W.
- At $D = 0.3$ the heater averages 12 W and its RMS current is $\sqrt{0.3} \times 1.667 = 0.91\ \text{A}$.

**Mains bed.** A 300 × 300 mm bed at $0.4\ \text{W/cm}^2$ needs $0.4 \times 900 = 360\ \text{W}$:
- 230 V: $I = 1.57\ \text{A}$, $R_h = 147\ \Omega$, SSR loss $1.6 \times 1.57 = 2.5\ \text{W}$. 120 V: $I = 3.0\ \text{A}$, $R_h = 40\ \Omega$, SSR loss 4.8 W.
- An 8 mm `materials/aluminum-6061-t6` plate of that size has $m = 0.3 \times 0.3 \times 0.008 \times 2700 = 1.94\ \text{kg}$; heating it by 85 K takes $1.94 \times 896 \times 85 = 148\ \text{kJ}$, i.e. at least 411 s at 360 W before losses.
- A ±10 % mains tolerance changes bed power by −19 % / +21 %.
