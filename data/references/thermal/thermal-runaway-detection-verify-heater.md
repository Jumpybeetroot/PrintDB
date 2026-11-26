---
id: references/thermal/thermal-runaway-detection-verify-heater
schema_version: 1
record_type: reference
domain: thermal
title: Thermal Runaway Detection as Implemented — Klipper/Kalico verify_heater, ADC min/max Bounds, Fault Coverage and Threshold Selection from the Lumped Heater Model
summary: The accumulated-error and heating-gain state machine of Klipper/Kalico verify_heater read from source, the micro-controller ADC range check behind min_temp and max_temp, which hardware faults each check can and cannot catch, the time to a fault for typical failures, and how max_error, check_gain_time and heating_gain relate to a heater's maximum heating rate P/C and loss conductance.
tags:
  - thermal-runaway
  - verify-heater
  - heater
  - safety
  - thermistor
  - min-temp
  - max-temp
  - hotend
  - heated-bed
  - kalico
  - klipper
verification: datasheet
used_by:
  - kalico
  - printsim
variables:
  - symbol: "T, T^*"
    unit: degC
    description: Smoothed heater temperature seen by the check and the heater target
  - symbol: "H"
    unit: K
    description: hysteresis - half-width of the band around the target treated as in range
  - symbol: "E, E_{\\max}"
    unit: K*s
    description: Accumulated temperature error and its limit max_error
  - symbol: "G, t_g"
    unit: K, s
    description: heating_gain and check_gain_time - required temperature rise and the time allowed for it
  - symbol: "P, u"
    unit: W, ratio
    description: Heater power at full duty and applied duty
  - symbol: "C"
    unit: J/K
    description: Lumped heat capacity of the heated body
  - symbol: "h"
    unit: W/K
    description: Loss conductance from the heated body to ambient
  - symbol: "T_{\\text{amb}}"
    unit: degC
    description: Ambient temperature around the heater
  - symbol: "N_{\\text{rc}}, t_{\\text{rep}}"
    unit: count, s
    description: Consecutive out-of-range ADC reports needed for shutdown and the ADC report interval
constants:
  kalico_verify_heater_max_error_default_k_s: 120
  kalico_verify_heater_hysteresis_default_k: 5
  kalico_verify_heater_heating_gain_default_k: 2
  kalico_verify_heater_check_gain_time_extruder_default_s: 20
  kalico_verify_heater_check_gain_time_bed_default_s: 60
  kalico_verify_heater_check_interval_s: 1.0
  kalico_adc_report_time_s: 0.300
  kalico_adc_range_check_count: 4
  kalico_heater_stale_reading_time_s: 7.0
  kalico_heater_max_heat_time_s: 3.0
  kalico_heater_max_mainthread_time_s: 5.0
  kalico_min_temp_lower_bound_c: -273.15
  kalico_mpc_doc_sample_block_heat_capacity_j_per_k: 22.311
  kalico_mpc_doc_sample_ambient_transfer_w_per_k: 0.155082
  kalico_mpc_doc_sample_full_fan_transfer_w_per_k: 0.216441
related_ids:
  - references/thermal/heater-control-pid-autotune-mpc
  - references/thermal/hotend-lumped-thermal-model
  - references/thermal/heated-bed-thermal-model
  - references/electromechanical/heater-power-electronics
  - references/electromechanical/temperature-sensor-signal-chain
  - components/hotends/e3d-revo-voron
  - components/hotends/phaetus-rapido-2-hf
  - components/heaters/keenovo-voron-340x340-750w-220v
  - components/sensors/atc-semitec-104nt-4
  - materials/alcoa-mic6-cast-aluminum
