---
id: references/materials_mechanics/heat-set-inserts-printed-plastic
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Heat-Set Threaded Inserts & Screws in Printed Plastic (Pull-Out, Torque-Out, Boss Rules)
summary: Shear-cylinder pull-out and torque-out models for heat-set inserts and directly tapped screws in FFF parts, vendor boss/hole design rules, and published M3 PETG pull-out and torque-out test data.
tags:
  - heat-set-insert
  - threaded-insert
  - pull-out
  - torque-out
  - fasteners
  - printed-parts
  - printsim
verification: measured
used_by:
  - printsim
variables:
  - symbol: "F_{po}"
    unit: N
    description: Axial pull-out force of an insert or a tapped thread
  - symbol: "T_{to}"
    unit: N*m
    description: Torque at which an insert spins in its boss or a tapped thread strips
  - symbol: "D_k"
    unit: m
    description: Insert knurl (outer) diameter defining the polymer shear cylinder
  - symbol: "L_e"
    unit: m
    description: Embedded insert length or thread engagement length
  - symbol: "\\tau_s"
    unit: Pa
    description: Effective shear strength of the printed polymer around the fastener
  - symbol: "d_m"
    unit: m
    description: Mean (pitch) diameter of a directly tapped thread
constants:
  cnckitchen_petg_m3_direct_screw_pullout_n: 1157.0
  cnckitchen_petg_m3_heatset_insert_pullout_n: 1167.0
  cnckitchen_petg_m3_helicoil_pullout_n: 1177.0
  cnckitchen_petg_m3_side_nut_pullout_n: 843.0
  cnckitchen_petg_m3_bottom_nut_pullout_n: 1628.0
  cnckitchen_petg_m3_direct_screw_torque_out_nm: 1.0
  cnckitchen_petg_m3_heatset_insert_torque_out_nm: 3.0
  cnckitchen_petg_m3_captive_nut_torque_out_nm: 2.0
  spirol_fdm_min_boss_to_knurl_diameter_ratio: 1.5
  spirol_fdm_full_strength_boss_to_knurl_diameter_ratio: 2.0
  spirol_fdm_min_infill_pct: 50.0
  spirol_fdm_vs_molded_performance_min_pct: 70.0
  spirol_fdm_vs_molded_performance_max_pct: 80.0
  spirol_install_temp_above_hdt_k: 65.0
  nasa_tapped_thread_pullout_factor_ratio: 0.3333
related_ids:
  - materials/generic-petg
  - materials/generic-abs
  - materials/generic-asa
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - references/materials_mechanics/polymer-creep-findley-burgers-tts
  - references/materials_mechanics/fff-orthotropic-laminate-infill
sources:
  - type: measurement
    title: CNC Kitchen (S. Hermann), Helicoils, Threaded Inserts and Embedded Nuts in 3D Prints - Strength & Strength Assessment
    url: https://www.cnckitchen.com/blog/helicoils-threaded-insets-and-embedded-nuts-in-3d-prints-strength-amp-strength-assessment
    accessed: "2026-11-26"
    notes: M3 fasteners in PETG, four perimeters, 100 percent infill; pull-out on a universal test machine (mean of three samples, reported in kg and converted here with 9.80665 N/kg); torque-out with a torque wrench. Author notes Tresca matched better than von Mises.
  - type: paper
    title: SPIROL White Paper (K. Ionkin), How to Select a Threaded Insert for Your 3D Printed Assembly
    url: https://www.spirol.com/assets/files/inserts-for-3d-printed-assemblies-us.pdf
    accessed: "2026-11-26"
    notes: Boss of at least 1.5x knurl diameter (maximum performance at 2x), infill above 50 percent with performance linear in infill, 0.16-0.2 mm layers, FDM reaching about 70-80 percent of moulded performance, soldering-iron install temperature rule HDT + 65 C.
  - type: datasheet
    title: SPIROL Threaded Inserts for Plastics Design Guide (UK edition)
    url: https://uk.spirol.com/assets/files/ins-threaded-inserts-design-guide-uk.pdf
    accessed: "2026-11-26"
    notes: Torque resistance scales with diameter and pull-out with length; optimum moulded boss diameter two to three times insert diameter; minimum hole depth is insert length plus two thread pitches.
  - type: paper
    title: Barrett (1990), Fastener Design Manual, NASA Reference Publication 1228
    url: https://ntrs.nasa.gov/api/citations/19900009424/downloads/19900009424.pdf
    accessed: "2026-11-26"
    notes: Tapped-hole pullout load P = pi*d_m*F_s*L/3 with empirical factor 1/3 (p. 21) and T = KFd (p. 17).
  - type: product_page
    title: Prusa Research, CNC Kitchen Threaded Inserts M3 Standard (100 pcs)
    url: https://www.prusa3d.com/product/threaded-inserts-m3-standard-100-pcs/
    accessed: "2026-11-26"
    notes: Brass M3 insert, 5.7 mm long; outer diameter appears only in an image and is not used here.
updated: "2026-11-26"
---

## Overview

Printed structural parts are joined with machine screws that either cut their own thread in an undersized hole, run into a brass heat-set insert melted into a boss, or pull against a captive nut. For `printsim` the questions are how much clamp force such a joint can carry before the polymer shears, and how much tightening torque it tolerates. Both failure modes are shear of a polymer cylinder around the fastener, so the same two-line model covers inserts and tapped threads; the published test data below anchors the effective shear strength.

## Governing Equations

