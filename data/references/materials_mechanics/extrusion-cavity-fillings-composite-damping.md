---
schema_version: 1
id: references/materials_mechanics/extrusion-cavity-fillings-composite-damping
record_type: reference
domain: materials_mechanics
title: "2020/4040 Aluminum Extrusion Cavity Fillings — Composite EI_eff, Bond Efficiency & Tap-Test Damping Ratios"
summary: "Literature-calibrated composite bending stiffness (bonded core shear-transfer efficiency eta_bond) and granular/viscoelastic tap-test damping increments (delta_zeta) for PU foam, kiln-dried silica sand, #8-#9 lead shot, epoxy granite (85% quartz), and non-shrink UHPC grout inside aluminum extrusions."
verification: calculated
updated: "2026-11-26"
used_by:
  - printsim
tags:
  - extrusion-filling
  - epoxy-granite
  - uhpc
  - particle-damping
  - silica-sand
  - lead-shot
  - pu-foam
  - printsim
related_ids:
  - references/materials_mechanics/aluminium-extrusion-frame-stiffness
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - components/profiles/misumi-hfs5-2020
constants:
  al_extrusion_bare_damping_ratio: 0.0025
  pu_foam_density_kg_m3: 45.0
  pu_foam_modulus_gpa: 0.02
  pu_foam_damping_boost_ratio: 0.008
  silica_sand_density_kg_m3: 1550.0
  silica_sand_damping_boost_ratio: 0.022
  lead_shot_density_kg_m3: 6800.0
  lead_shot_damping_boost_ratio: 0.038
  epoxy_granite_density_kg_m3: 2250.0
  epoxy_granite_modulus_gpa: 30.0
  epoxy_granite_bond_efficiency_ratio: 0.95
  epoxy_granite_loss_factor_ratio: 0.045
  epoxy_granite_damping_boost_ratio: 0.030
  uhpc_grout_density_kg_m3: 2350.0
  uhpc_grout_modulus_gpa: 42.0
  uhpc_grout_bond_efficiency_ratio: 0.80
  uhpc_grout_loss_factor_ratio: 0.032
  uhpc_grout_damping_boost_ratio: 0.025
variables:
  - symbol: eta_bond
    description: "Composite core-to-wall shear-transfer efficiency (accounting for cure shrinkage slip in cementitious grouts vs epoxy adhesive bonding)"
    unit: "dimensionless"
  - symbol: delta_zeta
    description: "Effective frame modal damping ratio increment from cavity fill"
    unit: "dimensionless"
sources:
  - type: paper
    title: "Cortes, F. & Castillo, G. (2007), Comparison between the dynamical properties of polymer concrete and grey cast iron for machine tool applications, Materials & Design 28(5), 1461-1466"
    url: "https://doi.org/10.1016/j.matdes.2006.03.012"
    accessed: "2026-11-26"
    notes: "10% epoxy polymer concrete damping ratio 0.008-0.022 (loss factor ~0.016-0.045), 3-7x higher than cast iron / aluminum."
  - type: paper
    title: "Suh, J. D. & Lee, D. G. (2008), Composite machine tool structures for high speed milling machines, Composite Structures"
    url: "https://doi.org/10.1016/j.compstruct.2007.01.008"
    accessed: "2026-11-26"
    notes: "Epoxy-granite / polymer concrete composite frames achieve 2.9-5.7% damping ratio and +10-18% flexural stiffness when cast into hollow metal shells."
  - type: paper
    title: "Friend, R. D. & Kinra, V. K. (2000) and Marhadi, K. S. & Kinra, V. K. (2005), Particle Impact Damping of Aluminum Beams with Sand and Lead Shot, J. Sound Vib."
    url: "https://doi.org/10.1006/jsvi.2000.2812"
    accessed: "2026-11-26"
    notes: "Experimental log-decrement tap tests on hollow aluminum beams filled with dry silica sand and lead spheres quantify momentum-transfer + Coulomb friction damping scaling with fill density."
  - type: paper
    title: "Mohring, H.-C. et al. (2015), Materials in machine tool structures, CIRP Annals 64(2), 725-748"
    url: "https://doi.org/10.1016/j.cirp.2015.05.005"
    accessed: "2026-11-26"
    notes: "CIRP benchmark comparing hollow aluminum, mineral cast (epoxy granite E=30-35 GPa), UHPC (E=40-48 GPa, higher cure shrinkage debonding risk on smooth Al), and polymer foam cores."
---

## Overview

Composite flexural stiffness $\Delta (EI) = \eta_{\text{bond}} E_{\text{fill}} I_{\text{cav}}$ and tap-test damping increments $\Delta \zeta$ for hollow aluminum extrusions filled with PU foam, dry silica sand, #8–#9 lead shot, epoxy granite, and UHPC grout.
