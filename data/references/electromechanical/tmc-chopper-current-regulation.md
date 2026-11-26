---
id: references/electromechanical/tmc-chopper-current-regulation
schema_version: 1
record_type: reference
domain: electromechanical
title: Trinamic Chopper Current Regulation — spreadCycle, stealthChop & run_current Scaling
summary: Current-scale (CS / GLOBALSCALER / IREF) formulas behind Klipper/Kalico run_current, spreadCycle off-time/blank-time/hysteresis timing, stealthChop voltage-mode PWM feed-forward (PWM_OFS, PWM_GRAD) and its current and velocity limits for TMC2209, TMC5160 and TMC2240.
tags:
  - stepper
  - tmc
  - tmc2209
  - tmc5160
  - tmc2240
  - spreadcycle
  - stealthchop
  - chopper
  - run-current
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "I_{\\text{RMS}}, I_{\\text{peak}}"
    unit: A
    description: Phase current of the sine-commutated coil, RMS and sine peak (I_peak = sqrt(2) * I_RMS)
  - symbol: "CS"
    unit: dimensionless
    description: 5-bit current scale 0..31 (IRUN / IHOLD / CoolStep actual), scales full-scale current by (CS+1)/32
  - symbol: "GS"
    unit: dimensionless
    description: 8-bit GLOBALSCALER of TMC5160/TMC2240 (32..255, register value 0 means 256)
  - symbol: "V_{FS}"
    unit: V
    description: Full-scale sense-comparator voltage at CS = 31
  - symbol: "R_S, R_{\\text{REF}}"
    unit: ohm
    description: External sense resistor (TMC2209/TMC5160) and IREF full-scale reference resistor (TMC2240)
  - symbol: "f_{\\text{CLK}}"
    unit: Hz
    description: Driver clock (internal oscillator unless an external clock is supplied)
  - symbol: "t_{\\text{OFF}}, t_{\\text{BLANK}}"
    unit: s
    description: spreadCycle slow-decay time and comparator blank time
  - symbol: "V_M, R_{\\text{coil}}"
    unit: V, ohm
    description: Motor supply voltage and phase resistance
  - symbol: "C_{\\text{BEMF}}"
    unit: V*s/rad
    description: Back-EMF constant per coil as defined by Trinamic, holding torque / (2 * rated phase current)
  - symbol: "f_{\\text{STEP}}"
    unit: Hz
    description: Step frequency expressed in 1/256 microsteps per second
  - symbol: "TSTEP"
    unit: clock cycles
    description: Measured time between two 1/256 microsteps in units of 1/f_CLK
constants:
  tmc2209_vfs_vsense0_v: 0.32
  tmc2209_vfs_vsense1_v: 0.18
  tmc2209_internal_series_resistance_ohm: 0.02
  tmc5160_vfs_v: 0.325
  tmc2240_kifs_range0_a_kohm: 11.75
  tmc2240_kifs_range1_a_kohm: 24.0
  tmc2240_kifs_range2_a_kohm: 36.0
  tmc2209_internal_clock_hz: 12000000
  tmc5160_internal_clock_hz: 12000000
  tmc2240_internal_clock_hz: 12500000
  klipper_tmc2209_default_sense_resistor_ohm: 0.110
  klipper_tmc5160_default_sense_resistor_ohm: 0.075
  klipper_tmc2240_default_rref_ohm: 12000
  spreadcycle_recommended_chopper_frequency_min_hz: 16000
  spreadcycle_recommended_chopper_frequency_max_hz: 30000
  sine_table_peak_amplitude: 248
related_ids:
  - references/electromechanical/stepper-torque-bemf
  - components/motors/ldo-42sth48-2504ac
  - components/motors/ldo-42sth48-2004mah-vrn
  - components/boards/btt-ebb36-v1-2
  - components/boards/btt-octopus-pro-v1-1-h723
  - references/kinematics/klipper-step-generation-compression
  - references/dynamics/stepper-electromagnetic-spring-midband-resonance
  - references/electromechanical/tmc-stallguard-coolstep
