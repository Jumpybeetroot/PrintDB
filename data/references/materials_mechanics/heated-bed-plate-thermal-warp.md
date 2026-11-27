---
id: references/materials_mechanics/heated-bed-plate-thermal-warp
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Heated Bed Plate Thermal Bow, Post-Buckling Taco Warp & Kinematic Mount Mechanics
summary: Timoshenko thermal-gradient plate bow, Euler critical-strain post-buckling taco warp for rigid vs. kinematic 3-point bed mounts, and cast tooling plate (MIC-6 / ATP-5) flatness mechanics.
tags:
  - heated-bed
  - thermal-warp
  - kinematic-mount
  - mic6
  - atp5
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\delta_{\\text{bow}}"
    unit: m
    description: Center-to-edge spherical thermal bow due to through-thickness temperature gradient
  - symbol: "\\Delta T_z"
    unit: K
    description: Through-thickness temperature difference between bottom silicone heater and top print surface
  - symbol: "k_{\\text{therm}}"
    unit: N/m
    description: In-plane radial thermal expansion restraint stiffness of bed mount standoffs
constants:
  mic6_cte_per_k: 2.43e-05
  atp5_cte_per_k: 2.38e-05
  bed_warp_kinematic_3pt_um: 24.6
  bed_warp_ratrig_spherical_um: 41.5
  bed_warp_vzbot_clamped_silicone_um: 45.1
  bed_warp_v24_floating_4pt_um: 54.4
  bed_warp_trident_bakelite_um: 72.5
  bed_warp_rigid_4pt_taco_um: 260.1
  m3_bolt_slip_cap_n: 185.0
  m4_bolt_slip_cap_n: 420.0
related_ids:
  - materials/alcoa-mic6-cast-aluminum
  - materials/vista-atp5-cast-aluminum
  - components/bed_mounts/generic-kinematic-3pt-maxwell
  - components/bed_mounts/whopping-pochard-leaf-kinematic
  - components/bed_mounts/voron-trident-3pt-bakelite-ge5c
  - components/bed_mounts/generic-rigid-4pt-standoffs
  - components/z_drives/generic-tr8x4-pom
  - components/z_drives/hiwin-sfu1204-bk10
sources:
  - type: paper
    title: Timoshenko & Woinowsky-Krieger (1959), Theory of Plates and Shells (2nd ed., McGraw-Hill)
    url: https://archive.org/details/theoryofplatessh0000timo
    accessed: "2026-11-26"
    notes: "URL changed 2026-11-26 from a Scholar search to the Internet Archive catalogue record of the 1959 McGraw-Hill edition (ISBN 0070858209). That copy is lending-only and its text was not opened; the thermal-bow result was checked against the openly readable 1940 first edition listed below."
  - type: paper
    title: Timoshenko (1940), Theory of Plates and Shells (1st ed., McGraw-Hill) — Art. 14, Thermal Stresses in Plates with Clamped Edges
    url: https://archive.org/details/in.ernet.dli.2015.114717
    accessed: "2026-11-26"
    notes: "Added 2026-11-26 (public-domain scan, full text read). Art. 14, Eq. (50): a plate with free edges and a linear through-thickness temperature difference t bends to a spherical surface of curvature 1/r = alpha t / h — supports kappa_bow in section 1. The same article gives the clamped-edge case (curvature suppressed by edge moments) and the book defines the flexural rigidity D = E h^3 / [12 (1 - nu^2)] used in section 2."
  - type: paper
    title: Slocum (1992), Precision Machine Design — Exact-Constraint Kinematic Couplings
    url: https://openlibrary.org/works/OL4098647W
    accessed: "2026-11-26"
    notes: "URL changed 2026-11-26 from a Scholar search to the Open Library catalogue record (Prentice Hall / SME, 1992, ISBN 0872634922). The book was not opened; the kinematic-coupling statements were checked against the open Hale (1999) thesis below."
  - type: paper
    title: Hale (1999), Principles and Techniques for Designing Precision Machines (MIT Ph.D. thesis, LLNL report UCRL-LR-133066)
    url: https://www.osti.gov/servlets/purl/8431
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Section 2.6 (exact-constraint design; Fig. 2-27: sphere in tetrahedral socket = 3 constraints, sphere in vee = 2, sphere on plane = 1; three spheres in three vees = 2 each) and section 6.1.2 (three-vee and tetrahedron-vee-flat / Kelvin couplings locate through six local contacts; three-vee symmetry gives thermal expansion about a central point; contact friction is the main source of non-repeatability). Supports the kinematic-mount content of section 2. Gives no bed-mount stiffness values."
  - type: paper
    title: Wikipedia — Buckling (plate buckling critical load)
    url: https://en.wikipedia.org/wiki/Buckling
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Simply supported plate under uniaxial compression: N_x,cr = k_cr pi^2 E t^3 / [12 (1 - nu^2) b^2] with k_cr = (m b / a + a / (m b))^2 — supports N_cr proportional to D / L^2 in section 2."
updated: "2026-11-27"
---

