---
id: references/electromechanical/foc-closed-loop-stepper-servo-control
schema_version: 1
record_type: reference
domain: electromechanical
title: Field-Oriented Control of 2-Phase Hybrid Steppers — Park Transform, d/q Model, Cascaded PI Loops, Encoder Quantisation & Voltage Limit
summary: Rotor-frame (d/q) model of a 2-phase hybrid stepper, torque as K_t times q-axis current, PI current-loop tuning by pole-zero cancellation (Kp = L*wc, Ki = R*wc), cascaded velocity and position loops with bandwidth separation, incremental-encoder resolution and the velocity-quantisation torque noise it causes, and the bus-voltage limit that sets the field-weakening corner.
tags:
  - stepper
  - foc
  - closed-loop
  - servo
  - encoder
  - park-transform
  - pi-control
  - current-loop
  - field-weakening
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "\\theta, \\omega"
    unit: rad, rad/s
    description: Mechanical rotor angle and angular velocity
  - symbol: "N_r"
    unit: count
    description: Rotor teeth (pole pairs); electrical angle is N_r * theta (50 for 1.8 deg, 100 for 0.9 deg motors)
  - symbol: "v_A, v_B, i_A, i_B"
    unit: V, A
    description: Phase voltages and currents in the stationary winding frame
  - symbol: "v_d, v_q, i_d, i_q"
    unit: V, A
    description: Direct-axis and quadrature-axis (torque-producing) voltages and currents in the rotor frame; amplitudes equal the phase peak values
  - symbol: "R, L"
    unit: ohm, H
    description: Phase resistance and inductance
  - symbol: "K_t"
    unit: N*m/A (= V*s/rad)
    description: Per-phase peak torque constant and back-EMF constant, as defined in stepper-torque-bemf
  - symbol: "\\omega_c, \\omega_v, \\omega_p"
    unit: rad/s
    description: Closed-loop bandwidths of the current, velocity and position loops
  - symbol: "K_p, K_i, K_V, K_{PP}"
    unit: V/A, V/(A*s), N*m*s/rad, 1/s
    description: Parallel-form current-loop PI gains (K_a, K_b are the series-form equivalents), velocity-loop proportional gain and position-loop proportional gain
  - symbol: "J"
    unit: kg*m^2
    description: Total inertia seen by the motor (rotor plus reflected load)
  - symbol: "N_c, T_s"
    unit: count/rev, s
    description: Encoder counts per revolution after quadrature decoding and velocity sample period
  - symbol: "V_{\\text{bus}}, I_{\\max}"
    unit: V, A
    description: DC bus voltage and peak phase-current limit
constants:
  quadrature_counts_per_encoder_cycle_count: 4
  cascade_inner_to_outer_bandwidth_min_ratio: 5
  cascade_inner_to_outer_bandwidth_max_ratio: 10
  printsim_servo_velocity_bandwidth_default_hz: 120
  printsim_servo_position_bandwidth_default_hz: 25
  ellis_lorenz_example_sample_period_s: 0.00025
  ellis_lorenz_example_encoder_lines_count: 1024
related_ids:
  - references/electromechanical/stepper-torque-bemf
  - references/electromechanical/tmc-chopper-current-regulation
  - references/electromechanical/stepper-microstepping-physics
  - references/dynamics/stepper-electromagnetic-spring-midband-resonance
  - components/motors/isik-tech-ouroboros-encstp
  - components/motors/ldo-42sth48-2504ac
  - components/pulleys/generic-2gt-20t-6mm-drive-pulley
