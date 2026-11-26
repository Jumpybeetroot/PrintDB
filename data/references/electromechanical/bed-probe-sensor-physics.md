---
id: references/electromechanical/bed-probe-sensor-physics
schema_version: 1
record_type: reference
domain: electromechanical
title: Bed Probe Sensor Physics — Eddy-Current (LDC1612), Load-Cell Nozzle Probes and Switch Repeatability Statistics
summary: LC-resonator frequency-to-distance principle and LDC1612 conversion as configured by Klipper, thermal drift compensation, Wheatstone-bridge load-cell counts-to-force scaling with HX711-class ADCs and tap detection limits, and the repeatability statistics Klipper reports for any probe.
tags:
  - probe
  - eddy-current
  - ldc1612
  - load-cell
  - strain-gauge
  - hx711
  - klicky
  - repeatability
  - bed-leveling
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "f_s"
    unit: Hz
    description: Eddy sensor LC resonant (oscillation) frequency
  - symbol: "L(d), C"
    unit: H, F
    description: Coil inductance at target distance d and total tank capacitance (sensor + parasitic)
  - symbol: "M(d)"
    unit: H
    description: Distance-dependent inductance reduction caused by eddy currents in the target
  - symbol: "DATA, f_{\\text{REF}}"
    unit: counts, Hz
    description: LDC1612 28-bit conversion result and reference frequency
  - symbol: "V_{ex}, V_{\\text{out}}"
    unit: V
    description: Bridge excitation voltage and differential bridge output
  - symbol: "S_b"
    unit: V/V
    description: Load-cell bridge sensitivity at rated load (1-3 mV/V typical)
  - symbol: "G"
    unit: dimensionless
    description: ADC programmable gain
  - symbol: "c_g"
    unit: counts/g
    description: Load-cell calibration slope (Klipper counts_per_gram)
  - symbol: "f_{sps}, v_p"
    unit: Hz, mm/s
    description: Load-cell ADC sample rate and probing speed
  - symbol: "z_i, \\bar{z}, \\sigma_z"
    unit: mm
    description: Individual probe results, their mean and standard deviation
constants:
  ldc1612_data_bits: 28
  ldc1612_internal_oscillator_typ_hz: 43400000
  ldc1612_internal_oscillator_tempco_ppm_per_c: -13
  klipper_ldc1612_default_clock_hz: 12000000
  klipper_ldc1612_data_rate_hz: 400
  klipper_ldc1612_max_sensor_default_hz: 5000000
  hx711_full_scale_input_gain128_avdd5_v: 0.020
  hx711_output_bits: 24
  hx711_input_noise_gain128_10sps_v: 5.0e-8
  hx711_input_noise_gain128_80sps_v: 9.0e-8
  hx711_sample_rate_max_hz: 80
  hx717_sample_rate_max_hz: 320
  load_cell_sensitivity_typical_min_mv_per_v: 1.0
  load_cell_sensitivity_typical_max_mv_per_v: 3.0
  klipper_load_cell_trigger_force_default_g: 75
  klipper_load_cell_force_safety_limit_default_g: 2000
  klipper_probe_range_poor_threshold_mm: 0.025
  klipper_samples_tolerance_default_mm: 0.100
related_ids:
  - components/sensors/btt-eddy-usb
  - components/sensors/btt-eddy-coil
  - components/sensors/beacon-rev-h
  - components/sensors/cartographer-3d-v3
  - components/sensors/voron-klicky-probe
  - components/sensors/euclid-probe
  - components/sensors/voron-tap-printed
  - components/sensors/chaoticlab-cnc-tap-v2
  - references/materials_mechanics/heated-bed-plate-thermal-warp
  - references/kinematics/gantry-levelling-z-tilt-qgl
  - references/kinematics/bed-mesh-skew-twist-compensation
