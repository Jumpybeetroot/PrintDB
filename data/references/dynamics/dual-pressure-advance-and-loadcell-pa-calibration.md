---
id: references/dynamics/dual-pressure-advance-and-loadcell-pa-calibration
schema_version: 1
record_type: reference
domain: dynamics
title: Dual Pressure Advance (Asymmetric Push/Pull PA) & Load-Cell / Eddy Auto-PA Calibration
summary: Asymmetric push-vs-pull pressure advance mechanics, steady-state settle mass conservation, physical origins of rise/fall PA asymmetry, and automated load-cell / eddy-flexure pulse PA calibration methods (PIRO-FALL, PIRO-AREA, PIRO-EDGE) for Klipper and Kalico.
tags:
  - pressure-advance
  - dual-pressure-advance
  - load-cell
  - eddy-current
  - klipper
  - kalico
  - extruder
  - calibration
  - printsim
verification: measured
used_by:
  - printsim
  - kalico
variables:
  - symbol: "k_{\\text{push}}"
    unit: s
    description: Linear pressure advance constant applied during extruder acceleration (speeding up)
  - symbol: "k_{\\text{pull}}"
    unit: s
    description: Linear pressure advance constant applied during extruder deceleration (slowing down)
  - symbol: "t_{\\text{settle}}"
    unit: s
    description: Cruise-phase time over which stored advance transitions from k_push * v to k_pull * v to conserve filament volume
  - symbol: "A_{\\text{rise}}, A_{\\text{fall}}"
    unit: ms
    description: Normalized post-step force-error integrals (in ms of full pressure step) after slow->fast and fast->slow transitions
  - symbol: "t_o"
    unit: s
    description: Sensor and melt-transport timing offset measured at 10% step crossing of the crispest edges
constants:
  dual_pa_settle_time_default_s: 0.200
  dual_pa_settle_time_max_s: 2.000
  dual_pa_be2_settle_step_s: 0.010
  petg_loadcell_run1_push_pa_s: 0.0578
  petg_loadcell_run1_pull_pa_s: 0.0493
  petg_loadcell_run2_push_pa_s: 0.0602
  petg_loadcell_run2_pull_pa_s: 0.0530
  pla_trinity_line_test_push_pa_s: 0.0560
  pla_trinity_line_test_pull_pa_s: 0.0500
  petg_moisture_drift_dry_pa_s: 0.0560
  petg_moisture_drift_wet_pa_s: 0.0720
  piro_auto_pa_measured_delay_s: 0.0050
  piro_pulse_fast_flow_default_mm3_per_s: 12.0
  piro_pulse_slow_flow_default_mm3_per_s: 1.8
  piro_pulse_fast_time_default_s: 0.600
  piro_pulse_slow_time_default_s: 1.000
  piro_pulse_cycles_default_count: 10
  piro_pulse_test_accel_default_mm_per_s2: 5000.0
  piro_area_integration_window_s: 0.150
  piro_edge_dip_moving_mean_window_s: 0.040
  piro_push_ramp_piece_max_s: 0.001
  piro_run42_240c_area_pa_s: 0.0659
  piro_run42_240c_area_unc_s: 0.0010
  piro_run42_240c_edge_pa_s: 0.0596
  piro_air_hx717_sample_rate_hz: 320.0
  bondtech_indx_ads131m02_sample_rate_nominal_hz: 500.0
  bondtech_indx_ads131m02_sample_rate_measured_hz: 488.0
  bondtech_indx_force_safety_limit_g: 3200.0
  bondtech_indx_trigger_force_g: 150.0
related_ids:
  - references/dynamics/pressure-advance-extruder-flow
  - references/dynamics/nonlinear-pressure-advance-kalico
  - references/dynamics/pressure-advance-compliance-benchmarks
  - references/electromechanical/bed-probe-sensor-physics
  - references/fluid_cooling/filament-drive-buckling-bowden-friction
  - components/sensors/avia-hx717
  - components/sensors/btt-eddy-coil
  - components/sensors/btt-eddy-usb
