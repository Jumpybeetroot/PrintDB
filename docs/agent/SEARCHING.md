# Agent Playbook: Searching & Consuming PrintDB

Use this guide whenever an AI agent — working inside **PrintDB**, **`printsim`**, or **`kalico`** — needs to look up hardware specs, dressed toolhead masses, performance curves, graph relationships, or physics/math references quickly and accurately.

---

## 1. Search Speed Hierarchy (Use the Fastest Tier Available)

| Tier | Method | Latency | When to Use |
| :--- | :--- | :--- | :--- |
| **1a (Cross-Repo Agents)** | Local **MCP server** (`printdb mcp` tools: `printdb_search`, `printdb_get`, `printdb_resolve_bom`, `printdb_graph_neighbors`, `printdb_get_curve`) | **< 5 ms** (SQLite + FTS5 + graph) | Best when working inside `printsim`, `kalico`, or another workspace without direct PrintDB filesystem access |
| **1b (Local Shell / Code)** | `printdb` CLI (`search`, `get`, `graph`, `curve` with `--json`) or `import printdb` in Python | **< 5 ms** (SQLite + FTS5 + graph) | Default inside PrintDB or Python scripts / `printsim` code |
| **2 (1-File Map / Direct DB)** | Read `build/index.md`, `build/catalog.json`, or query `build/printdb.sqlite` via `sqlite3` | **< 5 ms** | Fast bird's-eye orientation (1 file read of `build/index.md`) or when CLI isn't on PATH |
| **3 (Raw Fallback)** | `rg` / `grep` + `read_file` on `data/` and `local/` | 10–100 ms | Before Phase 2 index exists, or when verifying exact inline YAML comments and full Markdown prose |

> **Token efficiency rule:** Always query via MCP, CLI `--json`, or `build/index.md` first to pinpoint exact `id`s, then fetch only the 1–3 matching records you actually need. Never bulk-read an entire `data/` subfolder.

---

## 2. MCP Tools (Phase 2+ — Cross-Repo Agent Access)

Register `printdb mcp` in your MCP client config (e.g., `~/.gemini/config/mcp_config.json`):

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

Once configured, agents in `printsim` or `kalico` can call these structured tools directly:

| MCP Tool | Purpose |
| :--- | :--- |
| `printdb_search` | Full-text (FTS5) + category + verification + numeric `--where` filtering |
| `printdb_get` | Fetch a single record (optional `to_si=True` for physics-ready SI numbers) |
| `printdb_resolve_bom` | Resolve an assembly's full BOM tree, printed parts, and mass reconciliation |
| `printdb_graph_neighbors` | Traverse forward/reverse/multi-hop edges (`uses_component`, `mounts_to`, `compatible_with`, `governed_by`, `made_of`) |
| `printdb_get_curve` | Return structured curve rows + test conditions (torque-speed, fan P–Q, thermistor R–T) |
| `printdb_export_kalico` | Generate a Kalico/Klipper config snippet for a motor, thermistor, or MPC filament material |
| `printdb_add_local` | Stage a validated draft or bench measurement into `local/` and refresh the local cache |

---

## 3. Common CLI Search & Graph Recipes (Phase 2+)

### Full-Text Search (Names, Aliases, Tags, Reference Bodies)
```bash
# Find 5015 24V blower fans (compact JSON for agents)
printdb search "5015 24v" --category fans --json

# Search physics & math references for belt stiffness or input shaping
printdb search "belt stiffness resonance" --type reference --json

# Search only Git-tracked community records (exclude local/ overlay)
printdb search "stealthburner" --community-only --json
```

### Structured Numeric Filtering (`--where`)
```bash
# Find NEMA17 motors under 300g with >= 0.45 N·m holding torque and <= 2.0 mH inductance
printdb search \
  --category motors \
  --where "mass_g <= 300 and holding_torque_nm >= 0.45 and phase_inductance_mh <= 2.0" \
  --sort holding_torque_nm:desc \
  --json

# Find dressed toolheads under 400g with verified measurements
printdb search \
  --category toolheads \
  --verification measured,datasheet \
  --where "dressed_mass_g < 400" \
  --json
```

