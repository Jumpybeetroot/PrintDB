---
id: references/materials_mechanics/abrasive-wear-archard-nozzle-life
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Abrasive Wear — Archard Law, Abrasive-to-Surface Hardness Ratio, Nozzle Bore Wear With Fibre-Filled Filament, and the PV Limit of Polymer Lead-Screw Nuts
summary: Archard wear volume V = K F s / H and its depth form, the hardness-ratio condition for an abrasive to scratch a surface, a sliding-distance model for nozzle orifice growth per kilogram of fibre-filled filament with the published brass versus hardened-steel observations, and pressure-velocity (PV) sizing and linear PV wear of polymer lead-screw nuts.
tags:
  - wear
  - archard
  - nozzle
  - carbon-fiber
  - leadscrew
  - pv-limit
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "V_w"
    unit: m^3
    description: Worn volume
  - symbol: "K"
    unit: dimensionless
    description: Archard wear coefficient (experimental)
  - symbol: "F, p"
    unit: "N, Pa"
    description: Normal load on the sliding contact and nominal contact pressure
  - symbol: "s"
    unit: m
    description: Sliding distance
  - symbol: "H"
    unit: Pa
    description: Indentation hardness of the softer (wearing) surface; H_a and H_s denote abrasive and abraded-surface hardness
  - symbol: "d, \\Delta d"
    unit: m
    description: Nozzle orifice diameter and its growth by wear after extruding filament mass m_f of density rho
  - symbol: "P, V"
    unit: "Pa, m/s"
    description: Nut thread contact pressure and thread sliding velocity (PV is their product)
constants:
  archard_mild_wear_coefficient_ratio: 1.0e-08
  archard_severe_wear_coefficient_ratio: 0.01
  abrasive_to_surface_hardness_for_scratching_ratio: 1.2
  brass_mohs_hardness_ratio: 3
  glass_mohs_hardness_ratio: 5.5
  tungsten_carbide_vickers_number_ratio: 2600
  steel_60hrc_vickers_number_ratio: 746
  e3d_brass_nozzle_test_filament_mass_g: 250
  e3d_hardened_steel_nozzle_test_filament_mass_g: 2500
  leadscrew_pv_safety_factor_ratio: 2
  leadscrew_thread_contact_area_correction_low_ratio: 0.25
  leadscrew_thread_contact_area_correction_high_ratio: 0.75
  lubricated_acetal_nut_example_pv_near_limit_mpa_m_per_s: 0.396
related_ids:
  - references/materials_mechanics/leadscrew-ballscrew-z-axis
  - references/materials_mechanics/short-fiber-composites-halpin-tsai-orientation
  - materials/brass-c360
  - materials/hardened-tool-steel
  - materials/generic-pom-delrin
  - materials/bambu-pet-cf
  - materials/alcoa-mic6-cast-aluminum
  - components/z_drives/generic-tr8x8-pom
  - components/z_drives/generic-tr8x4-pom
  - components/hotends/e3d-v6-groove
