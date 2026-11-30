---
id: references/materials_mechanics/aluminium-extrusion-frame-stiffness
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Aluminium T-Slot Extrusion Section Properties, Torsion Weakness & Frame Racking Stiffness
summary: "Vendor-published bending and torsional section constants for 20, 30, 40 and 80 mm T-slot profiles (including item Profile 8 variants with closed grooves; one to three closed grooves raise the 40x40 light's torsion constant 2.3-6x), bending versus torsional rigidity, and a semi-rigid-joint portal model for racking stiffness of an open cube frame compared with a shear panel."
tags:
  - extrusion
  - t-slot
  - frame
  - racking
  - torsion
  - section-properties
  - joint-stiffness
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "I_x, I_y"
    unit: m^4
    description: Second moments of area of the profile about its principal axes (record fields iy_mm4, iz_mm4)
  - symbol: "I_t"
    unit: m^4
    description: Torsional constant of the profile (record field j_mm4)
  - symbol: "E, G"
    unit: Pa
    description: Young's and shear modulus of the extrusion alloy
  - symbol: "h"
    unit: m
    description: Free column height between the frame's horizontal members
  - symbol: "k_\\theta"
    unit: N*m/rad
    description: Rotational stiffness of one beam-to-column joint
  - symbol: "k_{\\text{rack}}"
    unit: N/m
    description: Lateral (racking) stiffness of a frame face or storey
