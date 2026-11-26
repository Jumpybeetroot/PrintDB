---
id: references/electromechanical/bldc-fan-electrical-model
schema_version: 1
record_type: reference
domain: electromechanical
title: Brushless DC Fan Electrical Model — Supply PWM vs. PWM Input, Tachometer and Klipper/Kalico Fan Semantics
summary: 2-, 3- and 4-wire brushless fan control (switched supply versus dedicated 25 kHz PWM input), duty-to-speed relation and minimum-speed behaviour, tachometer pulses to RPM as computed by Klipper, and the max_power / off_below / min_power / kick-start duty mapping in Klipper and Kalico.
tags:
  - fan
  - bldc
  - pwm
  - tachometer
  - kick-start
  - part-cooling
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "u"
    unit: dimensionless
    description: Requested fan speed 0..1 (M106 S value / 255)
  - symbol: "D"
    unit: dimensionless
    description: PWM duty actually applied to the fan pin 0..1
  - symbol: "V_s, V_{\\text{avg}}"
    unit: V
    description: Fan supply voltage and cycle-averaged voltage under supply-side PWM
  - symbol: "N, N_{\\max}"
    unit: RPM
    description: Fan speed and speed at 100 % duty
  - symbol: "D_{\\min}"
    unit: dimensionless
    description: Lowest duty at which the fan reliably starts and runs
  - symbol: "PPR"
    unit: pulses/rev
    description: Tachometer pulses per revolution (Klipper tachometer_ppr)
  - symbol: "f_{\\text{tach}}, f_{\\text{edge}}"
    unit: Hz
    description: Tachometer pulse frequency and counted edge frequency (both edges)
  - symbol: "t_{\\text{poll}}"
    unit: s
    description: Tachometer pin polling interval (Klipper tachometer_poll_interval)
constants:
  four_wire_pwm_frequency_nominal_hz: 25000
  four_wire_pwm_frequency_min_hz: 21000
  four_wire_pwm_frequency_max_hz: 28000
  four_wire_tach_pulses_per_rev: 2
  four_wire_speed_vs_duty_tolerance_fraction_of_max: 0.10
  four_wire_min_speed_max_fraction_of_max: 0.30
  four_wire_start_pulse_max_duration_s: 2.0
  klipper_fan_cycle_time_default_s: 0.010
  klipper_fan_kick_start_time_default_s: 0.100
  klipper_fan_kick_start_step_threshold: 0.5
  klipper_fan_off_below_default: 0.0
  klipper_fan_max_power_default: 1.0
  klipper_tachometer_ppr_default: 2
  klipper_tachometer_poll_interval_default_s: 0.0015
related_ids:
  - references/fluid_cooling/fan-pq-operating-point
  - components/fans/sanyo-denki-9ga0424p3j001
  - components/fans/noctua-nf-a4x10-24v-pwm
  - components/fans/sunon-mf40102v1-1000u-a99
  - components/fans/gdstime-gdb5015-24v-dual-ball
  - components/boards/btt-ebb36-v1-2
  - references/fluid_cooling/blower-types-specific-speed-compressibility
  - references/fluid_cooling/fan-acoustics-noise-scaling
  - references/fluid_cooling/impinging-jet-part-cooling
