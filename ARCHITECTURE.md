# PrintDB Architecture & Implementation Plan

This document captures the technical design, architecture decision record (ADR), data model, lightweight knowledge graph, local acceleration strategy, and phased implementation roadmap for **PrintDB**.

---

## 1. Goals & Requirements

PrintDB bridges three audiences with one canonical repository:

1. **Simulation & Firmware Projects (`printsim`, `kalico`)** — Needs strictly typed numeric specs in unambiguous units, curve tables (torque-speed, fan P–Q, thermistor R–T), composable assembly masses/inertias, and vetted physics/math equations.
2. **AI Engineering Agents** — Needs small, self-contained files (low token cost), deterministic naming, fast sub-millisecond local search and relationship traversal, a 1-file orientation map (`build/index.md`), optional native MCP tools across workspaces, and clear operational playbooks.
3. **GitHub 3D Printing Community** — Needs human-readable diffs, zero binary bloat, clear provenance/trust labels, clean pull request reviews with automated CI validation, and zero copyright/licensing hazards from vendor PDFs.

---

## 2. Storage Format & Backend Architecture

PrintDB uses a **dual-layer hybrid architecture**: Git-friendly plain-text source files as the canonical truth, validated by Pydantic v2 models (which export JSON Schemas), and compiled locally into a single SQLite database combining relational tables, FTS5 full-text search, and a lightweight property graph (`edges`).

| Layer | Format | Git-Tracked? | Purpose |
| :--- | :--- | :--- | :--- |
| **Hardware, Materials & Assemblies** | Atomic **YAML** (`.yaml`, 1 file per record) | Yes (`data/`) | Clean GitHub PR diffs, inline comments, low-token agent reads, zero merge conflicts |
| **Performance Curves & Tables** | Tidy **CSV** (`.csv` sidecars) | Yes (`data/curves/`) | Direct loading into NumPy/SciPy/pandas for `printsim`; keeps YAML concise |
| **Physics & Math References** | **Markdown + YAML frontmatter** (`.md`) | Yes (`data/references/`) | Rich KaTeX equations, derivations, assumptions, citations + structured searchable metadata |
| **Schema Source of Truth** | **Pydantic v2** (`src/printdb/models/`) → exported **JSON Schema (Draft 2020-12)** (`schemas/`) | Yes | Single source of truth: Rust-fast validation (`pydantic-core`), unit/BOM logic, plus standard JSON Schemas for VS Code & non-Python tools |
| **Local Private Overlay & Raw Inbox** | Same YAML / MD / CSV layout + `local/inbox/` | **No** (`local/`, gitignored) | Personal bench measurements, unreleased prototypes, and raw PDF/note staging for agent extraction |
| **Local Query, Graph & Map Cache** | **SQLite + FTS5 + `edges` graph** (`build/printdb.sqlite`), `build/catalog.json`, `build/index.md` | **No** (`build/`, gitignored) | Sub-millisecond local queries, numeric filters, multi-hop graph traversal, and 1-file LLM catalog map |
| **Agent Tool Transport (Optional)** | **FastMCP** (`printdb mcp` over `stdio`) | Code in `src/printdb/mcp_server.py` | Native MCP tools for agents in `printsim`, `kalico`, or other workspaces without shell/path gymnastics |

### Architecture Decision Record (Why This Stack vs. Alternatives)

- **Why not a pure "LLM Wiki" (Markdown-only with `[[wikilinks]]`)?**
  - Pure Markdown wikis excel at prose research synthesis, but `printsim` and `kalico` require strict typed floats, unit enforcement, CSV curve arrays, and deterministic BOM math. We adopt the *best* LLM-Wiki ideas — a raw staging inbox (`local/inbox/`), an auto-generated 1-file overview (`build/index.md`), cross-links/backlinks, and agentic linting (`printdb lint`) — on top of typed YAML + CSV + Markdown.
- **Why a lightweight graph inside SQLite instead of Neo4j or Kuzu/LadybugDB?**
  - Neo4j requires an external JVM server daemon (unsuitable for offline `pip install` and GitHub CI), and KuzuDB's original open-source project was archived into fragmented forks. PrintDB's relationship graph is modest in size (hundreds to tens of thousands of entities, 2–4 hops deep). A normalized `edges(src_id, rel, dst_id, meta_json)` table in SQLite with recursive CTE traversal delivers multi-hop queries and reverse backlinks in < 2 ms with **zero extra dependencies**.
