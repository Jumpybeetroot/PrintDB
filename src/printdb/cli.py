"""Command-line interface for PrintDB."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

import yaml

from printdb.db import build_index, open_db
from printdb.exporters import export_kalico_snippet
from printdb.paths import PrintDBPaths, resolve_paths
from printdb.schema_export import check_schemas_in_sync, export_schemas
from printdb.validator import lint_repo, validate_repo


def _print_json(payload: Any) -> None:
    print(json.dumps(payload, indent=2, default=str))


def _cmd_validate(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    report, _ = validate_repo(paths, include_local=not args.community_only)
    if args.json:
        _print_json(report.to_dict())
    else:
        status = "PASS" if report.ok else "FAIL"
        print(
            f"Validation {status}: {report.records_checked} records checked, "
            f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)."
        )
        for issue in report.issues:
            loc = issue.record_id or issue.path or "-"
            print(f"  [{issue.severity.upper()}] {issue.code} ({loc}): {issue.message}")
    return 0 if report.ok else 1


def _cmd_lint(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    report = lint_repo(paths, include_local=not args.community_only)
    if args.json:
        _print_json(report.to_dict())
    else:
        status = "CLEAN" if not report.issues else ("FAIL" if not report.ok else "WARNINGS")
        print(
            f"Lint {status}: {report.records_checked} records checked, "
            f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)."
        )
        for issue in report.issues:
            loc = issue.record_id or issue.path or "-"
            print(f"  [{issue.severity.upper()}] {issue.code} ({loc}): {issue.message}")
    return 0 if report.ok else 1


def _cmd_build(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    stats = build_index(paths, include_local=not args.community_only)
    if args.json:
        _print_json(
            {
                "records_indexed": stats.records_indexed,
                "edges_indexed": stats.edges_indexed,
                "curves_indexed": stats.curves_indexed,
                "community_count": stats.community_count,
                "local_count": stats.local_count,
                "sqlite_path": str(stats.sqlite_path),
                "catalog_path": str(stats.catalog_path),
                "index_md_path": str(stats.index_md_path),
            }
        )
    else:
        print(
            f"Built PrintDB index: {stats.records_indexed} records "
            f"({stats.community_count} community, {stats.local_count} local), "
            f"{stats.edges_indexed} graph edges, {stats.curves_indexed} curves -> {stats.sqlite_path}"
        )
    return 0


def _cmd_export_schemas(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    if args.check:
        drifted = check_schemas_in_sync(paths.schemas_dir)
        if drifted:
            print("Schemas out of sync:")
            for rel in drifted:
                print(f"  - schemas/{rel}")
            return 1
        print("All exported JSON Schemas are in sync with Pydantic v2 models.")
        return 0

    written = export_schemas(paths.schemas_dir)
    print(f"Exported {len(written)} JSON Schema files to {paths.schemas_dir}")
    return 0


def _cmd_search(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    verifications = [v.strip() for v in args.verification.split(",") if v.strip()] if args.verification else None
    with open_db(paths.root, include_local=not args.community_only) as db:
        results = db.search(
            args.query,
            record_type=args.type,
            category=args.category,
            tags=args.tag,
            verification=verifications,
            min_verification=args.min_verification,
            where=args.where,
            sort=args.sort,
            limit=args.limit,
            community_only=args.community_only,
        )
        if args.json:
            _print_json([r.to_dict(include_si=args.si) for r in results])
        else:
            if not results:
                print("No matching records.")
                return 0
            for r in results:
                origin = " [local]" if r.origin == "local" else ""
                print(f"{r.id} ({r.verification}{origin}) — {r.name}")
                if r.summary:
                    print(f"    {r.summary}")
    return 0


def _cmd_get(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    with open_db(paths.root, include_local=not args.community_only) as db:
        try:
            rv = db.get(args.record_id)
        except KeyError as exc:
            print(str(exc), file=sys.stderr)
            return 1

        payload = rv.to_dict(include_si=args.si, include_body=True)
        if args.resolve_bom and rv.record_type == "assembly":
            payload["resolved_bom"] = db.resolve_bom(rv.id)

        if args.json:
            _print_json(payload)
        else:
            print(f"{rv.id} — {rv.name} [{rv.verification}, {rv.origin}]")
            print(yaml.safe_dump(rv.specs if not args.si else rv.to_si(), sort_keys=False).rstrip())
            if args.resolve_bom and "resolved_bom" in payload:
                print("\nMass Reconciliation:")
                print(yaml.safe_dump(payload["resolved_bom"]["mass_summary"], sort_keys=False).rstrip())
    return 0


def _cmd_graph(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    with open_db(paths.root, include_local=not args.community_only) as db:
        try:
            neighbors = db.neighbors(
                args.record_id,
                rel=args.rel,
                direction=args.direction,
                depth=args.depth,
            )
        except KeyError as exc:
            print(str(exc), file=sys.stderr)
            return 1

        if args.json:
            _print_json({"record_id": args.record_id, "neighbors": neighbors})
        else:
            if not neighbors:
                print(f"No graph neighbors found for {args.record_id}.")
                return 0
            for n in neighbors:
                arrow = "->" if n["direction"] == "out" else "<-"
                print(f"  [hop {n['hop']}] {n['from_id']} {arrow}[{n['rel']}]{arrow} {n['id']} ({n['name']})")
    return 0


def _cmd_curve(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    with open_db(paths.root, include_local=not args.community_only) as db:
        try:
            curve = db.load_curve(args.record_id, args.curve_name)
        except KeyError as exc:
            print(str(exc), file=sys.stderr)
            return 1
        if args.json:
            _print_json(curve)
        else:
            print(f"{curve['record_id']} :: {curve['curve_name']} ({curve['path']})")
            print(f"Columns: {', '.join(curve['columns'])} ({len(curve['rows'])} rows)")
            for row in curve["rows"][:10]:
                print(" ", row)
    return 0


def _cmd_init_local(_args: argparse.Namespace, paths: PrintDBPaths) -> int:
    subdirs = [
        paths.inbox_dir,
        paths.local_dir / "components" / "motors",
        paths.local_dir / "components" / "fans",
        paths.local_dir / "materials",
        paths.local_dir / "assemblies" / "toolheads",
        paths.local_dir / "curves",
        paths.local_dir / "references",
    ]
    for d in subdirs:
        d.mkdir(parents=True, exist_ok=True)
    print(f"Initialized local overlay & inbox at {paths.local_dir}")
    return 0


def _cmd_promote(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    record_id = args.record_id
    is_ref = record_id.startswith("references/")
    ext = ".md" if is_ref else ".yaml"
    src = paths.local_dir / f"{record_id}{ext}"
    dst = paths.data_dir / f"{record_id}{ext}"

    if not src.is_file():
        print(f"Local record file not found: {src}", file=sys.stderr)
        return 1

    # Promote referenced local curves as well
    if not is_ref:
        raw_text = src.read_text(encoding="utf-8")
        data = yaml.safe_load(raw_text) or {}
        curves = data.get("curves") or {}
        updated_text = raw_text
        for cref in curves.values():
            cpath = cref.get("path", "")
            if cpath.startswith("local/curves/"):
                local_curve = paths.root / cpath
                new_rel = "data/" + cpath[len("local/") :]
                target_curve = paths.root / new_rel
                if local_curve.is_file():
                    target_curve.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(local_curve), str(target_curve))
                    updated_text = updated_text.replace(cpath, new_rel)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(updated_text, encoding="utf-8")
        src.unlink()
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))

    report, _ = validate_repo(paths, include_local=False)
    if not report.ok:
        print(f"Promoted {record_id} to {dst}, but community validation reported errors:", file=sys.stderr)
        for err in report.errors:
            print(f"  [ERROR] {err.code}: {err.message}", file=sys.stderr)
        return 1

    build_index(paths, include_local=True)
    print(f"Promoted {record_id} -> {dst} (validated & rebuilt index).")
    return 0


def _cmd_export_kalico(args: argparse.Namespace, paths: PrintDBPaths) -> int:
    with open_db(paths.root, include_local=not args.community_only) as db:
        try:
            snippet = export_kalico_snippet(
                db,
                args.record_id,
                section=args.section,
                driver=args.driver,
                run_current_a=args.run_current,
            )
        except (KeyError, ValueError) as exc:
            print(str(exc), file=sys.stderr)
            return 1
        print(snippet, end="")
    return 0


def _cmd_mcp(_args: argparse.Namespace, paths: PrintDBPaths) -> int:
    from printdb.mcp_server import run_mcp_server

    run_mcp_server(paths.root)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="printdb", description="PrintDB CLI — 3D printer engineering database")
    parser.add_argument("--root", type=str, default=None, help="Override PrintDB repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate all records, units, curves, references, and BOMs")
    p_val.add_argument("--community-only", action="store_true")
    p_val.add_argument("--json", action="store_true")
    p_val.set_defaults(func=_cmd_validate)

    p_lint = sub.add_parser("lint", help="Run validation plus health/drift lint checks")
    p_lint.add_argument("--community-only", action="store_true")
    p_lint.add_argument("--json", action="store_true")
    p_lint.set_defaults(func=_cmd_lint)

    p_build = sub.add_parser("build", help="Compile local SQLite+FTS5+graph DB, catalog.json, and index.md")
    p_build.add_argument("--community-only", action="store_true")
    p_build.add_argument("--json", action="store_true")
    p_build.set_defaults(func=_cmd_build)

    p_exp = sub.add_parser("export-schemas", help="Generate Draft 2020-12 JSON Schemas from Pydantic models")
    p_exp.add_argument("--check", action="store_true", help="Exit non-zero if schemas/ is out of sync")
    p_exp.set_defaults(func=_cmd_export_schemas)

    p_search = sub.add_parser("search", help="Full-text and structured spec search")
    p_search.add_argument("query", nargs="?", default=None)
    p_search.add_argument("--type", dest="type", choices=["component", "material", "assembly", "reference"])
    p_search.add_argument("--category", default=None)
    p_search.add_argument("--tag", action="append", default=None)
    p_search.add_argument("--verification", default=None, help="Comma-separated verification tiers")
    p_search.add_argument("--min-verification", default=None)
    p_search.add_argument("--where", default=None, help="Safe spec filter expression, e.g. 'mass_g <= 300'")
    p_search.add_argument("--sort", default=None, help="Sort spec field, e.g. 'holding_torque_nm:desc'")
    p_search.add_argument("--limit", type=int, default=50)
    p_search.add_argument("--si", action="store_true", help="Include SI-converted specs in JSON output")
    p_search.add_argument("--community-only", action="store_true")
    p_search.add_argument("--json", action="store_true")
    p_search.set_defaults(func=_cmd_search)

    p_get = sub.add_parser("get", help="Fetch a single record by canonical ID")
    p_get.add_argument("record_id")
    p_get.add_argument("--si", action="store_true")
    p_get.add_argument("--resolve-bom", action="store_true")
    p_get.add_argument("--community-only", action="store_true")
    p_get.add_argument("--json", action="store_true")
    p_get.set_defaults(func=_cmd_get)

    p_graph = sub.add_parser("graph", help="Traverse knowledge-graph edges for a record")
    p_graph.add_argument("record_id")
    p_graph.add_argument("--rel", default=None)
    p_graph.add_argument("--direction", choices=["out", "in", "both"], default="both")
    p_graph.add_argument("--depth", type=int, default=1)
    p_graph.add_argument("--community-only", action="store_true")
    p_graph.add_argument("--json", action="store_true")
    p_graph.set_defaults(func=_cmd_graph)

    p_curve = sub.add_parser("curve", help="Inspect a curve CSV attached to a record")
    p_curve.add_argument("record_id")
    p_curve.add_argument("curve_name")
    p_curve.add_argument("--community-only", action="store_true")
    p_curve.add_argument("--json", action="store_true")
    p_curve.set_defaults(func=_cmd_curve)

    p_init = sub.add_parser("init-local", help="Create gitignored local/ overlay and local/inbox/ directories")
    p_init.set_defaults(func=_cmd_init_local)

    p_prom = sub.add_parser("promote", help="Promote a record (and local curves) from local/ into data/")
    p_prom.add_argument("record_id")
    p_prom.set_defaults(func=_cmd_promote)

    p_export = sub.add_parser("export", help="Export records to external tool formats (e.g. kalico)")
    export_sub = p_export.add_subparsers(dest="export_target", required=True)
    p_ek = export_sub.add_parser("kalico", help="Emit a Kalico/Klipper config snippet for a motor, sensor, or material")
    p_ek.add_argument("record_id")
    p_ek.add_argument("--section", default=None, help="Config section name (e.g. stepper_x, extruder)")
    p_ek.add_argument("--driver", choices=["tmc2209", "tmc5160", "tmc2240"], default="tmc2209")
    p_ek.add_argument("--run-current", type=float, default=None, help="Override RMS run_current (A)")
    p_ek.add_argument("--community-only", action="store_true")
    p_ek.set_defaults(func=_cmd_export_kalico)

    p_mcp = sub.add_parser("mcp", help="Run the optional local FastMCP stdio server")
    p_mcp.set_defaults(func=_cmd_mcp)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    paths = resolve_paths(args.root)
    return int(args.func(args, paths))


if __name__ == "__main__":
    raise SystemExit(main())
