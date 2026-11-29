---
id: references/materials_mechanics/bolted-joint-preload-stiffness
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Bolted Joint Preload, Joint Stiffness & Preload Loss in Printed-Plastic Clamps
summary: Torque-preload relation with nut factor, bolt and clamped-member stiffness (Shigley frustum and Wileman fit), load factor and separation, and preload loss from embedment, thermal mismatch and creep of clamped printed plastic for M3/M5 printer fasteners.
tags:
  - bolted-joint
  - preload
  - nut-factor
  - joint-stiffness
  - embedment
  - creep
  - fasteners
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "T"
    unit: N*m
    description: Tightening torque applied to the screw head or nut
  - symbol: "F_p"
    unit: N
    description: Bolt preload (clamp force) after tightening
  - symbol: "K"
    unit: dimensionless
    description: Nut factor (torque coefficient) lumping thread and under-head friction
  - symbol: "d, d_m"
    unit: m
    description: Nominal thread diameter and mean (pitch) thread diameter
  - symbol: "\\mu, \\mu_c"
    unit: dimensionless
    description: Friction coefficient in the threads and under the head or nut
  - symbol: "k_b, k_m"
    unit: N/m
    description: Axial stiffness of the bolt and of the clamped members
  - symbol: "C"
    unit: dimensionless
    description: Joint load factor k_b / (k_b + k_m), the share of external tension taken by the bolt
  - symbol: "\\delta_e"
    unit: m
    description: Embedment (seating) displacement lost at contact faces and threads
  - symbol: "r(t)"
    unit: dimensionless
    description: Retained member stiffness ratio k_m(t) / k_m(0) of a creeping clamped polymer
constants:
  nasa_nut_factor_at_mu_0p05_ratio: 0.074
  nasa_nut_factor_at_mu_0p10_ratio: 0.133
  nasa_nut_factor_at_mu_0p15_ratio: 0.189
  nasa_nut_factor_at_mu_0p20_ratio: 0.25
  nasa_typical_steel_nut_factor_ratio: 0.15
  common_default_nut_factor_ratio: 0.2
  nasa_under_head_friction_radius_ratio: 0.625
  shigley_frustum_half_angle_deg: 30.0
  wileman_member_stiffness_coeff_ratio: 0.78952
  wileman_member_stiffness_exponent_ratio: 0.62914
  nasa_steel_joint_to_bolt_stiffness_ratio: 5.0
  nasa_embedment_loss_min_pct: 2.0
  nasa_embedment_loss_max_pct: 10.0
  nasa_embedment_loss_design_pct: 5.0
  torque_wrench_preload_scatter_pct: 25.0
related_ids:
  - references/materials_mechanics/bolted-enclosure-panels-mitc4
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - references/materials_mechanics/newmark-composite-beam-rail
  - materials/generic-abs
  - materials/aluminum-6063-t5
  - components/profiles/misumi-hfs5-2020
  - references/materials_mechanics/heat-set-inserts-printed-plastic
  - references/materials_mechanics/polymer-creep-findley-burgers-tts
  - references/materials_mechanics/thermal-expansion-mixed-material-frame
  - references/materials_mechanics/aluminium-extrusion-frame-stiffness
  - references/materials_mechanics/rough-contact-stiffness-bolted-printed-joints
sources:
  - type: paper
    title: Barrett (1990), Fastener Design Manual, NASA Reference Publication 1228
    url: https://ntrs.nasa.gov/api/citations/19900009424/downloads/19900009424.pdf
    accessed: "2026-11-26"
    notes: "Alternative torque formula T = KFd and the K expression (p. 17), Table VI torque coefficients and Table VII method accuracy (p. 18), bolt/joint spring-constant ratio R = 5 for steel (pp. 14-15), tapped-hole pullout load P = pi*d_m*F_s*L/3 (p. 21). Scanned PDF read by OCR."
  - type: paper
    title: Brown, Morrow, Durbin & Baca (2008), Guideline for Bolted Joint Design and Analysis Version 1.0, Sandia Report SAND2008-0371
    url: https://www.osti.gov/servlets/purl/929124
    accessed: "2026-11-26"
    notes: "Eq. 1 torque-preload, Table 4 nut-factor ranges, Eq. 3 bolt stiffness, Eq. 18 Shigley frustum stiffness with 30 deg recommendation, Eq. 19 Wileman fit, Eq. 26-28 load factor, Eq. 29 thermal growth."
  - type: paper
    title: Chambers (1995), Preloaded Joint Analysis Methodology for Space Flight Systems, NASA Technical Memorandum 106943
    url: https://ntrs.nasa.gov/api/citations/19960012183/downloads/19960012183.pdf
    accessed: "2026-11-26"
    notes: "Eq. 10 thermal preload change, Eq. 11 relaxation allowance (embedding 2-10 percent, 5 percent for design). Scanned PDF read by OCR."
  - type: paper
    title: Wikipedia, Bolted joint
    url: https://en.wikipedia.org/wiki/Bolted_joint
    accessed: "2026-11-26"
    notes: Bolt and clamped-part force split and separation load F_p / (1 - C); secondary source used as a cross-check.