constants:
  item_profile5_20x20_ix_cm4: 0.72
  item_profile5_20x20_it_cm4: 0.07
  item_profile5_20x20_area_cm2: 1.8
  item_profile5_20x20_mass_kg_per_m: 0.48
  item_profile6_30x30_ix_cm4: 4.15
  item_profile6_30x30_it_cm4: 0.41
  item_profile6_30x30_area_cm2: 4.67
  item_profile6_30x30_mass_kg_per_m: 1.26
  item_profile8_40x40_ix_cm4: 13.96
  item_profile8_40x40_it_cm4: 1.88
  item_profile8_40x40_area_cm2: 9.16
  item_profile8_40x40_mass_kg_per_m: 2.47
  item_profile8_40x40_light_ix_cm4: 9.0
  item_profile8_40x40_light_it_cm4: 1.36
  item_profile8_40x40_light_area_cm2: 6.46
  item_profile8_40x40_light_mass_kg_per_m: 1.74
  rspro_20x20_slot5_ix_cm4: 0.74
  rspro_20x20_slot5_mass_kg_per_m: 0.49
  rspro_20x40_slot5_ix_cm4: 5.12
  rspro_20x40_slot5_iy_cm4: 1.4
  rspro_20x40_slot5_mass_kg_per_m: 0.89
  rspro_40x40_slot8_ix_cm4: 9.18
  rspro_40x40_slot8_mass_kg_per_m: 1.5
  item_profile8_40x40_e_ix_cm4: 7.38
  item_profile8_40x40_e_it_cm4: 1.09
  item_profile8_40x40_1n_light_ix_cm4: 9.54
  item_profile8_40x40_1n_light_iy_cm4: 9.01
  item_profile8_40x40_1n_light_it_cm4: 3.14
  item_profile8_40x40_2n90_light_ix_cm4: 9.50
  item_profile8_40x40_2n90_light_it_cm4: 5.41
  item_profile8_40x40_2n180_light_ix_cm4: 10.12
  item_profile8_40x40_2n180_light_iy_cm4: 9.12
  item_profile8_40x40_2n180_light_it_cm4: 4.99
  item_profile8_40x40_3n_light_ix_cm4: 9.62
  item_profile8_40x40_3n_light_iy_cm4: 10.22
  item_profile8_40x40_3n_light_it_cm4: 8.27
  item_profile8_40x40_4n_light_ix_cm4: 9.79
  item_profile8_40x40_4n_light_it_cm4: 8.02
  item_profile8_40x40_2n90_e_ix_cm4: 8.06
  item_profile8_40x40_2n90_e_it_cm4: 4.82
  item_profile8_40x40_2n180_e_ix_cm4: 8.05
  item_profile8_40x40_2n180_e_iy_cm4: 8.63
  item_profile8_40x40_2n180_e_it_cm4: 4.64
  item_profile8_80x40_light_ix_cm4: 16.60
  item_profile8_80x40_light_iy_cm4: 69.54
  item_profile8_80x40_light_it_cm4: 9.94
  item_profile8_80x40_ix_cm4: 26.87
  item_profile8_80x40_iy_cm4: 101.19
  item_profile8_80x40_it_cm4: 18.83
  item_profile8_80x40_e_ix_cm4: 15.15
  item_profile8_80x40_e_iy_cm4: 57.81
  item_profile8_80x40_e_it_cm4: 9.42
  item_profile8_80x40_1n_light_ix_cm4: 16.92
  item_profile8_80x40_1n_light_iy_cm4: 72.13
  item_profile8_80x40_1n_light_it_cm4: 12.07
  item_profile8_80x40_2n_light_ix_cm4: 17.73
  item_profile8_80x40_2n_light_iy_cm4: 70.87
  item_profile8_80x40_2n_light_it_cm4: 16.79
  item_profile8_80x40_3n90_light_ix_cm4: 17.70
  item_profile8_80x40_3n90_light_iy_cm4: 73.25
  item_profile8_80x40_3n90_light_it_cm4: 19.61
  item_profile8_80x40_6n_light_ix_cm4: 18.09
  item_profile8_80x40_6n_light_iy_cm4: 74.31
  item_profile8_80x40_6n_light_it_cm4: 25.23
  item_profile8_80x40_2n180_e_ix_cm4: 15.85
  item_profile8_80x40_2n180_e_iy_cm4: 54.51
  item_profile8_80x40_2n180_e_it_cm4: 13.14
  item_profile8_80x40_3n90_e_ix_cm4: 15.32
  item_profile8_80x40_3n90_e_iy_cm4: 54.69
  item_profile8_80x40_3n90_e_it_cm4: 17.95
  item_profile8_80x40_4n180_e_ix_cm4: 15.12
  item_profile8_80x40_4n180_e_iy_cm4: 55.41
  item_profile8_80x40_4n180_e_it_cm4: 21.90
  item_profile8_80x80_light_ix_cm4: 134.06
  item_profile8_80x80_light_it_cm4: 80.80
  item_profile8_80x80_ix_cm4: 187.70
  item_profile8_80x80_it_cm4: 128.40
  item_profile8_80x80_e_ix_cm4: 100.69
  item_profile8_80x80_e_it_cm4: 50.93