### Fetching Records, BOM Trees, Graph Neighbors & Curves
```bash
# Get a single record as JSON (or converted to pure SI units)
printdb get components/motors/ldo-42sth48-2504ac --json
printdb get components/motors/ldo-42sth48-2504ac --si --json

# Get an assembly with every BOM component resolved and mass-checked
printdb get assemblies/toolheads/voron-stealthburner-cw2-revo --resolve-bom --json

# Graph queries (reverse backlinks & multi-hop relationships)
# Example: Which toolheads use the LDO 36STH20 pancake stepper?
printdb graph components/motors/ldo-36sth20-1004ahg --rel uses_component --direction in --json

# Example: Which physics references govern a given motor or assembly?
printdb graph components/motors/ldo-42sth48-2504ac --rel governed_by --direction out --json

# Inspect a curve CSV directly
printdb curve components/motors/ldo-42sth48-2504ac torque_speed --json
```

---

## 4. Python API for `printsim` & Scripts (Phase 2+)

When working inside `printsim` or a Python analysis script, import `printdb` directly instead of shelling out or hardcoding constants:

```python
import printdb

# Opens local SQLite index (auto-rebuilds if data/ or local/ changed)
db = printdb.open()

# 1. Fetch a stepper motor and convert to pure SI units for physics simulation
motor = db.get("components/motors/ldo-42sth48-2504ac")
si = motor.to_si()
# si["mass_kg"] == 0.36
# si["phase_inductance_h"] == 0.0015
# si["rotor_inertia_kg_m2"] == 6.8e-6
# si["holding_torque_nm"] == 0.55

# 2. Load torque-speed curve for interpolation
curve_rows = motor.load_curve("torque_speed")

# 3. Query filtered records
high_static_fans = db.search(
    category="fans",
    where={"voltage_v": 24, "max_static_pressure_pa__gte": 150},
    min_verification="datasheet",
)

# 4. Traverse the lightweight knowledge graph (forward, reverse, or multi-hop)
toolheads_using_pancake = db.neighbors(
    "components/motors/ldo-36sth20-1004ahg",
    rel="uses_component",
    direction="in",
)
physics_refs = db.neighbors(motor.id, rel="governed_by", direction="out")

# 5. Resolve a dressed toolhead assembly and check provenance
head = db.get("assemblies/toolheads/voron-stealthburner-cw2-revo", resolve_bom=True)
print(head.specs["dressed_mass_g"], head.verification, head.origin)
```

---

## 5. Raw File Fallback (Before Phase 2 Index or Without Python)

When `build/printdb.sqlite` is not built yet, use `build/index.md` (if present) or fast targeted `rg` searches on `data/` and `local/`:

```bash
# Find records matching a model/alias across data/ and local/
rg -i "42sth48|2504ac" data/ local/ 2>/dev/null

# List all dressed toolhead weights quickly
rg "dressed_mass_g:" data/assemblies/toolheads/ local/assemblies/toolheads/ 2>/dev/null

# Find physics references tagged for printsim
rg -l "printsim" data/references/

# Find all curves for a category
ls data/curves/fans/
```

---

## 6. Pre-Simulation Trust & Provenance Check

Before plugging any PrintDB number into `printsim` or `kalico` calculations, always check:

1. **`verification` tier (and `field_provenance`):**
   - Prefer `measured` and `datasheet` for quantitative simulations.
   - If using `cad_estimate`, `calculated`, or `community_reported`, explicitly surface that confidence level in simulation outputs/reports.
   - Never silently use `unverified` numbers in final engineering conclusions without flagging them to the user.
2. **`origin` (`community` vs. `local`):**
   - If a result came from `local/`, mention that it is a local overlay record (not yet committed to the public community DB) so reproducible `printsim` runs are clearly marked.
3. **Units:**
   - Raw YAML values use datasheet-friendly units (`_g`, `_mm`, `_mh`, `_g_cm2`). Always call `.to_si()` (or `--si` / `to_si=True`) before feeding into SI physics equations.
4. **Curve Conditions:**
   - Always read `curves.<name>.conditions` (e.g., supply voltage `24V` vs `48V`, drive current `1.5A` vs `2.5A`) before comparing two motors or fans.

---

## 7. What To Do When Data Is Missing

If a search returns no match:
1. Retry with broader terms or aliases (e.g., `"36sth20"` instead of `"LDO pancake"`, `"mgn12"` instead of `"Hiwin MGN12H"`).
2. Check graph neighbors or `build/index.md` to see whether the item is already listed under a different manufacturer prefix or inside an assembly BOM.
3. If genuinely missing, **do not guess a spec**. Either:
   - Ingest an official datasheet (via `local/inbox/` or URL) / ask the user for their physical measurement and add a properly sourced entry following [ADDING.md](ADDING.md), **or**
   - Clearly tell the user what record is missing so they can decide whether to add it now.
