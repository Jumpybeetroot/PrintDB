---
id: references/thermal/radiation-view-factors-enclosure-exchange
schema_version: 1
record_type: reference
domain: thermal
title: Radiative Exchange Inside a Printer Enclosure — View Factors, Rectangle Closed Forms, Grey Two-Surface Exchange, Radiosity Network & Linearised h_rad
summary: View-factor definition with the reciprocity, summation and superposition rules, closed-form factors for aligned parallel rectangles (bed to lid) and perpendicular rectangles sharing an edge (bed to wall), net exchange in a two-surface grey enclosure, the radiosity / surface-resistance / space-resistance network for more surfaces, and the error of the linearised coefficient h_rad = 4 eps sigma T^3.
tags:
  - radiation
  - view-factor
  - radiosity
  - emissivity
  - enclosure
  - chamber
  - heated-bed
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "F_{i \\to j}"
    unit: dimensionless
    description: View factor, the fraction of the diffuse radiation leaving surface i that strikes surface j
  - symbol: "A_i"
    unit: m^2
    description: Area of surface i
  - symbol: "\\varepsilon_i"
    unit: dimensionless
    description: Total hemispherical emissivity of grey, diffuse, opaque surface i
  - symbol: "E_{b,i}"
    unit: W/m^2
    description: Blackbody emissive power sigma * T_i^4
  - symbol: "J_i, G_i"
    unit: W/m^2
    description: Radiosity (all radiation leaving the surface, emitted plus reflected) and irradiation (all radiation arriving)
  - symbol: "X, Y, H, W"
    unit: dimensionless
    description: Side lengths of aligned parallel rectangles over their separation (X, Y); receiving height and emitting depth of perpendicular rectangles over the common edge length (H, W)
  - symbol: "h_{\\text{rad}}"
    unit: W/(m^2*K)
    description: Linearised radiation heat transfer coefficient, evaluated at the mean absolute temperature T_m = (T_1 + T_2) / 2
constants:
  stefan_boltzmann_w_per_m2_k4: 5.670374419e-08
  parallel_unit_squares_at_unit_spacing_view_factor_ratio: 0.1998
  perpendicular_unit_squares_common_edge_view_factor_ratio: 0.2000
  blackbody_linearised_coefficient_300k_w_per_m2k: 6.12
  emissivity_aluminum_highly_polished_low_ratio: 0.039
  emissivity_aluminum_highly_polished_high_ratio: 0.057
  emissivity_stainless_steel_polished_ratio: 0.075
related_ids:
  - references/thermal/heated-bed-thermal-model
  - references/thermal/enclosure-chamber-heat-balance
  - references/thermal/hotend-lumped-thermal-model
  - materials/alcoa-mic6-cast-aluminum
  - materials/polycarbonate-sheet
  - materials/acrylic-pmma-sheet
  - materials/acm-dibond-panel
  - materials/pir-chamber-insulation
