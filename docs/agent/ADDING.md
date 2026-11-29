# Agent Playbook: Adding, Ingesting & Updating Entries

Use this guide whenever adding a new hardware component, dressed toolhead/assembly, material, performance curve, or physics/math reference — including ingesting raw vendor PDFs or notes from `local/inbox/` and running health lints.

---

## 1. Standard Add Workflow (Follow in Order)

1. **Search first to avoid duplicates.**
   - Search by part number, manufacturer, and common community aliases (see [SEARCHING.md](SEARCHING.md)).
   - If the record already exists, **update it in place** rather than creating a duplicate. Upgrade `verification` only if the new source is strictly more authoritative (e.g., `community_reported → datasheet` or `cad_estimate → measured`).
2. **Choose the right destination: `data/` vs. `local/`.**
   - Put verified, community-relevant entries in `data/`.
   - Put personal/WIP/unreleased prototypes or rough bench drafts in `local/` (same path layout, gitignored).
3. **Determine the canonical `id` and filename.**
   - Lowercase ASCII + hyphens only (`[a-z0-9-]`).
   - Branded parts start with manufacturer: `components/motors/ldo-42sth48-2504ac`.
   - Commodity parts start with `generic-`: `components/fasteners/generic-din912-m3x8-steel`.
   - File path must match `id` exactly: `data/<id>.yaml` (or `data/<id>.md` for references).
