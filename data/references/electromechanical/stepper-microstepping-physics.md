---
id: references/electromechanical/stepper-microstepping-physics
schema_version: 1
record_type: reference
domain: electromechanical
title: Microstepping Physics — Sine/Cosine Commutation, Incremental Torque, Load-Angle Error & Interpolation
summary: Static torque-angle model of a 2-phase hybrid stepper under sine/cosine microstepping, incremental torque per microstep, position error under load and detent ripple, MicroPlyer interpolation lag as documented by Klipper, and 0.9 vs 1.8 degree trade-offs.
tags:
  - stepper
  - microstepping
  - load-angle
  - detent-torque
  - interpolation
  - microplyer
  - tmc
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "N_r"
    unit: dimensionless
    description: Rotor tooth count (50 for 1.8 deg, 100 for 0.9 deg)
  - symbol: "S"
    unit: rad
    description: Full-step angle, S = 2*pi / (4 * N_r)
  - symbol: "n"
    unit: dimensionless
    description: Microsteps per full step
  - symbol: "\\theta_e"
    unit: rad
    description: Electrical angle of the commanded current vector, theta_e = N_r * theta_m (one full step = pi/2)
  - symbol: "I_A, I_B, I_{\\text{peak}}"
    unit: A
    description: Coil currents and their sine peak amplitude
  - symbol: "T_H"
    unit: N*m
    description: Holding torque at the present current amplitude (peak of the static torque-angle curve)
  - symbol: "T_L, T_{\\text{det}}"
    unit: N*m
    description: External load (friction) torque and detent (cogging) torque amplitude
  - symbol: "\\delta"
    unit: rad
    description: Mechanical displacement of the rotor from the commanded equilibrium (load angle / N_r)
  - symbol: "k_\\theta"
    unit: N*m/rad
    description: Small-angle magnetic stiffness of the energised motor
  - symbol: "d_{\\text{fs}}"
    unit: mm
    description: Axis travel per full step, rotation_distance / (4 * N_r)
constants:
  tmc_sine_table_entries_per_electrical_rev: 1024
  tmc_sine_table_peak_amplitude: 248
  microplyer_output_microsteps_per_full_step: 256
  detent_torque_fraction_of_holding_typical_min: 0.05
  detent_torque_fraction_of_holding_typical_max: 0.20
  no_load_step_accuracy_deg: 0.05
related_ids:
  - references/electromechanical/stepper-torque-bemf
  - references/electromechanical/tmc-chopper-current-regulation
  - references/dynamics/belt-stiffness-resonance
  - components/motors/ldo-42sth48-2504ac
  - components/motors/ldo-42sth48-2004mah-vrn
  - references/kinematics/klipper-step-generation-compression
  - references/dynamics/stepper-electromagnetic-spring-midband-resonance
  - references/fluid_cooling/filament-drive-buckling-bowden-friction
sources:
  - type: paper
    title: Control of Stepping Motors — Stepping Motor Physics (Douglas W. Jones, University of Iowa)
    url: https://homepage.divms.uiowa.edu/~jones/step/physics.html
    accessed: "2026-11-26"
    notes: Sinusoidal torque-angle curve T = -h sin((pi/2)/S * theta), two-winding torque sqrt(2) h1, dead zone d = 2 (S/(pi/2)) asin(f/h), small-angle stiffness k = (pi/2) h / S, detent torque roughly 10 % of holding torque.
  - type: paper
    title: Control of Stepping Motors — Microstepping (Douglas W. Jones, University of Iowa)
    url: https://homepage.divms.uiowa.edu/~jones/step/micro.html
    accessed: "2026-11-26"
    notes: Sine/cosine current law, composite torque h = sqrt(a^2 + b^2) and equilibrium x = (S/(pi/2)) atan(b/a); 4th-harmonic distortion attributed to detent torque; friction and quantisation limits.
  - type: paper
    title: Faulhaber Application Note 015 — Microstepping
    url: https://www.faulhaber.com/fileadmin/Import/Media/AN015_EN.pdf
    accessed: "2026-11-26"
    notes: Incremental torque per microstep T_INC = T_HFS sin(90 deg / uPFS), Table 1 (9.80 % at 16, 0.61 % at 256), detent torque typically 5-20 % of holding torque.
  - type: paper
    title: Oriental Motor Technical Reference — Stepper Motors (angle-torque characteristics, angle accuracy)
    url: https://www.orientalmotor.com/products/pdfs/2018-2019/technical-reference/Technical_Reference_Stepper_Motors.pdf
    accessed: "2026-11-26"
    notes: Torque peaks a quarter tooth pitch from the stable point; no-load stop accuracy within +/-3 arcmin; friction load adds a displacement angle, doubled for bidirectional moves.
  - type: datasheet
    title: TMC2209 Datasheet Rev. 1.09 — sections 13.2 (microstep table) and 13.3 (MicroPlyer)
    url: https://media.githubusercontent.com/media/slimcdk/esphome-custom-components/master/esphome/components/tmc2209/docs/TMC2209_datasheet_rev1.09.pdf
    accessed: "2026-11-26"
    notes: Mirror of the vendor PDF. 1024-entry sine table per electrical revolution, amplitude 248, full steps at 45 deg electrical with 70.7 % in both coils; MicroPlyer divides the previous step interval into up to 256 microsteps, minimum step rate about 12 Hz at 12 MHz.
  - type: github
    title: Klipper docs/TMC_Drivers.md — "TMC interpolate setting introduces small position deviation"
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/TMC_Drivers.md
    accessed: "2026-11-26"
    notes: Systemic lag of half a configured microstep minus 1/512 of a full step at constant velocity; about 0.006 mm for 40 mm rotation_distance, 200 steps, 16 microsteps.
