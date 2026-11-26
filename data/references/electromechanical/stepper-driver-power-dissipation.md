---
id: references/electromechanical/stepper-driver-power-dissipation
schema_version: 1
record_type: reference
domain: electromechanical
title: Stepper Motor & Driver Power Dissipation, Temperature Rise and Heated-Chamber Derating
summary: Copper loss with temperature-dependent winding resistance, iron-loss speed trends, lumped winding/case temperature rise against insulation-class limits, H-bridge conduction and switching loss with junction temperature, and current derating versus ambient temperature.
tags:
  - stepper
  - motor
  - driver
  - tmc
  - power-dissipation
  - copper-loss
  - iron-loss
  - thermal
  - derating
  - heated-chamber
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "I_{\\text{RMS}}"
    unit: A
    description: RMS phase current (Klipper/Kalico run_current)
  - symbol: "R(T_W)"
    unit: ohm
    description: Phase winding resistance at winding temperature T_W
  - symbol: "\\alpha_{Cu}"
    unit: 1/K
    description: Temperature coefficient of copper resistance referenced to 25 C
  - symbol: "P_{Cu}, P_{Fe}"
    unit: W
    description: Motor copper (I^2 R) loss and iron (eddy-current + hysteresis) loss
  - symbol: "R_{th,m}"
    unit: K/W
    description: Lumped motor thermal resistance from winding to ambient (winding-to-case plus case-to-ambient)
  - symbol: "T_W, T_C, T_{\\text{amb}}"
    unit: degC
    description: Winding, case-surface and ambient (chamber) temperature
  - symbol: "R_{ON}"
    unit: ohm
    description: Driver MOSFET on-resistance (per FET)
  - symbol: "V_M, f_{\\text{PWM}}"
    unit: V, Hz
    description: Driver supply voltage and chopper frequency
  - symbol: "t_r, t_f"
    unit: s
    description: Bridge output rise and fall (slope) times, V_M / slew rate
  - symbol: "R_{\\theta JA}, T_J"
    unit: K/W, degC
    description: Driver junction-to-ambient thermal resistance and junction temperature
constants:
  copper_resistance_temp_coeff_per_k: 0.0039
  insulation_class_a_max_c: 105
  insulation_class_e_max_c: 120
  insulation_class_b_max_c: 130
  winding_to_case_gradient_oriental_k: 30
  class_b_case_surface_limit_c: 100
  tmc2209_ron_low_side_typ_ohm: 0.17
  tmc2209_ron_high_side_typ_ohm: 0.17
  tmc2209_slope_time_typ_s: 6.0e-8
  tmc2209_rth_junction_ambient_k_per_w: 30
  tmc2209_rth_junction_case_k_per_w: 6
  tmc2209_overtemp_prewarning_c: 120
  tmc2209_typ_dissipation_1a0_rms_24v_w: 1.4
  tmc2209_typ_dissipation_1a4_rms_24v_w: 2.8
  tmc2240_ron_total_3a_range_typ_ohm: 0.23
  fet_ron_ratio_150c_vs_25c: 2.0
related_ids:
  - references/electromechanical/stepper-torque-bemf
  - references/electromechanical/tmc-chopper-current-regulation
  - components/motors/ldo-42sth48-2504ac
  - components/motors/ldo-42sth48-2004mah-vrn
  - components/boards/btt-octopus-pro-v1-1-h723
  - references/thermal/enclosure-chamber-heat-balance
