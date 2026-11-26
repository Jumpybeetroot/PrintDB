---
id: references/thermal/heater-control-pid-autotune-mpc
schema_version: 1
record_type: reference
domain: thermal
title: Heater Control Algorithms as Implemented — Klipper PID, Relay Autotune, Bang-Bang & Kalico Velocity PID / Dual-Loop / MPC
summary: Exact discrete-time forms of the Klipper and Kalico heater controllers read from source — positional PID with clamped integrator and smooth_time derivative filter, Astrom-Hagglund relay autotune with Ziegler-Nichols constants, watermark bang-bang, Kalico velocity-form PID, min-select dual-loop PID, and the three-state MPC observer/controller with its calibration identities.
tags:
  - thermal
  - pid
  - mpc
  - autotune
  - ziegler-nichols
  - relay-method
  - heater
  - klipper
  - kalico
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "T_k, T^{*}"
    unit: degC
    description: Temperature sample k from the sensor and the target temperature
  - symbol: "\\Delta t_k"
    unit: s
    description: Time between consecutive temperature samples (sensor report interval)
  - symbol: "K_p, K_i, K_d"
    unit: 1/K, 1/(K*s), s/K
    description: Internal PID gains in duty-fraction units (config pid_Kp, pid_Ki, pid_Kd divided by 255)
  - symbol: "u_k"
    unit: dimensionless
    description: Heater PWM duty fraction, clamped to [0, max_power]
  - symbol: "t_s"
    unit: s
    description: smooth_time, the derivative and reported-temperature smoothing time (default 1.0 s)
  - symbol: "K_u, T_u"
    unit: 1/K, s
    description: Ultimate gain and ultimate period identified by the relay test
  - symbol: "C_b"
    unit: J/K
    description: MPC block_heat_capacity
  - symbol: "h_a"
    unit: W/K
    description: MPC ambient_transfer (optionally a fan-speed lookup table, fan_ambient_transfer)
  - symbol: "s"
    unit: 1/s
    description: MPC sensor_responsiveness (inverse sensor lag time constant, documented as K/s/K)
  - symbol: "c_f"
    unit: J/(mm*K)
    description: Filament heat capacity per millimetre of filament length (pi r^2 rho c_p)
  - symbol: "v_e"
    unit: mm/s
    description: Extruder filament feed speed taken from the step history
  - symbol: "T_b, T_s, T_a"
    unit: degC
    description: MPC modelled block, sensor, and ambient temperature states
constants:
  pid_param_base_count: 255
  klipper_smooth_time_default_s: 1.0
  klipper_bang_bang_max_delta_default_c: 2.0
  klipper_pid_settle_delta_c: 1.0
  klipper_pid_settle_slope_c_per_s: 0.1
  klipper_tune_pid_delta_c: 2.5
  klipper_autotune_peak_count: 12
  kalico_tune_pid_delta_c: 5.0
  zn_kp_over_ku_ratio: 0.6
  zn_ti_over_tu_ratio: 0.5
  zn_td_over_tu_ratio: 0.125
  mpc_target_reach_time_default_s: 2.0
  mpc_smoothing_default_ratio: 0.83
  mpc_min_ambient_change_default_c_per_s: 1.0
  mpc_steady_state_rate_default_c_per_s: 0.5
  mpc_maximum_retract_default_mm: 2.0
  mpc_filament_density_default_g_per_cm3: 1.2
  mpc_filament_heat_capacity_default_j_per_gk: 1.8
related_ids:
  - references/thermal/hotend-lumped-thermal-model
  - references/thermal/heated-bed-thermal-model
  - references/thermal/thermal-properties-vs-temperature-pvt
  - components/sensors/atc-semitec-104nt-4
  - components/hotends/phaetus-rapido-2-hf
  - components/hotends/e3d-revo-voron
  - references/electromechanical/heater-power-electronics
  - references/electromechanical/temperature-sensor-signal-chain