sources:
  - type: github
    title: Kalico klippy/extras/verify_heater.py (HeaterCheck)
    url: https://github.com/KalicoCrew/kalico/blob/main/klippy/extras/verify_heater.py
    accessed: "2026-11-26"
    notes: Defaults hysteresis 5, max_error 120, heating_gain 2, check_gain_time 20 (60 for heater_bed); check_event runs every 1.0 s and implements the state machine of section 1; fault message "Heater ... not heating at expected rate" raised through invoke_shutdown; checks disabled when writing to a debug output file.
  - type: github
    title: Kalico docs/Config_Reference.md — [verify_heater], [extruder] min_temp/max_temp, [danger_options] temp_ignore_limits
    url: https://github.com/KalicoCrew/kalico/blob/main/docs/Config_Reference.md
    accessed: "2026-11-26"
    notes: Parameter descriptions and defaults; verification is enabled automatically for every configured heater; min_temp/max_temp are enforced in the micro-controller, which shuts down when the measured temperature leaves the range; temp_ignore_limits disables that shutdown.
  - type: github
    title: Kalico klippy/extras/adc_temperature.py and src/adccmds.c (ADC range check)
    url: https://github.com/KalicoCrew/kalico/blob/main/klippy/extras/adc_temperature.py
    accessed: "2026-11-26"
    notes: SAMPLE_TIME 0.001, SAMPLE_COUNT 8, REPORT_TIME 0.300, RANGE_CHECK_COUNT 4; setup_minmax converts min_temp and max_temp to ADC limits; analog_in_event counts consecutive out-of-range sums and calls try_shutdown("ADC out of range") when the count reaches range_check_count.
  - type: github
    title: Kalico klippy/extras/heaters.py (Heater)
    url: https://github.com/KalicoCrew/kalico/blob/main/klippy/extras/heaters.py
    accessed: "2026-11-26"
    notes: get_temp returns the smoothed temperature, or 0.0 when the last reading is older than QUELL_STALE_TIME = 7.0 s; MAX_HEAT_TIME = 3.0 s maximum PWM duration without a host update; MAX_MAINTHREAD_TIME = 5.0 s after which set_pwm forces zero; set_pwm forces zero when the target is 0; min_temp lower bound -273.15.
  - type: github
    title: Kalico docs/MPC.md — sample SAVE_CONFIG block after MPC_CALIBRATE
    url: https://github.com/KalicoCrew/kalico/blob/main/docs/MPC.md
    accessed: "2026-11-26"
    notes: Sample calibrated values block_heat_capacity = 22.3110 J/K, ambient_transfer = 0.155082 W/K, fan_ambient_transfer = 0.155082, 0.20156, 0.216441 W/K. The hotend they belong to is not identified; used in the worked example as illustrative magnitudes only.
updated: "2026-11-26"
---

## Overview

Klipper/Kalico protect heaters with two independent mechanisms. The host-side `verify_heater` module checks once a second that each heater is either near its target or making progress towards it. The micro-controller separately shuts down if the sensor's ADC reading leaves the range that corresponds to `min_temp`…`max_temp`. Neither is a controller (those are in `references/thermal/heater-control-pid-autotune-mpc`); both only decide when to stop. The thresholds are heating-rate statements, so they can be checked against the lumped model of `references/thermal/hotend-lumped-thermal-model` and `references/thermal/heated-bed-thermal-model`.

## Governing Equations

### 1. verify_heater State Machine (as implemented)
Every second, with $T$ the smoothed temperature and $T^*$ the target:

1. **In range** if $T \ge T^* - H$ or $T^* \le 0$: leave the approach state; if also $T \le T^* + H$ set $E \leftarrow 0$. Nothing else is checked.
2. **Below range** otherwise: accumulate the shortfall
$$
E \leftarrow E + (T^* - H) - T
$$
3. **Holding** (not approaching): if the target differs from the one seen at the previous check, start an approach with $T_{\text{goal}} = T + G$ and deadline $t + t_g$; otherwise raise the fault when
$$
E \ge E_{\max}
$$
4. **Approaching**: if $T \ge T_{\text{goal}}$, set $E \leftarrow 0$, $T_{\text{goal}} = T + G$ and a new deadline $t + t_g$; else if the deadline has passed, leave the approach state with $E$ retained; else, while the temperature has not yet started to rise, $T_{\text{goal}} \leftarrow \min(T_{\text{goal}},\,T + G)$.

There is no check above the band: a temperature more than $H$ over target neither accumulates error nor clears it.

### 2. Minimum Heating Rate Implied by the Gain Check
During an approach the heater must keep gaining $G$ within every window $t_g$:
$$
\left.\frac{dT}{dt}\right|_{\min} = \frac{G}{t_g} = \frac{2\ \text{K}}{20\ \text{s}} = 0.1\ \text{K/s (extruder)}, \qquad \frac{2\ \text{K}}{60\ \text{s}} = 0.033\ \text{K/s (heater\_bed)}
$$