updated: "2026-11-28"
---

## Overview

Almost every structural interface in a printer (rail to extrusion, motor to mount, printed part to T-nut) is a preloaded screw joint. Its stiffness and its ability to transmit shear by friction both depend on the clamp force $F_p$ that is actually present, which is poorly controlled by torque and decays when the clamped stack contains printed polymer. This reference collects the torque–preload relation, the spring model of the joint, and three preload-loss mechanisms: embedment, differential thermal expansion, and creep of the clamped plastic.

## Governing Equations

### 1. Torque–Preload Relation
$$
T = K\,d\,F_p
$$
with the nut factor (NASA RP-1228, for a thread of helix angle $\psi$, flank half-angle $\alpha$):
$$
K = \frac{d_m}{2d}\,\frac{\tan\psi + \mu\sec\alpha}{1 - \mu\tan\psi\sec\alpha} + 0.625\,\mu_c,
\qquad \tan\psi = \frac{p}{\pi d_m}
$$
NASA Table VI (with $\mu=\mu_c$): $K = 0.074,\ 0.133,\ 0.189,\ 0.250$ for $\mu = 0.05,\ 0.10,\ 0.15,\ 0.20$. The usual default is $K = 0.2$; NASA suggests 0.15 as more typical for steel on steel, and the Sandia guideline tabulates measured ranges from about 0.06–0.14 (baked-on PTFE) to 0.26–0.40 (zinc plate). Preload scatter for a torque wrench is about $\pm 25\,\%$ ($\pm 35\,\%$ by feel).

### 2. Bolt and Clamped-Member Stiffness
Bolt (rod of nominal area $A_b$ over grip length $l$): $k_b = A_b E_b / l$. Layers of the clamped stack act in series, $1/k_m = \sum_i 1/k_i$. For one layer of thickness $l_i$ loaded through a pressure cone of half-angle $\alpha_f$ starting at bearing diameter $d_h$ (Shigley frustum, $\alpha_f = 30^\circ$ recommended):
$$
k_i = \frac{\pi E_i\,d\,\tan\alpha_f}{\ln\!\left[\dfrac{(2 l_i\tan\alpha_f + d_h - d)(d_h + d)}{(2 l_i\tan\alpha_f + d_h + d)(d_h - d)}\right]}
$$
A symmetric single-material grip of total thickness $l$ is two such frusta of thickness $l/2$ in series. For two plates of the same metal, Wileman's finite-element fit is $k_m = 0.78952\,E\,d\,e^{0.62914\,d/l}$.

### 3. Load Factor and Separation
$$
C = \frac{k_b}{k_b + k_m}, \qquad F_b = F_p + C F_e, \qquad F_m = F_p - (1-C)F_e, \qquad F_{e,\text{sep}} = \frac{F_p}{1-C}
$$
For steel bolts in steel flanges NASA quotes $k_m/k_b \approx 5$ ($C \approx 0.17$): the bolt sees little of the external load until separation.

### 4. Preload Loss from Embedment
A seating loss $\delta_e$ relaxes both springs, so (derived from the parallel-spring model):
$$
\Delta F_p = -\,\delta_e\,\frac{k_b k_m}{k_b + k_m}
$$
For metal-to-metal joints NASA TM-106943 reports 2–10 % loss and uses 5 % for design.

### 5. Thermal Preload Change
For members and bolt with expansion coefficients $\alpha_m$, $\alpha_b$ over grip $l$ (NASA TM-106943 Eq. 10):
$$
\Delta F_{p,\text{th}} = \frac{k_b k_m}{k_b + k_m}\,l\,\Delta T\,(\alpha_m - \alpha_b)
$$

