# PrintDB — AI Agent Guide

Single source of truth for 3D printer hardware, dressed assemblies, materials, performance curves, and simulation physics/math references (`printsim`, `kalico`, community).

## Quick Router

| Task | Playbook |
| :--- | :--- |
| **Search / consume** specs, curves, BOMs, graph links (MCP, CLI, Python) | [docs/agent/SEARCHING.md](docs/agent/SEARCHING.md) |
| **Add / ingest (`local/inbox/`) / update / lint** records | [docs/agent/ADDING.md](docs/agent/ADDING.md) |
| **Extend** categories, Pydantic v2 models, schemas, curves, or index | [docs/agent/CREATING.md](docs/agent/CREATING.md) |
| **Architecture, canonical units & graph relations** | [ARCHITECTURE.md](ARCHITECTURE.md) |

## Repository Layout
- `data/components/<category>/<slug>.yaml` — hardware components
- `data/materials/<slug>.yaml` — filaments, metals, composites, elastomers
- `data/assemblies/<category>/<slug>.yaml` — dressed toolheads, gantries, printers, beds
- `data/curves/<category>/<slug>__<type>.csv` — torque-speed, P–Q, R–T, DMA, viscosity, flow, PSD tables
- `data/references/<domain>/<slug>.md` — physics/math docs (YAML frontmatter + Markdown)
- `local/` (gitignored private/WIP overlay + `local/inbox/` raw staging), `build/` (gitignored SQLite/JSON/index.md), `schemas/` (auto-exported Draft 2020-12 JSON Schema), `src/printdb/` (Pydantic v2 models, CLI, FastMCP server).

## Rules & Pre-Finish Checklist
1. **Never fabricate measurements:** Omit unknown optional fields or mark `verification: unverified` and explain in `notes`. Distinguish `measured`, `datasheet`, `cad_estimate`, `calculated`, and `community_reported`.
2. **Canonical unit suffixes:** Every numeric field ends with an approved unit suffix (`_g`, `_mm`, `_nm`, `_mh`, `_g_cm2`, `_pa`, `_cfm`, etc.; see [ARCHITECTURE.md](ARCHITECTURE.md#4-canonical-units--si-conversion)). Convert non-canonical datasheet units on ingest and note raw values in `notes`.
3. **No committed PDFs/binaries:** Stage raw vendor files in `local/inbox/` (gitignored), extract structured YAML/CSV, and record `url`, optional `archive_url`, `sha256`, and `accessed` in `sources` (every record needs non-empty `sources`).
4. **Search first & match ID/path:** Check aliases and `data/` + `local/` to avoid duplicates. `id` must equal relative path without extension; slugs are lowercase `[a-z0-9-]`, manufacturer-prefixed for branded parts (or `generic-`).
5. **Default verified records to `data/`:** Write verified data directly to tracked `data/` (`printdb_add_record(..., target="data")`, or `printdb_promote(all_local=True)` before finishing). Reserve `local/` strictly for private/WIP prototypes and `local/inbox/`. Never commit `local/` or `build/`.
6. **Keep models, schemas, links & index in sync:** Pydantic v2 models (`src/printdb/models/`) are schema truth — never hand-edit `schemas/` (run `printdb export-schemas`). Ensure all `component_id`, `material_id`, `target_id`, and `related_ids` resolve and assembly `dressed_mass_g` reconciles. Update `ARCHITECTURE.md` and `docs/agent/*.md` when adding categories/conventions.
7. **Always verify:** Run `printdb validate`, `printdb lint`, and `printdb build` (plus `printdb validate --community-only` for `data/` edits, and `printdb export-schemas` if models changed).
