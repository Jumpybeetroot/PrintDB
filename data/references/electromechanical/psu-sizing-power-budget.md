---
id: references/electromechanical/psu-sizing-power-budget
schema_version: 1
record_type: reference
domain: electromechanical
title: Printer DC Power Budget & PSU Sizing — Load Summation, Stepper Supply Current, Derating, Efficiency Heat, 24 V vs 48 V and the Mains-Bed Split
summary: Summing heater, motor, fan and electronics loads on the DC rail, the power balance that makes stepper supply current a fraction of phase current, power-supply derating against ambient temperature and input voltage, conversion loss released into the electronics bay, the effect of bus voltage on current and wiring loss, and when the bed heater has to move to mains.
tags:
  - psu
  - power-supply
  - power-budget
  - derating
  - efficiency
  - stepper
  - heater
  - 24v
  - 48v
  - mains-bed
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "P_{\\text{DC}}, I_{\\text{DC}}"
    unit: W, A
    description: Total power and current drawn from the DC supply output
  - symbol: "P_{h,i}, D_i"
    unit: W, ratio
    description: Rated power of heater i at the rail voltage and its PWM duty
  - symbol: "I_{\\text{RMS}}, R"
    unit: A, ohm
    description: Stepper RMS phase current (run_current) and phase resistance at winding temperature
  - symbol: "P_{Cu}, P_{Fe}, P_{\\text{mech}}, P_{\\text{drv}}"
    unit: W
    description: Motor copper loss, iron loss, shaft power and driver dissipation
  - symbol: "V_{\\text{bus}}"
    unit: V
    description: DC rail voltage feeding the load
  - symbol: "\\eta"
    unit: ratio
    description: Power-supply conversion efficiency (output power over AC input power)
  - symbol: "k_T, k_V"
    unit: ratio
    description: Datasheet derating factors for ambient temperature and AC input voltage
  - symbol: "T_{\\text{amb}}"
    unit: degC
    description: Air temperature at the supply (electronics-bay temperature, not room temperature)
  - symbol: "R_w"
    unit: ohm
    description: Loop resistance of the wiring between supply and load
constants:
  meanwell_lrs_350_24_rated_current_a: 14.6
  meanwell_lrs_350_24_rated_power_w: 350.4
  meanwell_lrs_350_24_efficiency_typ_pct: 88
  meanwell_lrs_350_24_adjust_min_v: 21.6
  meanwell_lrs_350_24_adjust_max_v: 28.8
  meanwell_lrs_350_48_rated_current_a: 7.3
  meanwell_lrs_350_48_rated_power_w: 350.4
  meanwell_lrs_350_48_efficiency_typ_pct: 89
  meanwell_lrs_350_full_load_max_ambient_c: 50
  meanwell_lrs_350_max_ambient_c: 70
  meanwell_lrs_350_load_at_70c_pct: 60
  meanwell_lrs_350_load_at_90vac_pct: 80
  meanwell_lrs_350_overload_trip_min_pct: 110
  meanwell_lrs_350_overload_trip_max_pct: 140
  meanwell_lrs_350_inrush_current_typ_a: 60
  meanwell_lrs_350_fan_on_c: 50
  meanwell_lrs_350_fan_off_c: 40
  raspberry_pi_4b_supply_v: 5
  raspberry_pi_4b_recommended_psu_current_a: 3.0
  raspberry_pi_4b_bare_board_active_current_typ_a: 0.6
related_ids:
  - references/electromechanical/heater-power-electronics
  - references/electromechanical/stepper-driver-power-dissipation
  - references/electromechanical/stepper-torque-bemf
  - references/electromechanical/bldc-fan-electrical-model
  - references/electromechanical/bemf-regeneration-bus-pumping-bulk-capacitance
  - references/thermal/enclosure-chamber-heat-balance
  - components/power_supplies/meanwell-lrs-350-24
  - components/power_supplies/meanwell-lrs-350-48
  - components/heaters/keenovo-voron-110x110-60w-24v
  - components/heaters/keenovo-voron-290x290-500w-220v
  - components/hotends/phaetus-rapido-2-hf
  - components/motors/ldo-42sth48-2504ac
  - components/fans/gdstime-gdb5015-24v-dual-ball
  - components/fans/gdstime-gda2510-24v-12000rpm
  - components/boards/btt-octopus-pro-v1-1-h723
