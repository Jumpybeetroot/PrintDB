---
id: references/materials_mechanics/gantry-beam-deflection
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Gantry Beam Bending Stiffness, Specific Stiffness & Thermal Bowing
summary: Euler-Bernoulli beam stiffness, hollow tube second moment of area, aluminum vs. carbon fiber X-gantry resonance, and bimetallic thermal bow with steel rails.
tags:
  - beam
  - deflection
  - stiffness
  - gantry
  - carbon-fiber
  - aluminum
  - cte
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "E"
    unit: Pa
    description: Material Young's / flexural modulus (tensile_modulus_mpa * 1e6)
  - symbol: "I"
    unit: m^4
    description: Cross-sectional second moment of area about the bending axis
  - symbol: "L"
    unit: m
    description: Unsupported beam span length between Y-axis gantry joints
  - symbol: "k_{\\text{beam}}"
    unit: N/m
    description: Mid-span lateral or vertical bending stiffness of the X-beam
  - symbol: "\\rho"
    unit: kg/m^3
    description: Material volumetric density (density_g_per_cm3 * 1e3)
  - symbol: "\\Delta\\alpha"
    unit: 1/K
    description: Difference in CTE between steel linear rail (~11.5e-6 /K) and backing beam
  - symbol: "\\Delta T"
    unit: K
    description: Chamber temperature rise above assembly ambient temperature
constants:
  steel_rail_cte_per_k: 1.15e-05
related_ids:
  - references/dynamics/belt-stiffness-resonance
  - references/kinematics/corexy-motion
  - materials/aluminum-6061-t6
  - materials/carbon-fiber-pultruded-3k
  - components/linear_rails/hiwin-mgn12h
  - components/linear_rails/hiwin-mgn9h
sources:
  - type: paper
    title: Mechanics of Materials (R. C. Hibbeler) — Euler-Bernoulli Beam Deflection & Composite Bending
    url: https://www.pearson.com/
    accessed: "2026-11-26"
  - type: paper
    title: Analysis of Bi-Metal Thermostats (S. Timoshenko, J. Opt. Soc. Am., 1925)
    url: https://doi.org/10.1364/JOSA.11.000233
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

The X-gantry beam in a CoreXY printer must resist both **Y-axis acceleration bending** (which couples directly into Y-axis ringing modes) and **Z-axis toolhead gravity/probing deflection**, while keeping moving Y-mass ($m_g$) low.

## Governing Equations

### 1. Mid-Span Bending Stiffness (Euler–Bernoulli Beam)
For a point load $F$ (e.g., inertial force $m_t \ddot{Y}$) at the center of span $L$:
- **Simply supported ends (pinned joints):**
  $$
  \delta_{\max} = \frac{F L^3}{48 E I}, \qquad k_{\text{beam, pinned}} = \frac{48 E I}{L^3}
  $$
- **Fixed-fixed ends (rigid bolted XY joints):**
  $$
  \delta_{\max} = \frac{F L^3}{192 E I}, \qquad k_{\text{beam, fixed}} = \frac{192 E I}{L^3}
  $$
Real 3D-printed ABS XY joints sit between these bounds (typically effective factor $\approx 70\text{–}130\,EI / L^3$ depending on joint torsional stiffness).

### 2. Second Moment of Area — Hollow Square Tube
For an outer width $b_o$ and inner cavity width $b_i = b_o - 2t$:
$$
I_{\text{square}} = \frac{b_o^4 - b_i^4}{12}
$$

### 3. Specific Bending Stiffness & First Bending Mode
The unloaded beam's fundamental bending natural frequency scales as:
$$
f_1 \propto \frac{1}{L^2}\sqrt{\frac{E I}{\rho A}}
$$
At identical outer cross-section, switching from `materials/aluminum-6061-t6` ($E/\rho \approx 25.5\ \text{MN}\cdot\text{m/kg}$) to `materials/carbon-fiber-pultruded-3k` ($E/\rho \approx 77.4\ \text{MN}\cdot\text{m/kg}$) roughly **triples specific stiffness**, cutting beam mass by $\sim 45\text{–}55\%$ while maintaining or increasing $k_{\text{beam}}$.

### 4. Bimetallic Thermal Bowing (Heated Chamber Z-Drift)
When a stainless/bearing-steel linear rail ($\alpha_{\text{steel}} \approx 11.5 \times 10^{-6}\ \text{K}^{-1}$) is rigidly bolted to an aluminum extrusion ($\alpha_{\text{Al}} = 23.6 \times 10^{-6}\ \text{K}^{-1}$, $\Delta\alpha = +12.1 \times 10^{-6}\ \text{K}^{-1}$) or a carbon fiber tube ($\alpha_{\text{CF}} \approx 0.5 \times 10^{-6}\ \text{K}^{-1}$, $\Delta\alpha = -11.0 \times 10^{-6}\ \text{K}^{-1}$), heating by $\Delta T$ induces curvature $\kappa \propto \Delta\alpha\,\Delta T / h$ and mid-span Z-bow:
$$
\delta_Z \approx \frac{\kappa L^2}{8}
$$
Notably, **both** aluminum (bows one way) and carbon fiber (bows the opposite way) experience comparable $|\Delta\alpha| \approx 11\text{–}12\ \mu\text{m/(m}\cdot\text{K)}$ against a steel MGN rail, which is why heated-chamber printers rely on thermal soak + bed mesh / Beacon probing or titanium backers!

## Assumptions & Valid Domain

- Euler–Bernoulli theory neglects transverse shear deflection (valid for slender beams with $L / b_o > 10$, e.g., $350\text{–}450\ \text{mm}$ span on a $20\ \text{mm}$ beam).
- Bolt preload and rail backing stiffness act as a composite beam whose combined $EI$ exceeds the bare tube alone.

## Simulation Notes (`printsim` / `kalico`)

- Couple $k_{\text{beam}}$ in series with Y-axis belt stiffness (`references/dynamics/belt-stiffness-resonance`) to obtain the true Y-axis structural natural frequency:
  $$
  \frac{1}{k_{Y,\text{eff}}} = \frac{1}{k_{\text{belt},Y}} + \frac{1}{k_{\text{beam}}}
  $$

## Worked Example

Compare a $L = 0.40\ \text{m}$ hollow $20\times 20\times 1.5\ \text{mm}$ tube ($b_o = 0.020\ \text{m}$, $b_i = 0.017\ \text{m}$, $I = 6.37 \times 10^{-9}\ \text{m}^4$, $A = 1.11 \times 10^{-4}\ \text{m}^2$):
- **6061-T6 Aluminum** ($E = 68.9\ \text{GPa}$, $\rho = 2700\ \text{kg/m}^3$): bare mass $= 120\ \text{g}$, pinned $k_{\text{beam}} = 48 \times 68.9\times 10^9 \times 6.37\times 10^{-9} / 0.4^3 \approx 3.29 \times 10^5\ \text{N/m}$.
- **T300 Carbon Fiber** ($E = 120\ \text{GPa}$, $\rho = 1550\ \text{kg/m}^3$): bare mass $= 69\ \text{g}$ (**51 g lighter**), pinned $k_{\text{beam}} \approx 5.73 \times 10^5\ \text{N/m}$ (**74% stiffer**).
