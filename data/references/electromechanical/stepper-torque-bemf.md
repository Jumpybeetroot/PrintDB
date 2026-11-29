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
    description: Per-phase torque constant and back-EMF constant, both peak (amplitude) referenced - torque amplitude per ampere of phase current and peak back-EMF volts per rad/s; equal in SI units for an ideal sinusoidal 2-phase stepper. Trinamic's C_BEMF is the RMS-referenced equivalent, K_e / sqrt(2)
related_ids:
  - references/kinematics/corexy-motion
  - components/motors/ldo-42sth48-2504ac
  - components/motors/ldo-36sth20-1004ahg
  - components/motors/ldo-42sth48-2804ah
  - components/motors/leadshine-42cm06
  - components/motors/moons-ms17hd6p4200
  - components/motors/nanotec-st4118l3004-a
  - components/motors/nanotec-st4118l1804-a
  - components/motors/nanotec-sc4118l1804-eno05k
sources:
  - type: paper
    title: Control of Stepping Motors — A Tutorial (Douglas W. Jones, University of Iowa)
    url: https://homepage.divms.uiowa.edu/~jones/step/
    accessed: "2026-11-26"
    notes: Tutorial index page; the section actually used is the physics page listed below.
  - type: datasheet
    title: Analog Devices / Trinamic TMC2209 & TMC5160 Stepper Driver Application Notes
    url: https://www.analog.com/en/products/tmc2209.html
    accessed: "2026-11-26"
    notes: Product page pointer; not opened in the 2026-11-26 audit. The datasheet text was read from the mirror listed below.
  - type: paper
    title: Control of Stepping Motors — A Tutorial, Section 2 Stepping Motor Physics (Douglas W. Jones, University of Iowa)
    url: https://homepage.divms.uiowa.edu/~jones/step/physics.html
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Ideal sinusoidal torque curve T = -h sin(((pi/2)/S) theta), so N_r = (pi/2)/S = 50 for a 1.8 deg step and 100 for 0.9 deg; two-winding holding torque h2 = 2^0.5 h1 with both windings at rated current (the sqrt(2) in section 2); composite microstepping torque h = (a^2 + b^2)^0.5; qualitative statements that winding inductance sets current rise/fall time, that torque is flat up to a cutoff speed and falls above it, and that counter EMF grows in amplitude and frequency with speed. It gives no voltage-balance or corner-speed formula."
  - type: datasheet
    title: TMC2209 Datasheet Rev. 1.09 (2023-FEB-16), ADI Trinamic — section 6.4 Velocity Based Scaling, "Understanding the back EMF constant of a motor" (printed p. 44)
    url: https://media.githubusercontent.com/media/slimcdk/esphome-custom-components/master/esphome/components/tmc2209/docs/TMC2209_datasheet_rev1.09.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Mirror of the vendor PDF. C_BEMF [V/(rad/s)] = HoldingTorque [Nm] / (2 x I_COILNOM [A]), with holding torque reached at I_COILNOM in both coils; C_BEMF numerically equals the torque constant in SI units and is stated to be the RMS voltage per coil. The peak-referenced K_e used here is sqrt(2) times that. Section 11.5: at very high velocities the full sinusoidal current is no longer driven, typically where back EMF exceeds the supply voltage. The TMC5160A Rev. 1.18 datasheet (section 7.4, read from previously extracted text) repeats the same formula."
  - type: paper
    title: MathWorks Simscape Electrical documentation — Stepper Motor block equations
    url: https://www.mathworks.com/help/sps/ref/steppermotor.html
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. e_A = -K_m w sin(N_r theta), e_B = K_m w cos(N_r theta); di_A/dt = (v_A - R i_A - e_A)/L; T_e = -K_m i_A sin(N_r theta) + K_m i_B cos(N_r theta) (plus magnetizing-resistance and detent terms). One K_m (N m/A) serves as both torque and back-EMF amplitude constant. Supports sections 1 and 2."
  - type: paper
    title: Step Motor Basics guide (Geckodrive), forum-hosted PDF copy
    url: https://www.forum.linuxcnc.org/media/kunena/attachments/28339/Step_motor_basics.pdf
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Constant torque up to the corner speed, then current limited by inductive reactance and torque inversely proportional to speed (constant power); doubling supply voltage doubles torque at any speed in that region; output power proportional to supply voltage over the square root of inductance. Supports the qualitative content of sections 3 and 4; it gives no closed-form corner-speed expression.
  - type: paper
    title: Microchip AN907 — Stepping Motors Fundamentals (DS00907A)
    url: https://ww1.microchip.com/downloads/en/appnotes/00907a.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. R-L winding model, I(t) = (V/R)(1 - exp(-t R/L)) (eq. 5), dI/dt = V/L at switch-on (eq. 6); supports the L/R time constant in section 4."
  - type: github
    title: Klipper docs/Config_Reference.md — TMC driver run_current
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
    notes: Added 2026-11-26. run_current is specified in amps RMS.
  - type: datasheet
    title: "Nanotec ST4118 / SC4118 product pages, torque-speed tables at 24 V and 48 V"
    url: https://www.nanotec.com/us/en/products/1333-sc4118l1804-eno05k
    sha256: 128319fb66941b4ee8814721f936fd4f5cb65c98a991245101d58a2e4d2203ba
    accessed: "2026-11-29"
    notes: "Added 2026-11-29 for section 5. Tabulated torque vs rpm for six ST4118/SC4118 NEMA 17 windings to 3375-7000 rpm, read from each page's window.curveData JSON. The three used most are stored as components/motors/nanotec-st4118l3004-a, nanotec-st4118l1804-a and nanotec-sc4118l1804-eno05k with their own page hashes. Nanotec does not state the drive, step mode or test method; unrounded values (e.g. 0.499949 N.m) suggest bench readings."
  - type: paper
    title: "Sato, K. (Oriental Motor), Lower-Loss Technology for a Stepping Motor, Power Transmission Engineering, April 2009"
    url: https://ik.imagekit.io/agmamedia/issues/0409/sato.pdf
    sha256: 41f6ada0334800fd948027fdadafc1a3cc1b13aaad1c835ba79b551e8c7f8a56
    accessed: "2026-11-29"
    notes: "Added 2026-11-29 for section 5. Field iron loss of a conventional 60 mm sq x 60 mm, 2-phase, 50 pole-pair, 1.6 ohm, 1.7 A, 1.2 N.m hybrid stepper, measured by spinning it from outside through a torque meter: W0 = 7.84e-4 N^1.44 W with N in r/min (eq. 4, Table 1), i.e. a drag torque of 7.49e-3 N^0.44 N.m (0.16 N.m at 1000 r/min, 0.24 N.m at 2550 r/min). Eddy loss scales with N^2 and hysteresis with N per unit mass (eqs. 2-3)."