sources:
  - type: datasheet
    title: MEAN WELL LRS-350 series specification (file LRS-350-SPEC 2025-04-07), distributor-hosted copy
    url: https://www.meanwellaustralia.com.au/sites/default/files/2025-05/MEAN%20WELL%20LRS-350%20DATA%20SHEET.pdf
    accessed: "2026-11-26"
    notes: LRS-350-24 14.6 A / 350.4 W / 88 % typ, adjust 21.6-28.8 V; LRS-350-48 7.3 A / 350.4 W / 89 % typ; overload 110-140 % (hiccup on 3.3-36 V models, latch-off on 48 V); working temperature -25 to +70 C; inrush 60 A typ; fan on at 50 C, off at 40 C (internal sensor). Derating curve read from the graph - 100 % load to 50 C, falling linearly to 60 % at 70 C; static characteristic 100 % load down to 100 VAC, 80 % at 90 VAC on the 115 V range.
  - type: paper
    title: Jones, Control of Stepping Motors — 4. Current Limiting for Stepping Motors (University of Iowa)
    url: https://homepage.cs.uiowa.edu/~dwjones/step/current.html
    accessed: "2026-11-26"
    notes: Chopper duty cycle D = I * R_winding / V_supply = V_running / V_supply; with negligible switch and diode drops the regulator delivers its power to the winding without loss. The supply-current expression in section 2 is derived from this relation and is not stated on the page.
  - type: paper
    title: Raspberry Pi documentation — Raspberry Pi computer hardware, Power supply (typical power requirements table)
    url: https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
    accessed: "2026-11-26"
    notes: Boards run from a 5 V input; Raspberry Pi 4 Model B recommended PSU current 3.0 A, typical bare-board active current 600 mA.
updated: "2026-11-26"
---

## Overview

A printer's DC supply feeds resistive heaters, chopper-driven steppers, fans and logic. The heaters dominate and are simple; the steppers are the item most often overestimated, because the supply does not carry the phase current. Sizing has three parts: add the real loads, compare the sum against the supply's rating at the temperature it actually sits in, and account for the conversion loss it releases next to the electronics. Heater resistance, PWM, wiring drop and AC bed sizing are in `references/electromechanical/heater-power-electronics`; motor and driver losses are in `references/electromechanical/stepper-driver-power-dissipation`. Both are used here, not repeated.

## Governing Equations

### 1. Load Summation
$$
P_{\text{DC}} = \sum_i D_i\,P_{h,i} + \sum_j P_{\text{mot},j} + \sum_k V_k I_k + P_{\text{elec}}, \qquad I_{\text{DC}} = \frac{P_{\text{DC}}}{V_{\text{bus}}}
$$
For thermal and efficiency calculations use time-averaged duties. For the current rating use $D_i = 1$ for every heater that can be on at once: during warm-up the bed and hotend both run at full duty, and Klipper/Kalico heater PWM is slow (0.1 s default period, see `references/electromechanical/heater-power-electronics`), so the supply delivers the full on-state current during every on-period.

### 2. Stepper Supply Current (Power Balance Through the Chopper)
A chopper holds winding current $I$ by applying the bus voltage for a duty $D = IR/V_{\text{bus}}$ and letting the current recirculate for the rest of the cycle. The supply conducts only during the on-time, so the average supply current of one stalled phase is $D\,I = I^2R/V_{\text{bus}}$ (derivation). For two phases carrying sine and cosine currents and including the remaining losses and shaft power:
$$
P_{\text{mot}} = P_{Cu} + P_{Fe} + P_{\text{mech}} + P_{\text{drv}}, \qquad P_{Cu} = 2\,I_{\text{RMS}}^2\,R, \qquad I_{\text{supply}} = \frac{P_{\text{mot}}}{V_{\text{bus}}}
$$
At standstill the ratio of supply current to RMS phase current is therefore
$$
\frac{I_{\text{supply}}}{I_{\text{RMS}}} = \frac{2\,I_{\text{RMS}}\,R + P_{\text{drv}}/I_{\text{RMS}}}{V_{\text{bus}}}
$$
which is small whenever the winding's $IR$ drop is small against the bus. Shaft power $P_{\text{mech}} = \tau\omega$ adds on top during acceleration and is bounded by the torque-speed envelope of `references/electromechanical/stepper-torque-bemf`.

