# PrintDB — AI Agent Guide

Welcome to **PrintDB**, an engineering database of 3D printer hardware, dressed assemblies, materials, performance curves, and simulation physics/math references built for `printsim`, `kalico`, and the 3D printing community.

Read this file first before modifying or querying PrintDB.

---

## Quick Router (Pick Your Task)

| What you need to do | Read this playbook |
| :--- | :--- |
| **Search or consume** specs, toolhead weights, curves, graph links, or physics refs (via MCP, CLI, SQLite, or Python) | [docs/agent/SEARCHING.md](docs/agent/SEARCHING.md) |
| **Add, ingest (`local/inbox/`), update, or lint** a component, dressed toolhead, material, curve CSV, or physics reference | [docs/agent/ADDING.md](docs/agent/ADDING.md) |
| **Create** new categories, Pydantic v2 models + exported JSON schemas, curve standards, local overlays, or rebuild the index | [docs/agent/CREATING.md](docs/agent/CREATING.md) |
| **Understand** the overall architecture, ADR, unit table, graph relations, and roadmap | [ARCHITECTURE.md](ARCHITECTURE.md) |

---

## Non-Negotiable Rules

1. **Never fabricate or guess physical measurements.**
   - If a value is unknown, omit the optional field or explicitly mark `verification: unverified` and explain in `notes`.
   - Always distinguish scale-measured (`measured`), manufacturer datasheet (`datasheet`), CAD (`cad_estimate`), BOM-summed (`calculated`), and forum/store (`community_reported`) values.
2. **Always use canonical unit suffixes on every numeric field.**
   - Examples: `mass_g`, `holding_torque_nm`, `phase_inductance_mh`, `rotor_inertia_g_cm2`, `static_pressure_pa`, `airflow_cfm`, `length_mm`.
   - Convert non-canonical datasheet units (e.g., `mmH2O → _pa`, `oz·in → _nm`) on ingest and note the raw value in `notes`. See the full unit table in [ARCHITECTURE.md](ARCHITECTURE.md#4-canonical-units--si-conversion).
3. **Never commit vendor PDFs or copyrighted binaries into Git.**
   - Use `local/inbox/` (gitignored) as temporary staging when extracting datasheets or bench notes.
   - Extract structured specs into YAML and curve data into CSV (`data/curves/`), and record the datasheet `url`, optional `archive_url`, `sha256` hash, and `accessed` date in `sources`.
4. **Search before adding to prevent duplicates.**
   - Check aliases, alternate part numbers, and both `data/` and `local/` before creating a new file.
5. **Respect `data/` vs. `local/` separation (Default to `data/` for verified findings).**
   - `data/` is Git-tracked community truth — every file must pass `printdb validate --community-only`, pass `printdb lint` (including `related_ids` on references), and cite sources. Use `printdb_add_record(..., target="data")` by default for all verified datasheets, weigh-ins, curves, materials, and physics references (or promote with `printdb_promote(all_local=True)` before finishing).
   - `local/` is gitignored strictly for private/unreleased prototypes and `local/inbox/` raw files. Never commit `local/` or `build/`.
6. **Keep Pydantic models, exported schemas, index, and docs synchronized.**
   - **Pydantic v2 models (`src/printdb/models/`) are the schema source of truth.** Never hand-edit generated files in `schemas/` — edit the Python models and run `printdb export-schemas`.
   - Whenever you add a category, relation type, field convention, or CLI/MCP tool, update `ARCHITECTURE.md` and the relevant `docs/agent/*.md` playbook in the same task.
   - After modifying files in `data/` or `local/`, run `printdb validate` and `printdb build` (once the CLI is installed) so `build/printdb.sqlite`, `build/catalog.json`, and `build/index.md` stay fresh.

---

## Repository Map (Fast Orientation)

```text
data/
├── components/<category>/<slug>.yaml    # Motors, fans, rails, belts, pulleys, bearings, hotends, nozzles, heaters, extruders, sensors, boards, drivers, power supplies, fasteners
├── materials/<slug>.yaml                # Filaments & structural metals/composites
├── assemblies/<category>/<slug>.yaml    # Dressed toolheads, gantries, printers, beds (composable BOMs)
├── curves/<category>/<slug>__<type>.csv # Torque-speed, fan P-Q, thermistor R-T, modulus-temperature, viscosity tables
└── references/<domain>/<slug>.md        # Physics & math docs (Markdown + YAML frontmatter)

local/                                   # Gitignored personal/WIP overlay (mirrors data/) + local/inbox/ raw staging
build/                                   # Gitignored local SQLite+FTS5+graph DB, catalog.json & index.md
schemas/                                 # Auto-exported JSON Schema (Draft 2020-12) from src/printdb/models/
src/printdb/                             # Python library, Pydantic v2 models, CLI & optional FastMCP server
```

---

## Minimum Verification Before Finishing Any Edit

1. **ID matches path:** `id` equals the relative path under `data/` (or `local/`) without extension.
2. **Slug is valid:** lowercase `[a-z0-9-]`, hyphen-separated, manufacturer-prefixed for branded parts.
3. **Units are canonical:** every numeric key ends with an approved unit suffix.
4. **Sources are present:** non-empty `sources` list with valid `type`, `title`, and URL or measurement protocol.
5. **BOM & graph links resolve:** referenced `component_id`, `material_id`, `target_id`, and `related_ids` exist; assembly `dressed_mass_g` reconciles against printed parts + BOM + `misc_mass_g`.
6. **Validation, schema sync & index pass:** run `printdb validate`, `printdb lint`, and `printdb build` (plus `printdb export-schemas` if models changed). Before Phase 1–2 CLI exists, verify against conventions manually.