### 3. Time to Fault
While holding, a constant shortfall $\delta = T^* - H - T$ faults after (derivation)
$$
t_{\text{fault}} = \left\lceil \frac{E_{\max}}{\delta} \right\rceil\ \text{s}
$$
During an approach $E$ keeps accumulating between gains, so a stalled heater has $E \approx t_g\,\delta$ when its deadline expires and faults on the next check, $t_{\text{fault}} \approx t_g + 1\ \text{s}$, unless it stalled within $E_{\max}/t_g = 6\ \text{K}$ of the band (defaults), in which case the remaining budget is spent at rate $\delta$.

### 4. ADC Range Check (min_temp / max_temp)
`min_temp` and `max_temp` are converted to ADC limits. The micro-controller sums 8 samples per report, compares each sum with the limits, and shuts down after $N_{\text{rc}}$ consecutive violations:
$$
t_{\text{shutdown}} \le N_{\text{rc}}\,t_{\text{rep}} = 4 \times 0.3\ \text{s} = 1.2\ \text{s}
$$
This runs in the MCU and does not depend on the host.

### 5. Thresholds from the Lumped Heater Model
For a heated body $C\,dT/dt = uP - h\,(T - T_{\text{amb}})$:
$$
\left.\frac{dT}{dt}\right|_{\max} = \frac{P}{C}\ \ (\text{cold start}), \qquad \frac{dT}{dt}\bigg|_{T} = \frac{P - h\,(T - T_{\text{amb}})}{C}
$$
The gain check passes all the way to the band only if the slowest point of the approach still beats §2 (derivation):
$$
\frac{P - h\,(T^* - H - T_{\text{amb}})}{C} > \frac{G}{t_g} \quad\Longleftrightarrow\quad t_g > \frac{G\,C}{P - h\,(T^* - H - T_{\text{amb}})}
$$
A heater stuck fully on settles at
$$
T_\infty = T_{\text{amb}} + \frac{P}{h}
$$
and an unpowered one cools as $T_{\text{amb}} + (T_0 - T_{\text{amb}})\,e^{-t\,h/C}$, which fixes how quickly $E$ grows after a heater or wiring failure.

### 6. Fault Coverage
- **Sensor open or shorted.** The reading saturates and the ADC check fires within 1.2 s. For an NTC on a pull-up an open circuit reads as extremely cold (below `min_temp`) and a short as extremely hot (above `max_temp`); for a PT1000 on the same divider the directions are reversed (both follow from the divider relation in `references/electromechanical/temperature-sensor-signal-chain`).
- **Sensor detached from the heater (still connected).** The reading stays plausible and falls, the controller raises power, and `verify_heater` faults through §3. This is the classic runaway case, and the only protection against it is `verify_heater`.
- **Heater, wiring or driver open.** Temperature falls or fails to rise; §3 applies.
- **Heater undersized or over-cooled.** Indistinguishable from the previous case; faults at the temperature where the rate drops below §2.
- **Switch stuck on (shorted MOSFET or SSR).** With a non-zero target the temperature overshoots; `verify_heater` has no upper check, so only `max_temp` trips. With a target of 0 the check is skipped entirely and again only `max_temp` trips. Either way the firmware shutdown cannot open a shorted switch; limiting $T_\infty$ needs an independent cut-off (thermal fuse or supply relay).
- **Stale readings.** If no temperature update arrives for 7 s the heater reports 0 °C, so while holding $E$ exceeds the default limit at the next check for any target of 125 °C or more.

## Assumptions & Valid Domain

- Described from the Kalico source at the access date; the constants were confirmed identical on the upstream `main` branch. Mainline Klipper was not re-read for this reference.
- `verify_heater` sees the heater's smoothed temperature (`smooth_time`, 1 s default), so its response lags the raw sensor slightly; times in §3 are counted in whole 1 s checks.
- §5 is a single-node model with constant $h$. Real loss conductance rises with temperature and fan speed, and the sensor lags the block, so margins computed here should be generous.
- The checks need a working sensor that is thermally attached to something. A sensor that reads a constant plausible value is caught only when the heater is asked to change temperature or the reading leaves the band.
- A firmware shutdown removes the PWM command; it is not a hardware interlock. The host-independent protections are the 3 s maximum heater on-time without a fresh command and the MCU ADC check.
- `[danger_options] temp_ignore_limits` disables §4 completely.

