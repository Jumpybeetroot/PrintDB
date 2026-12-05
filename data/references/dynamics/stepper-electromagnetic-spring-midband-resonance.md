---
id: references/dynamics/stepper-electromagnetic-spring-midband-resonance
schema_version: 1
record_type: reference
domain: dynamics
title: Stepper Motor as a Nonlinear Torsional Spring, Rotor Resonance & Mid-Band Instability
summary: Sinusoidal torque-angle law of a hybrid stepper, small-signal electromagnetic spring stiffness, rotor-plus-load natural frequency, amplitude-dependent softening, load-angle lag under acceleration, and the mid-band (mid-range) instability with driver damping remedies.
tags:
  - stepper
  - resonance
  - torsional-stiffness
  - mid-band-instability
  - holding-torque
  - damping
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "h"
    unit: N*m
    description: Peak of the torque-angle curve at the operating current (single-winding holding torque in the source; equals the datasheet two-phase holding torque when both phases carry sine/cosine currents of peak sqrt(2) x rated)
  - symbol: "S"
    unit: rad
    description: Full-step angle (pi/100 for a 1.8 deg motor, pi/200 for 0.9 deg)
  - symbol: "N_r"
    unit: dimensionless
    description: Rotor tooth count, N_r = pi / (2 S) (50 for 1.8 deg, 100 for 0.9 deg)
  - symbol: "\\theta"
    unit: rad
    description: Rotor mechanical angle measured from the commanded equilibrium
  - symbol: "k_\\theta"
    unit: N*m/rad
    description: Small-signal electromagnetic torsional stiffness
  - symbol: "\\mu"
    unit: kg*m^2
    description: Moment of inertia of rotor plus rigidly coupled load (J_rot + m r_p^2)
  - symbol: "f_0"
    unit: Hz
    description: Small-amplitude natural frequency of the rotor on its magnetic spring
  - symbol: "r_p"
    unit: m
    description: Drive pulley pitch radius
constants:
  detent_torque_fraction_of_holding_typical: 0.1
  two_winding_to_single_winding_holding_ratio: 1.4142
  midband_full_step_rate_min_hz: 1200.0
  midband_full_step_rate_max_hz: 3000.0
  midband_speed_min_rev_per_s: 6.0
  midband_speed_max_rev_per_s: 15.0
  midband_oscillation_min_hz: 50.0
  midband_oscillation_max_hz: 150.0
  active_damping_min_speed_rev_per_s: 2.0
related_ids:
  - components/motors/ldo-42sth48-2004mah-vrn
  - references/electromechanical/stepper-torque-bemf
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/dynamics/belt-stiffness-resonance
  - components/motors/ldo-42sth48-2504ac
  - components/pulleys/generic-2gt-20t-6mm-drive-pulley
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
  - references/dynamics/modal-analysis-reduced-order-state-space
  - references/electromechanical/stepper-microstepping-physics
  - references/electromechanical/tmc-chopper-current-regulation
