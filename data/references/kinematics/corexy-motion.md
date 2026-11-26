---
id: references/kinematics/corexy-motion
schema_version: 1
record_type: reference
domain: kinematics
title: CoreXY Kinematics, Force Coupling & Effective Inertia
summary: Forward/inverse position, velocity, acceleration, motor force coupling, and effective moving-mass transforms for CoreXY gantries.
tags:
  - corexy
  - kinematics
  - jacobian
  - inertia
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "\\Delta X, \\Delta Y"
    unit: m
    description: Toolhead Cartesian displacement along X and Y axes
  - symbol: "\\Delta A, \\Delta B"
    unit: m
    description: Linear belt displacement driven by stationary A and B motors
  - symbol: "r_p"
    unit: m
    description: Drive pulley pitch radius (e.g., 20T 2GT pulley -> r_p = 0.006366 m)
  - symbol: "m_t"
    unit: kg
    description: Dressed toolhead + X-carriage moving mass (moves in X and Y)
  - symbol: "m_g"
    unit: kg
    description: X-gantry beam + rail + Y-carriages mass excluding toolhead (moves in Y only)
  - symbol: "J_r"
    unit: kg*m^2
    description: Single motor rotor + drive pulley rotational inertia
constants:
  diagonal_speed_factor: 1.4142135623730951
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/electromechanical/stepper-torque-bemf
  - components/motors/ldo-42sth48-2504ac
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
sources:
  - type: paper
    title: CoreXY Principles of Operation (Ilan Moyer, MIT)
    url: https://corexy.com/theory.html
    accessed: "2026-11-26"
  - type: github
    title: Klipper / Kalico CoreXY Kinematics Implementation (corexy.py)
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/kinematics/corexy.py
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

CoreXY couples two frame-mounted motors ($A$ and $B$) to the Cartesian toolhead coordinates $(X, Y)$ through two long continuous belts. Mounting both motors on the frame eliminates motor mass from the moving gantry at the expense of longer belt loops and coupled $A/B$ force dynamics.

## Governing Equations

### 1. Position, Velocity, and Acceleration Transforms
$$
\begin{bmatrix} \Delta A \\ \Delta B \end{bmatrix}
=
\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
\begin{bmatrix} \Delta X \\ \Delta Y \end{bmatrix},
\qquad
\begin{bmatrix} \Delta X \\ \Delta Y \end{bmatrix}
=
\frac{1}{2}
\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
\begin{bmatrix} \Delta A \\ \Delta B \end{bmatrix}
$$

The same linear Jacobian applies to velocity $(\dot{A}, \dot{B})$ and acceleration $(\ddot{A}, \ddot{B})$. Motor angular velocity is $\omega_A = \dot{A} / r_p$ and $\omega_B = \dot{B} / r_p$.

### 2. Force & Torque Coupling (Rigid-Belt Quasi-Static Model)
By virtual work ($F_X \delta X + F_Y \delta Y = F_A \delta A + F_B \delta B$):
$$
F_X = F_A + F_B, \qquad F_Y = F_A - F_B
$$
$$
F_A = \frac{1}{2}(F_X + F_Y), \qquad F_B = \frac{1}{2}(F_X - F_Y)
$$

Each motor provides belt tension differential $F_i = \tau_i / r_p$ (less rotational inertia $J_r \ddot{\theta}_i / r_p$).

### 3. Effective Reflected Mass per Motor
Including rotor + pulley inertia $m_{\text{rot}} = J_r / r_p^2$ on each motor:
- **Pure $X$ move ($\ddot{Y} = 0$, both motors co-rotate equally):**
  $$
  F_A = F_B = \left(\frac{m_t}{2} + m_{\text{rot}}\right)\ddot{X}
  $$
- **Pure $Y$ move ($\ddot{X} = 0$, motors counter-rotate equally):**
  $$
  F_A = -F_B = \left(\frac{m_t + m_g}{2} + m_{\text{rot}}\right)\ddot{Y}
  $$
- **Pure $45^\circ$ diagonal move ($\ddot{X} = \ddot{Y} = a_{\text{diag}}/\sqrt{2}$, only motor $A$ moves, $\ddot{A} = \sqrt{2}\,a_{\text{diag}}, \ddot{B} = 0$):**
  $$
  F_A = \left(\frac{2 m_t + m_g}{4} + m_{\text{rot}}\right)\ddot{A}
  $$

## Assumptions & Valid Domain

- Assumes identical pulley pitch radii ($r_A = r_B = r_p$), orthogonal gantry rails, and negligible belt elasticity for kinematic trajectory generation.
- For high-acceleration ringing and input shaper prediction in `printsim`, couple these equations with axial belt stiffness from `references/dynamics/belt-stiffness-resonance`.

## Simulation Notes (`printsim` / `kalico`)

- **Peak motor RPM occurs on $\pm 45^\circ$ diagonal moves**, not pure $X/Y$ moves: at Cartesian feedrate $v_{\text{diag}}$, the active motor belt velocity reaches $\sqrt{2}\,v_{\text{diag}}$, making diagonal travel the worst case for stepper back-EMF torque drop.
- **Peak gantry force occurs on pure $Y$ moves**, where both the toolhead ($m_t$) and X-beam ($m_g$) must accelerate together.

## Worked Example

For a Voron-class CoreXY using `components/motors/ldo-42sth48-2504ac` ($J_r = 8.45 \times 10^{-6}\ \text{kg}\cdot\text{m}^2$) with a 20T 2GT pulley ($r_p = \frac{20 \times 0.002}{2\pi} = 6.366 \times 10^{-3}\ \text{m}$):
- Reflected rotor mass per motor: $m_{\text{rot}} = \frac{8.45 \times 10^{-6}}{(6.366 \times 10^{-3})^2} \approx 0.208\ \text{kg}$ ($208\ \text{g}$!).
- On a $500\ \text{mm/s}$ diagonal move, active belt speed is $\sqrt{2} \times 0.500 = 0.707\ \text{m/s}$, corresponding to $\omega_A = 111.1\ \text{rad/s} \approx 1061\ \text{RPM}$.