related_ids:
  - components/profiles/misumi-hfs5-2020
  - components/profiles/misumi-hfs5-2040
  - components/profiles/misumi-hfs6-3030
  - components/profiles/misumi-hfs8-4040
  - components/profiles/al-tube-20x20x2
  - materials/aluminum-6063-t5
  - materials/aluminum-5052-h32
  - references/materials_mechanics/gantry-beam-deflection
  - references/materials_mechanics/bolted-enclosure-panels-mitc4
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - references/dynamics/modal-analysis-reduced-order-state-space
sources:
  - type: datasheet
    title: item Industrietechnik, Profile 5 20x20 natural (0.0.370.03) technical data
    url: https://www.item24.com/en-ae/profil-5-20x20-natur-37003
    accessed: "2026-11-26"
    notes: A = 1.8 cm2, m = 0.48 kg/m, Ix = Iy = 0.72 cm4, It = 0.07 cm4, Wx = Wy = 0.72 cm3.
  - type: datasheet
    title: item Industrietechnik, Profile 6 30x30 natural (0.0.419.01) technical data
    url: https://www.item24.com/en-ae/profil-6-30x30-natur-41901
    accessed: "2026-11-26"
    notes: A = 4.67 cm2, m = 1.26 kg/m, Ix = Iy = 4.15 cm4, It = 0.41 cm4, Wx = Wy = 2.77 cm3.
  - type: datasheet
    title: item Industrietechnik, Profile 8 40x40 natural (0.0.026.03) technical data
    url: https://www.item24.com/en-ae/profil-8-40x40-natur-2603
    accessed: "2026-11-26"
    notes: A = 9.16 cm2, m = 2.47 kg/m, Ix = Iy = 13.96 cm4, It = 1.88 cm4, Wx = Wy = 6.98 cm3.
  - type: datasheet
    title: item Industrietechnik, Profile 8 40x40 light natural (0.0.026.33) technical data
    url: https://www.item24.com/en-ae/profil-8-40x40-leicht-natur-2633
    accessed: "2026-11-26"
    notes: A = 6.46 cm2, m = 1.74 kg/m, Ix = Iy = 9.0 cm4, It = 1.36 cm4, Wx = Wy = 4.5 cm3.
  - type: datasheet
    title: RS PRO Strut Profile 20x40 mm, 5 mm groove (datasheet also listing the 20x20 profile)
    url: https://docs.rs-online.com/06f0/A700000015351546.pdf
    accessed: "2026-11-26"
    notes: 20x40 - 0.89 kg/m, Ix 5.12 cm4, Iy 1.40 cm4; 20x20 - 0.49 kg/m, Ix = Iy 0.74 cm4, W 0.74 cm3.
  - type: datasheet
    title: RS PRO Strut 40x40 mm, 8 mm groove (stock 761-3319) datasheet
    url: https://docs.rs-online.com/d719/A700000008913624.pdf
    accessed: "2026-11-26"
    notes: 1.5 kg/m, moment of inertia 9.18 cm4, section modulus 4.59 cm3.
  - type: datasheet
    title: "item Industrietechnik, Profiles and Accessories catalogue, Profile 8 pages 27-30 (20-page excerpt, third-party-hosted copy)"
    url: https://5.imimg.com/data5/SELLER/Doc/2022/12/NJ/JT/CP/9306829/heavy-duty-aluminium-profiles.pdf
    sha256: 9a7a9a356c1ea7a0e020ea3b254006af2cdd16cfae776e4d7a9cf24411828498
    accessed: "2026-11-30"
    notes: "Hosted on an IndiaMART seller server, not item's own site; no edition or year is printed. The PDF has no text layer; values were read from page renders on 2026-11-30. Material for all rows 'Al, anodized'. Columns A (cm2), m (kg/m), Ix, Iy, It (cm4), Wx, Wy (cm3). p.27: 40x40 E 5.07 / 1.37 / 7.38 / 7.38 / 1.09 / 3.69 / 3.69 (0.0.452.79); 40x40 light 6.46 / 1.74 / 9.00 / 9.00 / 1.36 (0.0.026.33); 40x40 9.16 / 2.47 / 13.96 / 13.96 / 1.88 (0.0.026.03). p.28: 40x40 1N light 6.64 / 1.79 / 9.54 / 9.01 / 3.14 (0.0.422.72); 40x40 2N90 E 4.83 / 1.30 / 8.06 / 8.06 / 4.82; 40x40 2N90 light 6.75 / 1.82 / 9.50 / 9.50 / 5.41 (0.0.404.50); 40x40 2N180 E 4.95 / 1.33 / 8.05 / 8.63 / 4.64; 40x40 2N180 light 6.78 / 1.83 / 10.12 / 9.12 / 4.99 (0.0.404.51); 40x40 3N light 6.96 / 1.90 / 9.62 / 10.22 / 8.27 (0.0.480.26); 40x40 4N light 6.86 / 1.86 / 9.79 / 9.79 / 8.02 (0.0.489.11, easy-to-open grooves); 80x40 E 8.93 / 2.42 / 15.15 / 57.81 / 9.42. p.29: 80x40 light 11.38 / 3.04 / 16.60 / 69.54 / 9.94 (0.0.026.34); 80x40 16.76 / 4.53 / 26.87 / 101.19 / 18.83 (0.0.026.04); 80x40 1N light 11.53 / 3.11 / 16.92 / 72.13 / 12.07; 80x40 2N light 11.60 / 3.13 / 17.73 / 70.87 / 16.79; 80x40 2N180 E 8.44 / 2.28 / 15.85 / 54.51 / 13.14; 80x40 3N90 E 8.24 / 2.22 / 15.32 / 54.69 / 17.95; 80x40 3N90 light 11.75 / 3.17 / 17.70 / 73.25 / 19.61; 80x40 4N180 E 8.04 / 2.17 / 15.12 / 55.41 / 21.90. p.30: 80x40 6N light 11.87 / 3.20 / 18.09 / 74.31 / 25.23 (easy-to-open grooves); 80x80 E 14.86 / 4.01 / 100.69 / 100.69 / 50.93; 80x80 light 19.75 / 5.33 / 134.06 / 134.06 / 80.80 (0.0.265.80); 80x80 26.66 / 7.19 / 187.70 / 187.70 / 128.40 (0.0.026.27). The 40x40 and 40x40 light rows match the item24 product pages above."