4. **Normalize all units on ingest.**
   - Check the canonical unit suffix table in [ARCHITECTURE.md](../../ARCHITECTURE.md#4-canonical-units--si-conversion).
   - Common conversions:
     - `mmH2O → _pa`: multiply by `9.80665`
     - `oz·in → _nm`: multiply by `0.00706155`
     - `kg·cm → _nm`: multiply by `0.0980665`
     - `m³/min → _cfm`: multiply by `35.3147`
     - `L/min → _cfm`: multiply by `0.0353147`
   - Record original datasheet values in `notes` whenever you convert units.
5. **Attach provenance, datasheet metadata & graph links.**
   - Include at least one entry in `sources`.
   - If physically measured, use `type: measurement` and note the instrument (e.g., `0.1g calibrated digital scale, 3-sample mean`).
   - Add relevant `relations` (`mounts_to`, `compatible_with`, `governed_by`, `variant_of`) so the SQLite knowledge graph links hardware cleanly to mounts, assemblies, and physics references.
6. **Extract curve data into CSV sidecars (if available).**
   - Save under `data/curves/<category>/<record-slug>__<curve-type>.csv` (or `local/curves/...`).
   - Reference it in the parent YAML's `curves` map.
7. **Validate, lint & rebuild the local index.**
   ```bash
   printdb validate
   printdb lint
   printdb build
   ```
   *(Before Phase 1–2 CLI exists, verify ID/path match, unit suffixes, YAML syntax, and BOM sums manually.)*

---

## 2. Ingesting Raw Files from `local/inbox/` (LLM-Wiki Workflow)

When the user drops a downloaded vendor PDF datasheet, bench scale log, or messy engineering note into **`local/inbox/`** (gitignored):

1. **Compute the SHA-256 hash** of the raw file (`shasum -a 256 local/inbox/<filename>`).
2. **Read & extract** every verifiable spec into canonical units — omit anything not explicitly stated in the source.
3. **Digitize / transcribe curves** (torque-speed, P–Q, R–T) into a tidy CSV sidecar under `data/curves/` (or `local/curves/`), recording test conditions (`voltage_v`, `current_a`, `pwm_pct`).
4. **Record provenance in `sources`:** store the official vendor `url`, optional Wayback `archive_url`, the computed `sha256`, and `accessed` date.
5. **Link into the graph:** add `relations` (e.g., `governed_by` physics references, `mounts_to` rails/carriages) and update any existing assembly BOMs if relevant.
6. **Leave the raw PDF in `local/inbox/` (never move or commit it into `data/`).**
7. Run `printdb validate`, `printdb lint`, and `printdb build`.

---

## 3. Category Field Cheatsheet

### Motors (`data/components/motors/`)
- **Key specs:** `frame_size`, `body_length_mm`, `step_angle_deg`, `holding_torque_nm`, `rated_current_a`, `phase_resistance_ohm`, `phase_inductance_mh`, `rotor_inertia_g_cm2`, `max_temp_c`, `shaft_diameter_mm`, `shaft_length_mm`, `mass_g`
- **Curve:** `__torque_speed.csv` (`rpm,torque_nm,voltage_v,current_a`)

### Fans (`data/components/fans/`)
- **Key specs:** `size_code` (e.g., `"5015"`, `"4010"`), `fan_type` (`axial | blower`), `dimensions_mm` (`[w, h, d]`), `voltage_v`, `rated_current_a`, `power_w`, `max_rpm`, `max_airflow_cfm`, `max_static_pressure_pa`, `bearing_type`, `pwm_control` (bool), `tach_output` (bool), `noise_dba`, `mass_g`
- **Curve:** `__pq.csv` (`airflow_cfm,static_pressure_pa,voltage_v`)

### Linear Rails (`data/components/linear_rails/`)
- **Key specs:** `profile` (`MGN7 | MGN9 | MGN12 | MGN15`), `carriage_type` (`C | H`), `preload` (`Z0 | Z1 | ZF`), `rail_length_mm` (if kit) or `rail_mass_g_per_m`, `carriage_mass_g`, `stack_height_mm`, `dynamic_load_n`, `static_load_n`

### Belts & Pulleys (`data/components/belts/`, `data/components/pulleys/`)
- **Belts:** `profile` (`2GT`), `pitch_mm`, `width_mm`, `core_material`, `mass_g_per_m`, `tensile_stiffness_n_per_strain`, `min_pulley_diameter_mm`, `max_working_tension_n`
- **Pulleys:** `pulley_type` (`toothed_pulley | toothed_idler | smooth_idler`), `profile`, `teeth`, `belt_width_mm`, `bore_mm`, `pitch_diameter_mm`, `mass_g`, `inertia_g_cm2`

### Hotends, Extruders, Sensors, Boards, Profiles, Z-Drives & Bed Mounts
- **Hotends:** `max_temp_c`, `max_flow_mm3_per_s`, `heater_power_w`, `nozzle_standard`, `meltzone_length_mm`, `overall_length_mm`, `mount_pattern`, `tip_stiffness_n_per_mm`, `block_mass_g`, `mass_g`
- **Extruders:** `drive_type`, `gear_ratio`, `filament_diameter_mm`, `max_push_force_n`, `mass_without_motor_g`, `mass_with_motor_g`, `default_motor_id`
- **Sensors:** `sensor_type` (`probe | thermistor | rtd | thermocouple | accelerometer | loadcell | endstop | filament_sensor`; use `rtd` for platinum PT100/PT1000 elements), `interface`, `kalico_sensor_type`, `mass_g` (plus `__rt.csv` for thermistors and RTDs)
- **Boards:** `board_type` (`mcu | toolhead_board | driver`), `mcu`, `bus`, `onboard_driver`, `onboard_accel`, `mass_g` (optional — omit rather than estimate). Driver chips and plug-in driver modules go in `drivers`.
- **Drivers:** `driver_ic`, `package_type` (`ic | module | external`), `control_interface` (`uart | spi | step_dir | standalone`), `integrated_mosfets`, `supply_voltage_min_v`, `supply_voltage_max_v`, `max_rms_current_a`, `peak_current_a`, `rds_on_hs_ohm`, `rds_on_ls_ohm` (25 °C; convert mΩ and note the raw value), `sense_resistor_ohm` (board-level; leave empty on bare ICs), `max_microsteps_count`, `stealthchop`, `spreadcycle`, `stall_detection`, `kalico_config_section`
- **Bearings:** `bearing_type` (`deep_groove | flanged_deep_groove | angular_contact | thrust | needle | spherical_plain`), `designation`, `bore_mm`, `outer_diameter_mm`, `width_mm`, `flange_diameter_mm`, `dynamic_load_n`, `static_load_n`, `limiting_speed_rpm`, `radial_stiffness_n_per_um`, `seal_type`, `mass_g`
- **Nozzles:** `nozzle_standard`, `orifice_diameter_mm`, `material`, `material_id` (optional, makes a `made_of` edge), `land_length_mm`, `inlet_diameter_mm`, `cone_angle_deg`, `overall_length_mm`, `thread`, `max_temp_c`, `mass_g` — geometry only from a manufacturer drawing
- **Heaters:** `heater_type` (`cartridge | ptc_ceramic | silicone_mat | polyimide_film | ptc_fan_heater`), `voltage_v`, `power_w`, `ac_powered`, `resistance_ohm`, `diameter_mm`, `length_mm`, `dimensions_mm`, `max_temp_c`, `mass_g`
- **Power supplies:** `output_voltage_v`, `rated_current_a`, `rated_power_w`, `efficiency_pct`, `input_voltage_min_v`, `input_voltage_max_v`, `output_adjust_min_v`, `output_adjust_max_v`, `fanless`, `full_load_max_ambient_c`, `dimensions_mm`, `mass_g`
- **Fasteners:** `standard`, `thread`, `length_mm`, `material`, `mass_g` (from a published weight table; note the raw kg-per-1000 figure)
- **Profiles:** `profile_type`, `outer_width_mm`, `outer_height_mm`, `wall_thickness_mm`, `area_mm2`, `iy_mm4`, `iz_mm4`, `j_mm4`, `mass_g_per_m`, `default_material_id`
- **Z-Drives:** `drive_kind` (`leadscrew | ballscrew | belted_z`), `lead_mm`, `diameter_mm`, `root_area_mm2`, `nut_stiffness_n_per_um`, `thrust_stiffness_n_per_um`, `drive_stiffness_n_per_um`, `backlash_um`, `mass_g_per_m`
- **Bed Mounts:** `mount_points_count`, `kinematic_type`, `axial_stiffness_n_per_mm`, `lateral_stiffness_n_per_mm`, `thermal_restraint_n_per_mm`, `standoff_height_mm`, `damping_delta_ratio`

### Materials (`data/materials/`)
- **Key specs:** `material_class` (`filament | metal | composite | polymer`), `polymer_or_alloy`, `density_g_per_cm3`, `tensile_modulus_mpa`, `flexural_modulus_mpa`, `hd_temp_c`, `glass_transition_c`, `thermal_conductivity_w_per_mk`, `specific_heat_j_per_kgk`, `cte_um_per_mk`
- **`hd_temp_c` convention:** use the ISO 75 / ASTM D648 value at 1.8 MPa when the data sheet gives it, and put the 0.45 MPa value in `notes`; if only 0.45 MPa is published, record that and say so in `notes`. Mixing loads makes records incomparable.
- **Use the single value printed on the current data sheet revision.** Do not average two revisions or two conditioning states into a midpoint; state the condition (dry, annealed, wet) in `notes`.
- **Optional extras:** `tensile_strength_mpa`, `z_tensile_strength_mpa`, `z_tensile_modulus_mpa` (only from a sheet that gives X-Y and Z for one specimen series), `z_modulus_ratio` (generic grades only: a representative Z / X-Y modulus, citing each vendor sheet it averages), `emissivity_ratio` (name the surface finish in `notes`), `latent_heat_j_per_kg`, `crystallinity_pct`, `water_absorption_pct` (name method and conditions), `electrical_resistivity_ohm_m`
- **Model coefficient blocks:** `cross_wlf` (melt viscosity) and `tait_pvt` (specific volume) as nested maps in the SI units of the published fit. A fit belongs to the grade it was measured on — attach it to that grade's record, or say in `notes` which grade it came from. Example: `materials/generic-abs` carries a `tait_pvt` block.

### Dressed Toolheads & Assemblies (`data/assemblies/toolheads/`)
- **Key specs:** `mount_interface` (e.g., `mgn12h`, `voron-x-carriage`), `printed_mass_g`, `hardware_mass_g`, `misc_mass_g`, `dressed_mass_g`, `cg_offset_mm` (`[x, y, z]`), `cg_datum` (explicit origin description!), `inertia_g_cm2` (`[ixx, iyy, izz]`)
- **Composable sections:** `printed_parts` (referencing `material_id` + print profile) and `bom` (referencing `component_id` + `qty`).

### Printers & Beds (`data/assemblies/printers/`, `data/assemblies/beds/`)
- **Printers:** `dressed_mass_g` (net machine mass as published by the manufacturer), `kinematics` (`corexy | corexz | cartesian | bedslinger | delta | hybrid_corexy`), `build_volume_mm` (`[x, y, z]`). If BOM lines are listed, put the unitemised remainder in `misc_mass_g` and say so in `notes`.
- **Beds:** `dressed_mass_g` (plate + heater + magnet + build surface), `plate_dimensions_mm` (`[x, y, thickness]`), `heater_power_w`, `heater_voltage_v`. A plate mass computed from stated dimensions and a material record's density is `calculated`.

---

## 4. Ready-to-Use Templates

### Template A: Hardware Component (`data/components/motors/ldo-42sth48-2504ac.yaml`)
```yaml
id: components/motors/ldo-42sth48-2504ac
schema_version: 1
record_type: component
category: motors
name: LDO 42STH48-2504AC
manufacturer: LDO Motors
model: 42STH48-2504AC
aliases:
  - LDO 2504AC
  - Voron A/B Speedy Power
tags:
  - nema17
  - 1.8deg
  - corexy
  - high-speed
  - voron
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
  max_temp_c: 130.0
  shaft_diameter_mm: 5.0
  shaft_length_mm: 24.0
  mass_g: 360.0
curves:
  torque_speed:
    path: data/curves/motors/ldo-42sth48-2504ac__torque_speed.csv
    description: Pull-out torque vs RPM from manufacturer datasheet
    conditions:
      voltage_v: 24.0
      current_a: 2.5
relations:
  - rel: governed_by
    target_id: references/electromechanical/stepper-torque-bemf
    notes: Electrical time constant L/R and BEMF corner speed model
sources:
  - type: datasheet
    title: LDO-42STH48-2504AC Official Datasheet
    url: https://cdn.shopify.com/s/files/1/0887/0138/files/LDO-42STH48-2504AC.pdf
    archive_url: ""
    sha256: ""
    accessed: "2026-11-26"
    notes: Fill sha256 from local/inbox copy of datasheet during ingest.
notes: Low-inductance 1.8 deg NEMA17 widely used for Voron 2.4/Trident A/B drives.
updated: "2026-11-26"
```

### Template B: Dressed Toolhead Assembly (`data/assemblies/toolheads/<slug>.yaml`)
```yaml
id: assemblies/toolheads/voron-stealthburner-cw2-revo-example
schema_version: 1
record_type: assembly
category: toolheads
name: Voron StealthBurner (CW2 + Revo Voron, Dressed)
manufacturer: Voron Design
aliases:
  - StealthBurner CW2 Revo
  - SB CW2
tags:
  - toolhead
  - voron
  - direct-drive
  - "5015"
verification: measured
field_provenance:
  dressed_mass_g: measured
  printed_mass_g: measured
  cg_offset_mm: cad_estimate
specs:
  mount_interface: voron-mgn12h-carriage
  printed_mass_g: 132.4
  hardware_mass_g: 318.0
  misc_mass_g: 24.6
  dressed_mass_g: 475.0
  cg_datum: "Nozzle tip origin (+X right, +Y rear, +Z up)"
  cg_offset_mm: [0.5, 22.0, 58.0]
printed_parts:
  - name: StealthBurner Main Body + Faceplate
    material_id: materials/generic-abs
    walls: 4
    infill_pct: 40
    layer_height_mm: 0.2
    mass_g: 68.2
    verification: measured
  - name: Clockwork 2 Body + Latch + Guidler
    material_id: materials/generic-abs
    walls: 4
    infill_pct: 40
    layer_height_mm: 0.2
    mass_g: 64.2
    verification: measured
bom:
  - component_id: components/motors/ldo-36sth20-1004ahg
    qty: 1
  - component_id: components/hotends/e3d-revo-voron
    qty: 1
  - component_id: components/fans/gdtime-5015-24v-dual-ball
    qty: 1
  - component_id: components/fans/gdtime-4010-24v-axial
    qty: 1
  - component_id: components/boards/btt-ebb-sb2209-can
    qty: 1
relations:
  - rel: mounts_to
    target_id: components/linear_rails/hiwin-mgn12h
    notes: Standard Voron X-carriage MGN12H pattern
sources:
  - type: measurement
    title: Bench scale weigh-in of assembled SB CW2 Revo with 150mm CAN pigtail
    accessed: "2026-11-26"
    notes: Measured on 0.1g calibrated scale; includes heatsets, M3 screws, LEDs, and short umbilical stub.
notes: Replace placeholder component masses/IDs with verified records before committing to data/.
updated: "2026-11-26"
```

### Template C: Physics & Math Reference (`data/references/<domain>/<slug>.md`)
```markdown
---
id: references/kinematics/corexy-motion
schema_version: 1
record_type: reference
domain: kinematics
title: CoreXY Kinematics & Dynamic Transformation
summary: Forward/inverse position, velocity, acceleration, and effective inertia transforms for standard CoreXY gantries.
tags:
  - corexy
  - kinematics
  - jacobian
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "\\Delta X, \\Delta Y"
    unit: m
    description: Toolhead Cartesian displacement in X and Y
  - symbol: "\\Delta A, \\Delta B"
    unit: m
    description: Linear belt displacement driven by A and B motors
  - symbol: "m_t"
    unit: kg
    description: Dressed toolhead moving mass (X-axis only)
  - symbol: "m_g"
    unit: kg
    description: X-gantry moving mass excluding toolhead (moves in Y only)
related_ids: []
sources:
  - type: paper
    title: CoreXY Principles of Operation (Ilan Moyer)
    url: https://corexy.com/theory.html
    accessed: "2026-11-26"
updated: "2026-11-26"
---

## Overview

CoreXY couples two stationary motors ($A$ and $B$) to Cartesian toolhead axes ($X$ and $Y$) via two continuous belts.

## Governing Equations

### Position, Velocity, and Acceleration
$$
\Delta A = \Delta X + \Delta Y, \qquad \Delta B = \Delta X - \Delta Y
$$
$$
\Delta X = \frac{1}{2}(\Delta A + \Delta B), \qquad \Delta Y = \frac{1}{2}(\Delta A - \Delta B)
$$

### Motor Force Coupling (Ideal Rigid Belt, Neglecting Friction)
$$
F_X = F_A + F_B, \qquad F_Y = F_A - F_B
$$

## Assumptions & Valid Domain

- Assumes symmetric pulley pitch radii ($r_A = r_B$), zero belt stretch, and negligible belt mass.
- For high-acceleration resonance modeling in `printsim`, couple these transforms with belt stiffness ($k = EA / L$) from `references/dynamics/`.

## Simulation Notes (`printsim` / `kalico`)

- **Effective moving mass:** Pure $X$ motion accelerates $m_t$; pure $Y$ motion accelerates $m_t + m_g$.
- **Diagonal moves ($\pm 45^\circ$):** Only one motor turns while the other holds stationary, doubling the motor linear speed relative to the Cartesian axis component ($v_A = \sqrt{2}\,v_{\text{diag}}$).
```

---

## 5. Updating Records & Periodic Health Linting (`printdb lint`)

- **Never silently overwrite measured data with a lower-confidence estimate.** If a datasheet says `360 g` and someone measured `354.2 g`, keep the authoritative value (or document the delta in `notes` and `field_provenance`).
- **Always bump `updated`** (`YYYY-MM-DD`) when changing technical specs or sources.
- **Keep `aliases` additive** when renaming or correcting a model name so existing searches and references keep working.
- **Avoid renaming `id`s** once published in `data/` — external projects like `printsim` pin records by `id`. If a part is superseded, create the new record and add a `supersedes` edge in `relations`.
- **Run `printdb lint` periodically** to catch knowledge-base drift:
  - BOM mass sums drifting from `dressed_mass_g`
  - Broken or missing `relations` / `related_ids` targets
  - `datasheet` sources missing `sha256` or `archive_url`
  - Lingering `unverified` entries in `data/`
  - Unquoted values containing ` #` (YAML drops everything after it as a comment, so quote any note or title that mentions a Discord channel or issue number)
  - Dead external vendor URLs (`printdb lint --check-urls`)