### 3. Supply Derating
The usable output is the rating multiplied by the datasheet derating factors:
$$
P_{\text{avail}} = k_T(T_{\text{amb}})\,k_V(V_{\text{AC}})\,P_{\text{rated}}
$$
For the LRS-350 the curve read from the datasheet is
$$
k_T = \begin{cases} 1 & T_{\text{amb}} \le 50\,^\circ\text{C} \\ 1 - 0.02\,(T_{\text{amb}} - 50) & 50 < T_{\text{amb}} \le 70\,^\circ\text{C} \end{cases}
\qquad
k_V = \begin{cases} 1 & V_{\text{AC}} \ge 100\ \text{V} \\ 0.8 + 0.02\,(V_{\text{AC}} - 90) & 90 \le V_{\text{AC}} < 100\ \text{V} \end{cases}
$$
The sizing condition is $P_{\text{DC}} \le P_{\text{avail}}$ at the worst-case bay temperature, with the peak of §1 below the overload trip point.

### 4. Conversion Loss and Heat into the Enclosure
$$
P_{\text{AC}} = \frac{P_{\text{DC}}}{\eta}, \qquad P_{\text{loss}} = P_{\text{DC}}\left(\frac{1}{\eta} - 1\right)
$$
$P_{\text{loss}}$ is released at the supply. Every other watt of $P_{\text{DC}}$ also ends as heat somewhere in the machine, so a supply inside the enclosure contributes $P_{\text{AC}}$ in total to the chamber balance of `references/thermal/enclosure-chamber-heat-balance`.

### 5. Bus Voltage: 24 V versus 48 V
For a load of fixed power $P$ fed through wiring of loop resistance $R_w$ (derivation):
$$
I = \frac{P}{V_{\text{bus}}}, \qquad P_w = I^2 R_w = \frac{P^2 R_w}{V_{\text{bus}}^2}, \qquad \frac{\Delta V}{V_{\text{bus}}} = \frac{P\,R_w}{V_{\text{bus}}^2}
$$
Doubling the bus voltage halves the current and quarters both the wiring loss and the fractional drop. For steppers the phase current is unchanged, so copper loss is unchanged; what doubles is the voltage headroom and hence the corner speed. A resistive heater is voltage specific: its power scales as $V^2$, so a 24 V element must stay on a 24 V rail.

### 6. Mains-Bed Split
A DC bed is feasible only if
$$
P_{\text{bed}} \le P_{\text{avail}} - \bigl(P_{\text{DC}} - P_{\text{bed}}\bigr)
$$
Otherwise the bed heater is fed from mains through a solid-state relay and drops out of $P_{\text{DC}}$ altogether; only the relay's control current remains on the DC side.

## Assumptions & Valid Domain

- §2 neglects recirculation-path and switching losses except through $P_{\text{drv}}$, and assumes the driver is in current regulation. Above the corner speed the phase current falls and the expression overestimates copper loss.
- The LRS-350 derating constants are for that series only, read from a printed graph (breakpoints at 50 °C and 70 °C, and at 90 and 100 VAC). Other supplies differ in breakpoint, slope and mounting-orientation conditions; read each datasheet.
- Datasheet efficiency is a typical figure; the datasheet opened does not give efficiency versus load, so §4 with the typical value is an estimate at partial load.
- $T_{\text{amb}}$ is the air temperature at the supply. A supply mounted in or under a heated chamber sees bay temperature, which is why derating is checked there and not at room temperature.
- Inrush (60 A typical for the LRS-350) is a mains-side quantity that affects breaker and switch selection, not the DC budget.
- Standby loads on separate 5 V supplies and USB-powered devices are outside the DC rail budget.

## Simulation Notes (`printsim` / `kalico`)

