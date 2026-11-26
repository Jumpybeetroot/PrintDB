---
id: references/electromechanical/temperature-sensor-signal-chain
schema_version: 1
record_type: reference
domain: electromechanical
title: Temperature Sensor Signal Chain — NTC Divider, PT1000, MAX31865 and Thermocouple Amplifier Resolution
summary: Pull-up divider transfer function and temperature sensitivity for NTC thermistors and directly connected PT1000 elements, 12-bit ADC quantisation and noise to temperature error, ratiometric MAX31865 conversion with the Callendar-Van Dusen equation, and thermocouple amplifier scaling, as implemented by Klipper/Kalico.
tags:
  - thermistor
  - ntc
  - pt1000
  - pt100
  - max31865
  - thermocouple
  - adc
  - quantisation
  - temperature-sensor
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "R_T"
    unit: ohm
    description: Sensor resistance at temperature T
  - symbol: "R_{pu}, R_{\\text{inline}}"
    unit: ohm
    description: Pull-up resistor to the ADC reference and optional series resistor (Klipper pullup_resistor, inline_resistor)
  - symbol: "a"
    unit: dimensionless
    description: Normalised ADC reading 0..1 (ADC voltage / reference voltage)
  - symbol: "N_{\\text{ADC}}"
    unit: counts
    description: ADC full-scale code (4095 for the 12-bit STM32 and RP2040 ADCs in Klipper)
  - symbol: "\\beta(T)"
    unit: K
    description: Local NTC beta, -T^2 * d(ln R)/dT with T in kelvin
  - symbol: "T, T_K"
    unit: degC, K
    description: Temperature in Celsius and absolute temperature
  - symbol: "R_0, A, B"
    unit: ohm, 1/degC, 1/degC^2
    description: Platinum RTD resistance at 0 C and IEC 60751 Callendar-Van Dusen coefficients
  - symbol: "R_{\\text{ref}}"
    unit: ohm
    description: MAX31865 reference resistor (Klipper rtd_reference_r)
  - symbol: "\\sigma_a, \\sigma_T"
    unit: dimensionless, K
    description: RMS noise of the normalised reading and the resulting temperature noise
constants:
  klipper_default_pullup_ohm: 4700
  klipper_adc_max_counts: 4095
  klipper_adc_sample_count: 8
  klipper_adc_sample_time_s: 0.001
  klipper_adc_report_time_s: 0.300
  cvd_a_per_c: 0.0039083
  cvd_b_per_c2: -5.775e-07
  cvd_c_per_c4: -4.183e-12
  max31865_adc_full_scale_counts: 32768
  klipper_max31865_default_rtd_nominal_ohm: 100
  klipper_max31865_default_rtd_reference_ohm: 430
  max31855_resolution_c: 0.25
  max31856_resolution_c: 0.0078125
  max6675_resolution_c: 0.25
related_ids:
  - references/thermal/hotend-lumped-thermal-model
  - references/electromechanical/heater-power-electronics
  - components/sensors/atc-semitec-104nt-4
  - components/sensors/atc-semitec-104gt-2
  - components/sensors/generic-pt1000-cartridge
  - components/sensors/generic-pt100-cartridge
  - references/thermal/heater-control-pid-autotune-mpc
sources:
  - type: github
    title: Klipper klippy/extras/thermistor.py — divider maths and Steinhart-Hart setup
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/thermistor.py
    accessed: "2026-11-26"
    notes: calc_temp uses r = pullup * adc / (1 - adc) - inline_resistor; calc_adc returns r / (pullup + r); pullup_resistor default 4700 ohm.
  - type: github
    title: Klipper klippy/extras/adc_temperature.py — ADC sampling constants, PT1000 table, thermocouple amplifier tables
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/adc_temperature.py
    accessed: "2026-11-26"
    notes: SAMPLE_TIME 0.001 s, SAMPLE_COUNT 8, REPORT_TIME 0.300 s; calc_pt100 with A = 3.9083e-3, B = -5.775e-7 tabulated 0-490 C; AD595/AD849x voltage tables; LinearVoltage adc_voltage default 5.0 V.
  - type: github
    title: Klipper klippy/extras/spi_temperature.py — MAX31865, MAX31855, MAX31856, MAX6675 conversion
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/spi_temperature.py
    accessed: "2026-11-26"
    notes: MAX31865_ADC_MAX = 1<<15, rtd_nominal_r 100, rtd_reference_r 430, quadratic CVD inversion; MAX31855_MULT 0.25, MAX31856_MULT 0.0078125, MAX6675_MULT 0.25.
  - type: github
    title: Klipper klippy/mcu.py (MCU_adc) and src/stm32/adc.c — ADC normalisation
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/mcu.py
    accessed: "2026-11-26"
    notes: Reading is the sum of sample_count conversions divided by sample_count * ADC_MAX; src/stm32/adc.c and src/rp2040/adc.c declare ADC_MAX = 4095.
  - type: github
    title: Klipper klippy/extras/temperature_sensors.cfg — built-in thermistor definitions
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/temperature_sensors.cfg
    accessed: "2026-11-26"
    notes: ATC Semitec 104NT-4-R025H42G defined by (25 C, 100000 ohm), (160 C, 1074 ohm), (300 C, 82.78 ohm).
  - type: paper
    title: TI Application Note SBAA275 — A Basic Guide to RTD Measurements
    url: https://www.ti.com/lit/pdf/sbaa275
    accessed: "2026-11-26"
    notes: Callendar-Van Dusen equations 1-2 with IEC 60751 coefficients A, B, C; ratiometric measurement principle; RTD self-heating coefficients 2.5-65 mW/C.