sources:
  - type: datasheet
    title: TI LDC1612, LDC1614 Multi-Channel 28-Bit Inductance to Digital Converter (SNOSCY9A)
    url: https://www.ti.com/lit/ds/symlink/ldc1612.pdf
    accessed: "2026-11-26"
    notes: Eddy-current coupled-coil model and L(d) = Linf - M(d) = 1/((2 pi f)^2 C) (section 8.1, eq. 3); f_sensor = DATA * fREF / 2^28 (eq. 4); conversion time RCOUNT*16/fREF; internal oscillator 43.4 MHz typ, -13 ppm/C; REF_CLK_SRC selects external clock.
  - type: github
    title: Klipper klippy/extras/ldc1612.py — LDC1612 configuration and frequency conversion
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/ldc1612.py
    accessed: "2026-11-26"
    notes: clock 12 MHz default, data_rate 400 Hz, sensor_div = ceil(4*max_sensor_hz/clock), freq_conv = clock*sensor_div/2^28, RCOUNT = clock/(16*data_rate), external clock selected.
  - type: github
    title: Klipper klippy/extras/probe_eddy_current.py and temperature_probe.py — calibration table and drift compensation
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/probe_eddy_current.py
    accessed: "2026-11-26"
    notes: Piecewise-linear frequency-to-Z interpolation of the calibration table; noise expressed as MAD_mm = MAD_Hz * dz / df; temperature_probe.py fits a quadratic frequency(temperature) per calibration height and interpolates between adjacent heights.
  - type: github
    title: Klipper docs/Eddy_Probe.md
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Eddy_Probe.md
    accessed: "2026-11-26"
    notes: Resonant frequency rises as the coil approaches a metal bed; default/scan/rapid_scan/tap methods; thermal drift of bed, coil and electronics affects results at the micron level.
  - type: paper
    title: TI Application Note SBAA532A — A Basic Guide to Bridge Measurements
    url: https://www.ti.com/lit/pdf/sbaa532
    accessed: "2026-11-26"
    notes: Quarter-bridge output VOUT = (VEX/2) * dR / (2R + dR) (eq. 4); bridge sensitivity typically 1-3 mV/V; common bridge resistances 120/350/1000 ohm; ratiometric reference.
  - type: datasheet
    title: Avia Semiconductor HX711 24-Bit ADC for Weigh Scales datasheet
    url: https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf
    accessed: "2026-11-26"
    notes: Full-scale differential input +/-0.5*AVDD/GAIN (+/-20 mV at gain 128, 5 V); 2's-complement output 0x800000..0x7FFFFF; 10 or 80 SPS; input noise 50 nV rms (10 SPS) and 90 nV rms (80 SPS) at gain 128.
  - type: github
    title: Klipper docs/Load_Cell.md and klippy/extras/load_cell.py, load_cell_probe.py, hx71x.py
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Load_Cell.md
    accessed: "2026-11-26"
    notes: counts_per_gram calibration, trigger_force (default 75 g, 10-250), force_safety_limit (default 2000 g), tare over 4/60 s, piecewise-linear tap fit on the first 300 ms of the ascent, overshoot example (100 g trigger giving 350 g peak), HX711 limited to below 2 mm/s, HX717 at 320 SPS.
  - type: github
    title: Klipper klippy/extras/probe.py (PROBE_ACCURACY) and docs/Probe_Calibrate.md (repeatability check)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/probe.py
    accessed: "2026-11-26"
    notes: Reports maximum, minimum, range, average, median and population standard deviation; a range above 25 microns is called insufficient, one Z step distance or up to 5 microns normal; samples_tolerance default 0.100 mm.
updated: "2026-11-26"
---

## Overview

Three sensing principles dominate printer bed probing. **Eddy-current probes** measure the resonant frequency of a small coil whose inductance drops as a conductive bed approaches; they are contact-free and fast but need a height calibration and drift with temperature. **Load-cell probes** measure the force on the nozzle itself through a strain-gauge bridge, giving a true nozzle-contact reference at the cost of touching the bed. **Switch probes** (Klicky, Euclid, Tap-style optical or microswitch triggers) deliver a single digital edge whose quality is characterised purely statistically. `printsim` needs, for each type, the map from physical quantity to reported Z and the noise that map introduces.

