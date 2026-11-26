---
id: references/dynamics/nonlinear-pressure-advance-kalico
schema_version: 1
record_type: reference
domain: dynamics
title: Kalico Nonlinear Pressure Advance (tanh / recipr Models) as Implemented on bleeding-edge-v2
summary: The advance functions, parameters, config and G-code names, velocity smoothing kernel, time offset and exclusion rules of Kalico's nonlinear pressure advance, taken from the bleeding-edge-v2 source, with the low-speed gain, saturation behaviour and extruder speed and acceleration demand that follow from them.
tags:
  - pressure-advance
  - nonlinear-pressure-advance
  - kalico
  - extruder
  - bleeding-edge
  - smoothing
  - printsim
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "e(t)"
    unit: mm
    description: Nominal extruder (filament) position, after input-shaper pulses when extruder synchronisation is enabled
  - symbol: "v_s(t)"
    unit: mm/s
    description: Smoothed nominal filament velocity fed to the advance function
  - symbol: "A(v_s)"
    unit: mm
    description: Advance, the distance the commanded position leads the nominal position
  - symbol: "a_{\\text{lin}}"
    unit: s
    description: Config linear_advance, slope of the advance at high filament speed
  - symbol: "b"
    unit: mm
    description: Config nonlinear_offset, the advance added by the saturating term at high speed
  - symbol: "v_l"
    unit: mm/s
    description: Config linearization_velocity, filament speed scale of the saturating term
  - symbol: "T_s"
    unit: s
    description: Config pressure_advance_smooth_time, full width of the velocity smoothing window
  - symbol: "t_o"
    unit: s
    description: Config pressure_advance_time_offset; positive values make the extruder act earlier
constants:
  pressure_advance_smooth_time_default_s: 0.040
  pressure_advance_smooth_time_max_default_s: 0.200
  pressure_advance_time_offset_min_s: -0.2
  pressure_advance_time_offset_max_s: 0.2
  tuning_start_smooth_time_s: 0.02
  tuning_start_linearization_velocity_mm_per_s: 1
  sv06_plus_example_nonlinear_offset_mm: 0.120
  sv06_plus_example_linear_advance_s: 0.017
  sv06_plus_example_time_offset_s: 0.0018
related_ids:
  - references/dynamics/pressure-advance-extruder-flow
  - references/dynamics/input-shapers-multi-hump-smooth-extruder-sync
  - references/fluid_cooling/bead-geometry-volumetric-flow
  - references/fluid_cooling/filament-drive-buckling-bowden-friction
  - references/kinematics/klipper-step-generation-compression
  - components/extruders/voron-clockwork-2
  - components/motors/ldo-36sth20-1004ahg
sources:
  - type: github
    title: Kalico klippy/chelper/kin_extruder.c (KalicoCrew/kalico, branch bleeding-edge-v2)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/klippy/chelper/kin_extruder.c
    accessed: "2026-11-26"
    notes: pressure_advance_linear_model_func, pressure_advance_tanh_model_func and pressure_advance_recipr_model_func; pa_smoother_coeffs {15/8, 0, -15, 0, 30}; extruder_calc_position (time offset, nominal or shaped position plus smoothed velocity, no advance when the smoothed velocity is not positive); can_pressure_advance test on the x and y move ratios; pa_model_integrate blending between successive parameter sets.
  - type: github
    title: Kalico klippy/kinematics/extruder.py (KalicoCrew/kalico, branch bleeding-edge-v2)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/klippy/kinematics/extruder.py
    accessed: "2026-11-26"
    notes: Config names, defaults and limits (pressure_advance_model linear/tanh/recipr with default linear, linear_advance, nonlinear_offset, linearization_velocity, pressure_advance_smooth_time 0.040, pressure_advance_time_offset within +/-0.2); SET_PRESSURE_ADVANCE parameters MODEL, ADVANCE, OFFSET, VELOCITY, TIME_OFFSET, SMOOTH_TIME; ExtruderSmoother coefficients [15/8, 0, -15, 0, 30]; extrude-only moves queued on the z ratio so that no advance applies.
  - type: github
    title: Kalico klippy/chelper/integrate.c (KalicoCrew/kalico, branch bleeding-edge-v2)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/klippy/chelper/integrate.c
    accessed: "2026-11-26"
    notes: init_smoother scales coefficient a[i] by (1/t_sm)^(i+1), sets the half width to t_sm/2 and normalises the window to unit area; integrate_velocity forms the weighted velocity integral.
  - type: github
    title: Kalico klippy/extras/danger_options.py (KalicoCrew/kalico, branch bleeding-edge-v2)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/klippy/extras/danger_options.py
    accessed: "2026-11-26"
    notes: override_pressure_advance_smooth_time_max default 0.200 s, the upper limit applied to pressure_advance_smooth_time and SMOOTH_TIME.
  - type: github
    title: Kalico docs/Nonlinear_Pressure_Advance.md (KalicoCrew/kalico, branch bleeding-edge-v2)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/docs/Nonlinear_Pressure_Advance.md
    accessed: "2026-11-26"
    notes: Physical motivation (buckling, melt-zone non-linearity, transport delay), roles of the three parameters and their interaction, recommendation of recipr for easier tuning while the written procedure starts from tanh, starting values (linearization_velocity 1, or 2 to 3 for Bowden; smooth time 0.02), SV06 Plus example values at 150 mm/s and 5000 mm/s^2.
  - type: github
    title: Kalico docs/Bleeding_Edge.md, section Nonlinear Pressure Advance (KalicoCrew/kalico, branch bleeding-edge-v2)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/bleeding-edge-v2/docs/Bleeding_Edge.md
    accessed: "2026-11-26"
    notes: Feature summary - advantages (print quality, settings less dependent on speed and acceleration) and considerations (slower tuning, possible extruder skipping on very fast printers).
