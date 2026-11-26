---
id: references/dynamics/belt-stiffness-resonance
schema_version: 1
record_type: reference
domain: dynamics
title: Timing Belt Axial Stiffness & Motion Axis Natural Resonance
summary: Spring stiffness of single and dual-span timing belts, transverse string-pluck tension formula, and fundamental damped natural frequency for 3D printer axes.
tags:
  - belt
  - stiffness
  - resonance
  - vibrations
  - corexy
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "EA"
    unit: N
    description: Belt specific axial tensile stiffness (force per unit strain, tensile_stiffness_n_per_strain)
  - symbol: "L_1, L_2"
    unit: m
    description: Free belt span lengths on either side of the driven carriage
  - symbol: "k_{\\text{eff}}"
    unit: N/m
    description: Effective linear spring stiffness acting on the moving mass
  - symbol: "m_{\\text{eff}}"
    unit: kg
    description: Effective moving mass of the axis (toolhead m_t on X; m_t + m_g on Y)
  - symbol: "f_n, f_d"
    unit: Hz
    description: Undamped and damped natural resonance frequencies
  - symbol: "\\zeta"
    unit: dimensionless
    description: Modal damping ratio (typically 0.05 to 0.12 for 3D printer belt axes; Klipper/Kalico defaults to 0.10)
  - symbol: "T"
    unit: N
    description: Installed static belt tension
  - symbol: "\\mu"
    unit: kg/m
    description: Belt linear mass density (mass_g_per_m * 1e-3)
constants:
  default_klipper_damping_ratio: 0.1
related_ids:
  - references/kinematics/corexy-motion
  - references/dynamics/input-shaping-zv-mzv-ei
  - components/belts/gates-2gt-6mm-ll
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
sources:
  - type: paper
    title: Mechanical Vibrations (Singiresu S. Rao) — Single-DOF Spring-Mass-Damper & Taut String Theory
    url: https://www.pearson.com/
    accessed: "2026-11-26"
  - type: datasheet
    title: Gates Light Power & Precision Drive Design Manual (PowerGrip GT2/GT3; distributor-hosted copy)
    url: https://www.maxiparts.com.au/Documents/Supplier/Gates/light-power-and-precision-manual.pdf
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

In belt-driven 3D printers, axial elasticity of the timing belt(s) acting against the inertia of the dressed toolhead (and X-gantry beam on $Y$) is typically the primary driver of the lowest-frequency ringing mode measured by Klipper/Kalico `SHAPER_CALIBRATE`.

## Governing Equations

### 1. Single & Dual-Span Belt Axial Stiffness
A belt span of length $L$ and axial rigidity $EA$ behaves as a linear spring of stiffness $k = EA / L$. When a carriage sits between two anchored/pulley spans $L_1$ and $L_2$, both spans resist displacement in parallel:
$$
k_{\text{belt}}(x) = EA \left(\frac{1}{L_1(x)} + \frac{1}{L_2(x)}\right)
$$

Stiffness reaches its **minimum** when the carriage is centered ($L_1 = L_2 = L_{\text{total}}/2$), giving $k_{\text{min}} = 4 EA / L_{\text{total}}$.

### 2. Fundamental Natural & Damped Frequency
Combining belt stiffness in series with frame/mount compliance $k_{\text{struct}}$ ($\frac{1}{k_{\text{eff}}} = \frac{1}{k_{\text{belt}}} + \frac{1}{k_{\text{struct}}}$):
$$
f_n = \frac{1}{2\pi}\sqrt{\frac{k_{\text{eff}}}{m_{\text{eff}}}}, \qquad f_d = f_n\sqrt{1 - \zeta^2}
$$

For CoreXY with two parallel belts contributing to $X$ or $Y$ motion, multiply single-belt span stiffness accordingly (accounting for the longer total belt loop path around the perimeter).

### 3. Transverse Belt Pluck Frequency vs. Static Tension (Tuning Formula)
When plucking a free belt span of length $L_{\text{span}}$ to measure tension with a phone/accelerometer:
$$
f_{\text{pluck}} = \frac{1}{2 L_{\text{span}}}\sqrt{\frac{T}{\mu}} \quad \Longleftrightarrow \quad T = 4\,\mu\,L_{\text{span}}^2\,f_{\text{pluck}}^2
$$

## Assumptions & Valid Domain

- Axial belt stiffness $EA$ is approximately linear within normal printer tensions ($15\text{–}35\ \text{N}$), though tooth shear compliance and idler bearing play reduce real-world $k_{\text{eff}}$ by 15–35% below ideal fiberglass-cord $EA$.
- Taut-string pluck formula ignores bending rigidity of the belt (accurate for spans $L_{\text{span}} \ge 120\ \text{mm}$ on 6 mm 2GT belts).

## Simulation Notes (`printsim` / `kalico`)

- **Scaling law for upgrades:** Halving dressed toolhead mass $m_t$ increases X-axis natural frequency by $\sqrt{2}$ ($\approx +41\%$), which roughly **doubles** allowable input-shaper acceleration ($a_{\text{max}} \propto f_n^2$).
- **6 mm vs. 9 mm 2GT belts:** Widening the belt by $1.5\times$ increases $EA$ by $\sim 1.5\times$, raising belt-limited $f_n$ by up to $\sqrt{1.5} \approx +22\%$ if structural frame stiffness is not the bottleneck.

## Worked Example

Plucking a `components/belts/gates-2gt-6mm-ll` belt ($\mu = 8.4 \times 10^{-3}\ \text{kg/m}$) across a $L_{\text{span}} = 0.150\ \text{m}$ free span at $f_{\text{pluck}} = 110\ \text{Hz}$:
- $T = 4 \times 0.0084 \times 0.150^2 \times 110^2 \approx 9.15\ \text{N}$ (or at $140\ \text{Hz}$, $T \approx 14.8\ \text{N}$).
- For a $1.4\ \text{m}$ single belt loop ($L_1 = L_2 = 0.7\ \text{m}$, $EA = 15500\ \text{N}$), two CoreXY belts in parallel give ideal $k_{\text{belt}} \approx 2 \times 15500 \times (2 / 0.7) \approx 8.86 \times 10^4\ \text{N/m}$. Against a $0.382\ \text{kg}$ toolhead (and including ~30% structural/tooth compliance loss, $k_{\text{eff}} \approx 6.2 \times 10^4\ \text{N/m}$), $f_n \approx \frac{1}{2\pi}\sqrt{62000 / 0.382} \approx 64\ \text{Hz}$.