sources:
  - type: paper
    title: Wikipedia, View factor
    url: https://en.wikipedia.org/wiki/View_factor
    accessed: "2026-11-26"
    notes: Double-area-integral definition of the view factor, summation rule for an enclosure, reciprocity A_i F_ij = A_j F_ji, superposition rule, and F_ii = 0 for convex and F_ii > 0 for concave surfaces.
  - type: paper
    title: Yovanovich, ME 353 Heat Transfer 1 (University of Waterloo), Maple worksheet for view factors of aligned parallel rectangles and perpendicular rectangles with a common edge
    url: https://www.mhtlab.uwaterloo.ca/courses_old/me353/maple/rad/view11.html
    accessed: "2026-11-26"
    notes: "Text (Maple) form of both closed-form factors with X = side/separation, Y = side/separation, H = height/common side, W = depth/common side (the worksheet refers to textbook Table 13.2). Transcribed into sections 3 and 4 and checked here: the two formulas satisfy the summation rule for a cube to machine precision and agree with a direct numerical double-area integration."
  - type: paper
    title: Howell, A Catalog of Radiation Heat Transfer Configuration Factors, entries C-11 (identical, parallel, directly opposed rectangles) and C-14 (two finite rectangles of same length with one common edge at 90 degrees)
    url: http://www.thermalradiation.net/sectionc/C-11.html
    accessed: "2026-11-26"
    notes: "Configuration names and variable definitions (C-11: X = a/c, Y = b/c; C-14 at http://www.thermalradiation.net/sectionc/C-14.html: H = h/l, W = w/l) and the original references (Hottel 1931; Hamilton and Morgan). The governing equations on these pages are images and were not read from them; the formula text comes from the Waterloo worksheet."
  - type: paper
    title: Tian, CHE 260 Thermodynamics and Heat Transfer lecture notes, Lecture 35 Radiation Analysis (2022)
    url: https://tylertian123.github.io/notes/2022_fall/che260_thermodynamics/lec35.pdf
    accessed: "2026-11-26"
    notes: "Black two-surface exchange Q12 = A1 F12 sigma (T1^4 - T2^4); radiosity J = eps Eb + (1 - eps) G; surface resistance (1 - eps)/(eps A); space resistance 1/(A_i F_ij); two-surface grey result with the three resistances in series; multi-surface nodal network with heat in equal to heat out at intermediate nodes."
  - type: paper
    title: Mechanics and Machines, Quick calculations for radiation heat transfer
    url: https://mechanicsandmachines.com/?p=682
    accessed: "2026-11-26"
    notes: Taylor expansion of sigma eps (T^4 - T0^4) about T0 giving q = 4 sigma eps T0^3 (T - T0) and h_rad = 4 sigma eps T_char^3 with the mean temperature as the characteristic temperature; stated to apply when the two temperatures are not too far apart (no numerical range given). The exact error factor in section 7 is derived here.
  - type: paper
    title: NIST CODATA, Stefan-Boltzmann constant
    url: https://physics.nist.gov/cgi-bin/cuu/Value?sigma
    accessed: "2026-11-26"
    notes: sigma = 5.670374419e-8 W m^-2 K^-4, exact.
  - type: paper
    title: Engineering ToolBox, Emissivity coefficients of materials
    url: https://www.engineeringtoolbox.com/emissivity-coefficients-d_447.html
    accessed: "2026-11-26"
    notes: Emissivities near 300 K for highly polished aluminium 0.039-0.057 and polished stainless steel 0.075; also smooth glass 0.92-0.94, plastics 0.90-0.97, anodized aluminium 0.77 and commercial aluminium sheet 0.09, which are already stored in the heated-bed reference and used in the example.
updated: "2026-11-26"
---

## Overview

`references/thermal/heated-bed-thermal-model` and `references/thermal/enclosure-chamber-heat-balance` treat radiation as a lumped term, $\varepsilon\sigma(T_s^4 - T_\infty^4)$ from a surface to surroundings at one temperature. That is exact only for a small convex body in a large isothermal cavity. Inside a printer the bed, lid, walls, gantry and part see each other at different temperatures and through finite solid angles. This reference supplies the geometry (view factors) and the algebra (radiosity network) needed to split bed radiation between lid, walls and part, and states when the lumped term and its linearised form are good enough. Emissivities for plastics and aluminium finishes are stored in the heated-bed reference and are not repeated here.

## Governing Equations

### 1. View Factor
For diffuse surfaces separated by distance $s$, with $\theta_1$, $\theta_2$ the angles between the connecting line and the surface normals:
$$
F_{1\to2} = \frac{1}{A_1}\int_{A_1}\!\int_{A_2}\frac{\cos\theta_1\cos\theta_2}{\pi s^2}\,dA_2\,dA_1
$$

### 2. View-Factor Algebra
$$
A_iF_{i\to j} = A_jF_{j\to i}, \qquad \sum_{j=1}^{n}F_{i\to j} = 1, \qquad F_{1\to(2,3)} = F_{1\to2} + F_{1\to3}
$$
A flat or convex surface has $F_{i\to i} = 0$; a concave one (a duct interior, a part pocket) sees itself. For an $n$-surface enclosure these rules leave $n(n-1)/2$ factors to compute; a flat bed under a box needs only the bed-to-lid factor and one bed-to-wall factor.