sources:
  - type: github
    title: Klipper klippy/extras/heaters.py (Heater, ControlBangBang, ControlPID)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/heaters.py
    accessed: "2026-11-26"
    notes: PID_PARAM_BASE = 255, smooth_time default 1.0, max_delta default 2.0, PID_SETTLE_DELTA = 1.0, PID_SETTLE_SLOPE = 0.1; ControlPID.temperature_update gives the discrete law in section 1.
  - type: github
    title: Klipper klippy/extras/pid_calibrate.py (ControlAutoTune)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/pid_calibrate.py
    accessed: "2026-11-26"
    notes: TUNE_PID_DELTA = 2.5, 12 peaks, calc_pid() with Ku = 4*(0.5*max_power)/(pi*amplitude), Ti = 0.5 Tu, Td = 0.125 Tu, Kp = 0.6 Ku * 255.
  - type: github
    title: Klipper klippy/extras/adc_temperature.py (thermistor sampling)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/adc_temperature.py
    accessed: "2026-11-26"
    notes: REPORT_TIME = 0.300 s — the sample interval at which ADC-thermistor heaters run their control law.
  - type: github
    title: Kalico klippy/extras/heaters.py (ControlPID, ControlVelocityPID, ControlDualLoopPID, MPC profile defaults)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/heaters.py
    accessed: "2026-11-26"
    notes: Velocity-form and dual-loop update laws; MPC defaults target_reach_time 2.0, smoothing 0.83, min_ambient_change 1.0, steady_state_rate 0.5.
  - type: github
    title: Kalico klippy/extras/control_mpc.py (ControlMPC, MpcCalibrate)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/control_mpc.py
    accessed: "2026-11-26"
    notes: temperature_update() predict/correct/output steps and process_first_pass()/process_second_pass() identification formulas.
  - type: github
    title: Kalico klippy/extras/pid_calibrate.py (adaptive relay autotune)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/extras/pid_calibrate.py
    accessed: "2026-11-26"
    notes: TUNE_PID_DELTA = 5.0, TUNE_PID_SAMPLES = 3, set_power() relay-bias update, calc_pid() and logged Cohen-Coon constants.
  - type: github
    title: Kalico docs/MPC.md — Model Predictive Control
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/docs/MPC.md
    accessed: "2026-11-26"
    notes: Parameter meanings and units, calibration procedure, example calibrated values (block_heat_capacity 22.3110 J/K, sensor_responsiveness 0.0998635, ambient_transfer 0.155082 W/K, fan_ambient_transfer 0.155082/0.20156/0.216441).
  - type: github
    title: Kalico docs/PID.md — PID calibration and positional vs velocity algorithms
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/docs/PID.md
    accessed: "2026-11-26"
    notes: Attributes the adaptive relay test to Taysom & Sorensen (2019) and the relay method to Astrom & Hagglund (1984).
  - type: github
    title: Marlin Marlin/src/module/temperature.cpp (MPC autotune, for comparison)
    url: https://raw.githubusercontent.com/MarlinFirmware/Marlin/bugfix-2.1.x/Marlin/src/module/temperature.cpp
    accessed: "2026-11-26"
    notes: Origin of the three-point asymptote and differential identification formulas that Kalico ports.
updated: "2026-11-26"
---

## Overview

`references/thermal/hotend-lumped-thermal-model` gives the *plant* (the lumped energy balance). This record gives the *controllers* exactly as coded, so that `printsim` can close the loop with the same arithmetic the firmware uses. All laws run once per temperature sample (the sensor report interval, typically 0.3 s for ADC thermistors), not at a fixed control rate; every law below therefore carries the measured $\Delta t_k$ explicitly.

## Governing Equations

### 1. Klipper / Kalico Positional PID (`control: pid`)
Config gains are scaled by 255: $K_p = \texttt{pid\_Kp}/255$, and likewise $K_i$, $K_d$. With error $e_k = T^{*} - T_k$:

$$
\dot T_k = \begin{cases} \dfrac{T_k - T_{k-1}}{\Delta t_k}, & \Delta t_k \ge t_s \\[2ex] \dfrac{\dot T_{k-1}\,(t_s - \Delta t_k) + (T_k - T_{k-1})}{t_s}, & \Delta t_k < t_s \end{cases}
$$
$$
I_k = \operatorname{clamp}\!\left(I_{k-1} + e_k\,\Delta t_k,\; 0,\; \frac{u_{\max}}{K_i}\right), \qquad u^{\text{raw}}_k = K_p e_k + K_i I_k - K_d \dot T_k, \qquad u_k = \operatorname{clamp}(u^{\text{raw}}_k, 0, u_{\max})
$$