- **Why SQLite + FTS5 instead of DuckDB or a vector database?**
  - `sqlite3` ships in Python's standard library (zero heavy binary installs), handles BM25 full-text search (FTS5), JSON1 filtering, and graph traversal in one portable file, and can even run client-side in a future GitHub Pages UI via WebAssembly (`sql.js`). DuckDB shines for gigabytes of Parquet time-series analytics, not a few thousand hardware records. Exact/lexical hardware queries (`42STH48`, `MGN12H`, `5015`) favor BM25 + structured filters over embeddings; if `data/references/` grows huge later, `sqlite-vec` can plug into the *same* SQLite file without touching source data.
- **Why Pydantic v2 → exported JSON Schema instead of hand-written JSON Schema, LinkML, or CUE?**
  - Hand-writing 14+ raw JSON Schema files duplicates Python model definitions and is tedious to maintain. Pydantic v2 (`pydantic-core` in Rust) defines models, physical bounds, unit checks, and BOM reconciliation *once* and exports standard Draft 2020-12 JSON Schemas for editor autocomplete and non-Python tooling. LinkML and CUE add steeper contributor learning curves without matching Pydantic's native Python/`printsim` ergonomics.
- **Why Python (with `uv` / PEP 621) instead of Rust or TypeScript?**
  - `printsim` and Kalico live in Python, giving native `import printdb` with zero FFI overhead and lowest community contributor friction. Hot paths already execute in native compiled code (`pydantic-core` in Rust, `sqlite3` and `libyaml` in C). Because source data is plain YAML + exported JSON Schema + SQLite, a Rust CLI validator or TypeScript web explorer can always be added later with zero migration cost.

---

## 3. Canonical ID, Path & Naming Conventions

Every record has a globally unique `id` equal to its relative path under `data/` (or `local/`) without the file extension:

| Record Kind | Path Pattern | Example `id` |
| :--- | :--- | :--- |
| Component | `data/components/<category>/<slug>.yaml` | `components/motors/ldo-42sth48-2504ac` |
| Material | `data/materials/<slug>.yaml` | `materials/polymaker-polylite-abs` |
| Assembly | `data/assemblies/<category>/<slug>.yaml` | `assemblies/toolheads/voron-stealthburner-cw2-revo` |
| Reference | `data/references/<domain>/<slug>.md` | `references/kinematics/corexy-motion` |
| Curve CSV | `data/curves/<category>/<record-slug>__<curve-type>.csv` | *(referenced by relative path from parent YAML)* |

### Slug Rules
- Lowercase ASCII only: `^[a-z0-9]+(?:-[a-z0-9]+)*$`
- Hyphen-separated (`-`), never spaces or underscores inside a slug.
- Version dots in model names become hyphens in slugs (e.g., `EBB36 v1.2` → `btt-ebb36-v1-2`), while `name` and `model` keep the exact display string.
- Prefix hardware slugs with manufacturer/brand when vendor-specific (e.g., `ldo-`, `moons-`, `hiwin-`, `gates-`, `e3d-`, `btt-`, `voron-`). Use `generic-` for commodity standard parts (e.g., `generic-din912-m3x8-steel`).
- Curve filenames use a **double underscore** (`__`) between the parent record slug and curve type: `<record-slug>__<curve-type>.csv` (e.g., `gdtime-5015-24v-dual-ball__pq.csv`).

---

## 4. Canonical Units & SI Conversion

Every numeric field name **must** end with a standardized unit suffix. Source YAML files use practical 3D-printer datasheet units (grams, millimeters, mH, g·cm²) so contributors can transcribe datasheets accurately without manual order-of-magnitude errors.

The `printdb` Python library provides automatic, lossless `.to_si()` conversion for `printsim`.