### 3. Aligned Parallel Rectangles (bed to lid)
Two identical, directly opposed rectangles $a \times b$ a distance $c$ apart, $X = a/c$, $Y = b/c$:
$$
F_{1\to2} = \frac{2}{\pi XY}\left[\ln\sqrt{\frac{(1+X^2)(1+Y^2)}{1+X^2+Y^2}} + X\sqrt{1+Y^2}\,\arctan\frac{X}{\sqrt{1+Y^2}} + Y\sqrt{1+X^2}\,\arctan\frac{Y}{\sqrt{1+X^2}} - X\arctan X - Y\arctan Y\right]
$$

### 4. Perpendicular Rectangles With a Common Edge (bed to wall)
Emitting rectangle of depth $w$, receiving rectangle of height $h$, common edge $l$, $W = w/l$, $H = h/l$:
$$
F_{1\to2} = \frac{1}{\pi W}\left[W\arctan\frac{1}{W} + H\arctan\frac{1}{H} - \sqrt{H^2+W^2}\,\arctan\frac{1}{\sqrt{H^2+W^2}} + \frac{1}{4}\ln\!\left(\frac{(1+W^2)(1+H^2)}{1+W^2+H^2}\left[\frac{W^2(1+W^2+H^2)}{(1+W^2)(W^2+H^2)}\right]^{W^2}\left[\frac{H^2(1+H^2+W^2)}{(1+H^2)(H^2+W^2)}\right]^{H^2}\right)\right]
$$
Unit squares give $F = 0.1998$ (parallel, unit spacing) and $0.2000$ (perpendicular), so the six faces of a cube satisfy $0.1998 + 4 \times 0.2000 = 1$.

### 5. Two-Surface Grey Enclosure
Black surfaces exchange $\dot Q_{12} = A_1F_{12}\,\sigma(T_1^4 - T_2^4)$. For two grey, diffuse, opaque surfaces that form a complete enclosure:
$$
\dot Q_{12} = \frac{\sigma\,(T_1^4 - T_2^4)}{\dfrac{1-\varepsilon_1}{\varepsilon_1A_1} + \dfrac{1}{A_1F_{12}} + \dfrac{1-\varepsilon_2}{\varepsilon_2A_2}}
$$
Limits: large parallel plates ($A_1 = A_2$, $F_{12} = 1$) give $\sigma(T_1^4 - T_2^4)/(1/\varepsilon_1 + 1/\varepsilon_2 - 1)$ per unit area; a convex body in a much larger cavity ($F_{12} = 1$, $A_1/A_2 \to 0$) gives the lumped term $\varepsilon_1\sigma A_1(T_1^4 - T_2^4)$, independent of the cavity emissivity.

### 6. Radiosity Network (three or more surfaces)
$$
J_i = \varepsilon_iE_{b,i} + (1-\varepsilon_i)G_i, \qquad \dot Q_i = \frac{E_{b,i} - J_i}{(1-\varepsilon_i)/(\varepsilon_iA_i)} = \sum_{j}\frac{J_i - J_j}{1/(A_iF_{ij})}
$$
Each surface is a node at potential $J_i$ joined to its own $E_{b,i}$ through a surface resistance and to every other node through a space resistance; the linear system is solved for the $J_i$. A black surface has $J = E_b$. A well-insulated (re-radiating) surface carries no net heat, so its node floats and it simply relays radiation between the others.

### 7. Linearised Coefficient
$$
h_{\text{rad}} = 4\,\varepsilon\,\sigma\,T_m^3, \qquad \frac{h_{\text{exact}}}{h_{\text{rad}}} = 1 + \left(\frac{T_1 - T_2}{2T_m}\right)^2
$$
The exact secant coefficient is $\varepsilon\sigma(T_1^2 + T_2^2)(T_1 + T_2)$; the ratio follows by writing $T_{1,2} = T_m \pm \Delta T/2$ (derived). For a black surface $4\sigma T_m^3$ is $6.12\ \text{W/(m}^2\text{K)}$ at 300 K. In an enclosure replace $\varepsilon$ by the effective value $1/(A_1R_{\text{tot}})$ from section 5.