sources:
  - type: datasheet
    title: TMC2209 Datasheet Rev. 1.09 (2023-FEB-16), ADI Trinamic — chapters 6 (StealthChop), 7 (SpreadCycle), 8-9 (sense resistors, motor current control)
    url: https://media.githubusercontent.com/media/slimcdk/esphome-custom-components/master/esphome/components/tmc2209/docs/TMC2209_datasheet_rev1.09.pdf
    accessed: "2026-11-26"
    notes: Mirror of the vendor PDF (analog.com timed out). RMS current formula and VFS in ch. 9; TOFF/TBL/HSTRT/HEND table and 16-30 kHz guidance in ch. 7; PWM frequency table 6.1, lower current limit 6.3.1, PWM_OFS / PWM_SCALE_SUM / PWM_GRAD / C_BEMF formulas in 6.4; TSTEP and TPWMTHRS in 5.2.
  - type: datasheet
    title: TMC5160 / TMC5160A Datasheet Rev. 1.18 (2023-MAR-01), ADI Trinamic — chapters 8-9 and electrical characteristics
    url: https://raw.githubusercontent.com/janelia-arduino/TMC51X0/main/datasheet/TMC5160A_datasheet_rev1.18.pdf
    accessed: "2026-11-26"
    notes: Mirror of the vendor PDF. GLOBALSCALER RMS formula and sense-resistor table in ch. 9; VSRT = 325 mV typ; TBL = 16/24/36/54 clocks; N_CLK = 24 + 32*TOFF.
  - type: datasheet
    title: TMC2240 Datasheet 19-101548 Rev 0 (7/22), Analog Devices — full-scale current range, SpreadCycle and StealthChop2 sections
    url: https://media.digikey.com/pdf/Data%20Sheets/Trinamic%20Motion%20Control%20PDFs/TMC2240.pdf
    accessed: "2026-11-26"
    notes: Distributor mirror. IFS = KIFS / RREF with KIFS 11.75 / 24 / 36 A*kOhm, RREF 12-60 kOhm (Table 17); TOFF = (tOFF * fCLK - 12) / 32; internal oscillator 12.5 MHz typ.
  - type: github
    title: Klipper klippy/extras/tmc2130.py (TMCCurrentHelper, also used by tmc2209.py)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/tmc2130.py
    accessed: "2026-11-26"
    notes: run_current to vsense/IRUN conversion; adds 0.020 ohm to sense_resistor, vref 0.32 / 0.18 V.
  - type: github
    title: Klipper klippy/extras/tmc5160.py and tmc2240.py (current helpers and register defaults)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/tmc5160.py
    accessed: "2026-11-26"
    notes: VREF = 0.325, globalscaler clamped to >= 32; tmc2240.py (same directory) uses KIFS = [11750, 24000, 36000, 36000] with rref in ohm.
  - type: github
    title: Klipper klippy/extras/tmc.py (TMCtstepHelper, TMCStealthchopHelper) and docs/TMC_Drivers.md
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/tmc.py
    accessed: "2026-11-26"
    notes: stealthchop_threshold velocity to TPWMTHRS conversion; spreadCycle is the Klipper default mode.
updated: "2026-11-26"
---

## Overview

A Trinamic driver turns a commanded microstep position into two sinusoidal coil currents and enforces them with one of two regulators. **spreadCycle** is a cycle-by-cycle hysteresis current chopper: a comparator on the sense voltage ends each on-phase, so current is controlled directly. **stealthChop** is a voltage-mode PWM: the driver applies a sinusoidal *voltage* whose amplitude is predicted from coil resistance and velocity (back-EMF), with only a slow amplitude regulator closing the loop. Klipper/Kalico `run_current` is an RMS value that the host converts into the driver's current-scale registers; `printsim` needs the same conversion to know the current (and therefore torque) the motor really receives.

## Governing Equations

### 1. Current Scale with External Sense Resistors (TMC2209)
$$
I_{\text{RMS}} = \frac{CS + 1}{32}\cdot\frac{V_{FS}}{R_S + 20\ \text{m}\Omega}\cdot\frac{1}{\sqrt{2}}
$$
$V_{FS} = 0.32\ \text{V}$ with `vsense = 0` (the formula text quotes 325 mV) and $0.18\ \text{V}$ with `vsense = 1`. Klipper inverts this as $CS = \lfloor 32\,(R_S + 0.02)\,I_{\text{RMS}}\sqrt{2}/V_{FS} + 0.5\rfloor - 1$ clamped to $0..31$; it tries `vsense = 1` first and falls back to `vsense = 0` only when $CS$ saturates at 31 below the request and the low-sensitivity result is closer. With the VREF pin in use, $V_{FS}' = V_{FS}\,V_{\text{VREF}}/2.5\ \text{V}$.