| Quantity | Canonical YAML Suffix | Unit | SI Target Suffix | Conversion Factor (`YAML → SI`) |
| :--- | :--- | :--- | :--- | :--- |
| Mass | `_g` | gram (g) | `_kg` | `× 1e-3` |
| Linear mass density | `_g_per_m` | g/m | `_kg_per_m` | `× 1e-3` |
| Volumetric density | `_g_per_cm3` | g/cm³ | `_kg_per_m3` | `× 1e3` |
| Length / Dimension | `_mm` | millimeter (mm) | `_m` | `× 1e-3` |
| Area | `_mm2` | mm² | `_m2` | `× 1e-6` |
| Volumetric flow | `_mm3_per_s` | mm³/s | `_m3_per_s` | `× 1e-9` |
| Second moment of area / torsion | `_mm4` | mm⁴ | `_m4` | `× 1e-12` |
| Micro-length / backlash | `_um` | µm | `_m` | `× 1e-6` |
| Force / Load | `_n` | Newton (N) | `_n` | `× 1` |
| Torque | `_nm` | Newton-meter (N·m) | `_nm` | `× 1` |
| Linear stiffness | `_n_per_mm` | N/mm | `_n_per_m` | `× 1e3` |
| Micro-axial stiffness | `_n_per_um` | N/µm | `_n_per_m` | `× 1e6` |
| Belt tooth stiffness per width | `_n_per_m_mm` | N/(m·mm) | `_n_per_m2` | `× 1e3` |
| Specific belt stiffness | `_n_per_strain` | N (per unit strain, `EA`) | `_n` | `× 1` |
| Elastic / Flexural modulus | `_mpa` | Megapascal (MPa) | `_pa` | `× 1e6` |
| Rotational inertia | `_g_cm2` | g·cm² | `_kg_m2` | `× 1e-7` |
| Voltage | `_v` | Volt (V) | `_v` | `× 1` |
| Current | `_a` | Ampere (A) | `_a` | `× 1` |
| Resistance | `_ohm` | Ohm (Ω) | `_ohm` | `× 1` |
| Inductance | `_mh` | millihenry (mH) | `_h` | `× 1e-3` |
| Power | `_w` | Watt (W) | `_w` | `× 1` |
| Temperature | `_c` | Celsius (°C) | `_k` | `+ 273.15` |
| Temperature delta / coeff | `_k` | Kelvin (K) | `_k` | `× 1` |
| Thermal conductivity | `_w_per_mk` | W/(m·K) | `_w_per_mk` | `× 1` |
| Specific heat capacity | `_j_per_kgk` | J/(kg·K) | `_j_per_kgk` | `× 1` |
| Thermal expansion (CTE) | `_um_per_mk` | µm/(m·K) | `_per_k` | `× 1e-6` |
| Airflow | `_cfm` | ft³/min (CFM) | `_m3_per_s` | `× 4.719474e-4` |
| Static pressure | `_pa` | Pascal (Pa) | `_pa` | `× 1` |
| Rotational speed | `_rpm` | rev/min | `_rad_per_s` | `× 2π / 60` |
| Frequency | `_hz` | Hertz (Hz) | `_hz` | `× 1` |
| Angle | `_deg` | degree (°) | `_rad` | `× π / 180` |
| Linear velocity | `_mm_per_s` | mm/s | `_m_per_s` | `× 1e-3` |
| Linear acceleration | `_mm_per_s2` | mm/s² | `_m_per_s2` | `× 1e-3` |
| Sound pressure level | `_dba` | dBA | `_dba` | `× 1` |
| Specific latent heat | `_j_per_kg` | J/kg | `_j_per_kg` | `× 1` |
| Dynamic viscosity | `_pa_s` | Pa·s | `_pa_s` | `× 1` |
| Electrical resistivity | `_ohm_m` | Ω·m | `_ohm_m` | `× 1` |
| Specific volume (Tait pvT) | `_m3_per_kg` | m³/kg | `_m3_per_kg` | `× 1` |
| Specific volume slope (Tait pvT) | `_m3_per_kgk` | m³/(kg·K) | `_m3_per_kgk` | `× 1` |
| Pressure shift of a temperature | `_k_per_pa` | K/Pa | `_k_per_pa` | `× 1` |
| Inverse temperature / inverse pressure | `_per_k`, `_per_pa` | 1/K, 1/Pa | `_per_k`, `_per_pa` | `× 1` |

> Polymer-model coefficient blocks (`cross_wlf`, `tait_pvt`) are transcribed directly in the SI units of the published fits, so these suffixes convert 1:1. Absolute temperatures inside those blocks use `_k`.

> **Rule on legacy datasheet units:** Convert non-canonical datasheet units on ingest and record the raw datasheet value in `notes` (e.g., `mmH2O × 9.80665 → _pa`, `oz·in × 0.00706155 → _nm`, `kg·cm × 0.0980665 → _nm`).

---

## 5. Data Model, Domain Categories & Graph Relations

### 5.1 Common Envelope (All YAML Records)
Every YAML record contains a consistent metadata header:
- `id`: Canonical path-derived ID
- `schema_version`: Integer schema version (starts at `1`)
- `record_type`: `component | material | assembly`
- `category`: Subcategory (e.g., `motors`, `fans`, `toolheads`)
- `name`: Human-readable canonical name
- `manufacturer`: Brand or project name (e.g., `LDO Motors`, `Voron Design`)
- `model`: Official model/part number (optional for generic/assemblies)
- `aliases`: List of common community nicknames / alternate part numbers (indexed for search)
- `tags`: Lowercase keyword tags (e.g., `nema17`, `high-temp`, `corexy`, `24v`, `voron`)
- `verification`: Highest-level confidence tier (see Section 6)
- `field_provenance`: Optional per-field verification overrides (e.g., `dressed_mass_g: measured`, `cg_offset_mm: cad_estimate`)
- `specs`: Category-specific typed measurements & parameters
- `curves`: Optional map of curve name → `{ path, description, conditions }`
- `relations`: Optional explicit typed graph edges `[{ rel, target_id, notes }]` (see Section 5.6)
- `sources`: Non-empty list of provenance citations
- `notes`: Optional freeform engineering notes, caveats, measurement setup
- `updated`: ISO-8601 date (`YYYY-MM-DD`)

