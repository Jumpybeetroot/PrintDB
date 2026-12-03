# Agent Playbook: Searching & Consuming PrintDB

## 1. Access Tiers (Fastest First)
1. **MCP server (`printdb mcp`):** Best from `printsim`, `kalico`, or other workspaces (`< 5 ms` SQLite/FTS5/graph).
   - Tools: `printdb_search`, `printdb_get` (`to_si=True`), `printdb_resolve_bom`, `printdb_graph_neighbors`, `printdb_get_curve`, `printdb_export_kalico`, `printdb_add_record` (`target="data"` default), `printdb_add_local`, `printdb_promote`, `printdb_validate`.
2. **CLI (`printdb ... --json`) or Python (`import printdb`):** Default inside PrintDB or Python code (`< 5 ms`).
3. **1-file map / raw fallback:** `build/index.md` for bird's-eye ID lookup, or targeted `grep` on `data/` when checking inline YAML comments. Never bulk-read an entire `data/` subfolder.

## 2. Common CLI Recipes
```bash
printdb search "5015 24v" --category fans --json
printdb search "belt stiffness resonance" --type reference --json
printdb search --category motors --where "mass_g <= 300 and holding_torque_nm >= 0.45" --sort holding_torque_nm:desc --json
printdb search --category toolheads --verification measured,datasheet --where "dressed_mass_g < 400" --json

printdb get components/motors/ldo-42sth48-2504ac --si --json
printdb get assemblies/toolheads/voron-stealthburner-cw2-revo --resolve-bom --json
printdb graph components/motors/ldo-36sth20-1004ahg --rel uses_component --direction in --json
printdb curve components/motors/ldo-42sth48-2504ac torque_speed --json
```

## 3. Python API
```python
import printdb

db = printdb.open()  # auto-rebuilds SQLite if data/ or local/ changed
motor = db.get("components/motors/ldo-42sth48-2504ac")
si = motor.to_si()                  # mass_kg, phase_inductance_h, rotor_inertia_kg_m2, ...
rows = motor.load_curve("torque_speed")
fans = db.search(category="fans", where={"voltage_v": 24, "max_static_pressure_pa__gte": 150}, min_verification="datasheet")
heads = db.neighbors("components/motors/ldo-36sth20-1004ahg", rel="uses_component", direction="in")
resolved = db.get("assemblies/toolheads/voron-stealthburner-cw2-revo", resolve_bom=True)
```

## 4. Pre-Simulation Trust & Missing Data
- **Provenance:** Prefer `measured`/`datasheet` for quantitative sims; surface `cad_estimate`/`calculated`/`community_reported` explicitly; never silently rely on `unverified` or `origin: "local"` records without flagging them.
- **Units & Conditions:** Always call `.to_si()` / `--si` / `to_si=True` before physics math, and check `curves.<name>.conditions` (voltage, current, PWM) before comparing parts.
- **Missing records:** Retry aliases/broader terms and check `build/index.md` / graph neighbors. If genuinely missing, never guess — either ingest a sourced record ([ADDING.md](ADDING.md)) or tell the user what is missing.