updated: "2026-11-26"
---

## Overview

Every heater loop is only as good as its temperature measurement. On most printer boards an NTC thermistor (or a PT1000) forms the lower leg of a divider with a 4.7 kΩ pull-up and is read by a 12-bit MCU ADC. The divider's sensitivity peaks where the sensor resistance equals the pull-up and collapses at both ends, which for a 100 kΩ NTC means excellent resolution near 100 °C and coarse, noise-sensitive readings near 300 °C. Dedicated converters (MAX31865 for RTDs, MAX31855/6 for thermocouples) trade that non-uniformity for a nearly constant resolution. The Beta and Steinhart–Hart $R(T)$ models are given in `references/thermal/hotend-lumped-thermal-model` and are not repeated here.

## Governing Equations

### 1. Pull-Up Divider (Klipper Form)
$$
a = \frac{R_T + R_{\text{inline}}}{R_{pu} + R_T + R_{\text{inline}}}, \qquad R_T = R_{pu}\,\frac{a}{1 - a} - R_{\text{inline}}
$$
The reading is ratiometric: the ADC reference and the pull-up share one supply, so its absolute value cancels.

### 2. Temperature Sensitivity of an NTC Divider
With $R_{\text{inline}} = 0$ and the local beta $\beta(T) = -T_K^2\,d(\ln R_T)/dT$ (derivation):
$$
\frac{da}{dT} = \frac{R_{pu}}{(R_{pu} + R_T)^2}\frac{dR_T}{dT} = -\frac{\beta(T)}{T_K^2}\,a\,(1 - a)
$$
$a(1-a)$ is maximal at $a = \tfrac12$ ($R_T = R_{pu}$); at high temperature $a \to 0$ and sensitivity falls roughly in proportion to $R_T/R_{pu}$.

### 3. Quantisation and Noise
$$
\Delta T_{\text{LSB}} = \frac{1}{N_{\text{ADC}}\,|da/dT|}, \qquad \sigma_T = \frac{\sigma_a}{|da/dT|}
$$
Klipper sums `SAMPLE_COUNT` = 8 conversions taken 1 ms apart and normalises by $8 \times 4095$, reporting every 0.3 s. Averaging reduces uncorrelated noise by $\sqrt{8}$ and resolves below one LSB only when noise dithers the input (standard oversampling argument, not a Klipper statement).

### 4. Platinum RTD (Callendar–Van Dusen, $T \ge 0\,^\circ$C)
$$
R_T = R_0\,(1 + A\,T + B\,T^2), \qquad A = 3.9083\times10^{-3}\ ^\circ\text{C}^{-1},\quad B = -5.775\times10^{-7}\ ^\circ\text{C}^{-2}
$$
$$
T = \frac{-A + \sqrt{A^2 - 4B\,(1 - R_T/R_0)}}{2B}, \qquad \frac{dR_T}{dT} = R_0\,(A + 2BT)
$$
Below 0 °C the standard adds the term $C\,T^3(T - 100)$ with $C = -4.183\times10^{-12}$; Klipper's `PT1000` sensor uses a 10 °C-spaced table from 0 to 490 °C with linear interpolation, read through the same divider as §1.

### 5. MAX31865 Ratiometric RTD Converter
$$
R_T = \frac{\text{code}}{2^{15}}\,R_{\text{ref}}, \qquad \Delta T_{\text{LSB}} = \frac{R_{\text{ref}}}{2^{15}\,R_0\,(A + 2BT)}
$$
followed by the inversion of §4. Klipper defaults are `rtd_nominal_r: 100` and `rtd_reference_r: 430`.