sources:
  - type: paper
    title: Wikipedia, Archard equation
    url: https://en.wikipedia.org/wiki/Archard_equation
    accessed: "2026-11-26"
    notes: Q = K W L / H with W the normal load, L the sliding distance and H the hardness of the softest contacting surface; asperity derivation; K about 1e-8 for mild and about 1e-2 for severe wear; K must be found experimentally.
  - type: paper
    title: Chintha (2019), Metallurgical aspects of steels designed to resist abrasion, and impact-abrasion wear, Materials Science and Technology 35(10), 1133-1148 (open access)
    url: https://www.phase-trans.msm.cam.ac.uk/2019/Chintha_review.pdf
    accessed: "2026-11-26"
    notes: The ratio of surface hardness to abrasive hardness is the rate-controlling parameter in abrasive wear; after Tabor a surface is scratched only when Ha >= 1.2 Hs; at Hs/Ha between 0.6 and 0.8 removal is by micro-ploughing or cutting, at higher ratios by fragmentation; abrasion wear rate correlates linearly with hardness. DOI 10.1080/02670836.2019.1615669.
  - type: paper
    title: Wikipedia, Mohs scale / Tungsten carbide / Hardness comparison
    url: https://en.wikipedia.org/wiki/Mohs_scale
    accessed: "2026-11-26"
    notes: "Mohs hardness of brass 3, steel 4-4.5, glass 5.5. Tungsten carbide about 9.0-9.5 Mohs and Vickers number around 2600 (https://en.wikipedia.org/wiki/Tungsten_carbide). Approximate steel conversion 60 HRC = 746 HV, stated to be approximate and valid for steels only (https://en.wikipedia.org/wiki/Hardness_comparison)."
  - type: product_page
    title: E3D, Are Abrasives Killing Your Nozzle? (2015 test write-up)
    url: https://e3d-online.com/blogs/news/are-abrasives-killing-your-nozzle
    accessed: "2026-11-26"
    notes: Two 0.40 mm brass nozzles each after 250 g of ColorFabb XT-CF20 - shortened, tip domed, orifice enlarged and tapered with an ovoid cavity; stainless said to wear at roughly 30 percent of the brass rate; hardened steel nozzle with zero observable wear after 2.5 kg of carbon- and glass-filled filament. Microscope observations only, no measured diameters or hardness values.
  - type: paper
    title: Linear Motion Tips, How do I calculate the PV value for a lead screw application?
    url: https://www.linearmotiontips.com/how-do-i-calculate-the-pv-value-for-a-lead-screw-application/
    accessed: "2026-11-26"
    notes: P = axial load / contact area; contact area = total helix length x depth of engagement (outer minus root diameter) x correction factor 0.25-0.75 for plastic nuts; helix length per revolution from lead and pitch circumference; total helix length = per-revolution length x nut length / lead x starts; V = rotational speed x helix length per revolution; PV rating is the highest pressure-velocity combination the pair withstands, set by sliding heat.
  - type: datasheet
    title: Haydon Kerk Pittman, Pressure-Velocity and Lead Screw Assemblies (white paper)
    url: https://www.haydonkerkpittman.com/learningzone/whitepapers/pressure-velocity-and-lead-screw-assemblies
    accessed: "2026-11-26"
    notes: Worked example of a 3/8 in, 0.1 in lead screw moving 18.5 lb at 2 in/s giving PV = 11314 psi-fpm (0.396 MPa m/s, converted here), described as very close to the limit of many lubricated acetal polymers; above the limit thread clearances close by plastic flow, drag and PV rise and the nut can seize; moment loads and accelerated testing raise PV. No tabulated limits.
  - type: paper
    title: Machine Design, Nailing down the limits of your leadscrew assembly
    url: https://www.machinedesign.com/archive/article/21827871/nailing-down-the-limits-of-your-leadscrew-assembly
    accessed: "2026-11-26"
    notes: System PV must stay below the material PV curve; a safety factor of two is recommended; wear accelerates when system PV exceeds half the limiting PV; wear and PV are the primary leadscrew failure modes.
  - type: datasheet
    title: Roton Products, Screw University - Wear Equations
    url: https://www.roton.com/screw-university/screw-actions/screw-wear-life/wear-equations/
    accessed: "2026-11-26"
    notes: Linear wear assumption Wear rate = K P V within the PV limit, with K a wear factor; K factors for lubricated bronzes and plastics said to be scarce; life estimates inexact by a factor of two to three.
updated: "2026-11-26"
---

## Overview