updated: "2026-11-26"
---

## Overview

Microstepping replaces the four coarse current states of full stepping with a rotating current vector, so the magnetic equilibrium can be placed anywhere inside a full step. It raises *commanded resolution* and smooths torque, but the rotor only follows the equilibrium as far as the motor's sinusoidal torque–angle spring allows: friction, cutting/belt loads and the motor's own detent torque displace it by an angle that does not shrink with the microstep count. This file gives the static model `printsim` needs to turn load torque into position error and to compare 0.9° and 1.8° motors.

## Governing Equations

### 1. Sine/Cosine Commutation
$$
I_A = I_{\text{peak}}\cos\theta_e, \qquad I_B = I_{\text{peak}}\sin\theta_e, \qquad \theta_e = N_r\,\theta_m, \qquad S = \frac{2\pi}{4N_r}
$$
One full step is $\pi/2$ electrical; a microstep advances $\theta_e$ by $\pi/(2n)$. With unsaturated iron the two phase torques add as a vector of constant magnitude $\sqrt{a^2 + b^2}$, so holding torque is independent of microstep position. Trinamic drivers read both currents from a 1024-entry table per electrical revolution and place full-step positions at 45° electrical (both coils at 70.7 %).

### 2. Static Torque–Angle Curve and Stiffness
For a rotor displaced by mechanical angle $\delta$ from the commanded equilibrium:
$$
T(\delta) = -T_H \sin\!\left(\frac{\pi}{2}\frac{\delta}{S}\right) = -T_H\sin(N_r\,\delta), \qquad k_\theta = \left.-\frac{dT}{d\delta}\right|_0 = \frac{\pi}{2}\frac{T_H}{S} = N_r\,T_H
$$
Torque peaks at $\delta = S$ (one full step, 90° load angle); beyond it the rotor falls to the next stable point four full steps away.

### 3. Position Error Under Load
A constant load or friction torque $T_L$ holds the rotor off its commanded position by
$$
\delta = \frac{1}{N_r}\arcsin\!\left(\frac{T_L}{T_H}\right) \approx \frac{T_L}{N_r\,T_H}
$$
For friction the sign follows the direction of motion, so the reversal dead zone is $2\delta$.

### 4. Incremental Torque per Microstep
Advancing the current vector by $N$ microsteps from rest builds a restoring torque
$$
T_N = T_H \sin\!\left(\frac{\pi}{2}\frac{N}{n}\right), \qquad T_{\text{inc}} = T_H\sin\!\left(\frac{\pi}{2n}\right)
$$
i.e. 9.80 % of holding torque for one 1/16 microstep and 0.61 % for one 1/256 microstep. The rotor does not move until the accumulated $T_N$ exceeds static friction plus detent torque.

### 5. Detent Torque Ripple
Detent torque has stable points at every full step, so it appears as a fourth harmonic of the electrical cycle. Superposing it on §2 and solving for the small-signal equilibrium (derivation) gives a periodic position error with one cycle per full step:
$$
T_{\text{det}}(\theta_e) \approx -T_{\text{det}}\sin(4\theta_e), \qquad \delta_{\text{det}}(\theta_e) \approx -\frac{T_{\text{det}}}{N_r\,T_H}\sin(4\theta_e)
$$
Sources quote $T_{\text{det}}$ at roughly 5–20 % of rated holding torque.