sources:
  - type: paper
    title: Intel — 4-Wire Pulse Width Modulation (PWM) Controlled Fans Specification, Revision 1.3 (September 2005)
    url: https://glkinst.com/cables/cable_pics/4_Wire_PWM_Spec.pdf
    accessed: "2026-11-26"
    notes: Third-party mirror (intel.com link redirects to a 404). Sections 2.1.3 (two tach pulses per revolution, open-collector), 2.1.4 (25 kHz target, 21-28 kHz), 3.2 (minimum RPM 30 % of maximum or less, start pulse up to 2 s), 3.3 (monotonic, RPM % within +/-10 % of duty %, full speed with no control signal), 3.4 (types A/B/C below minimum duty).
  - type: paper
    title: Microchip AN771 — Suppressing Acoustic Noise in PWM Fan Speed Control Systems (DS00771B)
    url: https://ww1.microchip.com/downloads/en/AppNotes/00771b.pdf
    accessed: "2026-11-26"
    notes: Brushless DC fan construction (Hall rotor-position sensor and on-board commutation chip powered from the fan supply); low-frequency supply PWM as the efficient speed-control method; PWM-frequency acoustic noise above about 300 mA and at low duty; inductive kick at switch-off.
  - type: github
    title: Klipper klippy/extras/fan.py — Fan._apply_speed and FanTachometer
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/fan.py
    accessed: "2026-11-26"
    notes: off_below gate, value * max_power scaling, kick start at max_power when starting from zero or stepping up by more than 0.5, rpm = frequency * 30 / ppr.
  - type: github
    title: Klipper docs/Config_Reference.md — [fan] section
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
    notes: cycle_time 0.010 s software PWM, hardware_pwm not recommended for most fans, kick_start_time 0.100 s, off_below, tachometer_ppr 2 (normally half the pole count), tachometer_poll_interval 0.0015 s must be below 30/(ppr*rpm), enable_pin for fans that keep running at 0 % PWM input.
  - type: github
    title: Klipper src/pulse_counter.c and klippy/extras/pulse_counter.py — edge counter
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/src/pulse_counter.c
    accessed: "2026-11-26"
    notes: The MCU polls the pin every poll_ticks and increments the count on every level change (both edges); frequency = delta count / delta time over 1 s samples.
  - type: github
    title: Kalico klippy/extras/fan.py and docs/Config_Reference.md — min_power scaling
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/fan.py
    accessed: "2026-11-26"
    notes: pwm = value * (max_power - min_power) + min_power for value > 0; off_below deprecated in favour of min_power; kick start skipped at value = 1.0.
updated: "2026-11-26"
---

## Overview

Printer fans are brushless DC motors with their commutation electronics built in. A **2-wire** fan exposes only supply and ground, a **3-wire** fan adds an open-collector tachometer output, and a **4-wire** fan adds a logic-level PWM input that commands speed while the supply stays on. Controller boards usually switch the fan's supply (low-side MOSFET) at a low PWM frequency, which works for 2- and 3-wire fans, whereas 4-wire fans expect a 25 kHz signal on their control pin. The duty that Klipper or Kalico finally writes to the pin is a remapped version of the G-code request; `references/fluid_cooling/fan-pq-operating-point` then converts speed into airflow.

## Governing Equations

### 1. Supply-Side PWM (2-/3-Wire Fans)
Switching the supply with duty $D$ applies a cycle-averaged voltage (derivation)
$$
V_{\text{avg}} = D\,V_s
$$
and the fan's internal electronics are only powered during the on-time. Speed is a monotonic but fan-specific function of $D$ with a start-up threshold $D_{\min}$; no universal curve exists, so $N(D)$ for these fans must be measured (tachometer or stroboscope) or taken from the vendor's speed-versus-voltage data.

### 2. Dedicated PWM Input (4-Wire Fans)
The 4-wire specification requires a continuous, monotonic response with speed tracking duty:
$$
\left|\frac{N(D)}{N_{\max}} - D\right| \le 0.10 \quad\text{for } D \ge D_{\min}, \qquad \frac{N_{\min}}{N_{\max}} \le 0.30
$$
with a 25 kHz control frequency (21–28 kHz acceptable), a non-inverted signal (100 % duty = maximum speed) and full speed when the control pin is left open. Below $D_{\min}$ the fan may hold minimum speed (type A), hold it and stop at 0 % (type B), or stop (type C). A first-order model is therefore
$$
N(D) \approx N_{\max}\,\max(D, D_{\min}) \quad (\text{type A}), \qquad N(0) = 0 \ \text{for types B and C}
$$

### 3. Tachometer
$$
N = \frac{60\,f_{\text{tach}}}{PPR}, \qquad f_{\text{tach}} = \frac{N\cdot PPR}{60}
$$
Klipper counts both edges of the tach signal, $f_{\text{edge}} = 2 f_{\text{tach}}$, and reports $N = 30\,f_{\text{edge}}/PPR$. To see every edge the polling interval must satisfy
$$
t_{\text{poll}} < \frac{30}{PPR\cdot N_{\max}}
$$