updated: "2026-11-30"
---

## Overview

Printer frames built from T-slot extrusion are stiff in axial load and adequate in bending, but each member is an open, slotted section that is very soft in torsion, and the frame as a whole is a set of rectangles held square only by the bending of its members and the rotational stiffness of its corner joints. This reference tabulates section constants actually published by profile vendors, quantifies the torsion weakness, and gives a small analytical model for racking (parallelogram) stiffness with semi-rigid joints.

## Governing Equations

### 1. Vendor Section Properties

| Profile (vendor / series) | $A$ (cm²) | Mass (kg/m) | $I_x = I_y$ (cm⁴) | $I_t$ (cm⁴) |
| :--- | :---: | :---: | :---: | :---: |
| item Profile 5 20×20 (slot 5) | 1.80 | 0.48 | 0.72 | 0.07 |
| RS PRO 20×20 (slot 5) | — | 0.49 | 0.74 | — |
| RS PRO 20×40 (slot 5) | — | 0.89 | 5.12 / 1.40 | — |
| item Profile 6 30×30 (slot 6) | 4.67 | 1.26 | 4.15 | 0.41 |
| item Profile 8 40×40 (slot 8) | 9.16 | 2.47 | 13.96 | 1.88 |
| item Profile 8 40×40 light | 6.46 | 1.74 | 9.00 | 1.36 |
| RS PRO 40×40 (slot 8) | — | 1.50 | 9.18 | — |

Same outer size does not mean same section: 40×40 profiles span $I = 7.4\text{–}14.0\ \text{cm}^4$ depending on wall layout. The PrintDB profile records (`iy_mm4`, `iz_mm4`, `j_mm4`) carry their own vendor values and must not be mixed with this table. For scale, item's 20×20 $I_t = 0.07\ \text{cm}^4$ (700 mm⁴) is 11 % below the 783 mm⁴ that `components/profiles/misumi-hfs5-2020` computes for the Misumi section; the profiles differ, so this is a consistency check, not a correction.

**item Profile 8 variants with closed grooves and 80 mm sections** (catalogue pp. 27-30). "$n$N" variants have $n$ grooves closed; 90 / 180 give the angle between two closed grooves. $I_{\min}$ is the smaller of $I_x$ and $I_y$; the ratio column is PrintDB arithmetic.