### 2. Current Scale with GLOBALSCALER (TMC5160) and IREF (TMC2240)
$$
I_{\text{RMS}} = \frac{GS}{256}\cdot\frac{CS + 1}{32}\cdot\frac{V_{FS}}{R_S}\cdot\frac{1}{\sqrt{2}} \qquad (\text{TMC5160},\ V_{FS} = 0.325\ \text{V})
$$
$$
I_{FS} = \frac{K_{IFS}}{R_{\text{REF}}}, \qquad I_{\text{RMS}} = \frac{GS}{256}\cdot\frac{CS + 1}{32}\cdot\frac{I_{FS}}{\sqrt{2}} \qquad (\text{TMC2240})
$$
$K_{IFS} = 11.75,\ 24,\ 36\ \text{A}\cdot\text{k}\Omega$ for the 1 A, 2 A and 3 A ranges. Klipper picks the lowest range that covers `run_current`, sets $GS = \lfloor 256\,I/I_{FS,\text{RMS}} + 0.5\rfloor$ (minimum 32, 256 written as 0) and then rounds $CS = \lfloor 32 \cdot 256\,I/(GS \cdot I_{FS,\text{RMS}}) - 0.5\rfloor$ (clamped to $0..31$); the TMC5160 helper is identical with $I_{FS,\text{RMS}} = V_{FS}/(\sqrt{2}R_S)$. The TMC2240 RMS expression is the form implemented in `tmc2240.py`.

### 3. spreadCycle Timing
$$
t_{\text{OFF}} = \frac{N_0 + 32\,TOFF}{f_{\text{CLK}}}, \qquad N_0 = 24\ (\text{TMC2209, TMC5160}),\quad N_0 = 12\ (\text{TMC2240})
$$
Blank time is $16/24/32/40$ clocks for $TBL = 0..3$ on the TMC2209 and $16/24/36/54$ on the TMC5160. Each chopper cycle is on → slow decay → fast decay → slow decay, so two slow-decay phases and two blank times bound the frequency:
$$
f_{\text{chop}} \le \frac{1}{2\,t_{\text{OFF}} + 2\,t_{\text{BLANK}}}
$$
The datasheet sizing rule assumes the slow-decay phases take about half the cycle, $t_{\text{OFF}} \approx 0.25/f_{\text{chop}}$, and recommends 16–30 kHz. Hysteresis is set in comparator units: the cycle starts at $(HSTRT + 1) + (HEND - 3)$ and decrements every 16 clocks to the end value $HEND - 3$; a larger hysteresis lowers $f_{\text{chop}}$.

### 4. stealthChop PWM Frequency and Feed-Forward Amplitude
$$
f_{\text{PWM}} = \frac{2}{N_{\text{PWM}}}\,f_{\text{CLK}}, \qquad N_{\text{PWM}} = 1024,\ 683,\ 512,\ 410 \ \text{for}\ PWM\_FREQ = 0..3
$$
$$
PWM\_SCALE\_SUM = PWM\_OFS\,\frac{CS + 1}{32} + PWM\_GRAD\cdot 256\,\frac{f_{\text{STEP}}}{f_{\text{CLK}}}, \qquad U_{\text{PWM,RMS}} = V_M\,\frac{PWM\_SCALE}{374}
$$
First-guess (or automatically tuned) coefficients:
$$
PWM\_OFS = \frac{374\,R_{\text{coil}}\,I_{\text{RMS}}}{V_M}, \qquad PWM\_GRAD = C_{\text{BEMF}}\,\frac{2\pi\,f_{\text{CLK}}\cdot 1.46}{V_M\cdot MSPR}, \qquad C_{\text{BEMF}} = \frac{\tau_{\text{hold}}}{2\,I_{\text{rated}}}
$$
with $MSPR = 256 \times$ full steps per revolution (51200 for 1.8°).

### 5. stealthChop Limits
The automatic regulator can only measure current during the on-time, giving a minimum regulated current
$$
I_{\text{lower}} = t_{\text{BLANK}}\,f_{\text{PWM}}\,\frac{V_M}{R_{\text{coil}}}
$$
The amplitude saturates at $PWM\_SCALE\_SUM = 255$; solving the feed-forward law for that point (a derivation from §4, not a datasheet formula) gives the highest step rate at which full current is still available:
$$
f_{\text{STEP,sat}} = \left(255 - PWM\_OFS\,\frac{CS+1}{32}\right)\frac{f_{\text{CLK}}}{256\,PWM\_GRAD}
$$

### 6. Velocity Thresholds (TSTEP)
$$
TSTEP = \frac{f_{\text{CLK}}\,d_{256}}{v}, \qquad d_{256} = \frac{\text{rotation\_distance}}{256 \times \text{full\_steps\_per\_rotation}}
$$
stealthChop is active while $TSTEP \ge TPWMTHRS$. Klipper computes `TPWMTHRS` $= \lfloor f_{\text{CLK}}\,d_{256}/v_{\text{thr}} + 0.5\rfloor$ from `stealthchop_threshold`, using 12 MHz for TMC2209/TMC5160 and 12.5 MHz for TMC2240.

