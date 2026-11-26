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
    url: https://openlibrary.org/works/OL1865035W
    accessed: "2026-11-26"
    notes: "URL changed 2026-11-26 from the publisher homepage (pearson.com) to the Open Library catalogue record of the book. The textbook itself was not opened; the beam equations in this file were checked against the open sources listed below."
  - type: paper
    title: Analysis of Bi-Metal Thermostats (S. Timoshenko, J. Opt. Soc. Am. 11(3), 233, 1925)
    url: https://doi.org/10.1364/JOSA.11.000233
    accessed: "2026-11-26"
    notes: "DOI and bibliographic details confirmed against Crossref 2026-11-26. The paper is closed access and was not opened; the curvature formula in section 4 was checked against the open Bimetallic strip source below, which cites this paper."
  - type: paper
    title: American Wood Council (2007), Design Aid No. 6 — Beam Design Formulas with Shear and Moment Diagrams
    url: https://awc.org/wp-content/uploads/2021/12/AWC-DA6-BeamFormulas-0710.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Supports section 1: Figure 7 (simple beam, concentrated load at centre, max deflection P l^3 / 48 E I) and Figure 24 (beam fixed at both ends, concentrated load at centre, max deflection P l^3 / 192 E I)."
  - type: paper
    title: Wikipedia — Deflection (engineering), centre-loaded simple beam
    url: https://en.wikipedia.org/wiki/Deflection_(engineering)
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Independent statement of the mid-span deflection F L^3 / (48 E I) for a centre-loaded simply supported beam (section 1)."
  - type: paper
    title: Wikipedia — List of second moments of area (hollow rectangle)
    url: https://en.wikipedia.org/wiki/List_of_second_moments_of_area
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Hollow rectangle I_x = (b h^3 - b_1 h_1^3) / 12, which reduces to (b_o^4 - b_i^4) / 12 for a square tube (section 2)."
  - type: paper
    title: Wikipedia — Euler-Bernoulli beam theory (hinged-hinged natural frequencies, shear-neglect limits)
    url: https://en.wikipedia.org/wiki/Euler%E2%80%93Bernoulli_beam_theory
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Hinged-hinged natural frequencies omega_n = (n^2 pi^2 / L^2) sqrt(E I / mu) with mu = rho A (section 3); centre-load deflection P L^3 / (48 E I); statement that shear effects are minor for length-to-thickness ratios of order 20 or more."
  - type: paper
    title: Wikipedia — Bimetallic strip (curvature formula, citing Villarceau 1863 and Timoshenko 1925)
    url: https://en.wikipedia.org/wiki/Bimetallic_strip
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Curvature 1/R = (3 / 2a) (alpha_2 - alpha_1) (T - T_0) / h with a = 1 + (E_1 h_1^2 - E_2 h_2^2)^2 / (4 E_1 h_1 E_2 h_2 h^2), used for the explicit form in section 4."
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
Real 3D-printed ABS XY joints sit between these bounds (typically effective factor $\approx 70\text{–}130\,EI / L^3$ depending on joint torsional stiffness — this intermediate range is an unsourced project estimate; only the two bounds 48 and 192 are taken from the cited beam tables).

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
For simply supported (hinged-hinged) ends the constant is explicit, $\omega_n = (n^2\pi^2 / L^2)\sqrt{EI / (\rho A)}$, so
$$
f_{1,\text{pinned}} = \frac{\pi}{2 L^2}\sqrt{\frac{E I}{\rho A}}
$$
At identical outer cross-section, switching from `materials/aluminum-6061-t6` ($E/\rho \approx 25.5\ \text{MN}\cdot\text{m/kg}$) to `materials/carbon-fiber-pultruded-3k` ($E/\rho \approx 77.4\ \text{MN}\cdot\text{m/kg}$) roughly **triples specific stiffness**, cutting beam mass by $\sim 43\%$ at the same wall thickness ($1 - 1550/2700 = 0.426$; corrected 2026-11-26 from "45–55%", which does not follow from the two densities) while maintaining or increasing $k_{\text{beam}}$.

