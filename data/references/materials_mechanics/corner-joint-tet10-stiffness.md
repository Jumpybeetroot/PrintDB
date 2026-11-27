---
schema_version: 1
id: references/materials_mechanics/corner-joint-tet10-stiffness
record_type: reference
domain: materials_mechanics
title: "2020 Aluminum Extrusion Corner Joint Stiffnesses — 3D Tet10 Continuum FEA Submodel Calibration"
summary: "100k-184k DOF 3D Tet10 continuum FEA calibrated translational (K_t), in-plane bending (K_r_inplane), and torsional (K_r_torsion) stiffnesses for Misumi HFS5-2020 cast L-bracket, Voron M5 blind joint, 5-hole CNC 6061 gusset plate, and 3-way corner cube."
verification: calculated
updated: "2026-11-26"
used_by:
  - printsim
tags:
  - corner-joint
  - fea
  - tet10
  - extrusion-2020
  - blind-joint
  - gusset
  - corner-cube
  - printsim
related_ids:
  - references/materials_mechanics/aluminium-extrusion-frame-stiffness
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - components/profiles/misumi-hfs5-2020
constants:
  l_bracket_2020_k_t_n_per_mm: 6500.0
  l_bracket_2020_k_r_inplane_nm_per_rad: 3100.0
  l_bracket_2020_k_r_torsion_nm_per_rad: 1400.0
  blind_joint_2020_k_t_n_per_mm: 16000.0
  blind_joint_2020_k_r_inplane_nm_per_rad: 13800.0
  blind_joint_2020_k_r_torsion_nm_per_rad: 4200.0
  gusset_plate_2020_k_t_n_per_mm: 32000.0
  gusset_plate_2020_k_r_inplane_nm_per_rad: 36500.0
  gusset_plate_2020_k_r_torsion_nm_per_rad: 7800.0
  corner_cube_2020_k_t_n_per_mm: 52000.0
  corner_cube_2020_k_r_inplane_nm_per_rad: 88500.0
  corner_cube_2020_k_r_torsion_nm_per_rad: 11200.0
variables:
  - symbol: K_t
    description: "Effective joint translational/shear stiffness"
    unit: "N/mm"
  - symbol: K_r_inplane
    description: "In-plane corner moment-rotation stiffness"
    unit: "N*m/rad"
  - symbol: K_r_torsion
    description: "Out-of-plane / torsional corner joint stiffness"
    unit: "N*m/rad"
sources:
  - type: paper
    title: "Back, N., Burdekin, M. & Cowley, A. (1973) and Yoshimura, M. (1979), Normal and Tangential Contact Stiffness of Bolted Machine Tool Joints"
    url: "https://doi.org/10.1115/1.3439491"
    accessed: "2026-11-26"
    notes: "Preloaded aluminum bolted interface contact stiffness k_n = 12 GPa/mm, k_t = 3.6 GPa/mm at 25-35 MPa VDI-2230 frustum clamping pressure."
  - type: cad
    title: "PrintSim scripts/calibrate_corner_joints_fea.py — 100k-184k DOF Gmsh + scikit-fem Tet10 Submodel Benchmark (Misumi HFS5-2020)"
    url: null
    accessed: "2026-11-26"
    notes: "Direct 3D Tet10 submodels of HFS5-2020 L-frames with 1.65 mm T-slot lip flexure, M5/M6 steel fasteners, and monolithic welded controls."
---

## Overview

3D Tet10 continuum FEA (`scripts/calibrate_corner_joints_fea.py`, 100k–184k DOFs) on Misumi HFS5-2020 L-frame joints shows that 1.65 mm T-slot lip cantilever bending under the M5 socket head governs `blind_joint` compliance (`10.5–13.8 kN·m/rad` in-plane, `4.2 kN·m/rad` torsion), while 5-hole CNC gussets (`36.5 kN·m/rad`) and 3-way corner cubes with T-slot anti-rotation tabs (`88.5 kN·m/rad` per interface) dramatically stiffen frame corners.
