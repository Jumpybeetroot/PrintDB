# Contributing to PrintDB

Thank you for helping build an open, verifiable 3D printing engineering database for **PrintSim**, **Kalico / Klipper**, AI agents, and the wider community!

---

## No-Code Community Submissions (GitHub Forms)

Don't want to edit YAML or open a pull request? Drop your measurements, datasheets, or Klipper logs directly using our structured issue forms:

- **[Hardware, Toolhead & Data Submission](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=hardware_request.yml)** — Scale-weighed toolheads, motor/fan/belt/rail datasheets, materials, or performance curves.
- **[ADXL Calibration Data](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=adxl_calibration.yml)** — Drag-and-drop Klipper `resonances_x.csv` / `resonances_y.csv` logs + build specs for PrintDB & PrintSim calibration.
- **[Physics / Math Reference Request](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=reference_request.yml)** — Propose or update a simulation physics, metrology, or numerical-methods reference.
- **[Bug Report / Data Correction](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=bug_report.yml)** — Report an incorrect spec, unit error, or CLI/MCP bug.

---

## Quick Setup (Pull Requests)

```bash
uv venv --python 3.11
uv pip install --python .venv/bin/python -e ".[dev,mcp]"

# Validate, lint, build local index, and run tests
.venv/bin/printdb validate --community-only
.venv/bin/printdb lint --community-only
.venv/bin/printdb build
.venv/bin/pytest -v
```

---

## Contribution Rules

1. **No guessed or fabricated numbers.** Omit unknown optional fields or explicitly document the provenance tier (`measured`, `datasheet`, `cad_estimate`, `calculated`, `community_reported`).
2. **Use canonical unit suffixes** on all numeric fields (`_g`, `_mm`, `_nm`, `_mh`, `_g_cm2`, `_pa`, `_cfm`, `_c`, etc.). See the conversion table in [ARCHITECTURE.md](ARCHITECTURE.md#4-canonical-units--si-conversion).
3. **Never commit copyrighted vendor PDFs.** Extract specs into YAML and curves into CSV (`data/curves/`), and cite the official `url`, optional Wayback `archive_url`, and file `sha256` in `sources`.
4. **Keep schemas and docs in sync.** Pydantic v2 models in `src/printdb/models/` are the schema source of truth — never hand-edit files in `schemas/`. Run `.venv/bin/printdb export-schemas` after model changes.
5. **Use `local/` for personal or WIP measurements.** When a local entry is ready to share, run `.venv/bin/printdb promote <id>` to move and validate it cleanly into `data/`.

---

## Detailed Guides

- **Architecture & Unit Table:** [ARCHITECTURE.md](ARCHITECTURE.md)
- **Adding Components, Toolheads, Curves & References:** [docs/agent/ADDING.md](docs/agent/ADDING.md)
- **Adding New Categories & Models:** [docs/agent/CREATING.md](docs/agent/CREATING.md)
- **Searching & Querying Locally:** [docs/agent/SEARCHING.md](docs/agent/SEARCHING.md)