sources:
  - type: paper
    title: Bodson, ECE 5670/6670 Lab 4 — Modeling and Identification of a Stepper Motor (University of Utah course handout)
    url: https://my.ece.utah.edu/~bodson/5670/Labs/Lab4.pdf
    accessed: "2026-11-26"
    notes: Two-phase permanent-magnet stepper model with n_p pole pairs (eq. 1), the DQ transformation and its inverse (eqs. 5-6), the DQ-frame model L did/dt = vd - R id + np w L iq, L diq/dt = vq - R iq - np w L id - K w, J dw/dt = K iq - tau_LF (eq. 7), the remark that the iq-to-speed response equals a current-controlled brush DC motor, and the steady-state relations for vd = 0 (eq. 10).
  - type: paper
    title: Wilson, Teaching Your PI Controller to Behave (Part II), Texas Instruments technical article SSZTCG4 (July 2015)
    url: https://www.ti.com/lit/pdf/ssztcg4
    accessed: "2026-11-26"
    notes: Series-form PI(s) = Ka*Kb/s + Ka (Equ. 1); setting Kb = R/L (Equ. 12) cancels the winding pole and leaves the single-pole closed loop G(s) = 1/((L/Ka)s + 1), so Ka = L * bandwidth in rad/s (Equ. 13); Kb is invisible to outer loops.
  - type: paper
    title: Ellis & Lorenz, Comparison of Motion Control Loops for Industrial Applications (university-hosted copy)
    url: https://gcp-web.sjsu.edu/people/burford.furman/docs/me190/Comparison%20of%20Motion%20Control%20Loops%20for%20Industrial%20Applications.pdf
    accessed: "2026-11-26"
    notes: PI velocity loop cascaded with a proportional position loop, TQCMD = (KVI * integral(VCMD - VFB) + VCMD - VFB) * KV (eq. 1); assumption of current regulators with bandwidth considerably beyond the motion bandwidths; velocity computed as the difference of the two most recent positions divided by sample time, with significant resolution limits; KV sets resolution noise and resonance susceptibility; test system used 250 us sampling and a 1024-line encoder.
  - type: paper
    title: Collins, How are servo system velocity control loops tuned? (Design World, 25 May 2017)
    url: https://www.designworldonline.com/how-are-servo-system-velocity-control-loops-tuned/
    accessed: "2026-11-26"
    notes: Rule of thumb that in cascaded loops the inner loop bandwidth should be 5 to 10 times that of the outer loop; tune the fastest loop first. Trade-press guidance, not a derivation.
  - type: paper
    title: Incremental encoder (Wikipedia)
    url: https://en.wikipedia.org/wiki/Incremental_encoder
    accessed: "2026-11-26"
    notes: Quadrature decoding resolves one quarter of a cycle; average speed = (C1 - C0)/(T1 - T0); speed resolution is proportional to encoder resolution and sampling period; differentiating quantised position is noisy at low speed.
  - type: paper
    title: MathWorks Motor Control Blockset — Field-Weakening Control (with MTPA) of PMSM
    url: https://www.mathworks.com/help/mcb/gs/field-weakening-control-mtpa-pmsm.html
    accessed: "2026-11-26"
    notes: Base speed is the speed at which back-EMF reaches the available supply voltage; a negative d-axis current lowers the flux linkage and allows operation above base speed; current limit Imax = sqrt(Id^2 + Iq^2); the reference Id in field weakening limits the available Iq.
updated: "2026-11-26"
---

## Overview

An open-loop stepper driver imposes a current vector at a commanded electrical angle and lets the rotor settle to it; torque is produced only by the lag between rotor and field. Field-oriented control (FOC) measures the rotor angle with an encoder, rotates the measured phase currents into the rotor frame and regulates them there, so the current vector is always placed 90 electrical degrees ahead of the rotor flux and the motor behaves like a current-controlled DC machine. Because a hybrid stepper already has two orthogonal windings, no Clarke (three-to-two phase) step is needed: the transform is a single Park rotation by the electrical angle $N_r\theta$. This reference covers the control structure; phase electrical parameters, $K_t$ and the open-loop corner speed are in `references/electromechanical/stepper-torque-bemf`.

## Governing Equations

### 1. Park Transform for a 2-Phase Machine
$$
\begin{bmatrix} v_d \\ v_q \end{bmatrix} =
\begin{bmatrix} \cos N_r\theta & \sin N_r\theta \\ -\sin N_r\theta & \cos N_r\theta \end{bmatrix}
\begin{bmatrix} v_A \\ v_B \end{bmatrix},
\qquad
\begin{bmatrix} v_A \\ v_B \end{bmatrix} =
\begin{bmatrix} \cos N_r\theta & -\sin N_r\theta \\ \sin N_r\theta & \cos N_r\theta \end{bmatrix}
\begin{bmatrix} v_d \\ v_q \end{bmatrix}
$$
The same rotation applies to currents. It is amplitude-preserving, so $\sqrt{i_d^2 + i_q^2}$ is the phase peak current, and sinusoidal phase quantities become constants at steady speed.

### 2. d/q Voltage Equations and Torque
$$
L\frac{di_d}{dt} = v_d - R\,i_d + N_r\,\omega\,L\,i_q, \qquad
L\frac{di_q}{dt} = v_q - R\,i_q - N_r\,\omega\,L\,i_d - K_t\,\omega
$$
$$
J\frac{d\omega}{dt} = K_t\,i_q - \tau_L
$$
Torque depends on $i_q$ alone; $i_d$ produces none and is normally held at zero. The two axes are cross-coupled through the speed-dependent terms $N_r\omega L\,i$, and the q-axis additionally carries the back-EMF $K_t\omega$.