sources:
  - type: measurement
    title: "Monolith Discord — Dual pressure advance: push and pull PA for Klipper / Kalico (thread 1571828505187065866)"
    url: https://discord.com/channels/1227971059764953230/1571828505187065866
    accessed: "2026-12-06"
    notes: "Community measurements by @ONBOX_CREATIONS (PETG load-cell push/pull 0.0578/0.0493 s and 0.0602/0.0530 s; ~5 ms transport/sensor delay; PETG moisture uptake PA drift 0.056 -> 0.072 s), @naytmare1 (Trinity green PLA line-test push/pull 0.056/0.050 s), and @kridi88 (Bondtech INDX ads131m02 [load_cell_probe] config: 500 Hz nominal / 488 Hz measured, 3200 g safety limit, 150 g trigger force)."
  - type: github
    title: "VcikeyTheCoder/dual_pa — Dual pressure advance for Klipper and Kalico"
    url: https://github.com/VcikeyTheCoder/dual_pa
    accessed: "2026-12-06"
    notes: "C helper (dual_pa.c), Klipper/Kalico main host module (dual_pa.py), Kalico bleeding-edge-v2 scheduler (bleeding_edge_v2/dual_pa.py), and docs/Dual_PA.md specifying three-phase advance planning, settle_time flow trade-off, and mass conservation."
  - type: github
    title: "VcikeyTheCoder/piro-air-pa-calibrator — PIRO-EDGE / PIRO-AREA / PIRO-FALL load-cell and Eddy PA calibrator"
    url: https://github.com/VcikeyTheCoder/piro-air-pa-calibrator
    accessed: "2026-12-06"
    notes: "Automated pulse-response PA calibration (klipper/pa_loadcell/analysis.py, testrun.py, pa_auto.cfg), stationary METHOD=push Klipper-PA emulation, PIRO-TAP eddy-flexure nozzle probing, and PIRO-LC load-cell Z homing with thermal nozzle growth compensation."
  - type: github
    title: "VcikeyTheCoder/pa_line_test — Browser push/pull PA line test generator"
    url: https://vcikeythecoder.github.io/pa_line_test/
    accessed: "2026-12-06"
    notes: "Generates OrcaSlicer 3MF-derived PA line tests with adaptive bed mesh support where the left end of each bar isolates push (accel) PA and the right end isolates pull (decel) PA."
updated: "2026-12-06"
---

## Overview

Standard Klipper and Kalico linear pressure advance uses a single scalar $k_{\text{PA}}$ for both acceleration (speed-up / push) and deceleration (slow-down / pull). Community load-cell pulse measurements and split-edge PA line tests (`VcikeyTheCoder/dual_pa`, `piro-air-pa-calibrator`) repeatedly observe that the optimal acceleration constant exceeds the optimal deceleration constant ($k_{\text{push}} > k_{\text{pull}}$) by roughly $10\text{--}17\%$.

## Governing Equations

### 1. Three-Phase Dual PA Schedule & Mass Conservation
To avoid cumulative filament drift when $k_{\text{push}} \neq k_{\text{pull}}$, stored advance $a(t)$ must return to zero whenever filament speed returns to zero. `dual_pa` splits every extruding XY move into up to four sub-phases:

1. **Acceleration (push):**
   $$\frac{da}{dt} = k_{\text{push}}\,a_e$$
2. **Cruise settle:** If $a \neq k_{\text{pull}}\,v_e$ and $t_{\text{settle}} > 0$, advance ramps linearly toward $k_{\text{pull}}\,v_e$ at constant rate:
   $$\left|\frac{da}{dt}\right| = \frac{|k_{\text{push}} - k_{\text{pull}}|\,v_e}{t_{\text{settle}}}$$
   This imposes a temporary relative flow perturbation during the settle interval:
   $$\frac{\Delta Q}{Q} = -\frac{k_{\text{push}} - k_{\text{pull}}}{t_{\text{settle}}}$$
   For example, $k_{\text{push}} = 0.0578\ \text{s}$, $k_{\text{pull}} = 0.0493\ \text{s}$, and $t_{\text{settle}} = 0.20\ \text{s}$ gives $\Delta Q / Q = -4.25\%$ over $0.20\ \text{s}$ ($40\ \text{mm}$ at $200\ \text{mm/s}$).
