"""Optional local FastMCP stdio server exposing PrintDB tools to cross-repo AI agents."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Literal

import yaml

from printdb.db import build_index, open_db
from printdb.exporters import TmcDriver, export_kalico_snippet
from printdb.models import parse_record
from printdb.paths import resolve_paths
from printdb.validator import lint_repo, validate_repo


def create_mcp_server(root: Path | str | None = None) -> Any:
    """Instantiate a configured MCP server bound to the local PrintDB repository."""
    try:
        from mcp.server.mcpserver import MCPServer as _ServerClass  # mcp >= 2.x
    except ImportError:
        try:
            from mcp.server.fastmcp import FastMCP as _ServerClass  # mcp 1.x fallback
        except ImportError as exc:
            raise RuntimeError(
                "The optional `mcp` dependency is not installed. Install with: `uv pip install -e '.[mcp]'`"
            ) from exc

    paths = resolve_paths(root)
    mcp = _ServerClass("PrintDB")

    @mcp.tool()
    def printdb_search(
        query: str | None = None,
        record_type: str | None = None,
        category: str | None = None,
        where: str | None = None,
        min_verification: str | None = None,
        sort: str | None = None,
        limit: int = 20,
        community_only: bool = False,
        include_si: bool = False,
    ) -> str:
        """Search PrintDB components, materials, assemblies, and physics references."""
        with open_db(paths.root, include_local=not community_only) as db:
            results = db.search(
                query,
                record_type=record_type,
                category=category,
                where=where,
                min_verification=min_verification,
                sort=sort,
                limit=limit,
                community_only=community_only,
            )
            return json.dumps([r.to_dict(include_si=include_si) for r in results], indent=2)

    @mcp.tool()
    def printdb_get(record_id: str, to_si: bool = False, include_body: bool = True) -> str:
        """Fetch a single PrintDB record by canonical ID (optionally converting specs to SI units)."""
        with open_db(paths.root) as db:
            rv = db.get(record_id)
            return json.dumps(rv.to_dict(include_si=to_si, include_body=include_body), indent=2)

    @mcp.tool()
    def printdb_resolve_bom(assembly_id: str) -> str:
        """Resolve an assembly's BOM components, printed parts, and mass reconciliation."""
        with open_db(paths.root) as db:
            return json.dumps(db.resolve_bom(assembly_id), indent=2)

    @mcp.tool()
    def printdb_graph_neighbors(
        record_id: str,
        rel: str | None = None,
        direction: Literal["out", "in", "both"] = "both",
        depth: int = 1,
    ) -> str:
        """Traverse PrintDB's lightweight knowledge graph (BOMs, mounts, compatibility, physics refs)."""
        with open_db(paths.root) as db:
            neighbors = db.neighbors(record_id, rel=rel, direction=direction, depth=depth)
            return json.dumps({"record_id": record_id, "neighbors": neighbors}, indent=2)

    @mcp.tool()
    def printdb_get_curve(record_id: str, curve_name: str) -> str:
        """Load structured rows and test conditions for a performance curve CSV."""
        with open_db(paths.root) as db:
            return json.dumps(db.load_curve(record_id, curve_name), indent=2)

    @mcp.tool()
    def printdb_add_local(record_yaml: str) -> str:
        """Validate and write a YAML record into the gitignored `local/` overlay and rebuild index."""
        data = yaml.safe_load(record_yaml)
        if not isinstance(data, dict):
            raise ValueError("record_yaml must be a YAML mapping")
        record = parse_record(data)
        if record.record_type == "reference":
            raise ValueError("Use Markdown files under local/references/ for reference records")
        target = paths.local_dir / f"{record.id}.yaml"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(record_yaml.rstrip() + "\n", encoding="utf-8")
        stats = build_index(paths, include_local=True)
        return json.dumps(
            {
                "written": str(target),
                "id": record.id,
                "records_indexed": stats.records_indexed,
            },
            indent=2,
        )

    @mcp.tool()
    def printdb_export_kalico(
        record_id: str,
        section: str | None = None,
        driver: TmcDriver = "tmc2209",
        run_current_a: float | None = None,
    ) -> str:
        """Generate a Kalico / Klipper config snippet for a motor, thermistor or RTD sensor, or filament material."""
        with open_db(paths.root) as db:
            return export_kalico_snippet(
                db,
                record_id,
                section=section,
                driver=driver,
                run_current_a=run_current_a,
            )

    @mcp.tool()
    def printdb_validate(community_only: bool = False, lint: bool = False) -> str:
        """Run PrintDB validation (or full health lint) and return structured JSON report."""
        if lint:
            report = lint_repo(paths, include_local=not community_only)
        else:
            report, _ = validate_repo(paths, include_local=not community_only)
        return json.dumps(report.to_dict(), indent=2)

    return mcp


def run_mcp_server(root: Path | str | None = None) -> None:
    """Start the PrintDB FastMCP server over stdio transport."""
    server = create_mcp_server(root)
    server.run(transport="stdio")