updated: "2026-11-29"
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
For a 2-phase motor with rated holding torque $\tau_{\text{hold}}$ at rated current $I_{\text{rated}}$ (both phases energized at $\pm I_{\text{rms}}$ or datasheet convention; the $\sqrt{2}$ below assumes the usual two-winding rating, both phases carrying $I_{\text{rated}}$):
$$
K_t \approx \frac{\tau_{\text{hold}}}{\sqrt{2}\,I_{\text{rated}}} \quad [\text{N}\cdot\text{m/A}], \qquad K_e = K_t \quad [\text{V}\cdot\text{s/rad}]
$$
*(Note: Check whether a specific vendor datasheet specifies holding torque with 2 phases energized at rated DC current; in that convention $K_t \approx \tau_{\text{hold}} / (\sqrt{2}\,I_{\text{rated}})$.)*

**Peak versus RMS reference.** $K_t$ and $K_e$ as defined here are per-phase *peak* constants: one phase carrying current $i$ produces a torque amplitude $K_t\,i$, and the back-EMF of one phase has peak amplitude $K_e\,\omega$ (as used in section 1). With sine/cosine microstepping at amplitude $I_{\text{peak}}$ the low-speed torque is $\tau_0 = K_t\,I_{\text{peak}}$. Trinamic datasheets quote the same quantity RMS-referenced, $C_{\text{BEMF}} = \tau_{\text{hold}} / (2\,I_{\text{rated}})$ in volts RMS per coil per rad/s, so $K_e = \sqrt{2}\,C_{\text{BEMF}}$.

### 3. Chopper Corner Speed & High-Speed Pull-Out Envelope
The driver loses full current regulation when the sum of inductive reactance voltage $\omega_e L I_{\text{peak}}$ and back-EMF $K_e \omega$ approaches available bus voltage $V_{\text{bus}}$:
$$
\omega_{\text{corner}} \approx \frac{V_{\text{bus}} - R I_{\text{peak}}}{\sqrt{(N_r L I_{\text{peak}})^2 + K_e^2}}
$$

This closed form is an approximation written for this reference, not an expression taken from a cited source (the sources give the corner-speed behaviour only qualitatively). The steady-state phasor balance it stands in for, with current in phase with the back-EMF, is $V_{\text{bus}}^2 = (R I_{\text{peak}} + K_e\omega)^2 + (N_r\omega L I_{\text{peak}})^2$; the two agree within a few percent when $R I_{\text{peak}} \ll V_{\text{bus}}$.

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

- Neglects iron core hysteresis/eddy-current losses, magnetic saturation above rated current, and mid-band mechanical resonance dips. Section 5 checks the first two against measured NEMA 17 curves.
- Sections 2-3 put the current in phase with the back-EMF. Real drives do not stop there: see section 5 for the behaviour above the corner.
- For high-accuracy `printsim` velocity-limit checks, prefer digitized manufacturer `torque_speed` CSV curves when available and use this analytical model to interpolate across bus voltages ($V_{\text{bus}}$) or drive currents ($I_{\text{rms}}$).

### 5. Comparison with Measured Torque-Speed Curves (2026-11-29)

Checked against 30 manufacturer curves of 16 NEMA 17/23 windings: the 17 voltage rows of the 10 `torque_speed` CSVs on PrintDB motor records from LDO, Kraken, Leadshine, MOONS' and StepperOnline (12-60 V, full/half-step chopper pull-out, to 900-2400 rpm), plus 13 rows for six Nanotec ST4118/SC4118 windings (12-48 V, to 2500-7000 rpm).

