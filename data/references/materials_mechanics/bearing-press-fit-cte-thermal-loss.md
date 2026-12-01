---
id: references/materials_mechanics/bearing-press-fit-cte-thermal-loss
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Bearing Press-Fit CTE Thermal Loss in Aluminum Housings & Belleville Axial Preload
summary: Differential thermal expansion between steel flanged bearings (F695, OD 13 mm) and 6061-T6 aluminum CNC gantry housings eliminates ISO P6 press-fit interference above ~66 C, requiring axial preload via M5 Belleville disc springs (10x5.2x0.25 mm).
tags:
  - bearings
  - press-fit
  - thermal-expansion
  - cte
  - belleville-spring
  - aluminum
  - heated-chamber
  - monolith
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "\\Delta d_{\\text{th}}"
    unit: um
    description: Differential diametral expansion between aluminum housing bore and steel bearing outer ring
  - symbol: "\\alpha_{\\text{Al}}, \\alpha_{\\text{st}}"
    unit: um/(m*K)
    description: Linear coefficients of thermal expansion for 6061-T6 aluminum (~23.6) and bearing steel (~11.5)
  - symbol: "d_o"
    unit: mm
    description: Bearing outer diameter (13.0 mm for F695-2RS)
  - symbol: "T_{\\text{loss}}"
    unit: degC
    description: Chamber/housing temperature at which nominal press-fit interference drops to zero
constants:
  f695_od_mm: 13.0
  al6061_cte_um_per_mk: 23.6
  bearing_steel_cte_um_per_mk: 11.5
  delta_cte_um_per_mk: 12.1
  p6_max_interference_um: 26.0
  thermal_loss_threshold_c: 66.0
  belleville_od_mm: 10.0
  belleville_id_mm: 5.2
  belleville_thickness_mm: 0.25
related_ids:
  - materials/aluminum-6061-t6
  - materials/slm-alsi10mg-aluminum
  - materials/slm-ti6al4v-titanium
  - materials/slm-17-4ph-stainless
  - materials/steel-4140
  - materials/slm-maraging-steel-ms1
  - references/materials_mechanics/slm-lpbf-metals-vs-cnc-billet
  - references/materials_mechanics/thermal-expansion-mixed-material-frame
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - assemblies/gantries/ldo-monolith-cnc-xy-joints-mgn12h-pair
  - assemblies/gantries/monolith-slm-al-xy-joints-mgn12h-pair
  - assemblies/gantries/monolith-sheet-metal-v2-awd-300
  - materials/aluminum-5052-h32
sources:
  - type: measurement
    title: Monolith3D CNC Aluminum Bearing Press-Fit Thermal Loosening & Belleville Preload Study
    url: https://monolith3d.xyz
    accessed: "2026-11-26"
    notes: F695 steel bearing in 6061-T6 Al housing with ISO P6 fit (up to 26 um max interference) loses interference above ~66 C; resolved using M5 Belleville disc springs (10x5.2x0.25 mm) for continuous axial bearing preload.
  - type: paper
    title: ISO 286-2 Limits and Fits — Standard Tolerance Classes for Holes (P6) and Rolling Bearing Mounting
    url: https://www.iso.org/standard/45976.html
    accessed: "2026-11-26"
    notes: Hole tolerance class P6 for 10-18 mm nominal diameter spans -29 um to -18 um; combined with bearing OD tolerance (0 to -8 um) yields 10-29 um theoretical interference window (nominal ~7-26 um with machining stackup).
updated: "2026-11-30"
---

## Physical Mechanism

When a hardened bearing-steel flanged idler bearing (such as an **F695-2RS**, outer diameter $d_o = 13.0\text{ mm}$, $\alpha_{\text{st}} \approx 11.5\,\mu\text{m/(m}\cdot\text{K)}$) is press-fit into a CNC-machined **6061-T6 aluminum** XY-joint or motor mount bore ($\alpha_{\text{Al}} \approx 23.6\,\mu\text{m/(m}\cdot\text{K)}$), heating the enclosed printer chamber expands the aluminum housing bore roughly twice as fast as the steel outer race:

$$\Delta d_{\text{th}} = d_o \, (\alpha_{\text{Al}} - \alpha_{\text{st}}) \, (T - T_0)$$

For $d_o = 13\text{ mm}$ and $\Delta\alpha = 12.1\,\mu\text{m/(m}\cdot\text{K)}$:

$$\frac{\Delta d_{\text{th}}}{\Delta T} \approx 0.157\,\mu\text{m/K}$$

Under an ISO **P6** interference specification (up to $26\,\mu\text{m}$ maximum diametral interference at room temperature, with practical minimum-material stackups around $7\text{–}10\,\mu\text{m}$), elevating chamber and gantry temperatures from $T_0 \approx 22\,^\circ\text{C}$ past **$T_{\text{loss}} \approx 66\,^\circ\text{C}$** ($\Delta T \approx 44\text{ K}$) erodes nominal press-fit radial interference to zero. Once radial interference vanishes, outer races can creep, fret, or rock axially under high AWD belt loads (80–120 N), degrading input-shaper peak sharpness and accelerating bearing wear.

## Engineering Mitigation (Monolith3D Practice)

1. **Axial Preload with M5 Belleville Disc Springs:** Insert an M5 Belleville spring washer (**$10.0 \times 5.2 \times 0.25\text{ mm}$**) in the double-shear idler/bearing stack. Even if radial bore interference relaxes at 65–85 °C chamber temperatures, the Belleville spring maintains positive axial clamping force across the inner/outer race seating shoulders without over-preloading the ball track.
2. **Matched-CTE Housings (general option, not the Monolith stock build):** Where heated chambers exceed 80–100 °C, a lower-CTE housing such as stainless steel (`materials/stainless-steel-304`, $\alpha \approx 17.3\,\mu\text{m/(m}\cdot\text{K)}$) or SLM Maraging Steel MS1 (`materials/slm-maraging-steel-ms1`, $\alpha \approx 10.3\,\mu\text{m/(m}\cdot\text{K)}$) reduces or reverses thermal interference loss. The Monolith sheet-metal gantry is not steel: its laser-cut plates are aluminium (default `materials/aluminum-5052-h32`, $\alpha \approx 23.8\,\mu\text{m/(m}\cdot\text{K)}$; 6061-T6 or 7075-T6 also used), so its bearing bores see the same aluminium-on-steel loss as the CNC 6061-T6 joints and rely on the Belleville axial preload above.