3. **Cruise hold:** Once settled, $a(t) = k_{\text{pull}}\,v_e$.
4. **Deceleration (pull):** Starts at $a = k_{\text{pull}}\,v_e$ with slope $da/dt = -k_{\text{pull}}\,a_e$. On short moves where $t_{\text{cruise}} < t_{\text{settle}}$, the unsettled remainder $(a_{\text{end,cruise}} - k_{\text{pull}}\,v_e)$ is released as a step at deceleration onset (filtered only by `pressure_advance_smooth_time`).

### 2. Physical Origins of $k_{\text{push}} > k_{\text{pull}}$ Asymmetry
1. **Nonlinear compliance ODE asymmetry (zero-hysteresis baseline):** Integrating the Cross-WLF + Graetz compliance ODE $dx/dt = v_{\text{in}}(t) - v_{\text{out}}(x/C)$ across a finite ramp + $40\ \text{ms}$ smoothing window with linear PA already produces $k_{\text{rise}} > k_{\text{fall}}$ by $+1\text{--}5\%$ (largest for PETG at high flow where Graetz melt cooling steepens local $dF/dv$).
2. **Directional friction, gear-bite & guide backlash hysteresis:** Coulomb wall friction in the PTFE guide/heatbreak and hobbed-gear backlash oppose forward loading during push and oppose unloading during pull, widening the effective gap beyond the conservative ODE baseline.
3. **Thermal melt-zone residence lag:** After a slow leg, the melt zone is thermally soaked (lower initial viscosity); stepping up to fast flow draws cold filament core into the melt zone over residence time $\tau_{\text{res}} = V_{\text{mz}}/Q$, whereas stepping down starts from a cooler, higher-viscosity core.
4. **Polymer melt viscoelasticity & die swell:** Shear/extensional stress overshoot during step-up and finite stress-relaxation / elastic-recoil recovery during step-down introduce directional lag.

### 3. Load-Cell / Eddy-Flexure Pulse Calibration (`PIRO-EDGE` / `PIRO-AREA` / `PIRO-FALL`)
Alternating fast ($12.0\ \text{mm}^3/\text{s}$, $0.6\ \text{s}$) and slow ($1.8\ \text{mm}^3/\text{s}$, $1.0\ \text{s}$) extrusion pulses are measured at $320\ \text{Hz}$ (PIRO-AIR HX717), $500\ \text{Hz}$ (Bondtech INDX ADS131M02), or raw I2C frequency shift (BTT Eddy LDC1612 watching hotend-mount flexure). A linear baseline joining pre-pulse and post-pulse slow levels cancels slow thermal/load-cell drift (after OznLab / KAPAT).

- **Normalized edge error integrals** (in ms of full step $\Delta F = F_{\text{fast}} - \tfrac{1}{2}(F_{\text{slow,pre}} + F_{\text{slow,post}})$ over $w = 0.150\ \text{s}$):
  $$A_{\text{rise}} = \frac{1000}{\Delta F}\int_{t_{\text{up}}}^{t_{\text{up}}+w} \!\big(F(t) - F_{\text{fast}}\big)\,dt, \qquad A_{\text{fall}} = -\frac{1000}{\Delta F}\int_{t_{\text{dn}}}^{t_{\text{dn}}+w} \!\big(F(t) - F_{\text{slow,post}}\big)\,dt$$
  Negative values indicate pressure lag (too little PA); positive values indicate overshoot/undershoot (too much PA).
- **PIRO-FALL (default):** Linear zero-crossing of $A_{\text{fall}}(k_{\text{PA}}) = 0$.
- **PIRO-AREA:** Linear zero-crossing of $A_{\text{rise}}(k_{\text{PA}}) + A_{\text{fall}}(k_{\text{PA}}) = 0$.
- **PIRO-EDGE:** Highest $k_{\text{PA}}$ before the deepest $40\ \text{ms}$ moving-mean post-deceleration dip exceeds the noise floor $\max\!\big(0.03,\; 4\sigma / (\sqrt{n_{\text{win}} N}\,|\Delta F|),\; 1.3\,|\text{dip}(0)| + 0.01\big)$.
- **Stationary Klipper-PA emulation (`METHOD=push`):** Sets Klipper PA to $10^{-6}\ \text{s}$ (keeping the smoothing window active) and queues $1\ \text{ms}$ piecewise extrude-only moves tracking unsmoothed $x(t) + k_{\text{PA}} v(t)$, eliminating XY gantry inertia coupling into the load cell.
- **Timing offset (`timing_offset`):** Median $10\%$ step-crossing time $t_{10}$ across the crispest third of PA runs estimates sensor + melt transport delay ($\approx 5\ \text{ms}$ measured).

