# Agent Playbook: Creating & Extending PrintDB

Use this guide when bootstrapping a workspace, adding a category or reference domain, updating Pydantic v2 models & schemas, defining curve CSVs, or managing `local/` and `build/`. For adding records to existing categories, see [ADDING.md](ADDING.md).

## 1. Workspace Bootstrap & Env Vars
```bash
uv pip install -e "/path/to/PrintDB[mcp]"
printdb init-local        # optional: local/ overlay + local/inbox/
printdb validate && printdb build
```
- `PRINTDB_ROOT`: PrintDB repo root (default: editable package root or CWD).
- `PRINTDB_LOCAL_DIR`: private overlay override (default: `<PRINTDB_ROOT>/local`).
- `PRINTDB_BUILD_DIR`: generated SQLite/JSON/index.md cache (default: `<PRINTDB_ROOT>/build`).

## 2. Adding a New Category or Reference Domain
1. **Prefer existing categories** differentiated by a `type` field over single-part folders.
2. **Naming:** Plural lowercase `snake_case` under `data/components/<cat>/` or `data/assemblies/<cat>/`; reference domains live in `ReferenceDomain` (`src/printdb/models/references.py`).
3. **Define Pydantic v2 model (`src/printdb/models/`):** Inherit from `BaseRecord` / `ComponentRecord`, set `model_config = ConfigDict(extra="forbid")` on `specs`, give every numeric field a canonical unit suffix + `Field(gt=0)`/`ge=0`, and register any new unit suffix in `src/printdb/units.py`.
   - Shared `BaseRecord` fields: `id` (`^(components|materials|assemblies|references)/[a-z0-9_/-]+$`, matches path), `schema_version >= 1`, `verification`, `tags` (`^[a-z0-9-]+$`), `relations`, non-empty `sources`.
4. **Export schemas:** Run `printdb export-schemas` (CI verifies `schemas/*.json` match models — never hand-edit `schemas/`).
5. **Graph edges:** If the model adds ID foreign keys, wire edge extraction in `src/printdb/db.py`.
6. **Seed record, tests & docs:** Add ≥1 sourced record in `data/`, tests in `tests/`, and update `ARCHITECTURE.md`, `AGENTS.md`, and [ADDING.md](ADDING.md) in the same task.

## 3. Curve CSV Standards (`data/curves/`)

| Curve Key | Filename Suffix | Required Columns | Optional Conditions |
| :--- | :--- | :--- | :--- |
| `torque_speed` | `__torque_speed.csv` | `rpm,torque_nm` | `voltage_v,current_a,driver,microsteps` |
| `pq` | `__pq.csv` | `airflow_cfm,static_pressure_pa` | `voltage_v,pwm_pct,rpm` |
| `rt` | `__rt.csv` | `temp_c,resistance_ohm` | — |
| `stress_strain` | `__stress_strain.csv` | `strain_pct,tension_n` | `temp_c` |
| `modulus_temp` | `__modulus_temp.csv` | `temp_c,storage_modulus_mpa` | `freq_hz,loss_modulus_mpa` |
| `viscosity_shear` | `__viscosity_shear.csv` | `shear_rate_per_s,viscosity_pa_s` | `temp_c` |
| `flow_temp` | `__flow_temp.csv` | `temp_c,max_flow_mm3_per_s` | `nozzle_diameter_mm` |
| `rpm_pwm` | `__rpm_pwm.csv` | `pwm_pct,rpm` | `voltage_v` |
| `resonance_psd` | `__resonance_psd.csv` | `freq_hz,psd_mm2_per_s3` | `axis` |

- Curve keys map to `CURVE_REQUIRED_COLUMNS` (`src/printdb/validator.py`). Material curves live in `data/curves/materials/`; assembly curves in `data/curves/<assembly-category>/`.
- Transcribe only points printed in the source (never formula-generated points). UTF-8, LF, pure numeric cells, sorted ascending by the first required column.
- Multi-condition files (e.g., 24 V + 48 V) keep each condition's rows grouped and sorted ascending with condition columns populated; the record's `conditions` map stores only shared conditions.

## 4. Local Overlay (`local/`) & Index (`build/`)
- `local/` mirrors `data/` using identical IDs/schemas (`origin: "local"`), plus `local/inbox/` for raw staging. Promote vetted entries via `printdb promote <id>` then `printdb validate --community-only && printdb lint --community-only`.
- `printdb build` atomically writes `build/printdb.sqlite` (tables, `edges`, `records_fts`), `build/catalog.json`, `build/index.md`, and `build/manifest.json`. Never hand-edit `build/` or `schemas/`.
