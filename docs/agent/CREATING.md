# Agent Playbook: Creating & Extending PrintDB

Use this guide when **bootstrapping a local PrintDB workspace**, **adding a new hardware category or reference domain**, **updating Pydantic v2 models & auto-exported JSON Schemas**, **defining curve/relation conventions**, **setting up `local/`**, or **building the local SQLite + FTS5 + graph index**.

If you only need to add or ingest a record in an existing category, use [ADDING.md](ADDING.md).

---

## 1. Bootstrapping a Local PrintDB Workspace

To make PrintDB fast and accessible from `printsim`, `kalico`, and AI agent sessions (including MCP):

```bash
# 1. Editable install (Phase 1+ pyproject.toml) — include [mcp] for local FastMCP server
uv pip install -e "/path/to/PrintDB[mcp]"
# (or: pip install -e "/path/to/PrintDB[mcp]")

# 2. Optional: initialize gitignored local/ overlay & local/inbox/ raw staging folder
printdb init-local

# 3. Validate canonical data and build local SQLite + FTS5 + graph index + index.md
printdb validate
printdb build
```

### Environment Variables
| Variable | Purpose | Default |
| :--- | :--- | :--- |
| `PRINTDB_ROOT` | Path to the PrintDB repository root (useful when invoking from `printsim`, `kalico`, or MCP) | Editable package root or current directory |
| `PRINTDB_LOCAL_DIR` | Override path for the private local overlay | `<PRINTDB_ROOT>/local` |
| `PRINTDB_BUILD_DIR` | Override path for generated SQLite/JSON/index.md cache | `<PRINTDB_ROOT>/build` |

---

## 2. Creating a New Category (e.g., `components/heaters` or `assemblies/beds`)

Follow this checklist whenever introducing a new category so Pydantic models, auto-exported JSON Schemas, SQLite indexers, and agent docs stay 100% synchronized:

1. **Check existing categories first.**
   - Can the part live cleanly in an existing category using a `type` field (e.g., `sensors` covers probes, thermistors, accelerometers, and endstops)? Prefer fewer, well-typed categories over fragmented single-part folders.
2. **Choose a plural lowercase snake_case category name.**
   - Component folders: `data/components/<category>/` (e.g., `linear_rails`, `motors`, `fans`).
   - Assembly folders: `data/assemblies/<category>/` (e.g., `toolheads`, `gantries`, `printers`).
   - Reference domains: `data/references/<domain>/` (`kinematics`, `dynamics`, `electromechanical`, `thermal`, `fluid_cooling`, `materials_mechanics`, `numerical_methods`, `metrology`). A new domain is one more entry in `ReferenceDomain` in `src/printdb/models/references.py`.