### 5.2 Hardware Component Categories (`data/components/`)
1. **`motors`** — NEMA frame size, body length, step angle, holding torque, rated current, phase resistance, phase inductance, rotor inertia, mass, max temp, shaft diameter/length, torque-speed CSV curve.
2. **`fans`** — Size (`4010`, `5015`, `4028`, etc.), type (`axial`, `blower`), voltage, current, power, RPM, max airflow (`_cfm`), max static pressure (`_pa`), bearing type, PWM/tach support, mass, noise (`_dba`), P–Q CSV curve.
3. **`linear_rails`** — Profile (`MGN7`, `MGN9`, `MGN12`, `MGN15`), carriage type (`C`, `H`), preload (`Z0`, `Z1`, `ZF`), rail mass per meter (`_g_per_m`), carriage mass (`_g`), dynamic/static load ratings (`_n`), stack height (`_mm`).
4. **`belts`** — Profile (`2GT`, `3GT`, `MXL`), pitch (`_mm`), width (`_mm`), core material (`fiberglass`, `steel`, `aramid`), linear mass (`_g_per_m`), tensile stiffness (`EA`, `_n_per_strain`), min pulley diameter (`_mm`), max working tension (`_n`).
5. **`pulleys`** — Type (`toothed_pulley`, `toothed_idler`, `smooth_idler`), profile (`2GT`, `2MGT`, `3GT`, `5GT`, `MXL`, `HTD3M`, `AT3`, `AT5`), teeth count, belt width, bore (`_mm`), pitch diameter (`_mm`), mass (`_g`), rotational inertia (`_g_cm2`).
6. **`hotends`** — Max temp (`_c`), max volumetric flow (`_mm3_per_s`), heater wattage (`_w`), thermistor type, nozzle standard (`V6`, `Volcano`, `Revo`, `Bambu`, etc.), meltzone length (`_mm`), mounting style, mass (`_g`).
7. **`extruders`** — Gear ratio, drive type (`dual_gear`, `planetary`, `direct`, `bowden`), filament diameter (`_mm`), max push force (`_n`), default motor ID (if bundled), mass without motor (`_g`), mass with motor (`_g`).
8. **`sensors`** — Type (`probe`, `thermistor`, `rtd`, `thermocouple`, `accelerometer`, `loadcell`, `endstop`, `filament_sensor`), interface (`usb`, `can`, `spi`, `i2c`, `analog`, `gpio`), Kalico/Klipper sensor type string, operating temp, mass (`_g`), R–T curve CSV (for thermistors).
9. **`boards`** — Type (`mcu`, `toolhead_board`, `driver`), MCU chip, bus (`usb`, `can`), onboard TMC driver, onboard accelerometer, mounting pattern, mass (`_g`, optional — omit when the manufacturer does not publish it). Electrical specs of driver chips and plug-in driver modules live in `drivers`, not here.
10. **`fasteners`** — Standard (`DIN912`, `ISO7380`, `heatset_m3x5x4`), thread, length (`_mm`), material, mass (`_g`).
11. **`profiles`** — Structural cross-sections (`extrusion`, `tube`, `cnc_beam`, `rail`, `rod`, `flat_bar`): outer width/height (`_mm`), wall thickness (`_mm`), area (`_mm2`), bending/torsion inertias (`iy_mm4`, `iz_mm4`, `j_mm4`), linear mass (`_g_per_m`), and `default_material_id` (`made_of` edge).
12. **`z_drives`** — Leadscrews (`TR8x4`, `TR8x8`), ballscrews (`SFU1204`, `SFU1605`), and belted-Z reductions: lead (`_mm`), diameter (`_mm`), root area (`_mm2`), nut/thrust/drive stiffness (`_n_per_um`), backlash (`_um`), linear mass (`_g_per_m`).
13. **`bed_mounts`** — Kinematic, semi-kinematic, rigid, and compliant bed mounts: mount point count, axial/lateral/thermal restraint stiffness (`_n_per_mm`), standoff height (`_mm`), and damping delta (`_ratio`).
14. **`drivers`** — Stepper driver ICs and plug-in modules: driver IC, package type (`ic`, `module`, `external`), control interface (`uart`, `spi`, `step_dir`), supply voltage range (`_v`), RMS/peak phase current (`_a`), high-/low-side FET on-resistance (`rds_on_hs_ohm`, `rds_on_ls_ohm`), sense resistor (`_ohm`), max microsteps (`_count`), chopper modes, stall detection, Klipper/Kalico config section.
15. **`bearings`** — Rotary rolling-element and spherical plain bearings (idlers, shafts, bed mounts): designation, bore/OD/width (`_mm`), flange diameter, dynamic/static load ratings (`_n`), limiting speed (`_rpm`), radial stiffness (`_n_per_um`), seal type, mass (`_g`).
16. **`nozzles`** — Nozzle standard (`V6`, `Volcano`, `Revo`, `MK8`, `Bambu`), orifice diameter (`_mm`), material (plus optional `material_id` → `made_of` edge), land length, inlet diameter, inlet cone angle (`_deg`), overall length, thread, max temp (`_c`), mass (`_g`).
17. **`heaters`** — Hotend cartridges, PTC/ceramic cores, silicone bed mats and chamber heaters: heater type, voltage (`_v`), power (`_w`), AC/DC, resistance (`_ohm`), dimensions (`_mm`), max temp (`_c`), mass (`_g`).
18. **`power_supplies`** — AC-DC PSUs: output voltage (`_v`), rated current (`_a`) and power (`_w`), efficiency (`_pct`), input and output-adjust ranges (`_v`), fanless flag, ambient temperature where derating begins (`_c`), dimensions (`_mm`), mass (`_g`).

