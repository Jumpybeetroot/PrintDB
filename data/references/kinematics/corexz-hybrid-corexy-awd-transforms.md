---
id: references/kinematics/corexz-hybrid-corexy-awd-transforms
schema_version: 1
record_type: reference
domain: kinematics
title: CoreXZ, Hybrid CoreXY (Markforged), Cartesian & AWD Transforms and Reflected Mass
summary: Stepper-space transforms Klipper/Kalico use for CoreXZ, hybrid CoreXY/CoreXZ, Cartesian and generic-Cartesian (including AWD multi-motor belts), with the motor-space mass matrix and per-motor reflected mass for each topology.
tags:
  - kinematics
  - corexz
  - hybrid-corexy
  - markforged
  - cartesian
  - awd
  - inertia
  - printsim
  - kalico
verification: calculated
used_by:
  - printsim
  - kalico
variables:
  - symbol: "X, Y, Z"
    unit: m
    description: Toolhead Cartesian position
  - symbol: "q_A, q_B"
    unit: m
    description: Stepper (belt) coordinates as defined by each kinematics class
  - symbol: "F_A, F_B"
    unit: N
    description: Belt force delivered by each stepper group (generalised force conjugate to q_A, q_B)
  - symbol: "m_t"
    unit: kg
    description: Mass that moves in both coupled axes (dressed toolhead and its carriage)
  - symbol: "m_g"
    unit: kg
    description: Mass that moves only in the gantry-travel axis (X beam, rail, end joints); for CoreXZ the axis is Z
  - symbol: "m_{\\text{rot}}"
    unit: kg
    description: Reflected rotor plus pulley inertia of one motor, J_r / r_p^2
  - symbol: "n"
    unit: dimensionless
    description: Number of motors sharing one belt or axis (2 for AWD)
  - symbol: "C"
    unit: dimensionless
    description: Generic-Cartesian coefficient matrix, one row (a_x, a_y, a_z) per stepper
related_ids:
  - references/kinematics/corexy-motion
  - references/dynamics/belt-stiffness-resonance
  - references/electromechanical/stepper-torque-bemf
  - components/motors/ldo-42sth48-2504ac
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
  - references/dynamics/modal-analysis-reduced-order-state-space
sources:
  - type: github
    title: Klipper CoreXZ kinematics (klippy/kinematics/corexz.py)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/kinematics/corexz.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper CoreXZ step generation (klippy/chelper/kin_corexz.c)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/chelper/kin_corexz.c
    accessed: "2026-11-26"
  - type: github
    title: Klipper hybrid CoreXY kinematics (klippy/kinematics/hybrid_corexy.py)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/kinematics/hybrid_corexy.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper hybrid CoreXZ kinematics (klippy/kinematics/hybrid_corexz.py)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/kinematics/hybrid_corexz.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper CoreXY step generation (klippy/chelper/kin_corexy.c) - plus/minus stepper functions reused by hybrid CoreXY
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/chelper/kin_corexy.c
    accessed: "2026-11-26"
  - type: github
    title: Klipper Cartesian kinematics (klippy/kinematics/cartesian.py)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/kinematics/cartesian.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper generic Cartesian kinematics (klippy/kinematics/generic_cartesian.py) - coefficient matrix, pseudo-inverse forward kinematics
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/kinematics/generic_cartesian.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper generic Cartesian step generation (klippy/chelper/kin_generic.c)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/chelper/kin_generic.c
    accessed: "2026-11-26"
  - type: github
    title: Klipper stepper rails (klippy/stepper.py) - LookupMultiRail adds stepper_x1, stepper_x2, ... to the same rail
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/stepper.py
    accessed: "2026-11-26"
  - type: github
    title: Klipper Config Reference - generic_cartesian carriages syntax and CoreXY AWD example
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Config_Reference.md
    accessed: "2026-11-26"
  - type: github
    title: Kalico hybrid CoreXY kinematics (klippy/kinematics/hybrid_corexy.py) - invert_kinematics, multi-stepper X rail
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/kinematics/hybrid_corexy.py
    accessed: "2026-11-26"
  - type: github
    title: Kalico Config Reference - hybrid_corexy / hybrid_corexz invert_kinematics option
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/docs/Config_Reference.md
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