- **Torque constant.** At low speed the Nanotec curves at rated current read $1.00 \pm 0.03\,\tau_{\text{hold}}$, as section 2 predicts for sine-commutated current, $\tau_0 = K_t\,\sqrt{2}\,I_{\text{rms}}$. Full-step chopper pull-out curves read $0.66$-$0.85\,\tau_{\text{hold}}$, matching the full-step two-phase-on pull-out limit $\tau_{\text{hold}}\cos 45^\circ = 0.707\,\tau_{\text{hold}}$, where adjacent step torque curves cross. So $K_t = \tau_{\text{hold}}/(\sqrt{2}\,I_{\text{rated}})$ holds to about $\pm 10\%$; no curve supports a torque constant half that size.
- **Knee.** Near the corner of section 3, measured torque starts falling at roughly 0.6-0.8 of the corner speed. At the corner it is 0.75-0.9 of the flat value, so the in-phase balance is up to about 15-25% optimistic in that band. Example: Nanotec ST4118L3004-A at 48 V, 3 A reads 0.44 N.m at 1500 rpm and 0.38 N.m at 1875 rpm, against 0.50 N.m from the balance.
- **Above the corner.** With the current in phase with the back-EMF, torque reaches zero at $K_e\omega = V_{\text{bus}}$. No measured curve shows this. Chopper and closed-loop drives shift the current to lead the back-EMF, a negative d-axis component that acts as natural field weakening, and torque keeps falling roughly as $1/\omega$. The envelope with the best current angle,
  $$\max\ K_t\, i_q \quad \text{s.t.}\ \ i_d^2 + i_q^2 \le I_{\text{peak}}^2,\ \ (R\,i_d - X\,i_q)^2 + (R\,i_q + X\,i_d + K_e\omega)^2 \le V_{\text{bus}}^2,\ \ X = N_r\,\omega\,L,$$
  tends to $\tau \to K_t V_{\text{bus}}/(N_r\,\omega\,L)$. Times a constant 0.6-1.0 (the step-mode factor above), it tracks every curve across its whole speed range. The Nanotec SC4118L1804-ENO05K encoder motor follows it within 3% from 1500 to 4000 rpm at 48 V.
- **Iron-loss drag.** Sato's 60 mm motor loses $7.84\times10^{-4} N^{1.44}$ W; scaled by iron volume to a 48 mm NEMA 17 ($\times 0.40$) that would be a drag of about $3.0\times10^{-3} N^{0.44}$ N.m (0.09 N.m at 2550 rpm). Fitting $\tau = c\,\tau_{\text{env}} - k N^{0.44}$ to the NEMA 17 curves that reach 3000+ rpm (all Nanotec rows) gives $k$ between $-0.44$ and $+0.03$ times that scaled value: drag at 2550 rpm between $-0.04$ and $+0.003$ N.m. Measured NEMA 17 shaft torque therefore leaves room for at most a few hundredths of a N.m of speed-dependent drag up to 3-6 kHz electrical, which is within the $\pm 20\%$ $R$/$L$ tolerance.

## Simulation Notes (`printsim` / `kalico`)

- **RMS vs. Peak current:** Klipper/Kalico `run_current` sets **RMS** current; peak phase current is $I_{\text{peak}} = \sqrt{2}\,I_{\text{rms}}$.
- **0.9° vs. 1.8° motors:** Because $N_r = 100$ doubles electrical frequency $\omega_e = N_r \omega$, a $0.9^\circ$ motor with identical $L$ hits its corner speed at half the mechanical RPM of a $1.8^\circ$ motor unless paired with lower $L$ or higher $V_{\text{bus}}$ (48 V).

## Worked Example

For `components/motors/ldo-42sth48-2504ac` ($L = 1.5\ \text{mH}$, $R = 1.2\ \Omega$, $N_r = 50$, $\tau_{\text{hold}} = 0.55\ \text{N}\cdot\text{m}$) driven at $I_{\text{rms}} = 1.4\ \text{A}$ ($I_{\text{peak}} = 1.98\ \text{A}$) on $V_{\text{bus}} = 24\ \text{V}$:
- $K_e \approx 0.55 / (\sqrt{2}\times 2.5) = 0.156\ \text{V}\cdot\text{s/rad}$ (peak; the Trinamic RMS-referenced value is $0.55 / (2 \times 2.5) = 0.110\ \text{V}\cdot\text{s/rad}$)
- $N_r L I_{\text{peak}} = 50 \times 0.0015 \times 1.98 = 0.149\ \text{V}\cdot\text{s/rad}$
- $\omega_{\text{corner}} \approx (24 - 2.38) / \sqrt{0.149^2 + 0.156^2} \approx 100.5\ \text{rad/s} \approx 960\ \text{RPM}$ (the phasor balance of section 3 gives $103.3\ \text{rad/s} \approx 987\ \text{RPM}$).
- $\tau_{\text{elec}} = L / R = 0.0015 / 1.2 = 1.25\ \text{ms}$.