### 5.3 Composable Assemblies (`data/assemblies/`)
Designed especially for **printed and dressed toolheads** (and full gantries). Assembly categories are `toolheads`, `gantries`, `printers` and `beds`:
- **Totals**: `printed_mass_g`, `hardware_mass_g`, `dressed_mass_g` (complete ready-to-mount toolhead including wiring pigtail, fasteners, fans, hotend, extruder, board, probe), optional `cg_offset_mm: [x, y, z]` relative to a documented `cg_datum`, and optional `inertia_g_cm2: [ixx, iyy, izz]`.
- **Printed Parts Breakdown (`printed_parts`)**: List of printed pieces referencing a `material_id` (`materials/polymaker-polylite-abs`), print settings (`walls`, `infill_pct`, `layer_height_mm`), `mass_g`, and whether `mass_g` is `measured` (scale) or `slicer_estimate`.
- **Hardware BOM (`bom`)**: List of `{ component_id, qty, mass_override_g (optional), notes }` referencing canonical component IDs in `data/components/`.
- **Printer-level fields (`printers`)**: optional `kinematics` (`corexy`, `corexz`, `cartesian`, `bedslinger`, `delta`, `hybrid_corexy`) and `build_volume_mm: [x, y, z]`; `dressed_mass_g` is the net machine mass.
- **Bed-level fields (`beds`)**: optional `plate_dimensions_mm: [x, y, thickness]`, `heater_power_w` and `heater_voltage_v`; `dressed_mass_g` is the total moving bed mass (plate + heater + magnet + build surface).
- **Allowance (`misc_mass_g`)**: Explicit bucket for wire pigtails, zip ties, grease, and small fasteners not individually itemized.
- **Automated Mass Reconciliation**: `printdb validate` computes `sum(printed_parts) + sum(bom) + misc_mass_g` and checks it against `dressed_mass_g`, warning if the discrepancy exceeds a configurable tolerance (default `±5%` or `±10 g`).

### 5.4 Materials (`data/materials/`)
- Filaments (as-printed and raw polymer properties): `density_g_per_cm3`, `tensile_modulus_mpa`, `flexural_modulus_mpa`, `hd_temp_c`, `glass_transition_c`, `print_temp_c`, `thermal_conductivity_w_per_mk`, `specific_heat_j_per_kgk`.
- Structural materials (aluminum extrusions, carbon fiber, steel): density, Young's modulus, yield strength, coefficient of thermal expansion (`cte_um_per_mk`), thermal conductivity.
- Strength and surface/physical extras (all optional): `tensile_strength_mpa`, `z_tensile_strength_mpa` (printed interlayer), `z_tensile_modulus_mpa` (printed interlayer, same specimen series as `tensile_modulus_mpa`), `z_modulus_ratio` (representative printed Z / X-Y modulus on a generic grade, with the datasheets it comes from in `sources`), `emissivity_ratio` (state the surface finish in `notes`), `latent_heat_j_per_kg`, `crystallinity_pct`, `water_absorption_pct` (state method and conditions), `electrical_resistivity_ohm_m`.
- Polymer-model coefficient blocks (optional nested maps, transcribed in the SI units of the published fit): `cross_wlf` (`n_ratio`, `tau_star_pa`, `d1_pa_s`, `d2_k`, `d3_k_per_pa`, `a1_ratio`, `a3_k`) for melt viscosity and `tait_pvt` (`b5_k`, `b6_k_per_pa`, melt and solid `b1`–`b4`, optional `b7`–`b9`) for specific volume. Attach a fit only to the grade it was measured on, or say in `notes` which grade it came from.