### 3. Current-Loop PI Tuning by Pole-Zero Cancellation
Each axis is a first-order plant $1/(Ls + R)$ once the coupling terms are treated as disturbances. With the series-form controller $PI(s) = K_a K_b/s + K_a$:
$$
K_b = \frac{R}{L}, \qquad K_a = L\,\omega_c \quad\Longrightarrow\quad \frac{i}{i^*}(s) = \frac{1}{1 + s/\omega_c}
$$
In parallel form $PI(s) = K_p + K_i/s$ the same design is (derivation, $K_p = K_a$, $K_i = K_a K_b$):
$$
K_p = L\,\omega_c, \qquad K_i = R\,\omega_c
$$
The controller zero cancels the winding pole at $R/L$, leaving a single real pole at the chosen bandwidth and no overshoot. Adding the coupling terms of §2 as feed-forward, $v_{d,\text{ff}} = -N_r\omega L\,i_q$ and $v_{q,\text{ff}} = N_r\omega L\,i_d + K_t\omega$ (derivation), removes the disturbance the PI integrators would otherwise have to track at speed.

### 4. Cascaded Velocity and Position Loops
A PI velocity loop commands torque and a proportional position loop commands velocity:
$$
\tau^* = K_V\Bigl[(\omega^* - \omega) + K_{VI}\!\int(\omega^* - \omega)\,dt\Bigr], \qquad \omega^* = K_{PP}\,(\theta^* - \theta) + \omega_{\text{ff}}
$$
With an ideal current loop and a rigid inertia $J$ (derivation): $\omega_v = K_V/J$ and, when $\omega_p \ll \omega_v$, $\omega_p \approx K_{PP}$. Without the integrator the drive presents a rotary stiffness and damping to the mechanism of
$$
k_\theta = K_V K_{PP} = J\,\omega_v\,\omega_p, \qquad b_\theta = K_V = J\,\omega_v
$$
The quoted rule of thumb is that each inner loop should have 5 to 10 times the bandwidth of the loop around it.

### 5. Encoder Resolution and Velocity Quantisation
An incremental encoder with $N_{\text{ppr}}$ lines gives $N_c = 4N_{\text{ppr}}$ counts per revolution after quadrature decoding. Velocity is estimated from the count difference over one sample period:
$$
\Delta\theta = \frac{2\pi}{N_c}, \qquad \hat\omega = \frac{2\pi}{N_c}\,\frac{C_1 - C_0}{T_s}, \qquad \Delta\omega = \frac{2\pi}{N_c\,T_s}
$$
$\Delta\omega$ is the velocity step produced by a single count (derivation). The velocity loop multiplies it by $K_V$, so one count of jitter appears as torque and q-axis current noise
$$
\Delta\tau = K_V\,\Delta\omega = \frac{2\pi\,J\,\omega_v}{N_c\,T_s}, \qquad \Delta i_q = \frac{\Delta\tau}{K_t}
$$
The noise grows with velocity bandwidth and sample rate and falls with encoder resolution; a low-pass filter on $\hat\omega$ trades it against phase lag in the velocity loop.

### 6. Voltage Limit and Field-Weakening Corner
Each H-bridge can apply at most $\pm V_{\text{bus}}$ to its phase, so for undistorted sinusoidal phase voltages (derivation from the amplitude-preserving transform)
$$
v_d^2 + v_q^2 \le V_{\text{bus}}^2, \qquad i_d^2 + i_q^2 \le I_{\max}^2
$$
In steady state §2 gives $v_d = R\,i_d - N_r\omega L\,i_q$ and $v_q = R\,i_q + N_r\omega L\,i_d + K_t\omega$. With $i_d = 0$ the voltage limit is reached at the base speed that solves
$$
(R\,i_q + K_t\,\omega)^2 + (N_r\,\omega\,L\,i_q)^2 = V_{\text{bus}}^2
$$
which is the phasor balance of `references/electromechanical/stepper-torque-bemf` §3. A negative $i_d$ subtracts $N_r\omega L\,|i_d|$ from the back-EMF term in $v_q$, extending the speed range at the cost of current headroom for $i_q$; $i_d = -K_t/(N_r L)$ cancels the back-EMF term entirely (derivation).

## Assumptions & Valid Domain

- Linear, non-salient machine: equal constant $L$ on both axes, sinusoidal back-EMF, no saturation, detent torque or iron loss. Real hybrid steppers deviate from all of these, most visibly as torque ripple at multiples of the electrical frequency.
- §3 assumes no delay in the loop. Computation, PWM update and current-sampling delays bound the usable $\omega_c$ to a fraction of the PWM frequency; no specific ratio was confirmed from an opened source, so none is given here.
- The 5–10× separation is a trade-press rule of thumb. The relations $\omega_v = K_V/J$ and $\omega_p \approx K_{PP}$ require it; with less separation the loops interact and the closed-loop poles must be computed from the full cascade.
- §4 treats the load as a rigid inertia. A belt-driven axis has compliant modes inside or near the velocity bandwidth, which is why $K_V$ is limited by resonance as well as by encoder noise.
- $R$ rises about 0.39 %/K with winding temperature (`references/electromechanical/stepper-driver-power-dissipation`), so a cancellation tuned cold leaves a slow residual pole when hot.
- Encoder interpolation errors, line-count eccentricity and commutation-angle offset are not modelled; an angle offset error $\delta$ scales torque by $\cos\delta$ and leaks the remainder into the d-axis.