### 6. Thermocouple Converters
Digital converters report temperature directly: $T = \text{code} \times 0.25\,^\circ\text{C}$ (MAX31855, MAX6675) or $\text{code} \times 0.0078125\,^\circ\text{C}$ (MAX31856). Analogue amplifiers (AD595, AD849x) output a voltage that Klipper maps through a vendor table; resolution on an MCU ADC is
$$
\Delta T_{\text{LSB}} = \frac{V_{\text{ref}}}{N_{\text{ADC}}\,S}, \qquad S = \frac{dV}{dT}
$$

## Assumptions & Valid Domain

- Ideal ADC: no offset, gain or integral non-linearity error and negligible input leakage. At small $a$ a fixed offset error of a few counts translates directly into several kelvin (§3).
- Wiring resistance adds to $R_T$. It is negligible for a 100 kΩ NTC when cold, but at 300 °C the NTC is below 100 Ω and a 1 Ω lead error is about 1 % of the sensor resistance; two-wire PT100/PT1000 elements are affected in the same way.
- Sensor self-heating ($V^2/R$ in the element) is ignored; TI quotes RTD self-heating coefficients of 2.5–65 mW/°C.
- Sensor interchange tolerance and the fit error of a three-point Steinhart–Hart model are separate from the electrical resolution computed here.

## Simulation Notes (`printsim` / `kalico`)

- Model a thermistor channel as: true temperature → $R_T$ (Steinhart–Hart from the sensor's `rt` curve) → $a$ (§1) → add noise $\sigma_a$ and quantise to $1/(8 \times 4095)$ → invert with the same coefficients. This reproduces the temperature-dependent noise floor a PID or MPC loop sees.
- Klipper additionally smooths heater readings with `smooth_time` (default 1 s) before control decisions; include that filter when comparing simulated and logged temperatures.
- `min_temp`/`max_temp` are converted to ADC limits with `calc_adc`, and the ADC range check is configured with `RANGE_CHECK_COUNT` = 4 (out-of-range readings tolerated before the MCU reports "ADC out of range"), so high-temperature noise also determines nuisance-shutdown risk.
- A smaller pull-up moves the sensitivity peak to higher temperature (§2) at the cost of more sensor self-heating and less resolution near ambient.

## Worked Example

`components/sensors/atc-semitec-104nt-4` with Klipper's definition (25 °C / 100 kΩ, 160 °C / 1074 Ω, 300 °C / 82.78 Ω), $R_{pu} = 4.7\ \text{k}\Omega$, 12-bit ADC. Steinhart–Hart fit: $c_1 = 7.958\times10^{-4}$, $c_2 = 2.136\times10^{-4}$, $c_3 = 6.483\times10^{-8}$.

| $T$ (°C) | $R_T$ (Ω) | $a$ | counts/K | °C per LSB |
| :--- | :--- | :--- | :--- | :--- |
| 25 | 100 000 | 0.955 | 8.3 | 0.12 |
| 100 | 5 571 | 0.542 | 32.0 | 0.031 |
| 200 | 446 | 0.087 | 6.6 | 0.15 |
| 250 | 178 | 0.037 | 2.4 | 0.42 |
| 300 | 82.8 | 0.017 | 0.98 | 1.03 |

- Check of §2 at 250 °C: $\beta = 4570\ \text{K}$, $T_K = 523.15$, $a(1-a) = 0.0351$ → $da/dT = -5.87\times10^{-4}\ \text{K}^{-1}$, i.e. 2.4 counts/K. The sensitivity peak ($R_T = R_{pu}$) is at 105 °C.
- Swapping to a 1 kΩ pull-up improves 300 °C resolution from 1.03 to 0.25 °C per LSB.
- `components/sensors/generic-pt1000-cartridge` on the same 4.7 kΩ divider: $R_{250} = 1941\ \Omega$, $a = 0.292$, 1.58 counts/K → 0.63 °C per LSB (0.45 at 25 °C, 0.78 at 400 °C) — nearly uniform but coarse.
- PT100 on a MAX31865 with 430 Ω reference: $430/32768 = 13.1\ \text{m}\Omega$ per code and $dR/dT = 0.362\ \Omega/\text{K}$ at 250 °C → 0.036 °C per LSB, about 17× finer than the direct PT1000 divider.
- AD8495 table slope $(0.999 - 0.100)/(200 - 20) = 4.99\ \text{mV/K}$; on a 3.3 V 12-bit ADC that is $3.3/(4095 \times 0.00499) = 0.16\ ^\circ\text{C}$ per LSB.