updated: "2026-11-26"
---

## Overview

Linear pressure advance (`references/dynamics/pressure-advance-extruder-flow`) leads the extruder by an amount proportional to filament speed. Kalico's `bleeding-edge-v2` branch lets that lead be a saturating function of speed instead: it rises steeply at low filament speed and continues with a shallower linear slope. The stated motivation is that filament buckling and the melt zone do not behave as a linear spring, so a single constant that suits fast corners under-compensates slow features such as seams and overhangs. This file documents what the code computes; it does not derive the functions from melt physics, and neither does the upstream documentation.

## Governing Equations

### 1. Commanded Position
With $t' = t + t_o$:
$$
e_{\text{cmd}}(t) = e(t') + A\big(v_s(t')\big) \quad \text{if } v_s(t') > 0, \qquad e_{\text{cmd}}(t) = e(t') \quad \text{otherwise}
$$
Only the velocity is smoothed; the position term is the nominal (or input-shaped) position itself.

### 2. Advance Functions
Selected by `pressure_advance_model`:
$$
\texttt{linear:}\quad A(v) = k_{\text{PA}}\,v
$$
$$
\texttt{tanh:}\quad A(v) = a_{\text{lin}}\,v + b\,\tanh\!\left(\frac{v}{v_l}\right)
$$
$$
\texttt{recipr:}\quad A(v) = a_{\text{lin}}\,v + b\left(1 - \frac{1}{1 + v/v_l}\right) = a_{\text{lin}}\,v + \frac{b\,v}{v + v_l}
$$
The saturating term is skipped when $b = 0$.

### 3. Velocity Smoothing Window
Polynomial coefficients $\{15/8,\ 0,\ -15,\ 0,\ 30\}$ in $x = \tau/T_s$ give the unit-area window
$$
w(\tau) = \frac{1}{T_s}\left(\frac{15}{8} - 15x^2 + 30x^4\right) = \frac{30}{T_s}\left(\frac14 - x^2\right)^2, \quad |x| \le \tfrac12, \qquad v_s(t) = \int_{-T_s/2}^{T_s/2} \dot e(t - \tau)\,w(\tau)\,d\tau
$$
It and its first derivative vanish at both ends. When extruder input-shaper synchronisation is active the same integral is summed over the shaper pulses of each axis.

### 4. Derived Properties (Derivation)
$$
A'(v) = a_{\text{lin}} + \frac{b}{v_l}\operatorname{sech}^2\frac{v}{v_l} \ \ (\texttt{tanh}), \qquad A'(v) = a_{\text{lin}} + \frac{b\,v_l}{(v + v_l)^2} \ \ (\texttt{recipr})
$$
Both start with slope $a_{\text{lin}} + b/v_l$ at $v = 0$ and tend to the line $a_{\text{lin}}v + b$. The `tanh` term reaches 76 % of $b$ at $v = v_l$ and 96 % at $2v_l$; the `recipr` term reaches 50 % at $v_l$ and 90 % at $9v_l$. The equivalent linear constant at a given speed is $A(v)/v$. The extruder velocity command is
$$
\dot e_{\text{cmd}} = \dot e + A'(v_s)\,\dot v_s
$$
so the low-speed slope, not $a_{\text{lin}}$, sets the peak extruder speed and acceleration.

## Assumptions & Valid Domain

