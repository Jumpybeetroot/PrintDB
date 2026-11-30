# PrintDB — Open 3D Printer Engineering Database

[![Launch PrintSim 3D Studio](https://img.shields.io/badge/Launch%20PrintSim%203D%20Studio-0a78bd?style=for-the-badge&logo=githubpages&logoColor=white)](https://jumpybeetroot.github.io/PrintSim/)
[![Support on Ko-fi](https://img.shields.io/badge/Support%20on%20Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/jumpybeetroot)
[![Data License: CC0 1.0](https://img.shields.io/badge/Data-CC0%201.0%20Public%20Domain-1e7e34?style=for-the-badge)](DATA_LICENSE)
[![Code License: MIT](https://img.shields.io/badge/Code-MIT-374151?style=for-the-badge)](LICENSE)

**PrintDB** is an open, version-controlled, machine- and agent-friendly engineering database for 3D printing hardware, dressed assemblies, materials, performance curves, and simulation physics/math references. It serves as the shared source of truth powering **[PrintSim](https://github.com/Jumpybeetroot/PrintSim)** ([live 3D Web Studio](https://jumpybeetroot.github.io/PrintSim/)), **Kalico / Klipper**, AI engineering agents, and the broader 3D printing community — with **600+ verified records**, **22 exported JSON Schemas**, **33 digitized performance curves**, and **1,600+ knowledge-graph links**.

### How You Can Use & Contribute Right Now

- **Submit Real Hardware, Scale Weights & Datasheets**: Have a weighed toolhead, motor datasheet, fan P–Q curve, or belt spec? Drop it in 30 seconds via our **[Hardware & Data Submission Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=hardware_request.yml)** (no Git or YAML required).
- **Share Real Klipper ADXL345 Resonance Logs**: Contribute real `resonances_x.csv` / `resonances_y.csv` logs and build specs via our **[ADXL Calibration Issue Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=adxl_calibration.yml)** to expand community benchmarks and tighten **PrintSim** calibration.
- **For Discord Server Admins (Opt-In `/log-result` Bot)**: Want to organize build-log / ADXL shaper feedback in your server while letting members opt in to sharing anonymized measurements with PrintDB? Try the **[Interactive Bot Preview](https://jumpybeetroot.github.io/PrintDB/)** or review our ToS-compliant **[Design & Privacy Policy](docs/COMMUNITY_BOT.md)** (zero passive reading, no `Message Content Intent`, `applications.commands` only).
- **Export Ready-to-Paste Kalico / Klipper Configs**: Generate verified stepper, thermistor, and MPC filament config snippets directly from datasheet records with `printdb export kalico`.
- **Query Offline via CLI, Python `.to_si()`, or Local MCP**: Sub-millisecond SQLite + FTS5 full-text search, numeric filtering, BOM mass reconciliation, and graph traversal — plus a zero-setup local stdio **MCP server** (`printdb mcp`) for Claude Desktop, Cursor, Antigravity, and Gemini CLI.
- **Dual-Licensed Open Data (`CC0 1.0` + `MIT`)**: Every record under `data/` is **CC0 1.0 Public Domain** so simulators, slicers, firmware projects, and CAD tools can ingest it freely with zero licensing friction.

> [!NOTE]
> **Work in Progress & Strict Data Provenance** — Every numeric field in PrintDB carries an explicit canonical unit suffix (`_g`, `_mm`, `_nm`, `_mh`, `_pa`, `_cfm`, `_c`), a verification tier (`measured`, `datasheet`, `cad_estimate`, `calculated`, `community_reported`, or `unverified`), and cited sources — we never fabricate or guess missing measurements. Spot a wrong spec, unit typo, or missing part? Report it with our **[Bug / Data Correction Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=bug_report.yml)**, propose a physics model via the **[Physics / Math Reference Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=reference_request.yml)**, or drop your real Klipper ADXL CSVs via the **[ADXL Calibration Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=adxl_calibration.yml)**!

## Project Status & Milestones

<details>
<summary><strong>Expand full milestone history (Phases 0–4: 600+ records, 22 JSON Schemas, 33 curves, 1,600+ graph edges…)</strong></summary>

- **Phase 0 (Complete):** Architecture review, format & backend decision record, and AI agent documentation (`ARCHITECTURE.md`, `AGENTS.md`, `docs/agent/*`).
- **Phase 1 (Complete):** Pydantic v2 models (`src/printdb/models/`), 14 auto-exported Draft 2020-12 JSON Schemas (`schemas/`), canonical unit conversion registry (`src/printdb/units.py`), and verified seed dataset (`data/` — 14 hardware components, 6 materials, 1 composable toolhead assembly, 1 thermistor R–T curve CSV, and 9 physics/math references).
- **Phase 2 (Complete):** Python `printdb` CLI, validator, linter (`printdb lint`), local SQLite + FTS5 + graph indexer (`build/printdb.sqlite`, `build/catalog.json`, `build/index.md`), `local/` overlay & `promote`, Python `.to_si()` API, optional local MCP server (`printdb mcp`), and `pytest` suite.
- **Phase 3 (Complete):** GitHub CI, automated release bundle workflow (`release.yml`), PR/issue templates, `CONTRIBUTING.md`, dual open licensing (`MIT` + `CC0-1.0`), `printdb export kalico` (steppers, thermistors, MPC filaments), and expanded `printsim` + community hardware/material/profile/assembly/physics catalog integration (**354 verified records**, 17 exported JSON Schemas, 9 digitized performance curves, 941 graph edges).
- **Phase 4 (Complete):** Coverage expansion to **570+ community records** (now **580+** and growing), 22 exported JSON Schemas, 33 curves, and 1,614+ graph edges: new component categories (`drivers`, `bearings`, `nozzles`, `heaters`, `power_supplies`), the `beds` assembly category, `numerical_methods` and `metrology` reference domains with 25 new references, new material fields (strength, emissivity, water absorption, resistivity, `cross_wlf` and `tait_pvt` coefficient blocks), five new curve types, and 24 curves digitized from manufacturer datasheets.

</details>

---

## What Lives in PrintDB

- **Hardware Components (`data/components/`)** — Stepper motors, TMC drivers, fans & CPAP blowers, linear rails & carriages, bearings, belts, pulleys/idlers, hotends, nozzles, heaters, extruders, probes/sensors, toolhead/MCU boards, power supplies, structural profiles (extrusions/CF tubes), Z-drives, bed mounts, and fasteners.
- **Dressed & Printed Assemblies (`data/assemblies/`)** — Complete printed + dressed toolheads, gantries, beds, and full printer builds with composable BOM references, printed-part mass breakdowns, center-of-gravity estimates, and scale-measured vs. BOM-summed mass checks.
- **Materials (`data/materials/`)** — Filaments (ABS, ASA, PETG, PLA, CF-PA, PC, PC-PBT-GF, TPU, etc.) and structural metals/composites (6061-T6 aluminum, carbon fiber tube, stainless steel, SLM/LPBF alloys) with density, stiffness, rheology (`cross_wlf`, `tait_pvt`), and thermal properties.
- **Performance Curves (`data/curves/`)** — Tidy CSV sidecars for motor torque-speed curves, fan P–Q (airflow vs. static pressure) curves, thermistor R–T tables, modulus-temperature, and viscosity curves ready for direct interpolation in `printsim`.
- **Physics & Math References (`data/references/`)** — Curated Markdown references with structured YAML frontmatter covering kinematics (CoreXY, Cartesian, Delta), dynamics (belt stiffness, resonance, input shaping), electromechanics (stepper BEMF, TMC drivers), thermal models, cooling airflow, materials mechanics, numerical methods, and metrology — complete with equations, units, assumptions, and citations.

---

## Core Design Principles

1. **GitHub-Native Source of Truth** — One human-readable file per record (YAML for structured specs, Markdown+frontmatter for physics/math references, CSV for curves) so community pull requests are clean, reviewable, and conflict-free.
2. **Single Schema Source of Truth (Pydantic v2 → JSON Schema)** — Typed Pydantic v2 models (`src/printdb/models/`) enforce physical bounds, unit suffixes, and BOM reconciliation at Rust speed (`pydantic-core`), and auto-export standard **JSON Schema (Draft 2020-12)** files to `schemas/` for editor autocomplete, CI, and non-Python tools.
3. **Fast Local Querying + Lightweight Knowledge Graph** — A local, auto-rebuilt **SQLite + FTS5 + `edges` graph** (`build/printdb.sqlite`), compact JSON catalog (`build/catalog.json`), and LLM-friendly map (`build/index.md`) make keyword search, numeric filtering, and multi-hop relationship traversal sub-millisecond and 100% offline.
4. **First-Class AI Agent Access (CLI + Optional Local MCP)** — Agents can query PrintDB via `printdb` CLI (`--json`), Python API, or an optional local **FastMCP** server (`printdb mcp` over `stdio`) usable seamlessly from `printsim`, `kalico`, or any other repo workspace.
5. **Local Overlay & Raw Inbox (`local/`)** — A gitignored `local/` layer holds personal bench measurements or unreleased prototypes (promotable to `data/` via `printdb promote`), plus `local/inbox/` as a raw staging folder for vendor PDFs/notes that agents extract into YAML/CSV + SHA-256 without committing binaries.
6. **Zero Unit Ambiguity & Verifiable Provenance** — Every numeric field ends with an explicit unit suffix (`_g`, `_mm`, `_nm`, `_mh`, `_g_cm2`, `_pa`, `_cfm`) with lossless `.to_si()` conversion for `printsim`, paired with verification tiers (`measured`, `datasheet`, `cad_estimate`, `calculated`, `community_reported`, `unverified`) and cited sources.

---

## Quickstart

### 1. Install & Query via CLI

```bash
# Install editable locally (with optional MCP server extra) using uv or pip
uv venv --python 3.11
uv pip install --python .venv/bin/python -e "/path/to/PrintDB[mcp]"

# Validate all records, cross-references, curves, and BOM mass reconciliation
printdb validate

# Run health/consistency lints (orphan refs, schema sync, unverified drafts)
printdb lint

# Build/refresh local SQLite + FTS5 + graph index, catalog.json, and index.md
printdb build

# Fast structured, full-text, and graph queries
printdb search "5015 24v" --category fans --json
printdb search --category motors --where "mass_g <= 400 and holding_torque_nm >= 0.5"
printdb get assemblies/toolheads/voron-stealthburner-cw2-revo-baseline --resolve-bom --json
printdb graph components/motors/ldo-36sth20-1004ahg --direction in --json

# Export Kalico / Klipper config snippets (motors, thermistors, MPC filament parameters)
printdb export kalico components/motors/ldo-42sth48-2504ac --section stepper_x --driver tmc2209
printdb export kalico materials/generic-pla

# Promote a tested local/ entry into data/ for a community PR
printdb promote assemblies/toolheads/my-custom-toolhead
```

### 2. Python SDK (`.to_si()` & Graph Traversal)

```python
import printdb

db = printdb.open()  # Auto-discovers local PrintDB & refreshes SQLite cache if stale
motor = db.get("components/motors/ldo-42sth48-2504ac")
si = motor.to_si()   # mass_kg=0.35, holding_torque_nm=0.55, phase_inductance_h=0.0015, rotor_inertia_kg_m2=8.45e-6
related = db.neighbors(motor.id, rel="governed_by", direction="out")  # Linked physics/math references
```

### 3. AI Agent & MCP Plug-and-Play Setup

Add PrintDB to `~/.gemini/config/mcp_config.json` (or your Claude Desktop / Cursor / Windsurf MCP config) so cross-repo sessions (`printsim`, `kalico`, etc.) can query PrintDB natively:

```json
{
  "mcpServers": {
    "printdb": {
      "command": "/path/to/PrintDB/.venv/bin/printdb",
      "args": ["mcp"],
      "env": {
        "PRINTDB_ROOT": "/path/to/PrintDB"
      }
    }
  }
}
```

---

## Repository Structure

```text
PrintDB/
├── README.md                 # You are here
├── ARCHITECTURE.md           # Format & backend decisions, graph/index design, roadmap
├── AGENTS.md                 # Entry-point guide for AI agents
├── CONTRIBUTING.md           # Community submission & PR guide
├── docs/
│   ├── COMMUNITY_BOT.md      # Opt-in /log-result Discord bot design, scoping & privacy policy
│   └── agent/
│       ├── CREATING.md       # Bootstrapping, Pydantic models -> schemas, categories, indexing
│       ├── ADDING.md         # Adding/updating entries, local/inbox ingestion, linting
│       └── SEARCHING.md      # Fast local & cross-repo search (MCP, CLI, SQLite/graph, Python)
├── schemas/                  # Auto-generated JSON Schema (Draft 2020-12) from Pydantic v2 models
├── data/                     # Canonical community database (Git-tracked, CC0 1.0)
│   ├── components/
│   ├── materials/
│   ├── assemblies/
│   ├── curves/
│   └── references/
├── local/                    # Gitignored personal/WIP overlay + raw staging inbox
│   ├── inbox/                # Drop vendor PDFs/notes here for agent extraction (never committed)
│   └── (mirrors data/)
├── build/                    # Gitignored local index artifacts (rebuilt via `printdb build`)
│   ├── printdb.sqlite        # SQLite + FTS5 + lightweight property graph (`edges`)
│   ├── catalog.json          # Compact machine-readable summary manifest
│   ├── index.md              # Auto-generated 1-file LLM-wiki style catalog map
│   └── manifest.json         # File fingerprints for auto-rebuild staleness checks
├── bot/                      # Stateless Cloudflare Worker for opt-in /log-result Discord bot
├── site/                     # Interactive GitHub Pages preview for server admins (https://jumpybeetroot.github.io/PrintDB/)
├── src/printdb/              # Python library, Pydantic v2 models, CLI & optional FastMCP server
└── tests/                    # Model, schema, unit, graph, query, and lint tests
```

---

## Quick Links, Contributing & License

- **Companion 3D Simulator:** **[PrintSim on GitHub](https://github.com/Jumpybeetroot/PrintSim)** · **[Launch 3D Web Studio](https://jumpybeetroot.github.io/PrintSim/)**
- **Submit Data or Report an Issue:** **[Hardware / Data Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=hardware_request.yml)** · **[ADXL Calibration Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=adxl_calibration.yml)** · **[Physics Reference Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=reference_request.yml)** · **[Bug / Correction Form](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=bug_report.yml)**
- **Community Research Bot (For Server Admins):** **[Bot Permissions, Channel Scoping & Privacy Policy](docs/COMMUNITY_BOT.md)**
- **Architecture & AI Agent Playbooks:** [ARCHITECTURE.md](ARCHITECTURE.md), [AGENTS.md](AGENTS.md), [CREATING.md](docs/agent/CREATING.md), [ADDING.md](docs/agent/ADDING.md), [SEARCHING.md](docs/agent/SEARCHING.md)
- **Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md).
- **Support the Project:** If PrintDB or PrintSim helps your 3D printing or simulation builds, consider [supporting my work on Ko-fi](https://ko-fi.com/jumpybeetroot).
- **License:** Dual-licensed to be as open as possible — **MIT** for code/tooling ([LICENSE](LICENSE)) and **CC0 1.0 Public Domain Dedication** for all data & references under `data/` ([DATA_LICENSE](DATA_LICENSE)).