### 5.5 Physics & Math References (`data/references/`)
Stored as **Markdown files with strict YAML frontmatter**:
- Domains: `kinematics`, `dynamics`, `electromechanical`, `thermal`, `fluid_cooling`, `materials_mechanics`, `numerical_methods` (FEM, optimisation and solver mathematics) and `metrology` (machine accuracy, error budgets and measurement uncertainty).
- Frontmatter fields: `id`, `schema_version`, `record_type: reference`, `domain`, `title`, `summary`, `tags`, `verification`, `used_by` (e.g., `[printsim, kalico]`), `variables` (structured symbol/unit/description list), `constants` (optional exact numerical constants), `related_ids` (links to related components/references), `sources`, `updated`.
- Markdown body: Structured sections — **Overview**, **Governing Equations** (KaTeX), **Assumptions & Valid Domain**, **Simulation Notes (`printsim` / `kalico`)**, and **Worked Example**.
- Both frontmatter and body text are indexed into SQLite FTS5 so agents can search by concept, equation name, or variable.

### 5.6 Lightweight Knowledge Graph Relations (`edges`)
During `printdb build`, PrintDB automatically extracts typed directed edges into the SQLite `edges` table from both structured fields and explicit `relations`:

| Relation (`rel`) | Source → Target | Extracted From |
| :--- | :--- | :--- |
| `uses_component` | `assembly → component` (or `assembly → assembly`) | `bom[].component_id` (with `qty` in `meta_json`) |
| `made_of` | `assembly → material`, `profile/nozzle → material` | `printed_parts[].material_id`, `specs.default_material_id`, `specs.material_id` |
| `default_motor` | `extruder → motor` | `specs.default_motor_id` |
| `mounts_to` | `assembly/component → component/interface` | `relations` |
| `compatible_with` | `component ↔ component/assembly` | `relations` |
| `governed_by` | `component/assembly → reference` | `relations` (links hardware to physics/math docs) |
| `related_to` | `reference → any` | `related_ids` |
| `variant_of` / `supersedes` | `record → record` | `relations` |

This enables instant bidirectional and multi-hop queries (e.g., *"which toolheads use motor X?"*, *"which physics equations govern a CoreXY belt + NEMA17 assembly?"*) using pure SQLite recursive CTEs.

---

## 6. Provenance, Trust Tiers & Datasheet Policy

### Verification Tiers (Ordered Highest → Lowest)
1. `measured` — Physically measured with documented instrument & procedure (e.g., calibrated 0.1 g scale, LCR meter at 1 kHz, accelerometer resonance sweep).
2. `datasheet` — Extracted directly from an official manufacturer datasheet or technical drawing.
3. `cad_estimate` — Derived from official STEP/CAD assembly geometry and material densities.
4. `calculated` — Analytically derived from other verified records (e.g., BOM sum of `datasheet`/`measured` parts).
5. `community_reported` — Sourced from vendor store pages, Discord/forum build logs, or community spreadsheets without official datasheet or measurement protocol.
6. `unverified` — Initial draft/estimate awaiting confirmation.

### Vendor Datasheet & Binary Policy
- **Do not commit copyrighted vendor PDFs into Git.**
- Drop downloaded vendor PDFs, bench measurement logs, or notes into **`local/inbox/`** (gitignored) when ingesting with an agent.
- Extract all relevant numerical specs into YAML and curves into CSV, and record the datasheet reference in `sources`:
  - `url`: Direct official vendor/manufacturer URL
  - `archive_url`: Wayback Machine (`web.archive.org`) or permalink mirror when available
  - `sha256`: SHA-256 digest of the downloaded PDF/file used during extraction (proves exact revision even if the vendor silently replaces the PDF later)
  - `accessed`: ISO-8601 date (`YYYY-MM-DD`)

---

## 7. Local Speed, Agent Ergonomics & Cross-Repo Integration

