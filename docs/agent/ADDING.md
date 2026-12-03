# Agent Playbook: Adding, Ingesting & Updating Entries

## 1. Standard Add Workflow
1. **Search first** by part number, manufacturer, and aliases ([SEARCHING.md](SEARCHING.md)); update in place instead of duplicating. Upgrade `verification` only when the new source is strictly more authoritative.
2. **Destination:** Default to tracked `data/` for verified records (`printdb_add_record(..., target="data")`); use `local/` only for private/WIP prototypes or `local/inbox/` raw staging.
3. **Canonical `id` & path:** Lowercase `[a-z0-9-]`, manufacturer-prefixed (`components/motors/ldo-42sth48-2504ac`) or `generic-` for commodities (`components/fasteners/generic-din912-m3x8-steel`). File path must match `id`: `data/<id>.yaml` (or `.md` for references).
4. **Normalize units on ingest** ([ARCHITECTURE.md](../../ARCHITECTURE.md#4-canonical-units--si-conversion)): `mmH2O × 9.80665 → _pa`, `oz·in × 0.00706155 → _nm`, `kg·cm × 0.0980665 → _nm`, `m³/min × 35.3147 → _cfm`, `L/min × 0.0353147 → _cfm`. Record raw datasheet values in `notes`.
5. **Provenance & graph links:** Attach non-empty `sources` (for scale weigh-ins: `type: measurement` + instrument in `notes`) and `relations` (`mounts_to`, `compatible_with`, `governed_by`, `variant_of`), plus `related_ids` on references.
6. **Curves:** Save CSV sidecars at `data/curves/<category>/<slug>__<type>.csv` and reference them in `curves`.
7. **Validate & rebuild:**
   ```bash
   printdb validate && printdb lint && printdb build
   ```

## 2. Ingesting Raw Files from `local/inbox/`
1. Hash raw file: `shasum -a 256 local/inbox/<filename>`.
2. Extract only explicitly stated specs into canonical units; digitize curves into `data/curves/` with test conditions (`voltage_v`, `current_a`, `pwm_pct`).
3. Record vendor `url`, optional `archive_url`, `sha256`, and `accessed` date in `sources`; add graph `relations`.
4. Leave raw PDFs in `local/inbox/` (never commit into `data/`), then run `printdb validate && printdb lint && printdb build`.

## 3. Category Field Cheatsheet
- **Motors (`components/motors/`):** `frame_size`, `body_length_mm`, `step_angle_deg`, `holding_torque_nm`, `rated_current_a`, `phase_resistance_ohm`, `phase_inductance_mh`, `rotor_inertia_g_cm2`, `max_temp_c`, `shaft_diameter_mm`, `shaft_length_mm`, `mass_g`; curve `__torque_speed.csv` (`rpm,torque_nm,voltage_v,current_a`).
- **Fans (`components/fans/`):** `size_code`, `fan_type` (`axial | blower`), `dimensions_mm` `[w,h,d]`, `voltage_v`, `rated_current_a`, `power_w`, `max_rpm`, `max_airflow_cfm`, `max_static_pressure_pa`, `bearing_type`, `pwm_control`, `tach_output`, `noise_dba`, `mass_g`; curve `__pq.csv` (`airflow_cfm,static_pressure_pa,voltage_v`).
- **Linear Rails (`components/linear_rails/`):** `profile` (`MGN7|MGN9|MGN12|MGN15`), `carriage_type` (`C|H`), `preload` (`Z0|Z1|ZF`), `rail_length_mm` or `rail_mass_g_per_m`, `carriage_mass_g`, `stack_height_mm`, `dynamic_load_n`, `static_load_n`.
- **Belts (`components/belts/`):** `profile` (`2GT`), `pitch_mm`, `width_mm`, `core_material`, `mass_g_per_m`, `tensile_stiffness_n_per_strain`, `min_pulley_diameter_mm`, `max_working_tension_n`.
- **Pulleys (`components/pulleys/`):** `pulley_type` (`toothed_pulley|toothed_idler|smooth_idler`), `profile`, `teeth`, `belt_width_mm`, `bore_mm`, `pitch_diameter_mm`, `mass_g`, `inertia_g_cm2`.
- **Hotends:** `max_temp_c`, `max_flow_mm3_per_s`, `heater_power_w`, `nozzle_standard`, `meltzone_length_mm`, `overall_length_mm`, `mount_pattern`, `tip_stiffness_n_per_mm`, `block_mass_g`, `mass_g`.
- **Extruders:** `drive_type`, `gear_ratio`, `filament_diameter_mm`, `max_push_force_n`, `mass_without_motor_g`, `mass_with_motor_g`, `default_motor_id`.
- **Sensors:** `sensor_type` (`probe|thermistor|rtd|thermocouple|accelerometer|loadcell|endstop|filament_sensor`; `rtd` for PT100/PT1000), `interface`, `kalico_sensor_type`, `mass_g` (`__rt.csv` for thermistors/RTDs).
- **Boards:** `board_type` (`mcu|toolhead_board|driver`), `mcu`, `bus`, `onboard_driver`, `onboard_accel`, `mass_g` (optional; omit rather than estimate). Driver ICs/modules go in `drivers`.
- **Drivers:** `driver_ic`, `package_type` (`ic|module|external`), `control_interface` (`uart|spi|step_dir|standalone`), `integrated_mosfets`, `supply_voltage_min_v`, `supply_voltage_max_v`, `max_rms_current_a`, `peak_current_a`, `rds_on_hs_ohm`, `rds_on_ls_ohm` (25 °C; convert mΩ, note raw), `sense_resistor_ohm` (board-level only), `max_microsteps_count`, `stealthchop`, `spreadcycle`, `stall_detection`, `kalico_config_section`.
- **Bearings:** `bearing_type` (`deep_groove|flanged_deep_groove|angular_contact|thrust|needle|spherical_plain`), `designation`, `bore_mm`, `outer_diameter_mm`, `width_mm`, `flange_diameter_mm`, `dynamic_load_n`, `static_load_n`, `limiting_speed_rpm`, `radial_stiffness_n_per_um`, `seal_type`, `mass_g`.
- **Nozzles:** `nozzle_standard`, `orifice_diameter_mm`, `material`, `material_id` (`made_of` edge), `land_length_mm`, `inlet_diameter_mm`, `cone_angle_deg`, `overall_length_mm`, `thread`, `max_temp_c`, `mass_g` (geometry from manufacturer drawing only).
- **Heaters:** `heater_type` (`cartridge|ptc_ceramic|silicone_mat|polyimide_film|ptc_fan_heater`), `voltage_v`, `power_w`, `ac_powered`, `resistance_ohm`, `diameter_mm`, `length_mm`, `dimensions_mm`, `max_temp_c`, `mass_g`.
- **Power Supplies:** `output_voltage_v`, `rated_current_a`, `rated_power_w`, `efficiency_pct`, `input_voltage_min_v`, `input_voltage_max_v`, `output_adjust_min_v`, `output_adjust_max_v`, `fanless`, `full_load_max_ambient_c`, `dimensions_mm`, `mass_g`.
- **Fasteners:** `standard`, `thread`, `length_mm`, `material`, `mass_g` (from published weight table; note raw kg/1000).
- **Profiles:** `profile_type`, `outer_width_mm`, `outer_height_mm`, `wall_thickness_mm`, `area_mm2`, `iy_mm4`, `iz_mm4`, `j_mm4`, `mass_g_per_m`, `default_material_id`.
- **Z-Drives:** `drive_kind` (`leadscrew|ballscrew|belted_z`), `lead_mm`, `diameter_mm`, `root_area_mm2`, `nut_stiffness_n_per_um`, `thrust_stiffness_n_per_um`, `drive_stiffness_n_per_um`, `backlash_um`, `mass_g_per_m`.
- **Bed Mounts:** `mount_points_count`, `kinematic_type`, `axial_stiffness_n_per_mm`, `lateral_stiffness_n_per_mm`, `thermal_restraint_n_per_mm`, `standoff_height_mm`, `damping_delta_ratio`.
- **Materials (`data/materials/`):** `material_class` (`filament|metal|composite|polymer`), `polymer_or_alloy`, `density_g_per_cm3`, `tensile_modulus_mpa`, `flexural_modulus_mpa`, `hd_temp_c` (ISO 75 / ASTM D648 at **1.8 MPa**; put 0.45 MPa in `notes`, or note if only 0.45 MPa exists), `glass_transition_c`, `thermal_conductivity_w_per_mk`, `specific_heat_j_per_kgk`, `cte_um_per_mk`. Optional: `tensile_strength_mpa`, `z_tensile_strength_mpa`, `z_tensile_modulus_mpa` (same specimen series only), `z_modulus_ratio` (generic grades only, cite averaged sheets), `emissivity_ratio` (name surface finish), `latent_heat_j_per_kg`, `crystallinity_pct`, `water_absorption_pct`, `electrical_resistivity_ohm_m`, and SI fit blocks `cross_wlf` / `tait_pvt` (grade-attributed). Use single current-revision sheet values — never average revisions or conditioning states (state dry/annealed/wet in `notes`).
- **Toolheads (`assemblies/toolheads/`):** `mount_interface`, `printed_mass_g`, `hardware_mass_g`, `misc_mass_g`, `dressed_mass_g`, `cg_offset_mm` `[x,y,z]`, `cg_datum` (explicit origin), `inertia_g_cm2` `[ixx,iyy,izz]`, plus `printed_parts` (`material_id` + print settings) and `bom` (`component_id` + `qty`).
- **Printers & Beds (`assemblies/{printers,beds}/`):** Printers: `dressed_mass_g` (net published mass; unitemized remainder in `misc_mass_g`), `kinematics`, `build_volume_mm`. Beds: `dressed_mass_g`, `plate_dimensions_mm` `[x,y,t]`, `heater_power_w`, `heater_voltage_v` (plate mass from dimensions × density = `calculated`).

## 4. Compact Templates

### Component (`data/components/<category>/<slug>.yaml`)
```yaml
id: components/motors/ldo-42sth48-2504ac
schema_version: 1
record_type: component
category: motors
name: LDO 42STH48-2504AC
manufacturer: LDO Motors
model: 42STH48-2504AC
aliases: [LDO 2504AC]
tags: [nema17, 1.8deg, corexy]
verification: datasheet
specs:
  frame_size: NEMA17
  body_length_mm: 48.0
  step_angle_deg: 1.8
  holding_torque_nm: 0.55
  rated_current_a: 2.5
  phase_resistance_ohm: 1.2
  phase_inductance_mh: 1.5
  rotor_inertia_g_cm2: 68.0
  mass_g: 360.0
curves:
  torque_speed:
    path: data/curves/motors/ldo-42sth48-2504ac__torque_speed.csv
    conditions: {voltage_v: 24.0, current_a: 2.5}
relations:
  - {rel: governed_by, target_id: references/electromechanical/stepper-torque-bemf}
sources:
  - type: datasheet
    title: LDO-42STH48-2504AC Official Datasheet
    url: https://cdn.shopify.com/s/files/1/0887/0138/files/LDO-42STH48-2504AC.pdf
    sha256: ""
    accessed: "2026-11-26"
updated: "2026-11-26"
```

### Assembly (`data/assemblies/toolheads/<slug>.yaml`)
```yaml
id: assemblies/toolheads/voron-stealthburner-cw2-revo-example
schema_version: 1
record_type: assembly
category: toolheads
name: Voron StealthBurner (CW2 + Revo Voron, Dressed)
manufacturer: Voron Design
tags: [toolhead, voron, direct-drive]
verification: measured
field_provenance: {dressed_mass_g: measured, cg_offset_mm: cad_estimate}
specs:
  mount_interface: voron-mgn12h-carriage
  printed_mass_g: 132.4
  hardware_mass_g: 318.0
  misc_mass_g: 24.6
  dressed_mass_g: 475.0
  cg_datum: "Nozzle tip origin (+X right, +Y rear, +Z up)"
  cg_offset_mm: [0.5, 22.0, 58.0]
printed_parts:
  - {name: Main Body, material_id: materials/generic-abs, walls: 4, infill_pct: 40, layer_height_mm: 0.2, mass_g: 132.4, verification: measured}
bom:
  - {component_id: components/motors/ldo-36sth20-1004ahg, qty: 1}
relations:
  - {rel: mounts_to, target_id: components/linear_rails/hiwin-mgn12h}
sources:
  - {type: measurement, title: Bench scale weigh-in, accessed: "2026-11-26", notes: "0.1g calibrated scale"}
updated: "2026-11-26"
```

### Physics Reference (`data/references/<domain>/<slug>.md`)
```markdown
---
id: references/kinematics/corexy-motion
schema_version: 1
record_type: reference
domain: kinematics
title: CoreXY Kinematics & Dynamic Transformation
summary: Forward/inverse transforms and effective inertia for CoreXY gantries.
tags: [corexy, kinematics, printsim, kalico]
verification: datasheet
used_by: [printsim, kalico]
variables:
  - {symbol: "\\Delta X, \\Delta Y", unit: m, description: Cartesian toolhead displacement}
related_ids: [components/belts/gates-2gt-6mm-epdm]
sources:
  - {type: paper, title: CoreXY Principles of Operation, url: https://corexy.com/theory.html, accessed: "2026-11-26"}
updated: "2026-11-26"
---

## Overview / Governing Equations / Assumptions / Simulation Notes
```

## 5. Updating & Health Linting (`printdb lint`)
- Never overwrite higher-confidence data with a lower-confidence estimate (document deltas in `notes` + `field_provenance`).
- Bump `updated` (`YYYY-MM-DD`) on technical/source edits; keep `aliases` additive; never rename published `id`s (use a `supersedes` relation instead).
- Quote YAML strings containing ` #` (otherwise YAML treats `#` as a comment).
- `printdb lint` flags BOM mass drift, broken `relations`/`related_ids`, missing `sha256`/`archive_url`, lingering `unverified` entries in `data/`, and (with `--check-urls`) dead URLs.