## Assumptions & Valid Domain

- Surfaces are grey, diffuse, opaque and isothermal, and the chamber air does not participate. Polished metal reflects specularly and bare aluminium emissivity depends strongly on oxide and contamination, so results with $\varepsilon < 0.1$ are sensitive to the assumed value.
- Glass, acrylic and polycarbonate panels are opaque at the long wavelengths emitted by a 60–110 °C bed, so they exchange as high-emissivity walls rather than as windows; this is the usual engineering treatment and is not checked against a spectral source here.
- The two closed forms need rectangles that are exactly aligned (section 3) or share a full edge at 90° (section 4). Offset or smaller rectangles are built from them by superposition and reciprocity, or integrated numerically from section 1.
- A gantry, toolhead and part block lines of sight; treating the cavity as empty overstates the bed-to-lid factor.
- The linearisation underestimates by 1.5 % for a 110 °C surface facing 25 °C, and by 0.5 % for 110 °C facing 60 °C.

## Simulation Notes (`printsim` / `kalico`)

- Replace the single $h_r$ of the bed model with section 5 or 6 when the walls are hot, low-emissivity, or close: the top-face loss then depends on wall temperature and finish, not only on chamber air temperature.
- Use section 7 to keep a lumped thermal network linear; evaluate $T_m$ from the current node temperatures each step rather than fixing it at ambient.
- For radiant chamber heaters and bed-to-part heating, compute $F$ from the heater or bed to the part's projected faces with sections 3–4 and superposition; the part receives $A_{\text{bed}}F_{\text{bed}\to\text{part}}(J_{\text{bed}} - J_{\text{part}})$.

## Worked Example

The 350 × 350 mm `materials/alcoa-mic6-cast-aluminum` bed of the heated-bed reference example, top face $\varepsilon_1 = 0.9$ (PEI) at 110 °C, forms the floor of a 350 × 350 mm cavity (`references/thermal/heated-bed-thermal-model` emissivity constants; the cavity height and the 60 °C wall temperature are assumed for illustration).

- Lid 350 mm above ($X = Y = 1$): $F_{\text{bed}\to\text{lid}} = 0.1998$, each wall ($H = W = 1$) $0.2000$; sum $= 1.0000$.
- Lid 150 mm above ($X = Y = 2.333$): $F_{\text{bed}\to\text{lid}} = 0.4666$, each wall ($H = 0.4286$, $W = 1$) $0.1334$; sum $= 1.0000$. Lowering the lid moves radiation from the walls to the lid.
- Two-surface exchange, bed ($A_1 = 0.1225\ \text{m}^2$) to the other five faces at 60 °C ($A_2 = 0.6125\ \text{m}^2$, $F_{12} = 1$), $E_{b1} - E_{b2} = 523.5\ \text{W/m}^2$: with `materials/polycarbonate-sheet` walls ($\varepsilon_2 = 0.9$) the resistances are $0.907 + 8.163 + 0.181 = 9.25\ \text{m}^{-2}$ and $\dot Q = 56.6\ \text{W}$; with bare aluminium skins as on `materials/acm-dibond-panel` ($\varepsilon_2 = 0.09$) they are $0.907 + 8.163 + 16.51 = 25.6\ \text{m}^{-2}$ and $\dot Q = 20.5\ \text{W}$. Black limit $64.1\ \text{W}$; lumped small-body term $57.7\ \text{W}$.
- Insulated walls: if the four walls re-radiate and only the lid is cold, the black-surface network gives an effective bed-to-lid factor $0.1998 + 0.8002/2 = 0.600$ instead of $0.200$.
- Linearisation: $T_m = 358.15\ \text{K}$, $h_{\text{rad}} = 4 \times 0.9\,\sigma\,T_m^3 = 9.38$ against the exact $9.42\ \text{W/(m}^2\text{K)}$ ($-0.5\,\%$). For the bed facing a 25 °C room, $8.07$ against $8.19$ ($-1.5\,\%$; ratio $1 + (85/681.3)^2 = 1.0156$), the $8.19$ being the value used in the heated-bed example.