### 4. Bimetallic Thermal Bowing (Heated Chamber Z-Drift)
When a stainless/bearing-steel linear rail ($\alpha_{\text{steel}} \approx 11.5 \times 10^{-6}\ \text{K}^{-1}$) is rigidly bolted to an aluminum extrusion ($\alpha_{\text{Al}} = 23.6 \times 10^{-6}\ \text{K}^{-1}$, $\Delta\alpha = +12.1 \times 10^{-6}\ \text{K}^{-1}$) or a carbon fiber tube ($\alpha_{\text{CF}} \approx 0.5 \times 10^{-6}\ \text{K}^{-1}$, $\Delta\alpha = -11.0 \times 10^{-6}\ \text{K}^{-1}$), heating by $\Delta T$ induces curvature $\kappa \propto \Delta\alpha\,\Delta T / h$ and mid-span Z-bow:
$$
\delta_Z \approx \frac{\kappa L^2}{8}
$$
(the small-deflection sagitta of a circular arc over chord $L$). For an ideal fully bonded two-layer strip of total thickness $h = h_1 + h_2$ the proportionality constant is explicit (Villarceau / Timoshenko bimetal result):
$$
\kappa = \frac{3}{2a}\,\frac{\Delta\alpha\,\Delta T}{h}, \qquad a = 1 + \frac{\left(E_1 h_1^2 - E_2 h_2^2\right)^2}{4\,E_1 h_1\,E_2 h_2\,h^2}
$$
so $\kappa = 1.5\,\Delta\alpha\,\Delta T / h$ when $E_1 h_1^2 = E_2 h_2^2$ (e.g. equal thickness and modulus, $a = 1$), and smaller otherwise ($a > 1$).

CTE provenance: $\alpha_{\text{Al}}$ and $\alpha_{\text{CF}}$ are the `cte_um_per_mk` values of the two linked material records; the steel-rail value $11.5 \times 10^{-6}\ \text{K}^{-1}$ (also in `constants`) is a typical bearing-steel figure that was **not** traced to a rail manufacturer's datasheet in the 2026-11-26 audit (unsourced).

Notably, **both** aluminum (bows one way) and carbon fiber (bows the opposite way) experience comparable $|\Delta\alpha| \approx 11\text{–}12\ \mu\text{m/(m}\cdot\text{K)}$ against a steel MGN rail, which is why heated-chamber printers rely on thermal soak + bed mesh / Beacon probing or titanium backers!

## Assumptions & Valid Domain

- Euler–Bernoulli theory neglects transverse shear deflection (valid for slender beams with $L / b_o > 10$, e.g., $350\text{–}450\ \text{mm}$ span on a $20\ \text{mm}$ beam).
- Bolt preload and rail backing stiffness act as a composite beam whose combined $EI$ exceeds the bare tube alone.
- The explicit bimetal curvature in section 4 assumes two fully bonded solid rectangular layers of equal width; a bolted rail on a hollow tube or slotted extrusion has partial shear interaction (`references/materials_mechanics/newmark-composite-beam-rail`) and a different section, so use it as a scaling law, not an exact prediction.

## Simulation Notes (`printsim` / `kalico`)

- Couple $k_{\text{beam}}$ in series with Y-axis belt stiffness (`references/dynamics/belt-stiffness-resonance`) to obtain the true Y-axis structural natural frequency:
  $$
  \frac{1}{k_{Y,\text{eff}}} = \frac{1}{k_{\text{belt},Y}} + \frac{1}{k_{\text{beam}}}
  $$

## Worked Example

Compare a $L = 0.40\ \text{m}$ hollow $20\times 20\times 1.5\ \text{mm}$ tube ($b_o = 0.020\ \text{m}$, $b_i = 0.017\ \text{m}$, $I = 6.37 \times 10^{-9}\ \text{m}^4$, $A = 1.11 \times 10^{-4}\ \text{m}^2$):
- **6061-T6 Aluminum** ($E = 68.9\ \text{GPa}$, $\rho = 2700\ \text{kg/m}^3$): bare mass $= 120\ \text{g}$, pinned $k_{\text{beam}} = 48 \times 68.9\times 10^9 \times 6.37\times 10^{-9} / 0.4^3 \approx 3.29 \times 10^5\ \text{N/m}$.
- **T300 Carbon Fiber** ($E = 120\ \text{GPa}$, $\rho = 1550\ \text{kg/m}^3$): bare mass $= 69\ \text{g}$ (**51 g lighter**), pinned $k_{\text{beam}} \approx 5.73 \times 10^5\ \text{N/m}$ (**74% stiffer**).
- Bare-beam first bending mode with pinned ends, $f_1 = \pi/(2 L^2)\sqrt{EI/(\rho A)}$: aluminum $\approx 376\ \text{Hz}$, carbon fiber $\approx 655\ \text{Hz}$ (ratio $\sqrt{77.4/25.5} = 1.74$); rail, carriage and toolhead mass lower both substantially.