Two wearing contacts in a printer limit service life rather than performance: the nozzle bore, scoured by the fibres or mineral fillers carried in the melt, and the polymer nut of a trapezoidal Z screw, which slides dry or greased on steel. Both are described by the same proportionality, wear grows with load and sliding distance and falls with the hardness of the wearing surface, but the governing limit differs (thread friction coefficients are in `references/materials_mechanics/leadscrew-ballscrew-z-axis`): for the nozzle it is whether the filler is hard enough to cut the wall at all, for the nut it is frictional heating, expressed as a PV limit.

## Governing Equations

### 1. Archard Wear Law
$$
V_w = K\,\frac{F\,s}{H}, \qquad h_w = \frac{V_w}{A} = K\,\frac{p\,s}{H}
$$
$K$ is dimensionless and experimental, of order $10^{-8}$ for mild and $10^{-2}$ for severe wear. The depth form (dividing by the nominal contact area $A$) shows the dimensionless wear rate $h_w/s = Kp/H$.

### 2. Hardness-Ratio Condition for Abrasion
A particle of hardness $H_a$ scratches a surface of hardness $H_s$ only if
$$
\frac{H_a}{H_s} \geq 1.2
$$
Below this ratio the abrasive cannot scratch the surface. Above it the removal mechanism depends on the ratio (micro-ploughing or cutting at $H_s/H_a$ of 0.6–0.8, fragmentation at higher ratios) and the wear rate falls as surface hardness rises, as section 1 states. Changing nozzle material therefore helps in two distinct ways: a proportional gain from higher $H$ while the filler still cuts, and loss of the cutting mechanism once $H_s > H_a/1.2$.

### 3. Nozzle Orifice Wear per Mass of Filament (derived)
Every volume element of melt slides the length of the orifice land, so the sliding distance seen by the bore wall equals the extruded length at orifice diameter $d$:
$$
s = \frac{m_f}{\rho\,\pi d^2/4}
$$
With section 1 the bore grows by
$$
\Delta d = 2\,h_w = \frac{2\,K\,p}{H}\;\frac{4\,m_f}{\rho\,\pi d^2}, \qquad m_{f,\text{life}} = \frac{\Delta d_{\text{allow}}}{2}\,\frac{H}{K\,p}\,\frac{\rho\,\pi d^2}{4}
$$
where $p$ is the pressure with which fibres bear on the wall (not the melt pressure; unknown, lumped with $K$). Life in kilograms scales with $d^2$: a larger orifice passes more plastic per metre of sliding. Flow area grows as $(1 + \Delta d/d)^2$, which is the over-extrusion a worn nozzle produces at unchanged slicer settings.

### 4. PV of a Lead-Screw Nut
$$
P = \frac{F_A}{C_f\,l_h\,d_t}, \qquad l_h = l_{hr}\,\frac{l_n}{L}\,S_t, \qquad l_{hr} = \sqrt{L^2 + (\pi D_p)^2}, \qquad V = n\,l_{hr}
$$
with axial load $F_A$, lead $L$, pitch diameter $D_p$, nut length $l_n$, number of starts $S_t$, depth of engagement $d_t$ (outer minus root diameter, as the source defines it), area correction $C_f = 0.25$–$0.75$ for plastic nuts and rotational speed $n$. The design condition is
$$
P\,V \;\leq\; \frac{(PV)_{\text{limit}}}{2}
$$
Below the limit wear is taken as linear, $dh_w/dt = K_w\,P\,V$, which is section 1 with $K_w = K/H$ and $s = Vt$. Above it the relation fails: frictional heat softens the polymer, thread clearance closes, drag rises and the nut can seize.

## Assumptions & Valid Domain

