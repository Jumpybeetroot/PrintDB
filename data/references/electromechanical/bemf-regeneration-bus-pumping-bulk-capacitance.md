---
id: references/electromechanical/bemf-regeneration-bus-pumping-bulk-capacitance
schema_version: 1
record_type: reference
domain: electromechanical
title: Back-EMF Regeneration & DC Bus Pumping — Returned Axis Energy, Bus-Voltage Rise, Bulk Capacitance and Clamp Resistor Sizing
summary: Kinetic energy of a decelerating axis returned through the stepper drivers to the DC bus, the fraction that survives motor losses, the bus-voltage rise from E = 1/2 C (V2^2 - V1^2), bulk-capacitor sizing against driver and power-supply over-voltage limits, uncontrolled rectification above the back-EMF speed, and brake (clamp) resistor sizing.
tags:
  - regeneration
  - back-emf
  - bus-pumping
  - bulk-capacitor
  - over-voltage
  - brake-resistor
  - stepper
  - driver
  - psu
  - 48v
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "m, m_{\\text{eff}}"
    unit: kg
    description: Translating mass of the axis and effective mass including motor rotors reflected through the pulley
  - symbol: "J, r, n"
    unit: kg*m^2, m, count
    description: Rotor inertia per motor, pulley pitch radius and number of motors turning with the axis
  - symbol: "v_0, a"
    unit: m/s, m/s^2
    description: Belt speed at the start of deceleration and deceleration magnitude
  - symbol: "P_L"
    unit: W
    description: Losses that absorb braking power before it reaches the bus (copper, iron, friction, driver)
  - symbol: "v_{\\text{th}}"
    unit: m/s
    description: Speed below which losses exceed braking power and no energy is returned
  - symbol: "E_{\\text{ret}}"
    unit: J
    description: Energy delivered to the DC bus during one deceleration
  - symbol: "C"
    unit: F
    description: Total bus capacitance (supply output, board bulk and driver decoupling capacitors)
  - symbol: "V_1, V_2, V_{\\max}"
    unit: V
    description: Bus voltage before and after the event, and the lowest over-voltage limit on the rail
  - symbol: "K_e"
    unit: V*s/rad
    description: Per-phase peak back-EMF constant (equals K_t, see stepper-torque-bemf)
  - symbol: "R_b, V_{\\text{clamp}}"
    unit: ohm, V
    description: Brake resistor value and clamp activation voltage
constants:
  tmc2209_supply_operating_max_v: 29
  tmc2209_supply_abs_max_inductive_load_v: 32
  tmc2209_supply_abs_max_v: 33
  tmc2240_supply_operating_max_v: 36
  tmc2240_supply_abs_max_v: 41
  tmc2240_brake_chopper_frequency_min_hz: 3000
  tmc2240_brake_chopper_frequency_max_hz: 4000
  tmc5160_supply_operating_max_v: 55
  tmc5160_supply_abs_max_v: 60
  tmc5160_supply_short_peak_abs_max_v: 64
  meanwell_lrs_350_24_ovp_min_v: 28.8
  meanwell_lrs_350_24_ovp_max_v: 33.6
  meanwell_lrs_350_48_ovp_min_v: 55.2
  meanwell_lrs_350_48_ovp_max_v: 64.8
  novanta_brake_resistor_voltage_margin_ratio: 1.1
related_ids:
  - references/electromechanical/stepper-torque-bemf
  - references/electromechanical/stepper-driver-power-dissipation
  - references/electromechanical/psu-sizing-power-budget
  - references/electromechanical/tmc-chopper-current-regulation
  - references/kinematics/corexy-motion
  - components/drivers/trinamic-tmc2209
  - components/drivers/trinamic-tmc5160
  - components/drivers/trinamic-tmc2240
  - components/power_supplies/meanwell-lrs-350-48
  - components/motors/ldo-42sth48-2504ac
  - components/pulleys/generic-2gt-20t-6mm-drive-pulley
  - components/boards/btt-octopus-pro-v1-1-h723
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
  - assemblies/gantries/misumi-2020-350-mgn12h-x-gantry