## Simulation Notes (`printsim` / `kalico`)

- To predict nuisance trips, integrate the heater model at full duty and apply §1 at 1 s steps; the usual failure is a high-loss or low-power bed whose rate near target falls below 0.033 K/s. Raise `check_gain_time` using §5 before touching `max_error`.
- Part-cooling airflow raises $h$ for a hotend. Evaluate §5 at the highest fan conductance (Kalico MPC's `fan_ambient_transfer` list gives it directly) to see whether a fan-on heat-up can stall.
- Set `max_temp` just above the highest working temperature: for a stuck-on switch it is the only software trip, and the excursion beyond it is governed by $T_\infty$ and $C/h$, not by firmware.
- `max_power` below 1 scales $P$ in §5 and lengthens every heat-up proportionally.

## Worked Example

**Hotend.** `components/hotends/e3d-revo-voron` (40 W) and `components/hotends/phaetus-rapido-2-hf` (85 W), using the Kalico MPC documentation's sample calibration $C = 22.31\ \text{J/K}$, $h = 0.155\ \text{W/K}$ (still air) and $0.216\ \text{W/K}$ (full fan) as illustrative values — they are not measurements of either record. $T_{\text{amb}} = 25\,^\circ\text{C}$, target 250 °C, defaults.

- Cold-start rate $P/C$: 1.79 K/s (40 W) and 3.81 K/s (85 W), 18× and 38× the 0.1 K/s requirement.
- At the edge of the band (245 °C) in still air: $(40 - 0.155 \times 220)/22.31 = 0.26\ \text{K/s}$, still passing. With the full-fan conductance the 40 W heater's ceiling is $25 + 40/0.216 = 210\,^\circ\text{C}$, so a fan-on heat-up to 250 °C would stall and fault; the 85 W heater keeps 1.68 K/s at 245 °C.
- Stuck-on switch: $T_\infty = 25 + 40/0.155 = 283\,^\circ\text{C}$ for 40 W but $25 + 85/0.155 = 573\,^\circ\text{C}$ for 85 W.
- Heater open-circuit while holding 250 °C: $\tau = C/h = 144\ \text{s}$; stepping §1 on the cooling curve gives the fault 16 s after the failure, at a reading of 226 °C.
- Sensor pulled out during heat-up and reading a constant 25 °C: approach deadline at 20 s, fault at 21 s with $E = 4840\ \text{K}\cdot\text{s}$. In that time the block reaches 60 °C (40 W) or 99 °C (85 W).
- Reading drops to 200 °C while holding ($\delta = 45\ \text{K}$): fault on the third check. A steady 240 °C ($\delta = 5\ \text{K}$) takes $120/5 = 24$ checks, 242 °C takes 40.

**Bed.** The 350 × 350 × 8 mm `materials/alcoa-mic6-cast-aluminum` plate of the heated-bed reference's example ($C = 2470\ \text{J/K}$, loss conductance 3.39 W/K evaluated at 110 °C), target 110 °C, `check_gain_time` 60 s.

- Net power needed to satisfy the gain check: $(2/60) \times 2470 = 82\ \text{W}$. At the band edge (105 °C) losses are $3.39 \times 80 = 271\ \text{W}$, so the heater must exceed 354 W.
- `components/heaters/keenovo-voron-340x340-750w-220v` (750 W) still gains $(750 - 271)/2470 = 0.194\ \text{K/s}$ at 105 °C, 5.8× the requirement; a 500 W heater gains 0.093 K/s and also passes.
- A 300 W heater could hold the target ($T_\infty = 25 + 300/3.39 = 113.5\,^\circ\text{C}$) but its rate falls below 0.033 K/s at $25 + (300 - 82)/3.39 = 89\,^\circ\text{C}$; stepping §1 on this model faults after 1029 s at 91.9 °C. Passing needs $t_g > 2 \times 2470/(300 - 271) = 172\ \text{s}$.