### 4. Klipper Duty Mapping
$$
D = \begin{cases} 0, & u < \texttt{off\_below} \\ u \cdot \texttt{max\_power}, & \text{otherwise} \end{cases}
$$
If the new duty is non-zero and either the fan was off or the duty rises by more than 0.5, Klipper first outputs `max_power` for `kick_start_time` (default 0.1 s) and then applies $D$.

### 5. Kalico Duty Mapping
$$
D = \begin{cases} 0, & u = 0 \\ \texttt{min\_power} + u\,(\texttt{max\_power} - \texttt{min\_power}), & u > 0 \end{cases}
$$
`off_below` is accepted only as a deprecated alias for `min_power`. The kick start uses the same conditions on $u$ but is skipped when $u = 1$.

### 6. Speed-Dependent Electrical Load (Estimate)
With the fan affinity law $P \propto N^3$ of `references/fluid_cooling/fan-pq-operating-point`, aerodynamic load power at reduced speed scales as $(N/N_{\max})^3$. The fan's nameplate $V_s I$ is the electrical input at full speed; applying the cube law to it is only an upper-level estimate because motor and driver losses do not follow it.

## Assumptions & Valid Domain

- The 4-wire figures come from Intel's specification for 12 V PC fans. 24 V industrial 4-wire fans generally follow the same control convention, but pull-up voltage, control frequency range and minimum-speed type must be confirmed in the fan's datasheet.
- §1 treats the fan as a load that integrates the supply; real fans contain input capacitors and controller ICs whose response to chopped power varies, which is why Klipper's documentation advises software PWM with a cycle time of 10 ms or longer and discourages hardware PWM for most fans.
- Because the Hall sensor and commutation chip are fed from the fan's own supply, a 3-wire fan's tach output is only meaningful while the supply is on; expect corrupted RPM readings under supply-side PWM (inference from the fan construction, not a quoted specification).
- No start-voltage or $D_{\min}$ values are tabulated: they are fan-specific and none of the opened sources gives numbers for printer fans. Klipper's calibration procedure (lower speed until the fan stalls, then set `off_below` / `min_power` slightly above) is the recommended way to obtain them.
- Supply-side switching of an inductive fan produces a voltage spike at turn-off; AN771 reports 70 V or more on an unprotected switch.

## Simulation Notes (`printsim` / `kalico`)

- Pipeline: G-code `M106 S` → $u$ → §4 or §5 → $D$ → $N(D)$ from §1 (measured curve) or §2 → affinity scaling of the P–Q curve. Include the 0.1 s full-power kick whenever the fan starts or steps up by more than 50 %.
- Kalico's `min_power` removes the dead band: with `min_power: 0.3` a 10 % request yields $D = 0.37$, whereas Klipper with `off_below: 0.3` yields $D = 0$ for the same request and $D = u$ above it.
- `max_power < 1` rescales every request (Klipper example: `max_power: 0.9`, request 0.8 → 0.72).
- For 4-wire fans driven from a switched supply header instead of the PWM pin, the fan sees supply PWM and §1 applies; Klipper's `enable_pin` exists for fans that keep spinning at 0 % on their PWM input (type A behaviour).

## Worked Example

`components/fans/sanyo-denki-9ga0424p3j001` (4-wire, 24 V, 0.27 A, 6.48 W, 18 000 RPM):
- Tach at full speed with $PPR = 2$: $f_{\text{tach}} = 18000 \times 2/60 = 600\ \text{Hz}$, $f_{\text{edge}} = 1200\ \text{s}^{-1}$, and Klipper reports $1200 \times 30/2 = 18\,000$ RPM.
- Polling limit: $30/(2 \times 18000) = 0.83\ \text{ms}$. The 1.5 ms default only covers $30/(2 \times 0.0015) = 10\,000$ RPM, so `tachometer_poll_interval` must be reduced below 0.83 ms for this fan.
- At 40 % duty on the PWM input the specification band is $N = 7200 \pm 1800$ RPM.
- Cube-law estimate at 50 % speed: $0.5^3 \times 6.48 = 0.81\ \text{W}$ (about 34 mA at 24 V) of the full-speed electrical power.

`components/fans/noctua-nf-a4x10-24v-pwm` (5000 RPM): $f_{\text{tach}} = 167\ \text{Hz}$ and the polling limit is 3.0 ms, so the default interval is adequate.