sources:
  - type: datasheet
    title: TMC2209 Datasheet Rev. 1.09 — sections 3.1 (attention box), 19 (absolute maximum ratings), 20.1 (operational range)
    url: https://media.githubusercontent.com/media/slimcdk/esphome-custom-components/master/esphome/components/tmc2209/docs/TMC2209_datasheet_rev1.09.pdf
    accessed: "2026-11-26"
    notes: Mirror of the vendor PDF. Voltage range 4.75-29 V; supply operating with inductive load max 32 V, supply and bridge voltage max 33 V. Requires overvoltage protection because significant energy can be fed back from the motor coils to the supply on quick deceleration or when the driver becomes disabled.
  - type: datasheet
    title: TMC5160 / TMC5160A Datasheet Rev. 1.18 — section 3 (sample circuits, attention box), 27 (absolute maximum ratings), 28.1 (operational range)
    url: https://raw.githubusercontent.com/janelia-arduino/TMC51X0/main/datasheet/TMC5160A_datasheet_rev1.18.pdf
    accessed: "2026-11-26"
    notes: Mirror of the vendor PDF. Supply for motor and bridge 10-55 V operational; absolute maximum 60 V operating with inductive load, 64 V short-time peak. Same feed-back warning as the TMC2209; notes that stray inductance can add a few volts of ringing near the maximum voltage.
  - type: datasheet
    title: TMC2240 Datasheet 19-101548 — absolute maximum ratings, "Overvoltage Protection and Pin OV"
    url: https://media.digikey.com/pdf/Data%20Sheets/Trinamic%20Motion%20Control%20PDFs/TMC2240.pdf
    accessed: "2026-11-26"
    notes: Supply range 4.5-36 V, VS absolute maximum 41 V. States that a quickly decelerated or stalled motor feeds voltage back to the supply rails and that for typical NEMA17 or larger motors the power capacitors and circuit consumption will not be sufficient; OV output drives an external transistor and brake resistor, chopping at about 3-4 kHz, threshold set by OVERVOLTAGE_VTH.
  - type: datasheet
    title: MEAN WELL LRS-350 series specification (file LRS-350-SPEC 2025-04-07), distributor-hosted copy
    url: https://www.meanwellaustralia.com.au/sites/default/files/2025-05/MEAN%20WELL%20LRS-350%20DATA%20SHEET.pdf
    accessed: "2026-11-26"
    notes: Over-voltage protection 28.8-33.6 V (24 V model, hiccup, auto-recovery) and 55.2-64.8 V (48 V model, shut down and latch off, re-power to recover); block diagram shows a rectifier-and-filter output stage with an O.V.P. detection circuit. Output capacitance is not specified.
  - type: paper
    title: Novanta (Celera Motion / Ingenia) — Sizing a shunt resistor for regenerative braking
    url: https://novanta.com/robotics-automation/?p=4129
    accessed: "2026-11-26"
    notes: Regeneration raises the DC bus as its capacitance is charged; capacitors need a large voltage swing to be effective and are typically dimensioned for EMI, not energy storage, in low-voltage DC drives; R approx Vmax(supply) * 1.1 / i(shunt); Pav = Em * Db (decelerations per second); Ppk = max(Em/tdec, Vmax(supply)^2/R); activation voltage must stay above the nominal supply voltage; conservative method assumes all deceleration energy reaches the resistor.
  - type: paper
    title: NI — Regeneration Considerations Using the NI C Series Drive Modules
    url: https://ni.com/en/support/documentation/supplemental/11/regeneration-considerations-using-the-ni-c-series-drive-modules.html
    accessed: "2026-11-26"
    notes: System capacitance is the power-supply capacitance plus the drive capacitance; most deceleration energy is dissipated in motor terminal resistance, cabling and drive electronics; the remainder raises the bus and is handled by adding bus capacitance; over-voltage can damage the drive, the supply or both. The page's equations are images and were not transcribed; the equations below are derived independently.
updated: "2026-11-26"
---

## Overview

While an axis decelerates, the motors act as generators: the driver bridges return braking power to the DC bus instead of drawing from it. A switch-mode supply cannot absorb that power, so whatever is not consumed by other loads charges the bus capacitance and the rail voltage rises. Trinamic's datasheets require over-voltage protection for exactly this case. On a printer most of the braking power is burned in the windings and only fast, heavy axes on high-voltage rails return a significant amount, but the limits are close: a 24 V rail has about 5 V of margin to a TMC2209's operating maximum.

## Governing Equations

### 1. Axis Kinetic Energy
For translating mass $m$ driven by $n$ motors of rotor inertia $J$ through pulleys of pitch radius $r$ (belt speed $v$, $\omega = v/r$):
$$
E_k = \tfrac{1}{2} m v^2 + \tfrac{n}{2} J\,\omega^2 = \tfrac{1}{2}\,m_{\text{eff}}\,v^2, \qquad m_{\text{eff}} = m + \frac{nJ}{r^2}
$$