- Build the budget from PrintDB fields: `heater_power_w` (hotends), `power_w` or `voltage_v × rated_current_a` (fans), and motor `phase_resistance_ohm` with the configured `run_current`. Use the hot winding resistance from `references/electromechanical/stepper-driver-power-dissipation` §1 for the worst case.
- Kalico's `max_power` on a heater section scales the on-state average, not the instantaneous current; the supply still sees full heater current during each PWM on-period.
- Lowering `run_current` reduces the motor share quadratically, but in a typical budget the heaters set the total.
- Feed $P_{\text{AC}}$ of an enclosed supply and the summed stepper and driver losses into the chamber heat balance as internal gains.
- Supply records (`components/power_supplies/*`) carry `rated_power_w`, `efficiency_pct` and `full_load_max_ambient_c`; the derating slope beyond that temperature and the input-voltage derating are not record fields and must come from the datasheet. Heater records (`components/heaters/*`) carry `power_w`, `voltage_v` and `ac_powered`, which decides whether a bed counts towards $P_{\text{DC}}$.

## Worked Example

24 V machine: `components/hotends/phaetus-rapido-2-hf` (85 W), two `components/fans/gdstime-gdb5015-24v-dual-ball` (2.2 W each), one `components/fans/gdstime-gda2510-24v-12000rpm` (1.44 W), four `components/motors/ldo-42sth48-2504ac` ($R_{25} = 1.2\ \Omega$) at 1.2 A RMS on TMC2209 drivers, and a Raspberry Pi 4B provisioned at its recommended $5\ \text{V} \times 3.0\ \text{A} = 15\ \text{W}$ (typical bare board: $5 \times 0.6 = 3\ \text{W}$).

- Motor, worst case hot: $R = 1.691\ \Omega$ at 130 °C, $P_{Cu} = 2 \times 1.2^2 \times 1.691 = 4.87\ \text{W}$; driver $1.4 \times 1.2^2 = 2.02\ \text{W}$ (datasheet fit from the driver-dissipation reference). Standstill total 6.89 W per axis, i.e. $6.89/24 = 0.287\ \text{A}$ from the supply against 1.2 A RMS (1.70 A peak) in each phase — a ratio of 0.24. Four axes: 27.5 W, 1.15 A.
- Transient shaft power for a 0.842 kg moving mass (`assemblies/toolheads/voron-stealthburner-cw2-revo-baseline` 382 g plus `assemblies/gantries/misumi-2020-350-mgn12h-x-gantry` 460 g) at $20\ \text{m/s}^2$ and 0.5 m/s: $0.842 \times 20 \times 0.5 = 8.4\ \text{W}$ peak, for tens of milliseconds.
- Budget without bed: $85 + 5.84 + 27.5 + 15 = 133.4\ \text{W}$, $I_{\text{DC}} = 5.56\ \text{A}$.
- `components/power_supplies/meanwell-lrs-350-24` (350.4 W, 88 %, full load to 50 °C): DC-bed headroom is $350.4 - 133.4 = 217\ \text{W}$ up to 50 °C, $0.8 \times 350.4 - 133.4 = 147\ \text{W}$ at 60 °C and $0.6 \times 350.4 - 133.4 = 77\ \text{W}$ at 70 °C. On a 90 VAC line the 50 °C figure drops to $280.3 - 133.4 = 147\ \text{W}$.
- A small DC bed fits: `components/heaters/keenovo-voron-110x110-60w-24v` (60 W, 2.5 A) brings the total to 193.4 W (8.06 A) and still leaves 17 W of margin at 70 °C. A 300 mm class bed does not: `components/heaters/keenovo-voron-290x290-500w-220v` (500 W, `ac_powered: true`) exceeds the headroom at any temperature and runs from mains at $500/220 = 2.27\ \text{A}$ (§6), outside $P_{\text{DC}}$.
- Heat released by the supply at 88 %: $133.4 \times (1/0.88 - 1) = 18.2\ \text{W}$ at this load and 47.8 W at full rated output ($P_{\text{AC}} = 398\ \text{W}$).
- Moving only the four motors to a 48 V rail (`components/power_supplies/meanwell-lrs-350-48`, 7.3 A) leaves their 27.5 W unchanged and halves that rail's current to 0.57 A; the hotend stays on 24 V at $85/24 = 3.54\ \text{A}$.