Every Cartesian-style kinematics in Klipper/Kalico is a constant linear map from toolhead coordinates to stepper coordinates, $\mathbf{q} = C\,[X\ Y\ Z]^{\mathsf T}$. This document lists those maps for the topologies not covered by `references/kinematics/corexy-motion`, and derives the motor-space mass matrix for each so per-motor force and torque can be computed in the same style. The transforms are read from firmware source; the reflected-mass results are a rigid-belt derivation (hence `verification: calculated`).

## Governing Equations

### 1. Stepper-Space Transforms (from source)

| Kinematics | Stepper coordinates | Forward |
| :--- | :--- | :--- |
| `cartesian` | $q_x = X,\ q_y = Y,\ q_z = Z$ | identity |
| `corexz` | $q_x = X + Z,\ q_y = Y,\ q_z = X - Z$ | $X = \tfrac12(q_x + q_z),\ Z = \tfrac12(q_x - q_z)$ |
| `hybrid_corexy` | $q_x = X - Y,\ q_y = Y,\ q_z = Z$ | $X = q_x + q_y,\ Y = q_y$ |
| `hybrid_corexz` | $q_x = X - Z,\ q_y = Y,\ q_z = Z$ | $X = q_x + q_z,\ Z = q_z$ |
| `generic_cartesian` | $q_i = a_{x,i} X + a_{y,i} Y + a_{z,i} Z$ | $[X\ Y\ Z]^{\mathsf T} = (C^{\mathsf T}C)^{-1} C^{\mathsf T}\mathbf{q}$ |

- Hybrid kinematics with a `[dual_carriage]` drive the second X carriage with the opposite sign ($q = X + Y$, forward $X = q - q_y$).
- Kalico `main` adds `invert_kinematics` to both hybrid classes, swapping the signs ($q_x = X + Y$, forward $X = q_x - q_y$), and builds the hybrid X rail as a multi-stepper rail in which any additional X stepper receives the opposite-sign function.
- `generic_cartesian` (Klipper mainline; no such file on Kalico `main` when accessed) takes the row $(a_x, a_y, a_z)$ from each stepper's `carriages` string, e.g. `carriage_x-carriage_y`, and rejects configurations whose $C^{\mathsf T}C$ is singular.

### 2. Multi-Motor Axes and AWD
Additional motors do not change the transform. In the fixed kinematics classes, sections `stepper_x1`, `stepper_y1`, ... join the same rail and receive the same stepper function; in `generic_cartesian` an AWD CoreXY is declared by giving two steppers identical `carriages` strings. With $n$ identical motors on a belt, each delivers $1/n$ of the belt force and the belt carries $n\,m_{\text{rot}}$ of reflected rotor mass.

### 3. Mass Matrix by Virtual Work
With kinetic energy $T = \tfrac12\dot{\mathbf{x}}^{\mathsf T} M_x \dot{\mathbf{x}} + \tfrac12\sum m_{\text{rot}}\dot{q}_i^2$ and $\dot{\mathbf{x}} = J\dot{\mathbf{q}}$, the generalised belt forces are
$$
\mathbf{F}_q = \left(J^{\mathsf T} M_x J + M_{\text{rot}}\right)\ddot{\mathbf{q}} + J^{\mathsf T}\mathbf{F}_{\text{ext}}
$$

### 4. CoreXZ ($M_x = \operatorname{diag}(m_t,\ m_t + m_g)$ in X, Z)
$$
M_q = \frac14\begin{bmatrix} 2m_t + m_g & -m_g \\ -m_g & 2m_t + m_g \end{bmatrix} + m_{\text{rot}} I
$$
- Pure X: $F_A = F_B = \left(\tfrac{m_t}{2} + m_{\text{rot}}\right)\ddot{X}$.
- Pure Z: $F_A = -F_B = \left(\tfrac{m_t + m_g}{2} + m_{\text{rot}}\right)\ddot{Z} + \tfrac12 (m_t + m_g)\,g$; the gravity term is a static holding load on both motors with opposite signs.

The matrix is identical to CoreXY's with Y replaced by Z; only gravity differs.