sources:
  - type: paper
    title: "Hojati, Baktash and Mukhopadhyay, 2024, static torque measurements (Tables 1 and 2)"
    url: "https://reference-global.com/article/10.2478/ijssis-2024-0020?tab=figures-and-tables"
    accessed: "2026-12-04"
  - type: datasheet
    title: Oriental Motor CVD brochure, p. 8, PKP266D28A2 and PKP266MD28A2 angle–torque curves
    url: https://www.orientalmotor.com/products/pdfs/2018-2019/559_CVD_Brochure.pdf
    accessed: "2026-12-04"
  - type: paper
    title: Jolliffe, The Design of Hybrid Stepping Motors aided by Three Dimensional Finite Element Analysis, Fig. 5.11
    url: https://wrap.warwick.ac.uk/id/eprint/3842/1/WRAP_THESIS_Jolliffe_1999.pdf
    accessed: "2026-12-04"
  - type: paper
    title: Control of Stepping Motors - A Tutorial, Section 2 Stepping Motor Physics (Douglas W. Jones, University of Iowa)
    url: https://homepage.divms.uiowa.edu/~jones/step/physics.html
    accessed: "2026-11-26"
    notes: T = -h sin(((pi/2)/S) theta); k = (pi/2)(h/S); f = (h/(8 pi mu S))^0.5; h2 = 2^0.5 h1; composite h = (a^2 + b^2)^0.5; detent torque roughly 10 % of holding torque (2.6-23 % surveyed); dead zone and damping remarks.
  - type: paper
    title: Step Motor Basics guide (Geckodrive), forum-hosted PDF copy
    url: https://www.forum.linuxcnc.org/media/kunena/attachments/28339/Step_motor_basics.pdf
    accessed: "2026-11-26"
    notes: Mid-band instability explanation (mass-spring 90 deg lag plus a further 90 deg when the drive acts as a voltage source above the corner speed); 0.5-10 s build-up; second-order (viscous) damping in the drive.
  - type: paper
    title: Motion Control Handbook - Midrange Resonance (Dover Motion)
    url: https://dovermotion.com/resources/motion-control-handbook/midrange-resonance
    accessed: "2026-11-26"
    notes: 1200-3000 full steps/s (6-15 rev/s), 50-150 Hz oscillation, stall within 0.1-1 s; half/microstepping does not cure it; electronic viscous damping does.
  - type: paper
    title: Keeping step motors from stalling (J. Nordquist, Machine Design, 2000)
    url: https://www.machinedesign.com/mechanical-motion-systems/linear-motion/article/21826369/keeping-step-motors-from-stalling
    accessed: "2026-11-26"
    notes: Resonance characterized by natural frequency (stiffness K, inertia J) and damping ratio; effective viscous coefficient can go negative at medium speed; active damping usable only above about 2 rev/s.
updated: "2026-12-04"
---

## Overview

An energized hybrid stepper does not hold its rotor rigidly: the magnetic field acts as a sinusoidal (softening) torsional spring about the commanded angle. Rotor and load inertia on that spring form a lightly damped resonator, which (a) adds compliance in series with the belt, (b) sets a load-angle lag proportional to torque demand, and (c) at medium speeds can self-excite (mid-band instability). The quantitative spring and frequency formulas below are from Jones; the mid-band material from vendor application guides is qualitative.

## Governing Equations

### 1. Torque–Angle Law
For a two-winding permanent-magnet or hybrid motor with step angle $S$:
$$
T(\theta) = -h\,\sin\!\Big(\frac{\pi}{2}\,\frac{\theta}{S}\Big) = -h\,\sin(N_r\theta), \qquad N_r = \frac{\pi}{2S}
$$
The torque curve has a period of four full steps. With two windings energized at torques $a$ and $b$, the composite peak is $h = \sqrt{a^2 + b^2}$ (hence $h_2 = \sqrt{2}\,h_1$ for equal currents), and the equilibrium shifts by $x = \frac{S}{\pi/2}\arctan(b/a)$; sine/cosine microstepping therefore keeps $h$ constant while moving the equilibrium.

### 2. Small-Signal Electromagnetic Spring
$$
k_\theta = \frac{\pi}{2}\,\frac{h}{S} = N_r\,h \quad [\text{N·m/rad}], \qquad k_{em} = \frac{k_\theta}{r_p^2} \quad [\text{N/m, reflected to the belt}]
$$
Below magnetic saturation $h \propto$ phase current, so $k_\theta \propto I$ (inference from the torque-per-ampere-turn proportionality; saturation flattens it near rated current).

### 3. Rotor + Load Natural Frequency
$$
\ddot\theta = -\frac{k_\theta}{\mu}\,\theta \quad\Longrightarrow\quad f_0 = \frac{1}{2\pi}\sqrt{\frac{k_\theta}{\mu}} = \sqrt{\frac{h}{8\pi\,\mu\,S}}, \qquad \mu = J_{\text{rot}} + m\,r_p^2
$$
($\mu$ uses the rigidly coupled load; with an elastic belt use the multi-DOF model in `references/dynamics/modal-analysis-reduced-order-state-space`.)