## Governing Equations

### 1. Eddy-Current Sensor: LC Resonator
$$
f_s \approx \frac{1}{2\pi\sqrt{L(d)\,C}}, \qquad L(d) = L_\infty - M(d) = \frac{1}{(2\pi f_s)^2\,C}
$$
Eddy currents induced in the target act as a shorted secondary that lowers the effective inductance, so $f_s$ rises monotonically as $d$ falls. Differentiating (derivation): $\Delta f_s/f_s = -\tfrac12\,\Delta L/L$. The response scales with coil diameter; TI characterises useful sensing range in multiples of the coil diameter.

### 2. LDC1612 Frequency Conversion
$$
f_s = N_{\text{div}}\;\frac{DATA}{2^{28}}\;f_{\text{REF}}, \qquad t_{\text{conv}} = \frac{16\,RCOUNT}{f_{\text{REF}}}
$$
Klipper selects the external clock ($f_{\text{REF}}$ = `frequency`, default 12 MHz), an input divider $N_{\text{div}} = \lceil 4 f_{\max}/f_{\text{REF}} \rceil$ (`max_sensor_hz` default 5 MHz) and $RCOUNT = f_{\text{REF}}/(16 \times 400)$ for a 400 Hz sample rate.

### 3. Frequency to Height and Noise Propagation
Klipper stores a calibration table of $(f, z)$ pairs and interpolates linearly between neighbours. Frequency noise maps to height noise through the local slope, which is how the calibration routine reports it:
$$
\sigma_z = \frac{\sigma_f}{|df_s/dz|}
$$
Because $|df_s/dz|$ falls steeply with distance, the same frequency noise costs far more height resolution at large standoff.

### 4. Thermal Drift
Any temperature-induced change in $L$, $C$ or the reference clock shifts $f_s$ and is read as a height change $\Delta z = \Delta f_T/|df_s/dz|$. Klipper's optional `[temperature_probe]` compensation fits $f(T) = a + bT + cT^2$ at each calibrated height and remaps a measured frequency from the current coil temperature to the calibration temperature by interpolating between the two bracketing polynomials.

### 5. Load Cell: Bridge Output and Counts per Gram
For a single active element, $V_{\text{out}} = \tfrac{V_{ex}}{2}\,\tfrac{\Delta R}{2R + \Delta R}$; a complete load cell is specified by its sensitivity, $V_{\text{out}} = S_b\,V_{ex}\,F/F_{\text{rated}}$. With a ratiometric ADC of bipolar full scale $\pm\tfrac12 V_{ex}/G$ and $n$ bits (derivation for the HX711 input range):
$$
\text{counts} = \frac{V_{\text{out}}}{\tfrac12 V_{ex}/G}\,2^{\,n-1} = 2\,S_b\,G\,2^{\,n-1}\,\frac{F}{F_{\text{rated}}}, \qquad c_g = \frac{2\,S_b\,G\,2^{\,n-1}}{m_{\text{rated}}}
$$
Klipper measures $c_g$ empirically (`LOAD_CELL_CALIBRATE`) and converts with $F_g = (\text{counts} - \text{tare})/c_g$. Input-referred noise $e_n$ becomes $\sigma_F = e_n\,2^{\,n-1}/(\tfrac12 V_{ex}/G)/c_g$.

### 6. Tap Detection Limits
The trigger fires when $|F_g| \ge$ `trigger_force` after taring. Between samples the nozzle advances $\Delta z_s = v_p/f_{sps}$, so with contact stiffness $k_c$ (N/mm, toolhead + bed in series) the force overshoot grows as (derivation)
$$
\Delta F \approx k_c\,v_p\,(t_{\text{sample}} + t_{\text{latency}}), \qquad t_{\text{sample}} = 1/f_{sps}
$$
Klipper refines the contact height afterwards by least-squares fitting a two-segment line (constant force above contact, linear force below) to the samples of the retract move.