### 6. Creep of a Clamped Polymer Layer (derived, quasi-elastic)
With the screw position fixed, total interference $F_{p0}(1/k_b + 1/k_{m0})$ is conserved. If the polymer's isochronous stiffness falls to $k_m(t) = r(t)\,k_{m0}$:
$$
\frac{F_p(t)}{F_{p0}} = \frac{r}{r\,(1-C_0) + C_0}
$$
A stiff screw through soft plastic ($C_0 \to 1$) loses preload in direct proportion to $r$; a compliant element in series (long screw, spring washer, $C_0 \to 0$) holds it.

### 7. Tapped-Hole Thread Pull-Out (end taps, T-nuts)
$P = \pi d_m F_s L / 3$ for engagement length $L$ in the weaker material of shear strength $F_s$ (NASA RP-1228; the factor 1/3 is empirical).

## Assumptions & Valid Domain

- Axisymmetric, concentric loading; no prying or bending. The frustum model fails near plate edges and for very thick grips.
- $K$ is an empirical lump: thread lubricant, plating, anodising and reused screws move it across the whole 0.1–0.3 range, so preload from torque alone is a $\pm 25\text{–}35\,\%$ estimate.
- Section 6 replaces true viscoelastic relaxation by an isochronous modulus ratio; obtain $r(t)$ from a creep model or from `references/materials_mechanics/mahieux-reifsnider-polymer-temp` for the temperature part.
- No embedment table for printed surfaces was found in an accessible source; the 2–10 % figure applies to metal joints only and layer-line surfaces should be expected to seat more.

## Simulation Notes (`printsim` / `kalico`)

- Use $k_b k_m/(k_b+k_m)$ per fastener as the axial interface stiffness and $\mu F_p(t)$ as the available friction shear per fastener when checking slip of rails, motor plates and printed mounts under inertial load.
- For printed clamps apply sections 5 and 6 in sequence over a heat-soak cycle: heating raises preload (polymer expands more than steel), relaxation at temperature removes it, and cooling then subtracts $\Delta F_{p,\text{th}}$ again. This ratchet is the usual cause of "loose after first heat soak" screws.
- The member stiffness $k_m$ here is the bulk (cone) compliance only. The contact between the clamped faces is a further spring in series, set by the clamp load and the surface roughness: see `references/materials_mechanics/rough-contact-stiffness-bolted-printed-joints`, which `printsim` uses with the 30° cone to model each bolt of a printed toolhead explicitly.
- Check the under-head bearing stress $F_p / A_\text{bearing}$ against the polymer's compressive yield before trusting any torque figure.

## Worked Example

M3 steel screw ($E_b = 205\ \text{GPa}$, nominal $A_b = 7.07\ \text{mm}^2$) clamping a $l = 6\ \text{mm}$ printed `materials/generic-abs` lug ($E = 2.1\ \text{GPa}$, treated as solid) through a 7 mm washer onto an extrusion T-nut:
- $k_b = 7.07\times10^{-6}\times205\times10^{9}/0.006 = 2.42\times10^{8}\ \text{N/m}$.
- Symmetric frustum, $\alpha_f = 30^\circ$, $d_h = 7\ \text{mm}$, $d = 3\ \text{mm}$: $k_m = 1.75\times10^{7}\ \text{N/m}$, so $C_0 = 0.932$ (the opposite regime to a steel flange; with a 6 mm aluminium member instead, $k_m = 5.7\times10^{8}\ \text{N/m}$ and $C = 0.30$).
- $T = 0.30\ \text{N·m}$ at $K = 0.2$: $F_p = 0.30/(0.2\times0.003) = 500\ \text{N}$ (333–833 N for $K = 0.30\text{–}0.12$). Bearing stress under the washer ($29.4\ \text{mm}^2$ annulus over a 3.4 mm hole): 17 MPa; without the washer (5.5 mm head, $14.7\ \text{mm}^2$): 34 MPa.
- Series stiffness $k_bk_m/(k_b+k_m) = 16.3\ \text{N/µm}$: total elastic stretch stored is only $31\ \text{µm}$, so each micrometre of embedment costs $16\ \text{N}$ ($3.3\,\%$).
- Heating by $40\ \text{K}$ ($\alpha_m = 90$, $\alpha_b = 11.5\ \text{µm/(m·K)}$): $\Delta F_{p,\text{th}} = 16.3\times10^{6}\times0.006\times40\times78.5\times10^{-6} = +308\ \text{N}$.
- Creep to $r = 0.5$: $F_p/F_{p0} = 0.5/(0.5\times0.068 + 0.932) = 0.52$.