- Archard's $K$ is not a material constant; it changes with the wear regime, filler type, loading and temperature and must be measured. No wear coefficient for a nozzle material against a fibre-filled melt, and no $K_w$ or tabulated PV limit for an acetal nut, was found in an opened source.
- Indentation hardness of free-cutting brass, of carbon fibre and of glass fibre was not confirmed in an opened source; only Mohs values (brass 3, steel 4–4.5, glass 5.5; ordinal scratch ranks, not proportional to indentation hardness) and one steel HRC-to-Vickers conversion are stored. Whether carbon fibre exceeds $1.2\times$ the hardness of a 60 HRC steel is therefore not established here; the published observation is that hardened steel showed no visible wear after ten times the filament mass that visibly wore brass.
- Section 3 assumes wear uniform along a cylindrical land. Reported brass wear is non-uniform (tapered, ovoid cavity, shortened and domed tip), and tip wear from dragging over fibre-filled roads is a second mechanism not modelled.
- The one near-limit PV figure for lubricated acetal is from a vendor example, not a rating; PV limits depend on heat removal and are not transferable between designs.

## Simulation Notes (`printsim` / `kalico`)

- Keep a per-nozzle odometer in metres of orifice sliding, $s = m_f/(\rho\pi d^2/4)$, per filament class; calibrate $Kp/H$ from one measured bore diameter and predict flow-area drift with section 3.
- Z-axis duty in a printer is far below any plastic-nut PV limit (example below), so nut life is governed by slow linear wear (section 4) and shows up as growing backlash in the `backlash_um` field of the z-drive record rather than as failure.

## Worked Example

**Nozzle.** `materials/bambu-pet-cf`, density $1.29\ \text{g/cm}^3$: 1 kg is $775\ \text{cm}^3$, i.e. $s = 775\times10^{-6}/(\pi \times 0.0002^2) = 6170\ \text{m}$ of sliding through a 0.4 mm orifice ($2740\ \text{m}$ through 0.6 mm). The 250 g that visibly wore a 0.40 mm brass nozzle (`materials/brass-c360`) in the published test corresponds to about $1.5\ \text{km}$ of sliding (at this density). Growth from 0.40 to 0.45 mm within 1 kg would require $Kp/H = 0.025\times10^{-3}/6170 = 4.1\times10^{-9}$ and raises flow area by $(0.45/0.40)^2 - 1 = 27\,\%$. Hardness ladder for `materials/hardened-tool-steel`, taking 60 HRC as an example temper (hardness is not stored in the record): 60 HRC ≈ 746 HV, so an abrasive must exceed about $895\ \text{HV}$ to scratch it and about $3100\ \text{HV}$ to scratch tungsten carbide (2600 HV).

**Z nut.** `components/z_drives/generic-tr8x8-pom` (lead 8 mm, 4 starts, outer diameter 8 mm, root area $23.8\ \text{mm}^2$): $D_r = 5.50\ \text{mm}$, $D_p \approx 6.75\ \text{mm}$ (mean of outer and root), $d_t = 2.50\ \text{mm}$, $l_{hr} = \sqrt{8^2 + (\pi \times 6.75)^2} = 22.7\ \text{mm}$. Nut length 15 mm and a 10 mm/s Z move are assumed (neither is stored in the record).

- $l_h = 22.7 \times (15/8) \times 4 = 170\ \text{mm}$; with $C_f = 0.5$, $A = 212\ \text{mm}^2$. Load: a 350 × 350 × 8 mm `materials/alcoa-mic6-cast-aluminum` plate weighs $2.74\ \text{kg}$; on three screws $F_A = 9.0\ \text{N}$, $P = 0.042\ \text{MPa}$.
- $n = 10/8 = 1.25\ \text{rev/s}$, $V = 28\ \text{mm/s}$, $PV = 1.2\times10^{-3}\ \text{MPa·m/s}$ ($2.4\times10^{-3}$ at $C_f = 0.25$).
- The vendor example near the limit of lubricated acetal, $11314\ \text{psi·fpm} = 0.40\ \text{MPa·m/s}$, is about 330 times higher. `components/z_drives/generic-tr8x4-pom` (lead 4 mm, 2 starts) at the same Z speed turns twice as fast: $V = 54\ \text{mm/s}$, $PV = 2.4\times10^{-3}\ \text{MPa·m/s}$.