- The derivative acts on the measurement (no setpoint kick) and is a first-order low-pass with time constant $t_s$ (`smooth_time`): the second branch is $\dot T_k = (1-a)\dot T_{k-1} + a\,(T_k - T_{k-1})/\Delta t_k$ with $a = \Delta t_k / t_s$.
- Anti-windup is twofold: the integral is clamped to $[0, u_{\max}/K_i]$ (so $K_i I \le u_{\max}$ and never negative), and $I_k$ is **only stored when the output is not saturated** ($u^{\text{raw}}_k = u_k$).
- The reported temperature is separately smoothed: $\bar T \mathrel{+}= (T_k - \bar T)\,\min(\Delta t_k/t_s, 1)$. A heater is "settled" when $|T^{*} - \bar T| \le 1$ and $|\dot T| \le 0.1\ \text{K/s}$.

### 2. Bang-Bang (`control: watermark`)
Heater fully on when $T_k \le T^{*} - \delta$, fully off when $T_k \ge T^{*} + \delta$, otherwise unchanged; $\delta = $ `max_delta` (default 2.0 K).

### 3. Relay Autotune (`PID_CALIBRATE`) — Åström–Hägglund + Ziegler–Nichols
Klipper switches the heater between 0 and $u_{\max}$ with a one-sided hysteresis band: off when $T \ge T_{\text{cal}}$, on again when $T \le T_{\text{cal}} - 2.5$. It records 12 turning points. With peak-to-peak temperature swing $\Delta T_{pp}$ and same-sign peak spacing $T_u$:

$$
K_u = \frac{4\,(u_{\max}/2)}{\pi\,(\Delta T_{pp}/2)}, \qquad K_p = 0.6\,K_u, \quad T_i = 0.5\,T_u, \quad T_d = 0.125\,T_u, \qquad K_i = \frac{K_p}{T_i}, \quad K_d = K_p T_d
$$

(reported multiplied by 255). The cycle used is the one with the median period among peaks 4–11.

Kalico replaces the fixed relay with an **adaptive relay** (credited in its docs to Taysom & Sorensen): band $T_{\text{cal}} \pm 2.5$, and after each low/high peak pair the relay "on" level is re-biased to make the oscillation symmetric about the target,

$$
u_{\text{on}} \leftarrow \min\!\left(u_{\max},\; 2\,u_{\text{on}}\,\frac{T_{\text{cal}} - T_{\text{low}}}{T_{\text{high}} - T_{\text{low}}}\right),
$$

until the last four $u_{\text{on}}$ values agree within `TOLERANCE`. It then averages the last three cycles and applies the same Ziegler–Nichols constants, but computes $K_u = 4\,\bar u_{\text{on}} / (\pi\,\Delta T_{pp}/2)$ — the **full** relay level rather than Klipper's half level (see Assumptions).

### 4. Kalico Velocity-Form PID (`control: pid_v`)
The controller integrates *increments* of duty. With $n_k = \max(1, t_s/\Delta t_k)$:

$$
d_{1,k} = \frac{(n_k-1)\,d_{1,k-1} + (T_k - T_{k-1})}{n_k}, \qquad d_{2,k} = \frac{(n_k-1)\,d_{2,k-1} + \dfrac{T_k - 2T_{k-1} + T_{k-2}}{\Delta t_k}}{n_k}
$$
$$
u_k = \operatorname{clamp}\!\left(u_{k-1} - K_p\,d_{1,k} + K_i\,e_k\,\Delta t_k - K_d\,d_{2,k},\; 0,\; u_{\max}\right)
$$

Both P and D act on the measurement. Because the accumulated quantity is the clamped output itself, there is no separate integrator to wind up.