### 2. Power and Energy Returned to the Bus
During a constant deceleration $a$ from $v_0$ the mechanism delivers braking power $m_{\text{eff}}\,a\,v(t)$ to the motor shafts. The losses $P_L$ are served first (derivation):
$$
P_{\text{ret}}(t) = m_{\text{eff}}\,a\,v(t) - P_L, \qquad P_L = P_{Cu} + P_{Fe} + P_{\text{fric}} + P_{\text{drv}}
$$
Power flows to the bus only while $v > v_{\text{th}}$. Integrating the positive part with $P_L$ constant:
$$
v_{\text{th}} = \frac{P_L}{m_{\text{eff}}\,a}, \qquad E_{\text{ret}} = \tfrac{1}{2}\,m_{\text{eff}}\,(v_0 - v_{\text{th}})^2 \quad (v_0 > v_{\text{th}})
$$
With chopper drivers holding constant phase current, $P_{Cu} = 2 I_{\text{RMS}}^2 R$ per motor is always present, so gentle decelerations return nothing.

### 3. Bus-Voltage Rise
The bus node balances returned power against the power $P_o$ drawn at the same instant by other loads on that rail:
$$
C\,V\frac{dV}{dt} = P_{\text{ret}} - P_o \quad (\text{supply not sourcing})
$$
If nothing else is drawing power, all returned energy is stored in the capacitance:
$$
E_{\text{ret}} = \tfrac{1}{2}\,C\,(V_2^2 - V_1^2) \quad\Longrightarrow\quad V_2 = \sqrt{V_1^2 + \frac{2\,E_{\text{ret}}}{C}}
$$

### 4. Bulk Capacitance Sizing
$$
C \ge \frac{2\,E_{\text{ret}}}{V_{\max}^2 - V_1^2}
$$
$V_1$ is the highest set-point of the supply and $V_{\max}$ the lowest limit on the rail: driver operating maximum, the lower edge of the supply's over-voltage-protection window, and the voltage rating of the capacitors themselves. Because the usable swing $V_{\max}^2 - V_1^2$ is small, capacitance alone is an inefficient absorber.

### 5. Uncontrolled Rectification and Coil Energy
With the driver disabled the bridge body diodes still connect each phase to the bus. A spinning rotor charges the bus whenever the back-EMF amplitude exceeds it (derivation):
$$
K_e\,\omega > V_{\text{bus}} \quad\Longleftrightarrow\quad \omega > \omega_{\text{rect}} = \frac{V_{\text{bus}}}{K_e}
$$
The magnetic energy released when the bridges are disabled is, for sine/cosine currents of peak $I_{\text{peak}}$,
$$
E_L = \tfrac{1}{2} L\,(i_A^2 + i_B^2) = \tfrac{1}{2} L\,I_{\text{peak}}^2
$$

### 6. Clamp (Brake) Resistor
A comparator switches a resistor across the bus above $V_{\text{clamp}}$, chosen so that $V_{1,\max} < V_{\text{clamp}} < V_{\max}$. Following the cited sizing procedure, with $I_{\text{ret}}$ the peak returned current and $N_d$ decelerations per second:
$$
R_b \approx \frac{1.1\,V_{1}}{I_{\text{ret}}}, \qquad P_{\text{pk}} = \max\!\left(\frac{E_{\text{ret}}}{t_{\text{dec}}},\ \frac{V_1^2}{R_b}\right), \qquad P_{\text{av}} = E_{\text{ret}}\,N_d
$$
The resistor must carry at least the peak returned power at the clamp voltage, $V_{\text{clamp}}^2/R_b \ge P_{\text{ret}}(0)$.

## Assumptions & Valid Domain

- §2 holds $P_L$ constant and counts only losses confirmed for the motor (copper loss in the worked example). Iron loss, belt and bearing friction and driver dissipation all reduce $E_{\text{ret}}$ further, so the result is an upper bound on returned energy.
- The driver is assumed to stay in current regulation while braking. Above the corner speed the current and the braking torque fall and the planned deceleration may not be achievable at all.
- That a switch-mode supply cannot sink current is inferred here from the LRS-350 block diagram (rectifier output stage) and from its over-voltage shutdown behaviour; the datasheet does not state a reverse-current rating. A supply whose protection latches off (LRS-350-48) turns a bus-pumping event into a mid-print power loss.
- $C$ is rarely known: the supply datasheet opened gives no output capacitance and PrintDB board, driver and power-supply records carry no bulk-capacitance field. Measure the bus with an oscilloscope during the fastest deceleration before relying on a computed margin.
- Electrolytic capacitor ESR, wiring inductance and bridge ringing add transient overshoot on top of the energy-balance voltage; Trinamic notes a few volts of ringing near the maximum rating.
- §5 ignores diode drops and winding impedance, which reduce the rectified current; it gives the threshold only.

## Simulation Notes (`printsim` / `kalico`)

