---
id: references/electromechanical/stepper-torque-bemf
schema_version: 1
record_type: reference
domain: electromechanical
title: Bipolar Stepper Motor Electrical Dynamics, Back-EMF & Torque Roll-Off
summary: Phase L/R current rise time, back-EMF corner speed, voltage/inductance scaling, and reflected rotor inertia for 2-phase hybrid steppers.
tags:
  - stepper
  - motor
  - inductance
  - bemf
  - torque
  - tmc
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "V_{\\text{bus}}"
    unit: V
    description: Stepper driver supply bus voltage (e.g., 24 V or 48 V)
  - symbol: "I_{\\text{peak}}"
    unit: A
    description: "Regulated peak phase current (note: Klipper/Kalico run_current is RMS, I_peak = sqrt(2) * I_rms)"
  - symbol: "R"
    unit: ohm
    description: Phase winding resistance
  - symbol: "L"
    unit: H
    description: Phase winding inductance
  - symbol: "N_r"
    unit: dimensionless
    description: Rotor tooth count (50 for 1.8 deg motor, 100 for 0.9 deg motor)
  - symbol: "\\omega"
    unit: rad/s
    description: Mechanical angular velocity of the motor shaft
  - symbol: "K_t, K_e"
    unit: N*m/A
    description: Torque constant and back-EMF constant (equal in SI units for an ideal sinusoidal 2-phase stepper)
related_ids:
  - references/kinematics/corexy-motion
  - components/motors/ldo-42sth48-2504ac
  - components/motors/ldo-36sth20-1004ahg
sources:
  - type: paper
    title: Control of Stepping Motors — A Tutorial (Douglas W. Jones, University of Iowa)
    url: https://homepage.divms.uiowa.edu/~jones/step/
    accessed: "2026-11-26"
  - type: datasheet
    title: Analog Devices / Trinamic TMC2209 & TMC5160 Stepper Driver Application Notes
    url: https://www.analog.com/en/products/tmc2209.html
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

At low speeds, a current-regulated (chopper) stepper driver such as a TMC2209 or TMC5160 holds phase current constant at $I_{\text{peak}}$ and delivers roughly constant torque. At high speeds, phase inductance $L$ and speed-proportional back-EMF $V_{\text{bemf}}$ oppose current reversal until the driver saturates at $V_{\text{bus}}$, causing pull-out torque to fall sharply.

## Governing Equations

### 1. Phase Voltage Balance (Per Winding)
$$
V(t) = R\,i(t) + L\frac{di}{dt} + K_e\,\omega\,\sin(N_r \theta)
$$

where the electrical angular frequency is $\omega_e = N_r \omega$ ($N_r = 50$ for $1.8^\circ$ motors, $N_r = 100$ for $0.9^\circ$ motors).

### 2. Torque Constant & Back-EMF Constant
For a 2-phase motor with rated holding torque $\tau_{\text{hold}}$ at rated current $I_{\text{rated}}$ (both phases energized at $\pm I_{\text{rms}}$ or datasheet convention):
$$
K_t \approx \frac{\tau_{\text{hold}}}{\sqrt{2}\,I_{\text{rated}}} \quad [\text{N}\cdot\text{m/A}], \qquad K_e = K_t \quad [\text{V}\cdot\text{s/rad}]
$$
*(Note: Check whether a specific vendor datasheet specifies holding torque with 2 phases energized at rated DC current; in that convention $K_t \approx \tau_{\text{hold}} / (\sqrt{2}\,I_{\text{rated}})$.)*

### 3. Chopper Corner Speed & High-Speed Pull-Out Envelope
The driver loses full current regulation when the sum of inductive reactance voltage $\omega_e L I_{\text{peak}}$ and back-EMF $K_e \omega$ approaches available bus voltage $V_{\text{bus}}$:
$$
\omega_{\text{corner}} \approx \frac{V_{\text{bus}} - R I_{\text{peak}}}{\sqrt{(N_r L I_{\text{peak}})^2 + K_e^2}}
$$

Above $\omega_{\text{corner}}$, peak phase current scales inversely with speed ($I(\omega) \propto V_{\text{bus}} / (N_r \omega L)$), so available pull-out torque decays roughly as:
$$
\tau_{\text{max}}(\omega) \approx \tau_0 \cdot \frac{\omega_{\text{corner}}}{\omega} \qquad (\omega > \omega_{\text{corner}})
$$

### 4. Stepper Electrical Time Constant
$$
\tau_{\text{elec}} = \frac{L}{R}
$$

Lower inductance $L$ and higher bus voltage $V_{\text{bus}}$ directly increase $\omega_{\text{corner}}$ (e.g., upgrading 24 V → 48 V roughly doubles high-RPM torque ceiling).

## Assumptions & Valid Domain

- Neglects iron core hysteresis/eddy-current losses, magnetic saturation above rated current, and mid-band mechanical resonance dips.
- For high-accuracy `printsim` velocity-limit checks, prefer digitized manufacturer `torque_speed` CSV curves when available and use this analytical model to interpolate across bus voltages ($V_{\text{bus}}$) or drive currents ($I_{\text{rms}}$).

## Simulation Notes (`printsim` / `kalico`)

- **RMS vs. Peak current:** Klipper/Kalico `run_current` sets **RMS** current; peak phase current is $I_{\text{peak}} = \sqrt{2}\,I_{\text{rms}}$.
- **0.9° vs. 1.8° motors:** Because $N_r = 100$ doubles electrical frequency $\omega_e = N_r \omega$, a $0.9^\circ$ motor with identical $L$ hits its corner speed at half the mechanical RPM of a $1.8^\circ$ motor unless paired with lower $L$ or higher $V_{\text{bus}}$ (48 V).

## Worked Example

For `components/motors/ldo-42sth48-2504ac` ($L = 1.5\ \text{mH}$, $R = 1.2\ \Omega$, $N_r = 50$, $\tau_{\text{hold}} = 0.55\ \text{N}\cdot\text{m}$) driven at $I_{\text{rms}} = 1.4\ \text{A}$ ($I_{\text{peak}} = 1.98\ \text{A}$) on $V_{\text{bus}} = 24\ \text{V}$:
- $K_e \approx 0.55 / (\sqrt{2}\times 2.5) = 0.156\ \text{V}\cdot\text{s/rad}$
- $N_r L I_{\text{peak}} = 50 \times 0.0015 \times 1.98 = 0.149\ \text{V}\cdot\text{s/rad}$
- $\omega_{\text{corner}} \approx (24 - 2.38) / \sqrt{0.149^2 + 0.156^2} \approx 100.3\ \text{rad/s} \approx 958\ \text{RPM}$.
