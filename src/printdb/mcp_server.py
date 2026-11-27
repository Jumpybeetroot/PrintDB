"""Optional local FastMCP stdio server exposing PrintDB tools to cross-repo AI agents."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any, Literal

import yaml

from printdb.db import build_index, open_db
from printdb.exporters import TmcDriver, export_kalico_snippet
from printdb.loader import discover_record_files, parse_markdown_frontmatter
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
    def printdb_add_record(
        record_content: str,
        target: Literal["data", "local"] = "data",
    ) -> str:
        """Validate and write a YAML record or Markdown+frontmatter reference into `data/` (default) or `local/`, rebuild the index, and return lint feedback."""
        stripped = record_content.lstrip()
        is_markdown = stripped.startswith("---")
        if is_markdown:
            data, body = parse_markdown_frontmatter(stripped)
            data["body"] = body
            record = parse_record(data)
            ext = ".md"
        else:
            data = yaml.safe_load(record_content)
            if not isinstance(data, dict):
                raise ValueError("record_content must be a YAML mapping or Markdown with '---' frontmatter")
            record = parse_record(data)
            if record.record_type == "reference":
                raise ValueError("Reference records must be Markdown with '---' YAML frontmatter")
            ext = ".yaml"

        base_dir = paths.data_dir if target == "data" else paths.local_dir
        dest = base_dir / f"{record.id}{ext}"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(record_content.rstrip() + "\n", encoding="utf-8")
        stats = build_index(paths, include_local=True)
        lint_report = lint_repo(paths, include_local=(target == "local"))
        record_issues = [i.to_dict() for i in lint_report.issues if i.record_id == record.id]
        return json.dumps(
            {
                "written": str(dest),
                "target": target,
                "id": record.id,
                "records_indexed": stats.records_indexed,
                "record_lint_issues": record_issues,
            },
            indent=2,
        )

    @mcp.tool()
    def printdb_promote(
        record_id: str | None = None,
        all_local: bool = False,
    ) -> str:
        """Promote one local overlay record (or all non-inbox local records) from `local/` to tracked `data/` and rebuild the index."""
        if not record_id and not all_local:
            raise ValueError("Provide either `record_id` or `all_local=True`")
        promoted: list[str] = []
        if all_local:
            for src in discover_record_files(paths.local_dir):
                rel = src.relative_to(paths.local_dir)
                dst = paths.data_dir / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(src), str(dst))
                promoted.append(rel.with_suffix("").as_posix())
        else:
            assert record_id is not None
            candidates = [
                paths.local_dir / f"{record_id}.yaml",
                paths.local_dir / f"{record_id}.md",
            ]
            src = next((p for p in candidates if p.is_file()), None)
            if src is None:
                raise FileNotFoundError(f"No local overlay record found for id {record_id!r}")
            rel = src.relative_to(paths.local_dir)
            dst = paths.data_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            promoted.append(record_id)

        stats = build_index(paths, include_local=True)
        report = lint_repo(paths, include_local=False)
        return json.dumps(
            {
                "promoted": promoted,
                "records_indexed": stats.records_indexed,
                "community_validation_ok": report.ok,
                "error_count": report.error_count,
                "warning_count": report.warning_count,
            },
            indent=2,
        )

    @mcp.tool()
    def printdb_add_local(record_yaml: str) -> str:
        """Validate and write a YAML record into the gitignored `local/` overlay and rebuild index. Prefer `printdb_add_record(target='data')` for verified community findings."""
        return printdb_add_record(record_yaml, target="local")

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