### 5. Hybrid CoreXY ($q_A = X - Y$, $q_B = Y$)
Here $X = q_A + q_B$, $Y = q_B$, so
$$
M_q = \begin{bmatrix} m_t + m_{\text{rot},A} & m_t \\ m_t & 2m_t + m_g + m_{\text{rot},B} \end{bmatrix},\qquad F_A = F_X,\quad F_B = F_X + F_Y
$$
- Pure X ($\ddot{q}_A = \ddot{X}$, $\ddot{q}_B = 0$): $F_A = (m_t + m_{\text{rot},A})\ddot{X}$, and the stationary Y drive must react $F_B = m_t\ddot{X}$.
- Pure Y ($\ddot{q}_A = -\ddot{Y}$, $\ddot{q}_B = \ddot{Y}$): $F_A = -m_{\text{rot},A}\ddot{Y}$ (the X motor spins only to keep X fixed), $F_B = (m_t + m_g + m_{\text{rot},B})\ddot{Y}$.
- With $n_Y$ Y motors, $m_{\text{rot},B} = n_Y m_{\text{rot}}$ and each supplies $F_B / n_Y$.
- With `invert_kinematics` the off-diagonal sign flips and $F_B = F_Y - F_X$.

The X motor's belt speed is $|\dot{X} - \dot{Y}|$: zero on one $45^\circ$ diagonal and $\sqrt{2}\,v$ on the other.

### 6. Cartesian and AWD CoreXY
- Cartesian: $F_x = (m_x + n\,m_{\text{rot}})\ddot{X}$ per axis, shared by $n$ motors; a bed-slinger's Y mass is the bed, not the gantry.
- AWD CoreXY ($n = 2$ per belt): replace $m_{\text{rot}}$ by $2m_{\text{rot}}$ in the CoreXY matrix and halve the belt force per motor, e.g. pure X: $F_{\text{motor}} = \left(\tfrac{m_t}{4} + m_{\text{rot}}\right)\ddot{X}$; pure Y: $\left(\tfrac{m_t + m_g}{4} + m_{\text{rot}}\right)\ddot{Y}$.

## Assumptions & Valid Domain

- Inextensible massless belts, identical pulley radii, no friction; belt compliance is treated in `references/dynamics/belt-stiffness-resonance`.
- The hybrid CoreXY coupling term assumes the X belt is routed over the moving gantry with the X motor on the frame (the Markforged arrangement the source comments name); a gantry-mounted X motor is plain Cartesian.
- AWD load sharing assumes equal motors, equal current and correct phase alignment between paired motors; any mismatch makes the motors fight through the belt.
- Firmware limits (`max_z_velocity`, `max_z_accel`) apply in Cartesian space; nothing in these classes limits per-stepper speed.

## Simulation Notes (`printsim` / `kalico`)

- Implement all of these as one matrix $C$ per printer; forward kinematics is the pseudo-inverse, exactly as `generic_cartesian.calc_position` does.
- Rotor inertia does not divide by $n$: AWD halves the load share but each motor still accelerates its own rotor, so the benefit shrinks as $m_{\text{rot}}$ dominates.
- For hybrid CoreXY, torque-check the Y motors on X moves as well as Y moves because of the $m_t\ddot{X}$ reaction.

## Worked Example

`components/motors/ldo-42sth48-2504ac` rotor ($J_r = 8.45\times10^{-6}$ kg·m²) on a 20T GT2 pulley ($r_p = 6.366$ mm): $m_{\text{rot}} = 0.2085$ kg. Toolhead $m_t = 0.382$ kg (`assemblies/toolheads/voron-stealthburner-cw2-revo-baseline`, calculated tier), illustrative gantry mass $m_g = 0.600$ kg, acceleration $10$ m/s².

| Case | Force per motor |
| :--- | :--- |
| CoreXY / CoreXZ pure X, 2 motors | $(0.191 + 0.2085)\times 10 = 3.99$ N |
| CoreXY pure Y (or CoreXZ pure Z, inertial part) | $(0.491 + 0.2085)\times 10 = 6.99$ N |
| CoreXZ Z holding load (gravity) | $\tfrac12 (0.982)(9.80665) = 4.82$ N |
| AWD CoreXY pure X / pure Y | $3.04$ N / $4.54$ N |
| Hybrid CoreXY pure X: X motor / Y reaction | $5.90$ N / $3.82$ N |
| Hybrid CoreXY pure Y: X motor / single Y motor | $-2.08$ N / $11.90$ N |
| Cartesian X, single motor | $5.90$ N |

Going from 2WD to AWD on the pure-Y move cuts per-motor torque from $6.99 \times 0.006366 = 0.0445$ N·m to $0.0289$ N·m (a 35 % reduction, not 50 %), because $m_{\text{rot}}$ is $46\,\%$ of the AWD per-motor load.