| Profile | $A$ (cm²) | Mass (kg/m) | $I_x$ / $I_y$ (cm⁴) | $I_t$ (cm⁴) | $I_t / I_{\min}$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 40×40 E | 5.07 | 1.37 | 7.38 | 1.09 | 0.15 |
| 40×40 light (open) | 6.46 | 1.74 | 9.00 | 1.36 | 0.15 |
| 40×40 1N light | 6.64 | 1.79 | 9.54 / 9.01 | 3.14 | 0.35 |
| 40×40 2N180 light | 6.78 | 1.83 | 10.12 / 9.12 | 4.99 | 0.55 |
| 40×40 2N90 light | 6.75 | 1.82 | 9.50 | 5.41 | 0.57 |
| 40×40 4N light (easy-open grooves) | 6.86 | 1.86 | 9.79 | 8.02 | 0.82 |
| 40×40 3N light | 6.96 | 1.90 | 9.62 / 10.22 | 8.27 | 0.86 |
| 40×40 2N180 E | 4.95 | 1.33 | 8.05 / 8.63 | 4.64 | 0.58 |
| 40×40 2N90 E | 4.83 | 1.30 | 8.06 | 4.82 | 0.60 |
| 80×40 E | 8.93 | 2.42 | 15.15 / 57.81 | 9.42 | 0.62 |
| 80×40 light (open) | 11.38 | 3.04 | 16.60 / 69.54 | 9.94 | 0.60 |
| 80×40 | 16.76 | 4.53 | 26.87 / 101.19 | 18.83 | 0.70 |
| 80×40 1N light | 11.53 | 3.11 | 16.92 / 72.13 | 12.07 | 0.71 |
| 80×40 2N light | 11.60 | 3.13 | 17.73 / 70.87 | 16.79 | 0.95 |
| 80×40 3N90 light | 11.75 | 3.17 | 17.70 / 73.25 | 19.61 | 1.11 |
| 80×40 6N light (easy-open grooves) | 11.87 | 3.20 | 18.09 / 74.31 | 25.23 | 1.39 |
| 80×40 2N180 E | 8.44 | 2.28 | 15.85 / 54.51 | 13.14 | 0.83 |
| 80×40 3N90 E | 8.24 | 2.22 | 15.32 / 54.69 | 17.95 | 1.17 |
| 80×40 4N180 E | 8.04 | 2.17 | 15.12 / 55.41 | 21.90 | 1.45 |
| 80×80 E | 14.86 | 4.01 | 100.69 | 50.93 | 0.51 |
| 80×80 light | 19.75 | 5.33 | 134.06 | 80.80 | 0.60 |
| 80×80 | 26.66 | 7.19 | 187.70 | 128.40 | 0.68 |

Closing grooves barely changes bending ($I$ within about 15 %) but multiplies torsion: one closed groove raises $I_t$ of the 40×40 light from 1.36 to 3.14 cm⁴ (2.3×), three raise it to 8.27 cm⁴ (6.1×). The 80 mm sections start near $I_t/I_{\min} = 0.6$ even with all grooves open, presumably because of their large closed central cavity (an inference from the drawings).

### 2. Bending and Torsional Rigidity
$$
(EI) = E\,I_x, \qquad (GJ) = G\,I_t, \qquad \varphi = \frac{T\,L}{G\,I_t}, \qquad \delta_{\text{mid}} = \frac{F L^3}{48\,E\,I_x}
$$
For the open 20-40 mm T-slot profiles above $I_t/I_x = 0.10\text{–}0.15$ (closed-groove and 80 mm variants: 0.35-1.4), whereas a closed thin-walled square tube of mid-wall width $b_m$ and wall $t$ has (Bredt) $I_t = b_m^3\,t$, of the same order as its $I_x$.

### 3. Racking Stiffness of a Column with Semi-Rigid Joints (derived)
A column of height $h$ whose ends are tied to much stiffer horizontal members through rotational springs $k_\theta$ deforms antisymmetrically under a lateral shear $V$; treating each half as a cantilever on a spring gives
$$
\frac{1}{k_{\text{col}}} = \frac{h^3}{12\,E\,I} + \frac{h^2}{2\,k_\theta}
$$
Limits: rigid joints $k_{\text{col}} = 12EI/h^3$; one end pinned $3EI/h^3$; the joint halves the stiffness when $k_\theta = 6EI/h$.