## Assumptions & Valid Domain

- Formulas give typical values; the datasheets quote ±5 % full-scale current tolerance (TMC5160) and the internal oscillator spreads by several percent, so every TSTEP-derived velocity carries that tolerance.
- §1 and §2 describe the regulated sine amplitude only below the corner speed of `references/electromechanical/stepper-torque-bemf`; above it neither chopper can reach the target.
- The stealthChop feed-forward law contains only resistance and back-EMF; it has no $\omega_e L I$ term, so $f_{\text{STEP,sat}}$ is an optimistic upper bound for inductive motors.
- The frequency bound in §3 ignores the on- and fast-decay durations, which depend on $L$, $V_M$ and hysteresis.

## Simulation Notes (`printsim` / `kalico`)

- Use the *realised* current from §1–§2, not the configured `run_current`: register quantisation gives steps of roughly 3 % of full scale on a TMC2209.
- Klipper register defaults: `toff 3, hstrt 5, tbl 2` on all three drivers; `hend 0` (TMC2209) or `2` (TMC5160/TMC2240); `pwm_freq 1`, `pwm_ofs 36`, `pwm_grad 14` (TMC2209). Klipper runs spreadCycle unless `stealthchop_threshold` is set, and its documentation recommends either always-spreadCycle or `stealthchop_threshold: 999999`, because switching modes while moving produces a jerk.
- $I_{\text{lower}}$ scales with $V_M/R_{\text{coil}}$, so low-resistance high-speed motors on 24 V can sit above typical run currents with the default `tbl`/`pwm_freq`; model stealthChop current for such motors as feed-forward only.
- Keep $CS \ge 16$ where possible: the datasheets note that low CS coarsens the effective microstep resolution.

## Worked Example

`components/motors/ldo-42sth48-2504ac` ($R = 1.2\ \Omega$, $\tau_{\text{hold}} = 0.55\ \text{N}\cdot\text{m}$ at 2.5 A) on a TMC2209 with $R_S = 0.110\ \Omega$, `run_current: 1.2`, 24 V, 40 mm `rotation_distance`, 16 microsteps:
- `vsense = 1`: $32 \times 0.13 \times 1.2\sqrt{2}/0.18 = 39.2 \Rightarrow CS$ clamps to 31, i.e. only $0.979\ \text{A}$. `vsense = 0`: $32 \times 0.13 \times 1.2\sqrt{2}/0.32 = 22.06 \Rightarrow CS = 21$, giving $22 \times 0.32/(32 \times 0.13\sqrt{2}) = 1.197\ \text{A RMS}$ ($1.692\ \text{A}$ peak). Klipper selects `vsense = 0`, $CS = 21$.
- spreadCycle: $t_{\text{OFF}} = (24 + 96)/12\ \text{MHz} = 10.0\ \mu\text{s}$, $t_{\text{BLANK}} = 32/12\ \text{MHz} = 2.67\ \mu\text{s}$, so $f_{\text{chop}} \le 1/(25.3\ \mu\text{s}) = 39.5\ \text{kHz}$.
- stealthChop: $f_{\text{PWM}} = 2/683 \times 12\ \text{MHz} = 35.1\ \text{kHz}$; $PWM\_OFS = 374 \times 1.2 \times 1.197/24 = 22.4$; $C_{\text{BEMF}} = 0.55/5 = 0.11\ \text{V}\cdot\text{s/rad}$; $PWM\_GRAD = 0.11 \times 2\pi \times 12\times10^{6} \times 1.46/(24 \times 51200) = 9.85$.
- $I_{\text{lower}} = 32 \times (2/683) \times 24/1.2 = 1.87\ \text{A}$ — above the 1.2 A target, so automatic tuning cannot regulate this motor at 24 V with these settings.
- $f_{\text{STEP,sat}} = (255 - 22.4 \times 22/32) \times 12\times10^{6}/(256 \times 9.85) = 1.14\times10^{6}\ \text{s}^{-1}$, i.e. 22.3 rev/s (1336 RPM, 890 mm/s) before inductance is considered.
- `stealthchop_threshold: 100` → $d_{256} = 40/51200 = 7.81\times10^{-4}\ \text{mm}$, $TPWMTHRS = \lfloor 12\times10^{6} \times 7.81\times10^{-4}/100 + 0.5\rfloor = 94$.