- Evaluate §2 for each axis at its configured `max_velocity` and `max_accel`. On CoreXY a pure Y move turns both motors at belt speed $v$ with $m$ equal to toolhead plus X-gantry mass (`references/kinematics/corexy-motion`); a pure X move carries the toolhead only.
- Other loads on the same rail absorb returned power. Heaters are PWM loads with a 0.1 s default period in Klipper/Kalico, so they cannot be counted on during a deceleration of a few tens of milliseconds; motors that are holding position draw their copper loss continuously and can be.
- The events the driver datasheets single out are quick deceleration, a stall, and the driver becoming disabled at speed. If the bridges can be disabled while an axis is moving, §5 at the highest axis speed is the governing check, chiefly on 48 V machines that run above $\omega_{\text{rect}}$ of a 24 V rail.
- Of the drivers cited here only the TMC2240 has a clamp facility (`OVERVOLTAGE_VTH` threshold and OV pin for an external brake transistor); TMC2209 and TMC5160 rails rely on capacitance or an external clamp.

## Worked Example

Y axis of a CoreXY: `assemblies/toolheads/voron-stealthburner-cw2-revo-baseline` (382 g) on `assemblies/gantries/misumi-2020-350-mgn12h-x-gantry` (460 g), two `components/motors/ldo-42sth48-2504ac` ($J = 84.5\ \text{g}\cdot\text{cm}^2$, $R = 1.2\ \Omega$, $L = 1.5\ \text{mH}$, $K_e = 0.1556\ \text{V}\cdot\text{s/rad}$) at 1.2 A RMS, `components/pulleys/generic-2gt-20t-6mm-drive-pulley` ($r = 6.366\ \text{mm}$).

- $m = 0.842\ \text{kg}$, rotors add $2 \times 8.45\times10^{-6}/0.006366^2 = 0.417\ \text{kg}$, $m_{\text{eff}} = 1.259\ \text{kg}$. Copper loss $P_L = 2 \times (2 \times 1.2^2 \times 1.2) = 6.91\ \text{W}$ (cold windings, both motors).
- **24 V, 0.5 m/s, 20 m/s².** $E_k = 0.157\ \text{J}$ (0.105 J translation, 0.052 J rotors at 750 RPM). $v_{\text{th}} = 6.91/(1.259 \times 20) = 0.274\ \text{m/s}$, $E_{\text{ret}} = \tfrac12 \times 1.259 \times 0.226^2 = 0.032\ \text{J}$, peak 5.7 W. Keeping the bus under the 29 V `supply_voltage_max_v` of `components/drivers/trinamic-tmc2209` needs $C \ge 2 \times 0.032/(29^2 - 24^2) = 242\ \mu\text{F}$; on an assumed 1000 µF the rise is to 25.3 V.
- **48 V, 1.0 m/s, 50 m/s².** $E_k = 0.630\ \text{J}$ (rotors at 1500 RPM), $v_{\text{th}} = 0.110\ \text{m/s}$, $E_{\text{ret}} = 0.499\ \text{J}$ over 17.8 ms, peak $1.259 \times 50 \times 1.0 - 6.91 = 56.0\ \text{W}$ (1.17 A into the bus). Staying under the 55 V `supply_voltage_max_v` of `components/drivers/trinamic-tmc5160` needs $C \ge 2 \times 0.499/(55^2 - 48^2) = 1384\ \mu\text{F}$; an assumed 1000 µF reaches 57.5 V, above that limit and inside the protection window of `components/power_supplies/meanwell-lrs-350-48` (55.2–64.8 V, latching).
- Clamp for the 48 V case at $V_{\text{clamp}} = 52\ \text{V}$: $I_{\text{ret}} = 56.0/52 = 1.08\ \text{A}$, $R_b \approx 1.1 \times 48/1.08 = 49\ \Omega$; a 47 Ω part dissipates $52^2/47 = 57.5\ \text{W}$ when on (≥ 56.0 W). $P_{\text{pk}} = \max(0.499/0.020,\ 48^2/47) = 49\ \text{W}$; at an assumed five such stops per second $P_{\text{av}} = 2.5\ \text{W}$. The supply's adjustment range reaches 52.8 V, so a unit trimmed above 52 V needs a higher clamp threshold and leaves even less swing.
- Rectification threshold: $\omega_{\text{rect}} = 24/0.1556 = 154\ \text{rad/s}$ (1473 RPM, 0.98 m/s of belt) on 24 V and 309 rad/s (2946 RPM, 1.96 m/s) on 48 V.
- Coil energy at 1.2 A RMS ($I_{\text{peak}} = 1.70\ \text{A}$): $\tfrac12 \times 0.0015 \times 1.70^2 = 2.2\ \text{mJ}$ per motor, negligible beside $E_{\text{ret}}$.
