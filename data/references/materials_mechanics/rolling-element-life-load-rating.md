---
id: references/materials_mechanics/rolling-element-life-load-rating
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Rolling-Element Rating Life & Static Safety (Linear Guides and Idler Ball Bearings)
summary: Basic rating life of ball linear guides on the 50 km basis with the 100 km conversion, static safety factors for force and moment loading, and L10 life and static load factor of miniature deep-groove ball bearings under belt tension, tied to the dynamic_load_n and static_load_n rail fields.
tags:
  - linear-rail
  - bearing-life
  - load-rating
  - l10
  - static-safety-factor
  - idler
  - mgn12
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "C, C_0"
    unit: N
    description: Basic dynamic and basic static load rating (rail fields dynamic_load_n, static_load_n)
  - symbol: "P, P_0"
    unit: N
    description: Dynamic and static equivalent load on one carriage or bearing
  - symbol: "M, M_0"
    unit: N*m
    description: Applied moment and permissible static moment about the same carriage axis
  - symbol: "L"
    unit: km
    description: Nominal (90 percent survival) travel life of a linear guide
  - symbol: "L_{10}, L_{10h}"
    unit: "1e6 rev, h"
    description: Basic rating life of a rotating bearing in million revolutions and in hours
  - symbol: "f_h, f_t, f_w"
    unit: dimensionless
    description: Hardness, temperature and load (vibration/speed) factors for linear guides
  - symbol: "f_{SL}, f_{SM}, f_s"
    unit: dimensionless
    description: Static safety factors C_0/P, M_0/M (linear guide) and C_0/P_0 (ball bearing)
  - symbol: "n"
    unit: rev/min
    description: Bearing rotational speed
constants:
  ball_guide_reference_travel_km: 50.0
  ball_guide_c50_over_c100_ratio: 1.26
  roller_guide_c50_over_c100_ratio: 1.23
  ball_life_exponent_ratio: 3.0
  hiwin_static_safety_normal_min_ratio: 1.25
  hiwin_static_safety_normal_max_ratio: 3.0
  hiwin_static_safety_shock_min_ratio: 3.0
  hiwin_static_safety_shock_max_ratio: 5.0
  hiwin_mgn12h_dynamic_load_n: 3720.0
  hiwin_mgn12h_static_load_n: 5880.0
  hiwin_mgn12h_static_moment_roll_nm: 38.2
  hiwin_mgn12h_static_moment_pitch_nm: 36.3
  hiwin_mgn12h_static_moment_yaw_nm: 36.3
  hiwin_mgn9h_dynamic_load_n: 2550.0
  hiwin_mgn9h_static_load_n: 4020.0
  hiwin_mgn9h_static_moment_roll_nm: 19.6
  hiwin_mgn9h_static_moment_pitch_nm: 18.6
  thk_contact_factor_two_blocks_ratio: 0.81
  nsk_623zz_dynamic_load_n: 695.0
  nsk_623zz_static_load_n: 218.0
  nsk_f695zz_dynamic_load_n: 1190.0
  nsk_f695zz_static_load_n: 430.0
  nsk_deep_groove_static_radial_factor_ratio: 0.6
  nsk_deep_groove_static_axial_factor_ratio: 0.5
  nsk_ball_static_factor_standard_min_ratio: 1.0
  nsk_ball_static_factor_shock_min_ratio: 1.5
  nsk_ball_static_factor_low_noise_min_ratio: 2.0
related_ids:
  - components/linear_rails/hiwin-mgn12h
  - components/linear_rails/hiwin-mgn9h
  - components/linear_rails/hiwin-mgn12c
  - components/linear_rails/hiwin-mgn15h
  - components/linear_rails/hiwin-hgh15ca
  - components/pulleys/generic-2gt-20t-6mm-smooth-idler
  - components/pulleys/generic-2gt-20t-6mm-toothed-idler
  - references/materials_mechanics/hertzian-linear-rail-contact
  - references/dynamics/belt-stiffness-resonance
  - references/materials_mechanics/timing-belt-drive-statics
  - references/materials_mechanics/leadscrew-ballscrew-z-axis