### 7.1 Local SQLite + FTS5 + Graph Cache (`build/`)
`printdb build` compiles all records from `data/` (and optionally `local/`) into three gitignored local artifacts:
1. **`build/printdb.sqlite`**:
   - `records(id PRIMARY KEY, record_type, category, name, manufacturer, model, verification, origin, path, updated, summary, data_json)`
   - `record_tags(record_id, tag)`
   - `edges(src_id, rel, dst_id, meta_json)` — indexed on `(src_id, rel)` and `(dst_id, rel)` for instant forward/reverse traversal
   - `curves(record_id, curve_name, path, description)`
   - `sources(record_id, type, title, url, archive_url, sha256)`
   - `records_fts` — SQLite FTS5 virtual table indexing `id`, `name`, `manufacturer`, `model`, `aliases`, `tags`, `summary`, and reference Markdown body.
2. **`build/catalog.json`**: Compact machine-readable summary list for scripts and static web UIs.
3. **`build/index.md`**: Auto-generated, LLM-wiki-style 1-file Markdown map grouping every record by category/domain with 1-line summary, key headline spec (e.g., `360 g, 0.55 N·m`), and verification tier.
4. **`build/manifest.json`**: File `(mtime_ns, size)` fingerprints enabling automatic staleness detection and transparent rebuilds when `printdb` opens the DB.

### 7.2 Local Overlay & Raw Staging (`local/`)
- `local/` is gitignored and mirrors `data/` (`local/components/...`, `local/assemblies/...`, `local/curves/...`, `local/references/...`), plus `local/inbox/` for temporary raw vendor PDFs and messy notes awaiting extraction.
- Local queries merge `data/` + `local/` by default (`origin = "local"` overrides `origin = "community"` if IDs collide).
- Pass `--community-only` (or `include_local=False` in Python) to inspect only Git-tracked records (used by CI and release builds).
- `printdb promote <id>` validates a `local/` record and its curves, moves them cleanly into `data/`, and updates curve paths ready for a GitHub PR.

### 7.3 Consuming PrintDB from `printsim`, `kalico`, and AI Agents
1. **Optional Local MCP Server (`printdb mcp` — Best for Cross-Repo AI Agents):**
   - Installed via `uv pip install -e "/path/to/PrintDB[mcp]"` (thin `FastMCP` server over `stdio`).
   - Exposes native tools: `printdb_search`, `printdb_get`, `printdb_resolve_bom`, `printdb_graph_neighbors`, `printdb_get_curve`, `printdb_add_local`, and `printdb_validate`.
   - Any MCP-capable agent working inside `printsim`, `kalico`, or another workspace can query PrintDB cleanly without filesystem path hacks or shell escaping.
2. **Editable Python Package (Best for `printsim` Code & Scripts):**
   - `uv pip install -e /path/to/PrintDB` (or pinned Git dependency) provides `import printdb` with zero-network SQLite reads and `.to_si()` physics conversion.
   - `PRINTDB_ROOT` overrides repo discovery when needed.
3. **CLI (`printdb ... --json`) & 1-File Map (`build/index.md`):**
   - Fast shell access for agents without MCP configured, plus `build/index.md` for zero-tool quick orientation.
4. **Health & Drift Linting (`printdb lint`):**
   - Distinct from strict schema validation (`printdb validate`): checks for BOM mass discrepancies, orphan references/components, missing `governed_by` / backlinks, `unverified` records, missing SHA-256 hashes on datasheet sources, unquoted YAML values containing ` #` (which YAML silently truncates as a comment), and (optionally with `--check-urls`) dead vendor URLs.

---

## 8. Implementation Roadmap

### Phase 0 — Plan, Architecture Review & Agent Documentation *(Complete)*
- [x] Finalize hybrid storage format, Pydantic v2 schema strategy, lightweight SQLite graph, LLM-Wiki ergonomics, and optional FastMCP server design.
- [x] Author `README.md`, `ARCHITECTURE.md`, `AGENTS.md`, and operational agent playbooks (`docs/agent/CREATING.md`, `ADDING.md`, `SEARCHING.md`).
- [x] Add `.gitignore` isolating `build/` and `local/`.