### 7. Repeatability Statistics (Any Probe)
`PROBE_ACCURACY` reports range $= \max z_i - \min z_i$, mean, median and the population standard deviation
$$
\sigma_z = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(z_i - \bar{z})^2}, \qquad \sigma_{\bar{z}} = \frac{\sigma_z}{\sqrt{n}}
$$
where the second expression is the standard error of an $n$-sample average for uncorrelated errors.

## Assumptions & Valid Domain

- §1 neglects the finite-Q correction to the resonant frequency and assumes a target much larger than the coil and thicker than the skin depth; bed material, coatings and magnets under a flexible plate change $M(d)$, which is why calibration is per machine.
- Klipper states eddy drift is "think microns" but gives no coefficient; no drift number is tabulated here. The −13 ppm/°C figure applies to the LDC1612 internal oscillator, which Klipper does not use.
- §5 assumes the bridge excitation equals the ADC reference (ratiometric). The counts formula is a design estimate; the calibrated `counts_per_gram` is authoritative.
- §7's $\sigma_{\bar z}$ assumes independent samples. Thermal drift, a sticking switch plunger or Z backlash produce correlated errors that averaging does not remove. Results are quantised to the Z microstep distance.
- No published repeatability figures for specific switch probes are included; use the `PROBE_ACCURACY` statistics of the actual machine.

## Simulation Notes (`printsim` / `kalico`)

- Eddy probe: simulate $z \to f_s$ with the machine's calibration table, add frequency noise, then apply the same table inversely; add a temperature-dependent frequency offset to reproduce drift between calibration and probing temperature.
- Load cell: simulate force as $k_c \cdot$ (penetration) after contact, sample it at $f_{sps}$, and trigger at `trigger_force` (default 75 g). Klipper documents that a 100 g trigger can reach about 350 g peak, that sample rates below 250 Hz require slower probing, and that an HX711 (80 SPS) should probe below 2 mm/s.
- `force_safety_limit` (default 2 kg, relative to `reference_tare_counts`) aborts the move; a tare is taken over 4/60 s before each probe to average mains-frequency noise.
- Klipper treats a `PROBE_ACCURACY` range above 0.025 mm as insufficient for bed levelling, and one Z step distance (or up to 5 µm) as normal.

## Worked Example

**LDC1612 as configured by Klipper** (12 MHz clock, defaults): $N_{\text{div}} = \lceil 4 \times 5\ \text{MHz}/12\ \text{MHz} \rceil = 2$; frequency resolution $12\times10^{6} \times 2/2^{28} = 0.0894\ \text{Hz}$ per count; $RCOUNT = 12\times10^{6}/(16 \times 400) = 1875$, $t_{\text{conv}} = 2.5\ \text{ms}$.

**Load cell on an HX711** (gain 128, $S_b = 1\ \text{mV/V}$, 5 kg rated, 24-bit):
- Counts at rated load $= 2 \times 0.001 \times 128 \times 2^{23} = 2.147\times10^{6}$, so $c_g = 429.5\ \text{counts/g}$ and the ADC saturates at about 3.9× rated load.
- Noise at 80 SPS: $90\ \text{nV}/19.53\ \text{mV} \times 2^{23} = 38.7$ counts rms $= 0.09\ \text{g}$ rms — far below the 75 g trigger, so mechanical and thermal drift, not ADC noise, limit the threshold.
- Travel per sample: 80 SPS at 2 mm/s → 25 µm; 320 SPS (HX717) at 5 mm/s → 15.6 µm; Klipper's equivalence of 500 Hz at 5 mm/s and 100 Hz at 1 mm/s is 10 µm per sample in both cases.
- Default tare window: $\lceil (4/60) \times 80 \rceil = 6$ samples (HX711) or 22 samples (HX717).

**Switch probe statistics** (Klipper's documented example, Z step distance 0.0125 mm): maximum 2.519448, minimum 2.506948 → range 0.0125 mm (one step), $\sigma_z = 0.00625$ mm; averaging $n = 5$ such samples would give $\sigma_{\bar z} = 0.0028$ mm if errors were independent.