sources:
  - type: paper
    title: Oriental Motor — Stepper Motor Lower Loss Technology Development (technical article)
    url: https://www.orientalmotor.com/stepper-motors/technology/stepper-motor-lower-loss-technology.html
    accessed: "2026-11-26"
    notes: Copper loss Wc = n I^2 R; iron loss = eddy (flux density^2, lamination thickness^2, speed^2) + hysteresis (flux density^1.6, speed); total iron loss rises with speed to a power between 1 and 2; at high speed motor loss is almost entirely iron loss.
  - type: product_page
    title: Oriental Motor FAQ — heat (surface temperature) of stepping motors
    url: https://faq.orientalmotor.com/im-concerned-about-the-heat-surface-temperature-of-stepping-motors-including-%CE%B1step.-is-this-abnormal
    accessed: "2026-11-26"
    notes: Class B insulation, 130 C allowable winding temperature, expected 30 C winding-to-case difference, hence 100 C case-surface limit; Class A 105 C for UL/CSA.
  - type: paper
    title: Oriental Motor — Temperature Rise and Life of an AC Motor (insulation classes)
    url: https://www.orientalmotor.com/ac-motors-gear-motors/technology/temperature-rise-and-life-of-an-ac-motor.html
    accessed: "2026-11-26"
    notes: Class E 120 C, Class B 130 C; winding up to 30 C above the case surface; bearing grease life halves per 15 C rise.
  - type: paper
    title: maxon DC motor and maxon EC motor — Key Information (May 2009), thermal behaviour
    url: https://people.ece.ubc.ca/leos/pdf/datasheets/Maxon/MaxonSpecs.pdf
    accessed: "2026-11-26"
    notes: University mirror of the catalogue pages. Winding temperature rise from Joule loss through Rth1 (winding-housing) + Rth2 (housing-ambient); resistance rises linearly with the copper coefficient (75 C winding gives nearly +20 %, i.e. about 0.0039 per K from 25 C); Rth2 can drop by up to 50 % on a metal mount.
  - type: paper
    title: TI Application Report SLVA504A — Calculating Power Dissipation for a H-Bridge or Half Bridge Driver
    url: https://www.ti.com/lit/pdf/slva504
    accessed: "2026-11-26"
    notes: P_RON = RON * IL^2 (eq. 1), slew loss eq. 2, dead-time loss eq. 3; RON approximately doubles at 150 C versus 25 C.
  - type: datasheet
    title: TMC2209 Datasheet Rev. 1.09 — sections 20.2 (DC characteristics) and 20.3 (thermal characteristics)
    url: https://media.githubusercontent.com/media/slimcdk/esphome-custom-components/master/esphome/components/tmc2209/docs/TMC2209_datasheet_rev1.09.pdf
    accessed: "2026-11-26"
    notes: Mirror of the vendor PDF. RON 170 mOhm typ per FET at 25 C, slope 60 ns typ, typical dissipation 1.4 W at 1.0 A RMS and 2.8 W at 1.4 A RMS (24 V), RthJA 30 K/W on a JEDEC 2s2p board, RthJC 6 K/W, prewarning 120 C.
  - type: datasheet
    title: TMC2240 Datasheet 19-101548 Rev 0 — output on-resistance by full-scale range
    url: https://media.digikey.com/pdf/Data%20Sheets/Trinamic%20Motion%20Control%20PDFs/TMC2240.pdf
    accessed: "2026-11-26"
    notes: Typical RDS(on) HS+LS 0.23 / 0.27 / 0.40 ohm for the 3 A / 2 A / 1 A ranges (Table 17).
  - type: github
    title: Klipper docs/TMC_Drivers.md — "Tuning motor current"
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/TMC_Drivers.md
    accessed: "2026-11-26"
    notes: Higher current raises motor and driver heat; an overheated driver disables itself and a hot motor loses torque and accuracy.
updated: "2026-11-26"
---

## Overview

A chopper-driven stepper draws nearly constant current whether or not it does mechanical work, so its losses are set by `run_current` and speed, not by load. Below the corner speed the dominant loss is winding $I^2R$; as speed rises, iron losses in the laminations grow until they dominate, while the driver adds its own conduction and switching loss. In an enclosed printer both the motor and the driver see an elevated ambient, so the same current produces a higher absolute temperature and the allowable current falls.

## Governing Equations