### Phase 1 — Pydantic v2 Models, Auto-Exported Schemas & Seed Dataset *(Complete)*
- [x] Scaffold `pyproject.toml` (PEP 621 / `uv`-ready, Python 3.11+, minimal core deps: `pydantic>=2`, `PyYAML`).
- [x] Implement `src/printdb/units.py` (canonical unit suffix registry + `.to_si()` converters) and `src/printdb/models/` (Pydantic v2 models for all component categories, materials, composable assemblies, references, curves, and graph relations).
- [x] Implement `printdb export-schemas` to generate 14 Draft 2020-12 JSON Schemas into `schemas/`.
- [x] Seed initial verified entries used by `printsim` & `kalico`:
  - Motors (`LDO 42STH48-2504AC`, `LDO 36STH20-1004AHG`), 5015 blower fan (`GDSTIME GDB5015 24V`), linear rail (`HIWIN MGN12H`), belt (`Gates 2GT 6mm`), hotend (`E3D Revo Voron`), thermistor (`ATC Semitec 104NT-4` + R–T CSV curve).
  - Materials (`Generic ABS`, `Aluminum 6061-T6`).
  - Composable baseline toolhead assembly (`Voron StealthBurner CW2 + Revo`).
  - 6 physics/math references (CoreXY kinematics, stepper torque/BEMF dynamics, belt stiffness & resonance, input shaping ZV/ZVD/MZV/EI, fan P–Q operating point & affinity laws, hotend lumped thermal model & thermistor equations) linked via `governed_by` / `related_ids`.

### Phase 2 — Local SQLite + FTS5 + Graph Engine, CLI, Linter & MCP Server *(Complete)*
- [x] Implement `printdb validate` (Pydantic validation, ID-to-path check, curve CSV header check, broken edge/cross-ref detection, BOM mass reconciliation).
- [x] Implement `printdb build` (atomic SQLite + FTS5 + `edges` graph + `build/catalog.json` + `build/index.md` + `build/manifest.json` with `local/` overlay merging and auto-staleness detection).
- [x] Implement `printdb search`, `printdb get`, `printdb graph`, `printdb curve`, `printdb lint`, `printdb promote`, and `printdb init-local`.
- [x] Implement `printdb` Python API (`open()`, `search()`, `get()`, `neighbors()`, `resolve_bom()`, `.to_si()`, `load_curve()`).
- [x] Implement optional local MCP server (`src/printdb/mcp_server.py`, `printdb mcp`, `[mcp]` extra; supports both `mcp` 2.x `MCPServer` and 1.x `FastMCP`).
- [x] Write `pytest` suite covering models, schema export sync, unit conversions, overlay merging, FTS5 search, recursive graph traversal, BOM resolution, and MCP server instantiation.

### Phase 3 — `printsim` & Kalico Integration + Community Readiness *(Complete)*
- [x] Add GitHub Actions CI (`printdb validate --community-only`, `printdb lint --community-only`, schema-export drift check, `pytest`), PR/issue templates, `CONTRIBUTING.md`, and open dual license (`MIT` for code + `CC0-1.0` Public Domain for data/references).
- [x] Add `printdb export kalico` helpers for stepper/TMC, thermistor, and Kalico MPC filament configs (CLI + MCP tool `printdb_export_kalico`).
- [x] Add automated GitHub Release bundle workflow (`.github/workflows/release.yml` publishing `printdb.sqlite`, `catalog.json`, and `index.md` on `v*` tags).
- [x] Integrate `printdb` into `printsim` as editable/pinned dependency + configure local `printdb mcp` + populate full `printsim` hardware, material, structural profile, Z-drive, bed-mount, assembly, and physics/benchmark catalogs (**184 records**).

### Phase 4 — Coverage Expansion *(Complete)*
- [x] Add component categories `drivers`, `bearings`, `nozzles`, `heaters` and `power_supplies`, the `beds` assembly category, and printer/bed fields on assemblies (`kinematics`, `build_volume_mm`, `plate_dimensions_mm`, bed heater rating); populate the previously empty `fasteners` category.
- [x] Add reference domains `numerical_methods` and `metrology` and 25 references (closed-loop FOC, PSU sizing, regeneration, CAN timing, thermal runaway, VFA ripple, friction, tuned mass dampers, nonlinear pressure advance, system identification, receptance coupling, ballbar, error budgets, kinematic couplings, measurement uncertainty, topology optimisation, sensitivities, eigensolvers, multi-objective optimisation, radiation view factors, moisture, warping, short-fibre composites, wear, fatigue).
- [x] Extend materials with strength, emissivity, latent heat, crystallinity, water absorption and resistivity fields plus nested `cross_wlf` and `tait_pvt` coefficient blocks; register the matching unit suffixes.
- [x] Add curve standards `modulus_temp`, `viscosity_shear`, `flow_temp`, `rpm_pwm` and `resonance_psd`, and allow several condition groups (e.g. 24 V and 48 V) in one curve file.
- [x] Digitize 12 fan P–Q, 8 motor torque–speed and 4 thermistor R–T curves from manufacturer documents (**570 community records, 33 curves, 22 JSON Schemas, 1614 graph edges**).