### 5. Kalico Dual-Loop PID (`control: dual_loop_pid`)
Two positional PIDs (section 1) run in parallel: a primary loop on the surface sensor against $T^{*}$ and a secondary loop on the heater-element sensor against the fixed `inner_target_temp`. The applied output is $u_k = \operatorname{clamp}(\min(u^{\text{raw}}_{\text{pri}}, u^{\text{raw}}_{\text{sec}}), 0, u_{\max})$; a loop whose raw output differs from the applied output has its integrator update discarded. This is an override (min-select) limiter, not a cascade in which the outer loop commands the inner setpoint.

### 6. Kalico MPC (`control: mpc`)
States $T_b$ (block), $T_s$ (sensor), $T_a$ (ambient). Each sample (if $\Delta t \notin [0, 1]$ s it is replaced by 0.1 s):

**Predict** with the previously applied power $P_{k-1}$:
$$
T_b \mathrel{+}= \frac{\bigl[P_{k-1} - h_a (T_b - T_a) - v_e c_f (T_b - T_a)\bigr]\Delta t}{C_b}, \qquad T_s \mathrel{+}= s\,(T_b - T_s)\,\Delta t
$$
**Correct** both states by the same amount using the measurement $T_k$:
$$
\lambda = 1 - (1 - \sigma)^{\Delta t}, \qquad \varepsilon = \lambda\,(T_k - T_s), \qquad T_b \mathrel{+}= \varepsilon, \quad T_s \mathrel{+}= \varepsilon
$$
with $\sigma$ = `smoothing`. When the model is near steady state the residual is also pushed into the ambient estimate, $T_a \mathrel{+}= \pm\max(|\varepsilon|, r_{\min}\Delta t)$ with $r_{\min}$ = `min_ambient_change`.

**Output**: the power that would close the block error in `target_reach_time` $t_r$ plus feed-forward of both losses,
$$
P_k = \operatorname{clamp}\!\left(\frac{(T^{*} - T_b)\,C_b}{t_r} + h_a (T_b - T_a) + v_e c_f (T_b - T_{\text{fil}}),\; 0,\; u_{\max} P_{\text{heater}}\right), \qquad u_k = \frac{P_k}{P_{\text{heater}}}
$$
$$
c_f = \frac{\pi (d_f/2)^2}{1000}\,\rho_f\,c_{p,f} \quad [\text{mm}^2 \cdot \text{g/cm}^3 \cdot \text{J/(g K)} \to \text{J/(mm K)}]
$$
$h_a$ is linearly interpolated over the `fan_ambient_transfer` list (equally spaced fan-speed breakpoints from 0 to 1) when a `cooling_fan` is configured. Despite the name this is a one-step model-inversion (deadbeat-style) law with an observer, not a receding-horizon optimiser.

### 7. MPC Parameter Identification (`MPC_CALIBRATE`)
1. Settle at ambient → $T_{\text{amb}}$. 2. Full-power heat-up to the target (default 200 °C; 90 °C for `heater_bed`), logging $T(t)$. 3. Hold with the provisional model and measure average holding power $\bar P_j$ at each fan breakpoint.

From three equally spaced samples $T_1, T_2, T_3$ (spacing $\Delta t$) above the threshold temperature, the first-order asymptote and block rate are
$$
T_\infty = \frac{T_2^2 - T_1 T_3}{2T_2 - T_1 - T_3}, \qquad b = -\frac{1}{\Delta t}\ln\frac{T_2 - T_\infty}{T_1 - T_\infty}
$$
Default ("differential") estimates: $C_b = P_{\text{heater}} / \dot T_{\max}$ from the steepest part of the heat-up, and $h_a = \bar P_0 / (T_{\text{hold}} - T_{\text{amb}})$, `fan_ambient_transfer`$_j = \bar P_j / (T_{\text{hold}} - T_{\text{amb}})$ from the hold test. With `USE_DELTA` the analytic set is used instead: $C_b = h_a / b$ and $s = b \big/ \bigl[1 - (T_{\text{start}} - T_\infty)\,e^{-b t_1}/(T_1 - T_\infty)\bigr]$.

## Assumptions & Valid Domain