### 1. Copper Loss and Winding Resistance
For a 2-phase motor with sine/cosine currents of RMS value $I_{\text{RMS}}$ in each phase:
$$
P_{Cu} = 2\,I_{\text{RMS}}^2\,R(T_W), \qquad R(T_W) = R_{25}\,\bigl[1 + \alpha_{Cu}(T_W - 25\,^\circ\text{C})\bigr], \qquad \alpha_{Cu} \approx 0.0039\ \text{K}^{-1}
$$

### 2. Iron Loss Trend with Speed
$$
P_{Fe} = P_{\text{eddy}} + P_{\text{hyst}}, \qquad P_{\text{eddy}} \propto B^2\,t_{\text{lam}}^2\,N^2, \qquad P_{\text{hyst}} \propto B^{1.6}\,N
$$
with flux density $B$, lamination thickness $t_{\text{lam}}$ and speed $N$. The sum grows with speed to a power between 1 and 2 and is independent of load torque to first order; once the driver runs out of voltage the falling current reduces the stator-current part of $B$.

### 3. Lumped Temperature Rise and Thermal Limits
$$
T_W = T_{\text{amb}} + R_{th,m}\,(P_{Cu} + P_{Fe}), \qquad T_C \approx T_W - \Delta T_{WC}
$$
Insulation classes limit $T_W$ (A 105 °C, E 120 °C, B 130 °C). Oriental Motor assumes $\Delta T_{WC} \approx 30\ \text{K}$ and therefore limits a Class B stepper to a 100 °C case surface. Because $R$ rises with $T_W$, the copper-loss-only steady state is implicit; solving §1 with §3 (derivation) gives
$$
P_{Cu} = \frac{2\,I_{\text{RMS}}^2\,R_{25}\,\bigl[1 + \alpha_{Cu}(T_{\text{amb}} - 25)\bigr]}{1 - 2\,\alpha_{Cu}\,R_{th,m}\,I_{\text{RMS}}^2\,R_{25}}
$$

### 4. Driver Conduction and Switching Loss
Each coil current always flows through one high-side and one low-side FET of its H-bridge, so for two bridges (derivation from the per-FET loss $R_{ON} I_L^2$):
$$
P_{\text{cond}} = 2\,I_{\text{RMS}}^2\,\bigl(R_{ON,HS} + R_{ON,LS}\bigr)
$$
Slew and dead-time losses per switching bridge, with $t_r = V_M/SR_{\text{rise}}$ and body-diode drop $V_D$:
$$
P_{SW1} = \tfrac{1}{2}\,V_M\,I_L\,(t_r + t_f)\,f_{\text{PWM}}, \qquad P_{SW2} = V_D\,I_L\,(t_{\text{dead},r} + t_{\text{dead},f})\,f_{\text{PWM}}
$$
For a sinusoidal coil current use the rectified mean $\bar{I}_L = (2\sqrt{2}/\pi)\,I_{\text{RMS}}$. $R_{ON}$ is temperature dependent (about $2\times$ at 150 °C). An external sense resistor additionally dissipates up to $I_{\text{coil}}^2 R_S$ per phase.

### 5. Driver Junction Temperature
$$
T_J = T_{\text{amb}} + R_{\theta JA}\,P_D
$$
The TMC2209 raises its prewarning flag at 120 °C; the datasheet's 30 K/W corresponds to 3.3 W at 25 °C ambient for a 125 °C die on a thermally optimised four-layer board.

### 6. Current Derating versus Ambient
With a fixed temperature limit $T_{\lim}$ and fixed thermal resistance, loss $\propto I^2$ gives (derivation, copper-loss dominated, constant $R$)
$$
\frac{I_{\max}(T_{\text{amb}})}{I_{\max}(T_{\text{ref}})} = \sqrt{\frac{T_{\lim} - T_{\text{amb}}}{T_{\lim} - T_{\text{ref}}}}
$$
The same expression applies to the driver with $T_{\lim}$ the junction limit.