sources:
  - type: datasheet
    title: HIWIN GmbH, Linear Guideways catalogue (GW-11-7-EN-2401-K), sections 2.3-2.5 and MG series tables
    url: https://www.albeco.com.pl/pl/katalog/preview/hiwin-linear-guideways-accessories.pdf
    accessed: "2026-11-26"
    notes: "F 2.1 static support stability f_SL = C0/P, f_SM = M0/M with Table 2.1 minima; C_dyn 50 km = 1.26 x C_dyn 100 km (ball series incl. MG); F 2.2-2.6 nominal life (C/P)^3 x 50 km with f_h, f_t, f_w; MGN12H 3,720 / 5,880 N and 38.2 / 36.3 / 36.3 N.m; MGN09H 2,550 / 4,020 N and 19.6 / 18.6 / 18.6 N.m. Distributor-hosted copy of the manufacturer catalogue."
  - type: product_page
    title: THK, LM Guide selection - Calculating the Nominal Life
    url: https://www.thk.com/eu/en/products/lm_guide/selection/0007/
    accessed: "2026-11-26"
    notes: Reference distance 50 km (balls) and 100 km (rollers), short-stroke caveat (stroke at or below twice block length), contact factor Table 10 (0.81 for two blocks in close contact), load factor Table 11 (1-1.2 up to 2-3.5). Formula images not machine-readable; formulas taken from the HIWIN catalogue.
  - type: paper
    title: NSK Technical Report CAT. No. E728 (sections 2.1, 2.2, 2.15, 2.16)
    url: https://www.nsk.com/content/dam/nsk/common/catalogs/ctrgPdf/bearings/e728.pdf
    accessed: "2026-11-26"
    notes: "L = (C/P)^3 (ball) and (C/P)^(10/3) (roller) in 1e6 rev; P_r = X F_r + Y F_a; rating basis 33.3 rev/min x 500 h = 1e6 rev; static equivalent load P0 = max(X0 F_r + Y0 F_a, F_r) with X0 = 0.6, Y0 = 0.5 for deep-groove; f_s = C0/P0 with Table 1 lower limits."
  - type: datasheet
    title: NSK bearing data page 623ZZ (3 x 10 x 4 mm)
    url: https://www.nsk.com/engineering/623zzmc5-apn.html
    accessed: "2026-11-26"
    notes: C_r = 695 N, C_0r = 218 N, 7 balls of 1.588 mm, grease limiting speed 50,000 rev/min.
  - type: datasheet
    title: NSK bearing data page F695ZZ (5 x 13 x 4 mm, flanged)
    url: https://www.nsk.com/engineering/f695zzmc5-apn.html
    accessed: "2026-11-26"
    notes: C_r = 1190 N, C_0r = 430 N, 8 balls of 2 mm, grease limiting speed 43,000 rev/min.
updated: "2026-11-26"
---

## Overview

Linear-rail carriages and the small deep-groove bearings inside idlers and pulleys are rated by two catalogue numbers: a basic dynamic rating $C$ (fatigue life) and a basic static rating $C_0$ (permanent indentation). In PrintDB these are the `dynamic_load_n` and `static_load_n` fields of `components/linear_rails/*`. This reference gives the life and static-safety formulas that turn those fields, plus belt tension and toolhead inertial loads, into a life estimate and a crash/overload margin.

## Governing Equations

### 1. Linear Guide Nominal Life (ball type)
$$
L = \left(\frac{f_h\,f_t\,C}{f_w\,P}\right)^{3}\times 50\ \text{km}, \qquad L_h = \frac{L\times10^{3}}{60\,v}\ \ [\text{h},\ v\ \text{in m/min}]
$$
$L$ is the travel reached by 90 % of identical guides. $f_h = 1$ at the standard 58 HRC raceway hardness, $f_t = 1$ up to 100 °C; $f_w = 1.0\text{–}1.2$ (smooth, slow) up to $2.0\text{–}3.5$ (shock, fast), doubled for strokes shorter than two block lengths.

### 2. 50 km vs. 100 km Rating Basis
Because life scales with $C^3$, a rating quoted for 100 km is smaller by $2^{1/3}$:
$$
C_{50} = 2^{1/3}\,C_{100} = 1.26\,C_{100}
$$
(roller guides, exponent 10/3: $C_{50} = 1.23\,C_{100}$). HIWIN MG/HG ratings are on the 50 km basis; convert before comparing brands that publish $C_{100}$.

### 3. Static Safety of a Carriage
$$
f_{SL} = \frac{C_0}{P}, \qquad f_{SM} = \frac{M_0}{M}
$$
with recommended minima 1.25–3.0 for normal load and 3.0–5.0 with shock or vibration. Since $M_0$ is defined as the moment that loads the raceways to the same level as $C_0$, a combined force-plus-moment case can be reduced to one equivalent load (linear interaction, derived from that definition):
$$
P_{eq} = |P| + C_0\sum_{i\in\{x,y,z\}}\frac{|M_i|}{M_{0,i}}
$$
Two blocks butted together on one rail derate $C$ by a contact factor of 0.81 (THK).