### 6. Driver Interpolation (MicroPlyer)
With `interpolate: True` the driver spreads each incoming step over the *previous* step interval at 1/256 resolution, so the motor lags the commanded position during constant-velocity motion by
$$
e_{\text{interp}} = d_{\text{fs}}\left(\frac{1}{2n} - \frac{1}{512}\right)
$$
MicroPlyer needs a step rate above $f_{\text{CLK}}/2^{20}$ (about 12 Hz at 12 MHz); slower input is treated as standstill.

### 7. 0.9° versus 1.8° Motors
Doubling $N_r$ halves $S$ and $d_{\text{fs}}$, doubles $k_\theta$ at equal $T_H$, and doubles the electrical frequency $f_e = N_r\,\text{RPM}/60$ at a given shaft speed, which doubles the $N_r L I$ term in the corner-speed expression of `references/electromechanical/stepper-torque-bemf`.

## Assumptions & Valid Domain

- Static, single-harmonic model: sinusoidal torque–angle curve, no magnetic saturation, perfectly regulated currents. Real motors add higher harmonics and phase mismatch; vendors quote ±3 arcmin no-load stop accuracy for full-step positions.
- $T_H$ is the holding torque *at the operating current amplitude*. With the convention of the existing torque reference, $T_H = K_t\,I_{\text{peak}}$ and $K_t = \tau_{\text{hold}}/(\sqrt{2}\,I_{\text{rated}})$.
- §3–§5 are quasi-static. At speed the load angle also contains the inertial torque $J\alpha$ and the current-loop lag; near mid-band resonance the linear spring model fails.
- §6 is Klipper's documented spreadCycle behaviour; Klipper notes that stealthChop adds a larger positional inaccuracy of its own.

## Simulation Notes (`printsim` / `kalico`)

- Convert load to axis error with $\Delta x = \delta \cdot \text{rotation\_distance}/(2\pi)$. Linear magnetic stiffness at the belt is $k_\theta/r^2$ with $r = \text{rotation\_distance}/(2\pi)$; it acts in series with the belt stiffness of `references/dynamics/belt-stiffness-resonance`.
- Raising the microstep count does not reduce $\delta$ or $\delta_{\text{det}}$; it only reduces the commanded-position quantisation and the excitation of resonances.
- Klipper recommends spreadCycle with `interpolate: False` and 64 or 128 microsteps when positional accuracy matters, which removes $e_{\text{interp}}$ entirely.
- Lowering `run_current` lowers $T_H$ and therefore $k_\theta$ proportionally: load-induced error grows as $1/I$.

## Worked Example

`components/motors/ldo-42sth48-2504ac` ($N_r = 50$, 0.55 N·m at 2.5 A, detent 0.02 N·m) at 1.2 A RMS, 40 mm `rotation_distance`, 16 microsteps:
- $K_t = 0.55/(\sqrt{2}\times 2.5) = 0.1556\ \text{N}\cdot\text{m/A}$; $I_{\text{peak}} = 1.697\ \text{A}$; $T_H = 0.264\ \text{N}\cdot\text{m}$; $k_\theta = 50 \times 0.264 = 13.2\ \text{N}\cdot\text{m/rad}$.
- One 1/16 microstep (12.5 µm of travel) builds $T_{\text{inc}} = 0.264 \times 0.0980 = 0.0259\ \text{N}\cdot\text{m}$.
- A 0.02 N·m friction load gives $\delta = \arcsin(0.02/0.264)/50 = 1.517\times10^{-3}\ \text{rad} = 0.087^\circ$, i.e. $9.7\ \mu\text{m}$ of axis error (0.77 microstep) and a $19\ \mu\text{m}$ reversal dead zone.
- Detent ripple amplitude: $0.02/13.2 = 1.52\times10^{-3}\ \text{rad} \Rightarrow \pm 9.6\ \mu\text{m}$ with a spatial period of one full step (0.2 mm).
- Interpolation lag: $0.2 \times (1/32 - 1/512) = 5.9\ \mu\text{m}$, matching Klipper's quoted ~0.006 mm.
- 0.9° comparison at rated holding torque: `components/motors/ldo-42sth48-2004mah-vrn` ($N_r = 100$, 0.40 N·m) has $k_\theta = 100 \times 0.40 = 40\ \text{N}\cdot\text{m/rad}$ versus $50 \times 0.55 = 27.5\ \text{N}\cdot\text{m/rad}$ for the 1.8° motor above: 45 % stiffer despite 27 % less holding torque, with a 0.1 mm instead of 0.2 mm full step and 1000 Hz instead of 500 Hz electrical frequency at 600 RPM.