## Assumptions & Valid Domain

- Single-node motor model: real motors heat the winding within seconds to tens of seconds and the stator/case over minutes to tens of minutes, and mounting to a metal frame lowers the case-to-ambient resistance substantially. $R_{th,m}$ must be measured or fitted; no universal value is given here.
- §2 states proportionalities only. The loss coefficients depend on lamination grade, thickness and stack fastening and must come from measurement for a specific motor.
- The 30 K winding-to-case gradient is Oriental Motor's figure for its own steppers; apply it to other motors as an estimate only. Motors rated above Class B (for example the 180 °C rating recorded for `components/motors/ldo-42sth48-2004mah-vrn`) use that rating as $T_{\lim}$.
- §4's bottom-up estimate with 25 °C $R_{ON}$ underestimates published dissipation (see the worked example); prefer datasheet dissipation points where they exist.

## Simulation Notes (`printsim` / `kalico`)

- Use the realised RMS current from `references/electromechanical/tmc-chopper-current-regulation` and `phase_resistance_ohm` from the motor record; apply the resistance correction of §1 before computing torque-speed limits, since a hot winding raises $R I$ and lowers the corner speed.
- Above the corner speed replace $I_{\text{RMS}}$ in §1 by the voltage-limited current; copper loss then falls while iron loss keeps rising.
- For TMC2209 at 24 V the two datasheet points fit $P_D \approx 1.4\ \text{W}\cdot(I_{\text{RMS}}/1\ \text{A})^2$ (ratio $2.8/1.4 = 2.0$ versus $1.4^2 = 1.96$); this empirical law is a better default than §4.
- Klipper's guidance is qualitative: raise current until the motor is warm but not painful to touch and the driver reports no warnings. `hold_current` reduces standstill loss by $(I_{\text{hold}}/I_{\text{run}})^2$ but is discouraged because the current change itself can move the axis.

## Worked Example

`components/motors/ldo-42sth48-2504ac` ($R_{25} = 1.2\ \Omega$, Class B) at 1.2 A RMS on a TMC2209, 24 V:
- $P_{Cu}(25\,^\circ\text{C}) = 2 \times 1.2^2 \times 1.2 = 3.46\ \text{W}$. With the winding at the 130 °C class limit, $R = 1.2 \times (1 + 0.0039 \times 105) = 1.691\ \Omega$ and $P_{Cu} = 4.87\ \text{W}$.
- To keep $T_W \le 130\,^\circ\text{C}$ at that loss, $R_{th,m} \le (130 - 25)/4.87 = 21.6\ \text{K/W}$ in a 25 °C room but $\le (130 - 60)/4.87 = 14.4\ \text{K/W}$ in a 60 °C chamber (copper loss only; iron loss tightens both).
- At fixed $R_{th,m}$, moving from 25 °C to 60 °C ambient scales allowable current by $\sqrt{(130 - 60)/(130 - 25)} = 0.82$ (winding limit) or $\sqrt{(100 - 60)/(100 - 25)} = 0.73$ (100 °C case-surface limit).
- Driver, bottom-up: $P_{\text{cond}} = 2 \times 1.2^2 \times 0.34 = 0.98\ \text{W}$; $\bar{I}_L = 1.08\ \text{A}$, $P_{SW1} = 0.5 \times 24 \times 1.08 \times 120\ \text{ns} \times 35.1\ \text{kHz} = 0.055\ \text{W}$ per bridge, 0.11 W total, giving ≈ 1.1 W.
- Driver, datasheet fit: $1.4 \times 1.2^2 = 2.0\ \text{W}$, so $T_J \approx T_{\text{amb}} + 30 \times 2.0 = T_{\text{amb}} + 60\ \text{K}$: 85 °C in a 25 °C bay and 120 °C — the prewarning threshold — in a 60 °C bay without forced airflow.