3. **Define the Pydantic v2 Model (`src/printdb/models/`).**
   - Pydantic v2 models are the **single schema source of truth** (powered by Rust `pydantic-core`).
   - Inherit from the shared base (`BaseRecord` / `ComponentRecord`) and set `model_config = ConfigDict(extra="forbid")` on `specs` so field typos fail immediately.
   - Every numeric field must:
     - End with a canonical unit suffix from [ARCHITECTURE.md](../../ARCHITECTURE.md#4-canonical-units--si-conversion).
     - Declare physical bounds via `Field(gt=0, description="...")` (or `ge=0`).
   - Register any brand-new unit suffixes in `src/printdb/units.py` with exact SI conversion factors.
4. **Auto-export JSON Schemas (`schemas/`).**
   - Run `printdb export-schemas` to regenerate Draft 2020-12 JSON Schemas in `schemas/` (`schemas/components/<singular>.schema.json`, etc.).
   - **Never hand-edit generated files in `schemas/`** — CI verifies that committed `schemas/*.json` match `printdb export-schemas`.
5. **Wire graph edge extraction (if the category references other IDs).**
   - If the new model includes ID references (e.g., `default_heater_id`, `compatible_hotends`), register edge extraction in `src/printdb/db.py` so `edges` in `build/printdb.sqlite` captures them automatically.
6. **Add a verified seed record & tests.**
   - Add at least one real, sourced record in `data/...` to exercise validation, `.to_si()`, and search/graph indexing.
   - Add unit tests in `tests/`.
7. **Update documentation in the same task.**
   - Update [ARCHITECTURE.md](../../ARCHITECTURE.md), [AGENTS.md](../../AGENTS.md), and the category field cheatsheet in [ADDING.md](ADDING.md).

---

## 3. Pydantic v2 Model Pattern (`src/printdb/models/`)

Define each category once in Python so validation, `.to_si()` physics conversion, IDE types, and exported JSON Schema never drift apart:

```python
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class MotorSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    frame_size: Literal["NEMA8", "NEMA11", "NEMA14", "NEMA17", "NEMA23", "other"]
    body_length_mm: float | None = Field(default=None, gt=0)
    step_angle_deg: Literal[0.9, 1.8, 7.5]
    holding_torque_nm: float | None = Field(default=None, gt=0)
    rated_current_a: float | None = Field(default=None, gt=0)
    phase_resistance_ohm: float | None = Field(default=None, gt=0)
    phase_inductance_mh: float | None = Field(default=None, gt=0)
    rotor_inertia_g_cm2: float | None = Field(default=None, gt=0)
    detent_torque_nm: float | None = Field(default=None, ge=0)
    max_temp_c: float | None = Field(default=None, ge=40)
    shaft_diameter_mm: float | None = Field(default=None, gt=0)
    shaft_length_mm: float | None = Field(default=None, gt=0)
    mass_g: float = Field(gt=0)
```

Shared fields on `BaseRecord`:
- `id` (validated against `^(components|materials|assemblies|references)/[a-z0-9_/-]+$` and verified to match file path)
- `schema_version` (`>= 1`)
- `verification` (`measured | datasheet | cad_estimate | calculated | community_reported | unverified`)
- `tags` (unique lowercase hyphenated strings `^[a-z0-9-]+$`)
- `relations` (optional list of `{ rel, target_id, notes }` using canonical edge types from [ARCHITECTURE.md](../../ARCHITECTURE.md#56-lightweight-knowledge-graph-relations-edges))
- `sources` (non-empty list requiring `type` and `title`, plus optional `url`, `archive_url`, `sha256`, `accessed`, `notes`)

---

## 4. Creating Curve CSV Standards (`data/curves/`)

When defining a new curve type, standardize CSV column names using canonical unit suffixes so `printsim` can parse every curve of that type with one loader:

| Curve Type | Filename Suffix | Required Columns | Optional Condition Columns |
| :--- | :--- | :--- | :--- |
| Motor torque-speed | `__torque_speed.csv` | `rpm,torque_nm` | `voltage_v,current_a,driver,microsteps` |
| Fan P–Q curve | `__pq.csv` | `airflow_cfm,static_pressure_pa` | `voltage_v,pwm_pct,rpm` |
| Thermistor R–T table | `__rt.csv` | `temp_c,resistance_ohm` | — |
| Belt tension-strain | `__stress_strain.csv` | `strain_pct,tension_n` | `temp_c` |
| Storage modulus vs. temperature (DMA) | `__modulus_temp.csv` | `temp_c,storage_modulus_mpa` | `freq_hz,loss_modulus_mpa` |
| Melt viscosity vs. shear rate | `__viscosity_shear.csv` | `shear_rate_per_s,viscosity_pa_s` | `temp_c` |
| Hotend max flow vs. temperature | `__flow_temp.csv` | `temp_c,max_flow_mm3_per_s` | `nozzle_diameter_mm` |
| Fan speed vs. PWM duty | `__rpm_pwm.csv` | `pwm_pct,rpm` | `voltage_v` |
| Accelerometer resonance PSD | `__resonance_psd.csv` | `freq_hz,psd_mm2_per_s3` | `axis` |

The key used in a record's `curves` map (`torque_speed`, `pq`, `rt`, `stress_strain`, `modulus_temp`, `viscosity_shear`, `flow_temp`, `rpm_pwm`, `resonance_psd`) selects the required columns in `CURVE_REQUIRED_COLUMNS` (`src/printdb/validator.py`). Material curves go under `data/curves/materials/`, assembly curves under `data/curves/<assembly-category>/`. Transcribe only points printed in the source; never generate points from a fitted formula.

Rules for all CSV files:
- UTF-8, LF line endings, comma-separated, header row on line 1, no blank trailing rows.
- Pure numeric cells (no unit strings inside cells — units live exclusively in column headers).
- Sorted ascending by the primary independent variable (the first required column, e.g. `rpm`, `airflow_cfm`, `temp_c`, `strain_pct`, `shear_rate_per_s`, `pwm_pct`, `freq_hz`).
- One file may hold several curves of the same type measured under different conditions (for example 24 V and 48 V torque-speed curves). Label each row with the condition columns (`voltage_v`, `current_a`, `pwm_pct`, …), keep each condition's rows together, and sort ascending by the primary variable within each group. Consumers must filter on the condition columns before interpolating; the record's `conditions` map then lists only what is common to all groups.

---

## 5. Creating & Managing the Local Overlay & Inbox (`local/`)

Use `local/` for fast local measurements, prototypes, and raw datasheet staging before upstreaming to GitHub:

1. Mirror the exact directory layout of `data/`, plus `local/inbox/`:
   - `local/inbox/` — Drop raw vendor PDFs, bench measurement photos/CSVs, or messy notes here for agent ingestion (never committed to Git).
   - `local/assemblies/toolheads/my-prototype-head.yaml`
   - `local/components/motors/bench-measured-motor.yaml`
   - `local/curves/fans/bench-fan__pq.csv`
2. Follow the **exact same schema and ID conventions** (`id: assemblies/toolheads/my-prototype-head`) so `printdb build` merges them cleanly (`origin: "local"`) and `printdb promote` works without rewriting fields.
3. Promote a vetted local entry to `data/` for a community PR:
   ```bash
   printdb promote assemblies/toolheads/my-prototype-head
   printdb validate --community-only
   printdb lint --community-only
   ```

---

## 6. Building the Local Index, Graph & Map (`build/`)

`printdb build` compiles everything atomically (writes to a temp file, then renames) in four steps:
1. Scans `data/` (and `local/` unless `--community-only`).
2. Parses YAML records, Markdown frontmatter + body, curve metadata, and all graph edges (`bom`, `printed_parts`, `default_motor_id`, `relations`, `related_ids`).
3. Writes **`build/printdb.sqlite`** with relational tables, `edges` graph indexes, and the `records_fts` FTS5 full-text index.
4. Writes **`build/catalog.json`** (compact JSON summary), **`build/index.md`** (1-file LLM-friendly Markdown map with headline specs & verification badges), and **`build/manifest.json`** (file mtime/size fingerprints for automatic staleness rebuilds).

> **Tip for agents:** Never hand-edit anything inside `build/` or `schemas/`. Edit `data/`/`local/` and run `printdb build`, or edit `src/printdb/models/` and run `printdb export-schemas`.