- All controllers assume a constant-resistance heater so that duty ∝ power. For PTC heaters Kalico's docs recommend setting `heater_power` to the power at printing temperature.
- Ziegler–Nichols "classic" constants target quarter-amplitude damping and typically overshoot on a first-order-plus-dead-time hotend; that is the positional controller's documented behaviour, not a tuning fault.
- Relay-gain discrepancy: for a relay switching between 0 and $d$ the describing-function amplitude is $d/2$, which is what Klipper uses. Kalico's `calc_pid` uses $d$ itself, so for the same oscillation it returns gains twice Klipper's. This is reported as read from the source, not as a recommendation.
- Kalico source quirks worth mirroring only if bit-exact emulation is needed: (a) the ambient-adaptation gate tests `0 < last_power < 1.0` with `last_power` in watts; (b) the differential-method sensor estimate is coded as $\dot T_{\max} / (\dot T_{\max} t_f + T_{\text{amb}} - t_f)$, whereas Marlin's original uses the *temperature* at the fastest point, $\dot T_{\max} / (\dot T_{\max} t_f + T_{\text{amb}} - T_f)$, which is the form that follows from a pure-lag sensor model.
- The MPC predict step uses $(T_b - T_a)$ for the filament term while the output step uses $(T_b - T_{\text{fil}})$; they coincide unless `FILAMENT_TEMP` is set to a sensor or fixed value.

## Simulation Notes (`printsim` / `kalico`)

- Drive the plant of `references/thermal/hotend-lumped-thermal-model` with $P = u_k P_{\text{heater}}$ held over each sample, plus a first-order sensor lag $1/s$; this is exactly the model the MPC observer assumes, so MPC calibration outputs ($C_b$, $h_a$, $s$) can be used directly as plant parameters.
- Convert slicer flow to feed speed with $v_e = \dot V / (\pi d_f^2/4)$ before applying $c_f$.
- For PID emulation keep the 255 scaling: a config `pid_Kp = 22.2` means $K_p = 0.0871$ duty/K.

## Worked Example

**Autotune.** Relay test at $u_{\max} = 1$ gives $\Delta T_{pp} = 6.0\ \text{K}$ and $T_u = 20\ \text{s}$. Klipper: $K_u = 4(0.5)/(\pi \cdot 3.0) = 0.2122\ \text{K}^{-1}$; reported `pid_Kp` $= 0.6 \times 0.2122 \times 255 = 32.47$, `pid_Ki` $= 32.47 / 10 = 3.247$, `pid_Kd` $= 32.47 \times 2.5 = 81.17$. Internally $K_i = 0.01273$, so the integrator clamp is $u_{\max}/K_i = 78.5\ \text{K·s}$. With $\Delta t = 0.3\ \text{s}$ and $t_s = 1\ \text{s}$ the derivative filter coefficient is $a = 0.3$.

**MPC.** Using the calibrated example from Kalico's docs ($C_b = 22.311\ \text{J/K}$, $h_a = 0.155082\ \text{W/K}$, $s = 0.0998635\ \text{s}^{-1}$): block time constant $C_b/h_a = 143.9\ \text{s}$, sensor lag $1/s = 10.0\ \text{s}$. Default filament ($d_f = 1.75$ mm, $\rho_f = 1.2$, $c_{p,f} = 1.8$): $c_f = \pi (0.875)^2/1000 \times 1.2 \times 1.8 = 5.195 \times 10^{-3}\ \text{J/(mm·K)}$. At $T_b = 250$ °C, $T_a = 25$ °C and 20 mm³/s ($v_e = 20/2.405 = 8.315$ mm/s): ambient loss $= 225 \times 0.155082 = 34.9\ \text{W}$ (48.7 W at 100 % fan with 0.216441 W/K), filament loss $= 225 \times 8.315 \times 0.005195 = 9.72\ \text{W}$. A 5 K block deficit adds $5 \times 22.311 / 2.0 = 55.8\ \text{W}$, so the request is $100.4\ \text{W}$ and saturates any heater below that rating. The observer gain per 0.3 s sample is $\lambda = 1 - 0.17^{0.3} = 0.412$.