### 1. Pull-Out as a Polymer Shear Cylinder
For an insert whose knurls and undercuts are fully filled, the polymer fails on a cylinder of diameter $D_k$ and length $L_e$ (upper bound, derived):
$$
F_{po} \le \pi\,D_k\,L_e\,\tau_s
$$
For a screw tapped straight into the polymer, NASA RP-1228 gives the engineering form with an empirical 1/3 thread-fit factor:
$$
F_{po} = \frac{\pi\,d_m\,\tau_s\,L_e}{3}
$$

### 2. Torque-Out of an Insert
The same shear surface resists rotation at lever arm $D_k/2$ (upper bound, derived):
$$
T_{to} \le \pi\,D_k\,L_e\,\tau_s\,\frac{D_k}{2}
$$
so torque capacity grows with $D_k^2$ and pull-out with $D_k L_e$, which is the vendor rule "torque is a function of diameter, pull-out a function of length".

### 3. Effective Shear Strength
From a tensile yield or ultimate strength $\sigma$ the two classical estimates are $\tau_s = \sigma/2$ (Tresca) and $\tau_s = \sigma/\sqrt{3}$ (von Mises). The CNC Kitchen tests ranked the fastening methods correctly with either, but only Tresca came close in magnitude. Across layers, $\sigma$ must be the interlayer (Z) value when the screw axis is parallel to the layers' normal and the shear cylinder cuts through layer bonds.

### 4. Usable Clamp Force
The preload reached at a seating torque $T$ is $F_p = T/(K d)$ (nut factor $K \approx 0.2$). A joint is sound only if $F_p < F_{po}$ and $T < T_{to}$ with margin; for a screw tapped into plastic the thread friction is polymer-on-steel and $K$ is not well characterised.

## Published Data (PETG, M3, 100 % infill, four perimeters; CNC Kitchen)

| Fastening method | Pull-out (N) | Torque-out (N·m) | Failure mode |
| :--- | :---: | :---: | :--- |
| Screw tapped into undersized printed hole | 1157 | 1 | Polymer threads shear |
| Heat-set insert | 1167 | 3 | Insert pulled out / spun |
| Helicoil | 1177 | 1 | Polymer threads shear |
| Nut in side pocket | 843 | ~2 | Nut shears through / digs in |
| Nut in bottom pocket | 1628 | ~2 | Crater torn out / nut digs in |

A heat-set insert therefore adds essentially no pull-out strength over a properly tapped printed thread, but triples the torque capacity and gives a reusable metal thread.

## Boss and Hole Design Rules (SPIROL)

- Solid wall (perimeters) around the insert of at least $1.5\,D_k$ outer diameter; full performance at $2\,D_k$. A practical FDM rule is as many wall loops as the metric thread size.
- Infill above 50 %; insert performance rises about linearly with infill density.
- Layer height 0.16–0.2 mm; printed holes vary by ±0.3–0.5 mm on desktop machines, so calibrate hole diameter rather than trusting the catalogue tolerance (+0.08 mm).
- Hole depth at least insert length plus two thread pitches.
- Soldering-iron installation temperature about the polymer's heat-deflection temperature plus 65 °C; installation quality is credited with up to 70–75 % of insert performance.
- Well-made FDM bosses reach roughly 70–80 % of the same insert's performance in moulded material.

## Assumptions & Valid Domain

- The shear-cylinder expressions are upper bounds: they assume full polymer fill of the knurls and ignore boss hoop splitting, which governs thin-walled bosses.
- All numeric data are short-term, room-temperature tests in PETG at one geometry; they are single-source and should be scaled, not copied, to other polymers.
- No published torque-out or pull-out data at chamber temperature was found. Scale $\tau_s$ with the modulus/strength retention in `references/materials_mechanics/mahieux-reifsnider-polymer-temp` and expect sustained-load pull-out to be creep limited.

## Simulation Notes (`printsim` / `kalico`)

- Treat each insert as a fastener with capacity $\min(F_{po},\ \text{screw tensile strength})$ and a friction-shear capacity $\mu F_p$; do not assign more preload than the torque-out limit allows.
- For toolhead and motor mounts that see chamber heat, apply a creep/relaxation factor to $F_p$ rather than to $F_{po}$: the insert seldom pulls out, the joint simply loses clamp.

## Worked Example

Back-calculating the effective shear strength from the PETG insert test: the M3 insert is $L_e = 5.7\ \text{mm}$ long, and M3 heat-set inserts have knurl diameters of roughly 4–5 mm (the exact value is not stated in the fetched pages). $F_{po} = 1167\ \text{N}$ gives $\tau_s = 1167/(\pi D_k \times 5.7\ \text{mm}) = 16.3\text{–}13.0\ \text{MPa}$ for $D_k = 4\text{–}5\ \text{mm}$. The 3 N·m torque-out gives $\tau_s = 2T_{to}/(\pi D_k^2 L_e) = 20.9\text{–}13.4\ \text{MPa}$ over the same range, consistent with a single shear strength of about 13–20 MPa.

Design use: with $\tau_s = 16\ \text{MPa}$, a screw tapped directly into polymer over $L_e = 8\ \text{mm}$ ($d_m = 2.675\ \text{mm}$ for M3×0.5) is credited by the NASA formula with $F_{po} = \pi\times2.675\times16\times8/3 = 359\ \text{N}$; carrying a 500 N clamp load with that conservative factor needs $L_e = 11.2\ \text{mm}$. Tightening an M3 screw to 1 N·m at $K = 0.2$ would demand $F_p = 1667\ \text{N}$, above every pull-out value in the table, which is why 1 N·m strips printed threads.