### 4. Rotating Ball Bearing Life
$$
L_{10} = \left(\frac{C_r}{P_r}\right)^{3}\ [10^{6}\ \text{rev}], \qquad L_{10h} = \frac{10^{6}}{60\,n}\left(\frac{C_r}{P_r}\right)^{3}\ [\text{h}], \qquad P_r = X F_r + Y F_a
$$
For pure radial load on a deep-groove bearing $X = 1$, $Y = 0$.

### 5. Static Load Factor of a Ball Bearing
$$
P_0 = \max\left(0.6\,F_r + 0.5\,F_a,\ F_r\right), \qquad f_s = \frac{C_{0r}}{P_0}
$$
with lower limits $f_s \ge 1$ (standard running), $1.5$ (vibration and shock), $2$ (low-noise applications).

### 6. Radial Load on an Idler from Belt Tension (derived)
A belt of span tension $T$ wrapping an idler through angle $\theta$ loads its shaft with $F_r = 2T\sin(\theta/2)$ ($2T$ at a 180° return, $\sqrt{2}\,T$ at a 90° corner), shared between the idler's bearings.

## Assumptions & Valid Domain

- Rating life is a subsurface-fatigue statistic for clean, lubricated, correctly mounted bearings. In printers the computed lives are so long that contamination, grease loss in a heated chamber, brinelling from crashes and misalignment govern instead; use the result as a load-margin indicator.
- Catalogue ball-bearing ratings assume a rotating inner ring; idlers rotate the outer ring, which this simple form does not correct for.
- Stroke lengths below about twice the carriage length (short reciprocating moves) invalidate the linear-guide formula.
- The combined-load expression in section 3 is a conservative linear interaction, not a manufacturer formula.
- Ratings are manufacturer-specific even for identical boundary dimensions; use the catalogue values of the bearing actually fitted.
- HIWIN states an ambient range of −10 to 80 °C for standard profile rails (steel-deflector "SE" versions to 150 °C) and reduced ratings above 100 °C rail temperature, which is relevant to heated chambers.

## Simulation Notes (`printsim` / `kalico`)

- Compute $P_{eq}$ per carriage from toolhead mass, acceleration and the nozzle/centre-of-mass offsets; report $f_{SL}$ for the worst commanded acceleration and for a crash deceleration.
- Preload from `references/materials_mechanics/hertzian-linear-rail-contact` adds internal load not included in $P$.
- Idler bearing static margin under belt tension is usually the tightest rating in a motion system; evaluate it at the registration-level belt tension, not the nominal one.

## Worked Example

**Idler bearings.** A 9 mm 2GT belt at $T = 75.6\ \text{N}$ per span returning 180° over an idler: $F_r = 151\ \text{N}$, i.e. $75.6\ \text{N}$ on each of two bearings. At $0.3\ \text{m/s}$ on a 12.73 mm pitch diameter, $n = 450\ \text{rev/min}$.
- Two F695ZZ: $L_{10} = (1190/75.6)^3 = 3900\times10^{6}\ \text{rev}$, $L_{10h} = 1.44\times10^{5}\ \text{h}$, $f_s = 430/75.6 = 5.7$.
- Two 623ZZ: $L_{10} = (695/75.6)^3 = 776\times10^{6}\ \text{rev}$, $L_{10h} = 2.9\times10^{4}\ \text{h}$, $f_s = 218/75.6 = 2.9$. A single 623ZZ carrying the full 151 N would have $f_s = 1.4$, below the vibration/shock minimum of 1.5.

**X carriage.** `components/linear_rails/hiwin-mgn12h` carrying a $0.5\ \text{kg}$ toolhead whose centre of mass is $40\ \text{mm}$ from the rail, accelerating at $20\ \text{m/s}^2$: $P = 4.9\ \text{N}$, $M = 0.5\times20\times0.04 = 0.40\ \text{N·m}$ (pitch, $M_0 = 36.3\ \text{N·m}$), $P_{eq} = 4.9 + 5880\times0.40/36.3 = 69.7\ \text{N}$, $f_{SL} = 84$. With $f_w = 1.5$: $L = (3720/104.5)^3\times50 = 2.25\times10^{6}\ \text{km}$. On a 100 km basis the same carriage would be listed as $C_{100} = 3720/1.26 = 2950\ \text{N}$.