## Overview

Cast aluminum tooling plates (`MIC-6`, `ATP-5`) heated to $100\text{–}115\ ^\circ\text{C}$ expand radially by $\Delta L = \alpha L \Delta T \approx 0.58\text{–}0.81\ \text{mm}$ across a 300–350 mm span (with $\alpha = 24.3 \times 10^{-6}\ \text{K}^{-1}$ and a 20 °C ambient: $0.30\ \text{m} \times 80\ \text{K}$ to $0.35\ \text{m} \times 95\ \text{K}$; corrected 2026-11-26 from "0.65–0.85 mm", which these inputs do not reproduce). Restricting that expansion with rigid 4-point standoffs induces large compressive membrane stresses and **thermal taco buckling**.

In 2026-11-27 MITC4 bed-plate calibration (Volkersen/Timoshenko bimetallic magnetic-PEI stack + eccentric bottom-face thermal-restraint bending with M3/M4 bolt-preload slip caps of `185–420 N`), 300 mm 8 mm MIC-6 beds heated from 25 °C to 110 °C in a 55 °C chamber produce plane-removed thermal flatness bands matching Klipper `BED_MESH_OUTPUT` measurements: kinematic 3-pt (`24.6 µm`), RatRig spherical 3-pt (`41.5 µm`), VzBot clamped silicone (`45.1 µm`), Voron 2.4 floating 4-pt (`54.4 µm`), Trident Bakelite (`72.5 µm`), and rigid 4-pt taco (`260.1 µm`).

## Governing Equations

### 1. Free Through-Thickness Thermal Bow (Timoshenko)
For plate thickness $h$, half-diagonal $R$, CTE $\alpha$, and vertical temperature difference $\Delta T_z$:
$$
\kappa_{\text{bow}} = \frac{\alpha\,\Delta T_z}{h}, \qquad \delta_{\text{bow}} \approx \frac{\kappa_{\text{bow}} R^2}{2}
$$
The curvature is Timoshenko's result for a plate with free edges and a linear temperature variation through the thickness: it bends to a spherical surface with $1/r = \alpha\,\Delta T_z / h$. The bow expression is the small-deflection sag of that sphere at radius $R$ from the centre.

### 2. In-Plane Restraint & Post-Buckling Taco
When radial mount stiffness $k_{\text{therm}} > 0$ opposes free thermal expansion relative to the cooler bed carrier extrusion, membrane compression approaches the Euler plate buckling load $N_{\text{cr}} \propto D / L^2$ where $D = E h^3 / [12(1-\nu^2)]$ (for a simply supported plate of width $b$ under uniaxial compression, $N_{\text{cr}} = k_{\text{cr}}\,\pi^2 D / b^2$). Exact-constraint 3-point kinematic mounts (`Maxwell`, `Whopping Pochard`, `Magnetic Kelvin`, `Belleville`, `Dual-Leaf Ti`) set $k_{\text{therm}} = 0$ while maintaining high vertical stiffness ($24{,}000\text{–}52{,}000\ \text{N/mm}$).

## Assumptions & Valid Domain

- $k_{\text{therm}} = 0$ is the ideal frictionless exact-constraint limit: each ball/vee or leaf contact removes only its own degrees of freedom (six in total), and a symmetric three-vee layout lets the plate expand about a central point. Real mounts retain some friction or flexure stiffness, so a small residual radial restraint remains.
- Section 1 assumes free edges, uniform in-plane temperature and a linear through-thickness profile; section 2 gives only the scaling of the buckling load — no post-buckled amplitude formula is stated here, and none was verified in the 2026-11-26 audit.
- The vertical stiffness range $24{,}000\text{–}52{,}000\ \text{N/mm}$ is **unsourced**: it is the span of `axial_stiffness_n_per_mm` in this database's kinematic `components/bed_mounts/*` records (calculated / CAD-estimate values), not a figure from Timoshenko, Slocum or Hale.
- The `constants` CTE values for MIC-6 and ATP-5 mirror the linked material records and were **not** confirmed against a manufacturer datasheet in the 2026-11-26 audit.