## Simulation Notes (`printsim` / `kalico`)

- `printsim` (`fea/mechatronics.py`, `DriveControlConfig`) represents a `foc_servo` axis by the §4 stiffness and damping reflected to the belt, $k_{em} = m_{\text{eff}}\,\omega_v\,\omega_p$ and $b_{em} = m_{\text{eff}}\,\omega_v$, with defaults `servo_vel_bw_hz = 120` and `servo_pos_bw_hz = 25`. The current loop is assumed ideal, so the model is only valid while $\omega_c \gg \omega_v$ and the drive is below the §6 voltage limit.
- The `closed_loop_stepper` drive type in the same file keeps the open-loop electromagnetic spring of `references/dynamics/stepper-electromagnetic-spring-midband-resonance` and adds velocity damping; it models encoder-corrected stepping, not full torque control.
- Check §5 before raising simulated bandwidths: the $\Delta i_q$ implied by the encoder must stay well below the current available for acceleration.
- Klipper/Kalico schedule open-loop step timing; a closed-loop drive sits behind that interface and its following error is not visible to the host. No FOC driver module (`klippy/extras/tmc4671.py`) was present on the upstream Kalico `main` branch on the access date, so no firmware behaviour is cited here.

## Worked Example

`components/motors/isik-tech-ouroboros-encstp`: $R = 1.2\ \Omega$, $L = 1.6\ \text{mH}$, $\tau_{\text{hold}} = 0.55\ \text{N}\cdot\text{m}$ at 2.5 A, $J_{\text{rotor}} = 82\ \text{g}\cdot\text{cm}^2$, 1.8° ($N_r = 50$), 1000 PPR encoder.

- $K_t = 0.55/(\sqrt{2} \times 2.5) = 0.1556\ \text{N}\cdot\text{m/A}$. Winding pole $R/L = 750\ \text{rad/s}$ (119 Hz), $\tau_e = 1.33\ \text{ms}$.
- Current loop at a chosen 1 kHz ($\omega_c = 6283\ \text{rad/s}$): $K_p = 0.0016 \times 6283 = 10.05\ \text{V/A}$, $K_i = 1.2 \times 6283 = 7540\ \text{V/(A}\cdot\text{s)}$ (series form $K_a = 10.05$, $K_b = 750\ \text{s}^{-1}$).
- With the `printsim` defaults the separation is $1000/120 = 8.3$ (current to velocity) and $120/25 = 4.8$ (velocity to position), the latter just under the 5× rule.
- Rotor alone: $K_V = 8.2\times10^{-6} \times 754 = 6.18\times10^{-3}\ \text{N}\cdot\text{m}\cdot\text{s/rad}$ and $k_\theta = 8.2\times10^{-6} \times 754 \times 157 = 0.971\ \text{N}\cdot\text{m/rad}$; both scale with the total inertia once the load is reflected.
- Encoder: $N_c = 4000$, $\Delta\theta = 1.571\ \text{mrad}$ (0.09°). On `components/pulleys/generic-2gt-20t-6mm-drive-pulley` (pitch diameter 12.732 mm, 40.0 mm per revolution) one count is 0.010 mm of belt.
- Velocity quantisation at $T_s = 250\ \mu\text{s}$: $\Delta\omega = 2\pi/(4000 \times 2.5\times10^{-4}) = 6.28\ \text{rad/s}$ (60 RPM, 40 mm/s of belt), giving $\Delta\tau = 0.039\ \text{N}\cdot\text{m}$ and $\Delta i_q = 0.25\ \text{A}$ for the rotor-only $K_V$. At $T_s = 1\ \text{ms}$: 1.57 rad/s (15 RPM), 0.0097 N·m, 0.062 A.
- Voltage limit at $i_q = 2.0\ \text{A}$ peak (1.41 A RMS, $\tau = 0.311\ \text{N}\cdot\text{m}$), $i_d = 0$: base speed 99.8 rad/s (953 RPM) on 24 V and 207.5 rad/s (1981 RPM) on 48 V. Adding $i_d = -1.0\ \text{A}$ raises these to 123.4 rad/s (1178 RPM) and 259.2 rad/s (2475 RPM).
- Full back-EMF cancellation needs $i_d = -0.1556/(50 \times 0.0016) = -1.94\ \text{A}$; together with $i_q = 2.0\ \text{A}$ the phase current is 2.79 A peak (1.97 A RMS), inside the 2.5 A rating.