### 4. Open Cube Frame
With stiff top and bottom rectangles, the four columns act in parallel for sway along either horizontal axis:
$$
k_{\text{rack}} = \sum_{i=1}^{4} k_{\text{col},i}
$$
The same four columns resist twist of the top rectangle about the vertical axis with $k_{\text{twist}} = \sum_i k_{\text{col},i}\,r_i^2$ ($r_i$ = column distance from the frame centre), plus the (small) torsion of the columns themselves.

### 5. Shear Panel for Comparison
A sheet of thickness $t_p$, width $w$, height $h$, fastened without slip on its edges: $k_{\text{panel}} = G_p\,t_p\,w/h$. Fastener slip and panel buckling reduce this; see `references/materials_mechanics/bolted-enclosure-panels-mitc4`.

## Assumptions & Valid Domain

- Section constants are for the named vendor series only. No Misumi HFS datasheet could be opened in this session, so the HFS values stored in `components/profiles/` were not re-verified here.
- **Joint stiffness is not sourced.** No accessible vendor or published measurement of $k_\theta$ for blind (tapped-end) joints, corner brackets or gusset plates was found; $k_\theta$ must be calibrated (static push test or frame-mode frequency) and is left as a parameter. Qualitatively, a blind joint relies on one screw's preload over a 20 mm face, a corner bracket adds a second load path at a lever arm, and a gusset plate approaches the rigid limit in its own plane.
- Section 3 assumes the horizontal members are rigid in bending compared with the columns; if they are the same profile and span, add their flexibility (the true stiffness is lower).
- Euler–Bernoulli bending; warping-restraint torsion of open sections is neglected (it stiffens short members).

## Simulation Notes (`printsim` / `kalico`)

- Frame racking modes sit in series with gantry and belt compliance for the lowest machine resonances; reduce the frame to $k_{\text{rack}}$ per axis plus a twist stiffness and attach the gantry mass at its height.
- Never rely on a single extrusion's torsion to hold a gantry or bed square; close the load path with a second member, a plate, or a panel.
- Use the per-record `j_mm4` for torsion of the specific profile; when it is missing, do not estimate it from $I_x$ with a closed-tube formula.

## Worked Example

Open frame with four item Profile 5 20×20 columns, $h = 0.40\ \text{m}$, `materials/aluminum-6063-t5` ($E = 68.9\ \text{GPa}$, $\nu = 0.33$, so $G = E/[2(1+\nu)] = 25.9\ \text{GPa}$):
- $EI = 68.9\times10^{9}\times0.72\times10^{-8} = 496\ \text{N·m}^2$; $GI_t = 25.9\times10^{9}\times0.07\times10^{-8} = 18.1\ \text{N·m}^2$ ($GI_t/EI = 0.037$).
- Rigid-joint column: $12EI/h^3 = 9.30\times10^{4}\ \text{N/m}$; four columns $3.72\times10^{5}\ \text{N/m}$. One end pinned: $2.33\times10^{4}\ \text{N/m}$ per column.
- Joint sensitivity: $k_\theta = 6EI/h = 7.4\times10^{3}\ \text{N·m/rad}$ halves the column stiffness; $k_\theta = 2000\ \text{N·m/rad}$ leaves 21 % ($1.97\times10^{4}\ \text{N/m}$), $k_\theta = 10^{4}\ \text{N·m/rad}$ leaves 57 %.
- Same frame with 40×40 light columns: $12EI/h^3 = 1.16\times10^{6}\ \text{N/m}$ each (12.5× the 20×20).
- One slip-free 3 mm aluminium 5052 panel on a 400×400 mm face: $k_{\text{panel}} = 25.9\times10^{9}\times0.003 = 7.8\times10^{7}\ \text{N/m}$, about 200× the four rigid-joint 20×20 columns together.
- Torsion: a 0.40 m length of 20×20 profile twists $1\times0.4/18.1 = 0.022\ \text{rad} = 1.26^\circ$ per N·m. A 20×20×2 mm closed tube ($I_t = 18^3\times2 = 11664\ \text{mm}^4$, about 17× larger) twists $0.076^\circ$.