## Community Measurements

| Setup / Filament | Metric | Measured Value | Source |
| :--- | :--- | :--- | :--- |
| PIRO-AIR (HX717, 320 Hz), PETG run 1 | Load-cell push / pull PA | `0.0578 s` / `0.0493 s` (+17.2% gap) | Monolith thread msg `1571828505187065866` |
| PIRO-AIR, PETG run 2 | Auto-PA push / pull vs line test | `0.0602 s` / `0.0530 s` (line: `0.060` / `0.050–0.055 s`) | Monolith thread msgs `1571859226337353729`, `1571860072747896856` |
| PIRO-AIR, Run 42 @ 240 °C (`12.0`/`1.8 mm³/s`, 40 ms smooth) | PIRO-AREA vs PIRO-EDGE | `0.0659 ± 0.0010 s` ($R^2=0.985$) vs `0.0596 s` | `piro-air-pa-calibrator/README.md`, `docs/images/how.png` |
| PIRO-AIR, PETG moisture uptake | Single PA drift (dry -> humid) | `0.056 s` -> `0.072 s` (+28.6%) | Monolith thread msg `1575903899251118161` |
| Trinity toolhead (`@naytmare1`), opaque green PLA | Line-test push / pull PA | `0.056 s` / `0.050 s` (+12.0% gap) | Monolith thread msg `1573777264703705172` |
| PIRO-AIR load-cell auto-PA | Sensor + transport delay $t_o$ | `~0.005 s` (`5 ms`) | Monolith thread msg `1574258937455317055` |
| Bondtech INDX (`@kridi88`) | `[load_cell_probe]` `ads131m02` telemetry | `500 Hz` nominal (`488/s` actual), `3200 g` safety, `150 g` trigger | Monolith thread msgs `1575887480735932468`, `1575890749269217371` |

## Assumptions, Limitations & Implementation Notes (`printsim` / `kalico`)

- **Controlled print-quality validation still pending:** In the Monolith thread, tester `@naytmare1` reported visual differences between dual PA and well-tuned single PA on calibration cubes were subtle to indistinguishable; a controlled multi-object single-plate A/B comparison remained open as of 2026-12-06.
- **Short-line caveat & nonlinear PA interaction:** `dual_pa` only supports linear PA (`pressure_advance_model: linear`) and dumps unsettled excess advance at deceleration onset when $t_{\text{cruise}} < t_{\text{settle}}$. On machines with strong shear-thinning curvature, Kalico's nonlinear PA (`tanh`/`recipr`) + `pressure_advance_time_offset` already addresses speed-dependent advance without imposing a steady-state cruise flow error.
- **Kalico `bleeding-edge-v2` C-helper memory-leak warning (`kin_extruder.c`):** `bleeding_edge_v2/dual_pa.py` calls `extruder_set_pressure_advance()` on every accel/decel and every `10 ms` of settle. In Kalico `klippy/chelper/kin_extruder.c`, the cleanup loop unlinks expired `struct pressure_advance_params` nodes (`list_del(&first_pa->node)`) without calling `free(first_pa)` and recomputes `extruder_note_generation_time()` / `init_smoother()` on every call. Any high-frequency per-move PA scheduler on Kalico must first fix the missing `free(first_pa)` (and avoid redundant `init_smoother()` when `time_offset` is unchanged).
- **Load-cell force vs nozzle outflow bias:** Integrating force error $F(t) - F_{\text{target}}$ from ramp midpoint yields a ~3–6% higher zero-crossing than integrating actual nozzle outflow error $Q_{\text{out}}(t) - Q_{\text{nom}}(t)$ on nonlinear Cross-WLF/Graetz hotends, and force-at-extruder can include guide/heatbreak friction absent from true melt pressure.