- **Configuration:** `pressure_advance_model` (`linear`, `tanh`, `recipr`; default `linear`); `linear_advance` and `nonlinear_offset` (default 0, not negative); `linearization_velocity` (required and positive whenever `nonlinear_offset` is non-zero); `pressure_advance_smooth_time` (default 0.040 s, positive, at most `override_pressure_advance_smooth_time_max` = 0.200 s by default); `pressure_advance_time_offset` (default 0, within ±0.2 s). The `linear` model keeps the `pressure_advance` option.
- **G-code:** `SET_PRESSURE_ADVANCE` with `MODEL=`, `ADVANCE=` (`pressure_advance` or `linear_advance`), `OFFSET=`, `VELOCITY=`, `TIME_OFFSET=`, `SMOOTH_TIME=`.
- **No advance** is applied to extrude-only moves (retractions, purges), to moves without an X or Y component, or whenever the smoothed filament velocity is zero or negative.
- A parameter change is blended into the previous set with the same polynomial window over the step-generation look-around time, so it does not step the extruder position.
- `references/dynamics/pressure-advance-extruder-flow` describes a triangular smoothing kernel applied to the advanced position; this branch instead smooths only the velocity, with the polynomial window of Section 3.
- The feature is specific to `bleeding-edge-v2`. The parameters interact (the linear term adds advance at low speed, the offset adds advance at high speed), so they are tuned iteratively; upstream recommends `recipr` for independence of the low- and high-speed settings, while its written procedure uses `tanh`.

## Simulation Notes (`printsim` / `kalico`)

- Reproduce the model as Section 1 with the window of Section 3; replacing the window with a triangle or smoothing the position as well gives a different extruder trajectory at corners.
- Check extruder limits with $A'(0) = a_{\text{lin}} + b/v_l$ rather than with $a_{\text{lin}}$. A small `linearization_velocity` multiplies the acceleration demand; the upstream guide raises it to 2–3 mm/s for Bowden machines for that reason and warns of skipped steps on very fast printers.
- A positive `pressure_advance_time_offset` shifts the whole extruder trajectory earlier and is tuned after the advance parameters; it addresses the transport delay that no choice of $A$ can.
- For a plant model, $A(v)$ plays the role of the steady filament compression as a function of flow (inference from Section 1): a simulated hotend whose static compression curve equals $A$ is exactly compensated in steady state, and any other curve leaves a speed-dependent residual.

## Worked Example

Upstream SV06 Plus tuning result (model `tanh` as in the upstream procedure, $a_{\text{lin}} = 0.017$ s, $b = 0.120$ mm, $v_l = 1$ mm/s, $T_s = 0.02$ s, $t_o = 0.0018$ s, 150 mm/s, 5000 mm/s²; initial linear value 0.04 s) applied to 1.75 mm filament (`components/extruders/voron-clockwork-2`, `filament_diameter_mm` 1.75, area 2.405 mm²) and an assumed 0.45 × 0.2 mm bead (see `references/fluid_cooling/bead-geometry-volumetric-flow`). Recomputed in Python; the transient figures come from numerically convolving a 0 → 150 mm/s ramp with the window, without input-shaper pulses.
- **Filament speeds:** extrusion ratio $0.09/2.405 = 0.0374$; 20, 50 and 150 mm/s give 0.75, 1.87 and 5.61 mm/s of filament (1.8, 4.5 and 13.5 mm³/s).
- **Advance (`tanh`):** 0.089, 0.146 and 0.215 mm, i.e. equivalent linear constants of 0.119, 0.078 and 0.038 s. Linear 0.04 s gives 0.030, 0.075 and 0.225 mm: nearly equal at full speed, one third at 20 mm/s.
- **Advance (`recipr`, same numbers):** 0.064, 0.110 and 0.197 mm (0.086, 0.059, 0.035 s).
- **Low-speed slope:** $A'(0) = 0.017 + 0.120/1 = 0.137$ s, eight times $a_{\text{lin}}$.
- **Acceleration from rest:** filament acceleration $5000 \times 0.0374 = 187$ mm/s² for 0.03 s. Peak filament speed 14.6 mm/s (`tanh`), 9.3 mm/s (`recipr`), 11.6 mm/s (linear 0.04 s), against 5.6 mm/s at cruise; peak filament acceleration 2070, 1380 and 890 mm/s². With $T_s = 0.04$ s the `tanh` peaks fall to 9.9 mm/s and 890 mm/s².
- **Motor side:** the Clockwork 2 record cites `rotation_distance` 22.6789511 with a 50:10 reduction, i.e. 4.536 mm of filament per motor revolution. 14.6 mm/s is 3.22 rev/s (644 full steps/s) of the 1.8° `components/motors/ldo-36sth20-1004ahg`, against 1.24 rev/s at cruise.
- **Time offset:** 1.8 ms at 150 mm/s corresponds to 0.27 mm of toolhead travel.