### 4. Large-Amplitude Softening (Derivation)
In the electrical angle $\varphi = N_r\theta$ the undamped rotor obeys the pendulum equation $\ddot\varphi = -\omega_0^2\sin\varphi$, so for oscillation amplitude $\varphi_0$
$$
\frac{f(\varphi_0)}{f_0} = \frac{\pi}{2\,K\!\big(\sin(\varphi_0/2)\big)}
$$
with $K$ the complete elliptic integral of the first kind; the frequency falls as amplitude grows and the restoring torque vanishes at $\varphi = \pm 180^\circ$ (two full steps), beyond which the rotor slips four steps.

### 5. Load-Angle Lag and Tangent Stiffness (Derivation)
A quasi-static field torque demand $T_L = (m\,a + F_{\text{fric}})\,r_p + J_{\text{rot}}\,a/r_p$ (load force plus the rotor's own inertia torque) deflects the rotor to
$$
\theta_L = \frac{1}{N_r}\arcsin\!\frac{T_L}{h}, \qquad k_{\theta,\tan} = N_r h\cos(N_r\theta_L) = N_r\sqrt{h^2 - T_L^2}
$$
so both positional lag and resonance frequency depend on torque utilization. Static friction $f$ gives a dead zone of width $d = \frac{S}{\pi/4}\arcsin(f/h)$.

### 6. Kinematic Excitation Frequencies (Derivation)
For belt speed $v$ and travel per revolution $2\pi r_p$:
$$
f_{\text{elec}} = \frac{N_r\,v}{2\pi r_p}, \qquad f_{\text{full-step}} = 4 f_{\text{elec}}
$$
Detent torque (typically about 10 % of holding torque, with an equilibrium at every step) and microstep non-linearity inject torque ripple at these frequencies; resonance is excited when one of them coincides with a structural or rotor mode.

### 7. Mid-Band Instability (Qualitative)
- Rotor inertia on the magnetic spring puts velocity 90° behind torque. Below the corner speed the chopper drive is a current source and adds no lag; above it the winding inductance limits current, the drive behaves as a voltage source and contributes a further ≈ 90°, so total lag approaches 180° and oscillation can grow (Geckodrive).
- Equivalent description: the effective viscous damping coefficient of the motor becomes negative at medium speed, driving the damping ratio to zero or below (Machine Design).
- Reported symptoms: onset at roughly 1200–3000 full steps/s (6–15 rev/s), rotor oscillation at 50–150 Hz growing over 0.1–10 s until synchronism is lost; half- and microstepping do not cure it (Dover Motion, Geckodrive).
- Remedies: electronic (second-order / viscous) damping in the drive, accelerating through the band rather than dwelling in it, or mechanical dampers.

## Assumptions & Valid Domain

- Ideal sinusoidal torque curve, constant phase-current amplitude (low speed, below the corner speed of `references/electromechanical/stepper-torque-bemf`), no saturation or detent harmonics in sections 2–5.
- $h$ must be the torque-curve peak at the *operating* current. For sine/cosine drive at RMS current $I_{\text{rms}}$, $h \approx T_{\text{hold,datasheet}}\,(I_{\text{rms}}/I_{\text{rated}})$ if the datasheet holding torque is quoted with two phases at rated current (inference from $h_2 = \sqrt2 h_1$; check the vendor convention).
- The mid-band figures come from vendor guides for conventional open-loop chopper drives; no quantitative model or data for current Trinamic-type drivers was found. Treat the band limits as indicative only.
- A statement found only in a search snippet (Acarnley's textbook: instability near the step rate where the electrical angular frequency equals $R/L$) could not be opened and is not relied on here.

## Simulation Notes (`printsim` / `kalico`)

- Put $k_{em}$ in series with belt stiffness: it lowers the axis mode slightly and adds a separate rotor mode at a few hundred Hz (see the worked example in `references/dynamics/modal-analysis-reduced-order-state-space`).
- Lowering `run_current` lowers $k_\theta$ and the rotor mode by $\sqrt{I}$, and increases acceleration-induced lag; this is one physical reason measured shaper frequencies shift with motor current.
- A 0.9° motor ($N_r = 100$) has twice the stiffness per unit holding torque of a 1.8° motor.
- Model the motor as $T = -h\sin(N_r(\theta - \theta_{\text{cmd}}))$ rather than as a linear spring when torque utilization exceeds about 40 % (tangent stiffness down by more than 8 %).

## Worked Example

`components/motors/ldo-42sth48-2504ac` ($T_{\text{hold}} = 0.55$ N·m, $J_{\text{rot}} = 84.5\ \text{g·cm}^2 = 8.45\times10^{-6}\ \text{kg·m}^2$, 1.8°, rated 2.5 A) on a 20-tooth 2GT pulley ($r_p = 6.366$ mm, 40 mm/rev) driving a rigidly coupled 0.382 kg toolhead; recomputed in Python.
- $k_\theta = 50 \times 0.55 = 27.5$ N·m/rad (same as $(\pi/2)h/S$ with $S = \pi/100$); $k_{em} = 27.5/(6.366\times10^{-3})^2 = 6.79\times10^5$ N/m.
- Unloaded rotor: $f_0 = \frac{1}{2\pi}\sqrt{27.5/8.45\times10^{-6}} = 287$ Hz.
- Reflected load $m r_p^2 = 1.548\times10^{-5}\ \text{kg·m}^2$ (1.83× rotor inertia) → $\mu = 2.393\times10^{-5}$, $f_0 = 170.6$ Hz at rated current; at 1.4 A RMS ($h = 0.308$ N·m, $k_\theta = 15.4$) $f_0 = 127.7$ Hz; at 1.0 A, 107.9 Hz.
- Load lag at $a = 20\ \text{m/s}^2$ (20,000 mm/s², no friction): toolhead $7.64\ \text{N} \times r_p = 0.0486$ N·m plus rotor inertia $J_{\text{rot}}a/r_p = 0.0265$ N·m gives $T_L = 0.0752$ N·m. At rated current this is 13.7 % of $h$: electrical lag 7.86°, mechanical 0.157°, i.e. 17.5 µm at the belt. At 1.4 A: 24.4 % of $h$, 31.4 µm. At $50\ \text{m/s}^2$ and 1.4 A: $T_L = 0.188$ N·m, 61 % of $h$, 83.6 µm, tangent stiffness factor 0.79.
- Softening: oscillation amplitude of half a full step (45° electrical) lowers the frequency by 3.8 %; one full step (90°) by 15.3 %.
- Excitation speeds: full-step travel 0.2 mm, so the full-step rate equals 170.6 Hz at 34 mm/s and the electrical frequency equals it at 136 mm/s. The vendor-quoted mid-band range of 6–15 rev/s corresponds to 240–600 mm/s on this pulley.

## Static torque–angle cross-checks

Oriental Motor's printed standard and high-resolution curves peak near 1.40 N·m. Digitizing their tangent at zero gives about 70 and 140 N·m/rad respectively, consistent with 50 and 100 electrical radians per shaft radian. The catalog plot illustrates the specified characteristics without reporting experimental scatter.

Jolliffe's Fig. 5.11 separates experimental and three-dimensional FEA curves. At about 0.45° mechanical displacement, the experimental single-phase points read approximately 0.60 N·m (3.5 A) and 1.50 N·m (7 A). The experimental peaks are about 1.50 and 2.42 N·m. Anchoring a sine independently to each peak predicts 0.57 and 0.93 N·m. At high current, the measured finite-angle stiffness on that motor is about 191 N·m/rad, against 118 N·m/rad from the sine. These are secants from zero to the first measured point. The chart cannot resolve the zero-angle derivative or a correction for other motor families.

### Current dependence of holding torque

Table 2 reports currents of 1.05, 1.53, 1.96, 2.35 and 2.73 A with torques of 0.1308, 0.1782, 0.2238, 0.2598 and 0.2862 N m. A normalized tanh curve fit only to the first and last measurements has a current scale of 3.209 A in the paper’s excitation convention. On the three intermediate currents its mean absolute percentage error is 1.43%, compared with 7.78% for a line through zero and the highest measurement. This checks amplitude interpolation on one motor. It does not identify the torque-angle derivative, the back-EMF constant, or a scale for an LDO printer motor.
