"""Local SQLite + FTS5 + property-graph index builder and fast query engine."""

from __future__ import annotations

import ast
import datetime as dt
import json
import operator
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Literal

from printdb.loader import LoadedRecord, discover_record_files, load_all_records, load_curve_csv
from printdb.models import (
    VERIFICATION_RANK,
    AnyRecord,
    AssemblyRecord,
    ComponentRecord,
    MaterialRecord,
    ReferenceRecord,
    parse_record,
)
from printdb.paths import PrintDBPaths, resolve_paths
from printdb.units import specs_to_si

_SCHEMA_SQL = """
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = OFF;

CREATE TABLE records (
    id TEXT PRIMARY KEY,
    record_type TEXT NOT NULL,
    category TEXT NOT NULL,
    name TEXT NOT NULL,
    manufacturer TEXT,
    model TEXT,
    verification TEXT NOT NULL,
    verification_rank INTEGER NOT NULL,
    origin TEXT NOT NULL,
    path TEXT NOT NULL,
    updated TEXT NOT NULL,
    summary TEXT,
    data_json TEXT NOT NULL,
    body TEXT NOT NULL DEFAULT ''
);

CREATE INDEX idx_records_type_cat ON records(record_type, category);
CREATE INDEX idx_records_verification ON records(verification_rank);
CREATE INDEX idx_records_origin ON records(origin);

CREATE TABLE record_tags (
    record_id TEXT NOT NULL,
    tag TEXT NOT NULL,
    PRIMARY KEY (record_id, tag)
);
CREATE INDEX idx_record_tags_tag ON record_tags(tag);

CREATE TABLE edges (
    src_id TEXT NOT NULL,
    rel TEXT NOT NULL,
    dst_id TEXT NOT NULL,
    meta_json TEXT NOT NULL DEFAULT '{}'
);
CREATE INDEX idx_edges_src ON edges(src_id, rel);
CREATE INDEX idx_edges_dst ON edges(dst_id, rel);

CREATE TABLE curves (
    record_id TEXT NOT NULL,
    curve_name TEXT NOT NULL,
    path TEXT NOT NULL,
    description TEXT NOT NULL,
    conditions_json TEXT NOT NULL DEFAULT '{}',
    PRIMARY KEY (record_id, curve_name)
);

CREATE TABLE sources (
    record_id TEXT NOT NULL,
    type TEXT NOT NULL,
    title TEXT NOT NULL,
    url TEXT,
    archive_url TEXT,
    sha256 TEXT,
    accessed TEXT,
    notes TEXT
);
CREATE INDEX idx_sources_record ON sources(record_id);

CREATE VIRTUAL TABLE records_fts USING fts5(
    id UNINDEXED,
    name,
    manufacturer,
    model,
    aliases,
    tags,
    summary,
    body,
    tokenize = "unicode61 tokenchars '-_.'"
);
"""


@dataclass(frozen=True)
class BuildStats:
    records_indexed: int
    edges_indexed: int
    curves_indexed: int
    community_count: int
    local_count: int
    sqlite_path: Path
    catalog_path: Path
    index_md_path: Path


@dataclass
class RecordView:
    """Ergonomic record handle returned by PrintDB queries."""

    id: str
    record_type: str
    category: str
    name: str
    manufacturer: str | None
    model: str | None
    verification: str
    origin: str
    path: str
    updated: str
    summary: str | None
    data: dict[str, Any]
    body: str
    _db: PrintDB

    @property
    def specs(self) -> dict[str, Any]:
        if self.record_type == "reference":
            return dict(self.data.get("constants") or {})
        return dict(self.data.get("specs") or {})

    @property
    def tags(self) -> list[str]:
        return list(self.data.get("tags") or [])

    @property
    def sources(self) -> list[dict[str, Any]]:
        return list(self.data.get("sources") or [])

    @property
    def curves(self) -> dict[str, Any]:
        return dict(self.data.get("curves") or {})

    def to_model(self) -> AnyRecord:
        payload = dict(self.data)
        if self.record_type == "reference":
            payload["body"] = self.body
        return parse_record(payload)

    def to_si(self) -> dict[str, Any]:
        """Return this record's specs converted into pure SI units."""
        return specs_to_si(self.specs)

    def load_curve(self, curve_name: str) -> list[dict[str, Any]]:
        """Load rows for a named CSV curve sidecar."""
        return self._db.load_curve(self.id, curve_name)["rows"]

    def to_dict(self, include_si: bool = False, include_body: bool = False) -> dict[str, Any]:
        out = {
            "id": self.id,
            "record_type": self.record_type,
            "category": self.category,
            "name": self.name,
            "manufacturer": self.manufacturer,
            "model": self.model,
            "verification": self.verification,
            "origin": self.origin,
            "path": self.path,
            "updated": self.updated,
            "summary": self.summary,
            "data": self.data,
        }
        if include_si:
            out["specs_si"] = self.to_si()
        if include_body and self.body:
            out["body"] = self.body
        return out


def _compute_manifest(paths: PrintDBPaths, include_local: bool) -> dict[str, Any]:
    files: dict[str, list[int]] = {}
    roots = [paths.data_dir]
    if include_local and paths.local_dir.is_dir():
        roots.append(paths.local_dir)

    for base in roots:
        for fpath in discover_record_files(base):
            st = fpath.stat()
            rel = fpath.relative_to(paths.root).as_posix() if fpath.is_relative_to(paths.root) else str(fpath)
            files[rel] = [st.st_mtime_ns, st.st_size]

    return {
        "include_local": include_local,
        "files": dict(sorted(files.items())),
    }


def _headline_for_record(rec: AnyRecord) -> str:
    if isinstance(rec, ComponentRecord):
        s = rec.specs_dict()
        bits: list[str] = []
        if "mass_g" in s:
            bits.append(f"{s['mass_g']} g")
        elif "carriage_mass_g" in s:
            bits.append(f"carriage {s['carriage_mass_g']} g")
        elif "mass_g_per_m" in s:
            bits.append(f"{s['mass_g_per_m']} g/m")
        if "holding_torque_nm" in s:
            bits.append(f"{s['holding_torque_nm']} N·m")
        if "phase_inductance_mh" in s:
            bits.append(f"{s['phase_inductance_mh']} mH")
        if "max_airflow_cfm" in s:
            bits.append(f"{s['max_airflow_cfm']} CFM")
        if "max_static_pressure_pa" in s:
            bits.append(f"{s['max_static_pressure_pa']} Pa")
        if "max_temp_c" in s and rec.category in ("hotends", "sensors"):
            bits.append(f"max {s['max_temp_c']} °C")
        if "tensile_stiffness_n_per_strain" in s:
            bits.append(f"EA {s['tensile_stiffness_n_per_strain']:.0f} N")
        if "area_mm2" in s and "iy_mm4" in s:
            bits.append(f"A={s['area_mm2']:.1f} mm², Iy={s['iy_mm4']:.0f} mm⁴")
        if "axial_stiffness_n_per_mm" in s:
            bits.append(f"kz={s['axial_stiffness_n_per_mm']:.0f} N/mm")
        if "lead_mm" in s:
            bits.append(f"lead {s['lead_mm']} mm")
        if "backlash_um" in s:
            bits.append(f"backlash {s['backlash_um']} µm")
        if "rds_on_ls_ohm" in s:
            bits.append(f"Rds(on) LS {s['rds_on_ls_ohm']} Ω")
        if "max_rms_current_a" in s:
            bits.append(f"{s['max_rms_current_a']} A RMS")
        if "supply_voltage_max_v" in s:
            bits.append(f"max {s['supply_voltage_max_v']} V")
        if "outer_diameter_mm" in s and "bore_mm" in s and "width_mm" in s:
            bits.append(f"{s['bore_mm']}x{s['outer_diameter_mm']}x{s['width_mm']} mm")
        if "dynamic_load_n" in s and rec.category == "bearings":
            bits.append(f"C={s['dynamic_load_n']:.0f} N")
        if "orifice_diameter_mm" in s:
            bits.append(f"{s['orifice_diameter_mm']} mm orifice")
        if "power_w" in s and rec.category == "heaters":
            bits.append(f"{s['power_w']} W @ {s['voltage_v']} V")
        if "rated_power_w" in s:
            bits.append(f"{s['rated_power_w']} W, {s['output_voltage_v']} V")
        return ", ".join(bits)
    if isinstance(rec, MaterialRecord):
        s = rec.specs_dict()
        bits = [f"{s['density_g_per_cm3']} g/cm³"]
        if "tensile_modulus_mpa" in s:
            bits.append(f"E={s['tensile_modulus_mpa']} MPa")
        return ", ".join(bits)
    if isinstance(rec, AssemblyRecord):
        return f"dressed {rec.specs.dressed_mass_g} g"
    if isinstance(rec, ReferenceRecord):
        return rec.summary
    return ""


def _render_index_md(records: dict[str, LoadedRecord]) -> str:
    lines: list[str] = [
        "# PrintDB Catalog Index",
        "",
        f"Auto-generated map of **{len(records)}** records. Do not edit by hand — run `printdb build`.",
        "",
    ]

    grouped: dict[tuple[str, str], list[LoadedRecord]] = {}
    for loaded in records.values():
        rec = loaded.record
        cat = rec.category
        grouped.setdefault((rec.record_type, cat), []).append(loaded)

    section_order = ["component", "material", "assembly", "reference"]
    for rtype in section_order:
        cats = sorted(cat for rt, cat in grouped if rt == rtype)
        if not cats:
            continue
        lines.append(f"## {rtype.title()}s")
        lines.append("")
        for cat in cats:
            if rtype != "material":
                lines.append(f"### `{cat}`")
                lines.append("")
            for loaded in sorted(grouped[(rtype, cat)], key=lambda x: x.record.id):
                rec = loaded.record
                headline = _headline_for_record(rec)
                origin_badge = " *(local)*" if loaded.origin == "local" else ""
                summary_part = f" — {headline}" if headline else ""
                lines.append(
                    f"- **`{rec.id}`** (`{rec.verification}`{origin_badge}): {rec.name}{summary_part}"
                )
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def build_index(paths: PrintDBPaths, include_local: bool = True) -> BuildStats:
    """Compile YAML, Markdown references, and graph edges into `build/` artifacts atomically."""
    records = load_all_records(paths, include_local=include_local)
    paths.build_dir.mkdir(parents=True, exist_ok=True)

    tmp_sqlite = paths.build_dir / ".printdb.sqlite.tmp"
    if tmp_sqlite.exists():
        tmp_sqlite.unlink()

    conn = sqlite3.connect(tmp_sqlite)
    edges_count = 0
    curves_count = 0
    community_count = 0
    local_count = 0
    catalog_entries: list[dict[str, Any]] = []

    try:
        conn.executescript(_SCHEMA_SQL)
        for loaded in sorted(records.values(), key=lambda x: x.record.id):
            rec = loaded.record
            if loaded.origin == "local":
                local_count += 1
            else:
                community_count += 1

            if isinstance(rec, ReferenceRecord):
                data_dict = rec.model_dump(mode="json", exclude={"body"})
                body = rec.body
                summary = rec.summary
                manufacturer = None
                model = None
                aliases: list[str] = []
                curves: dict[str, Any] = {}
            else:
                data_dict = rec.model_dump(mode="json")
                body = ""
                summary = rec.notes or _headline_for_record(rec)
                manufacturer = rec.manufacturer
                model = rec.model
                aliases = list(rec.aliases)
                curves = rec.curves

            conn.execute(
                """
                INSERT INTO records (
                    id, record_type, category, name, manufacturer, model,
                    verification, verification_rank, origin, path, updated,
                    summary, data_json, body
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    rec.id,
                    rec.record_type,
                    rec.category,
                    rec.name,
                    manufacturer,
                    model,
                    rec.verification,
                    VERIFICATION_RANK[rec.verification],
                    loaded.origin,
                    loaded.rel_path,
                    rec.updated.isoformat(),
                    summary,
                    json.dumps(data_dict, sort_keys=True),
                    body,
                ),
            )

            for tag in rec.tags:
                conn.execute("INSERT INTO record_tags(record_id, tag) VALUES (?, ?)", (rec.id, tag))

            for src_id, rel, dst_id, meta in rec.extract_edges():
                conn.execute(
                    "INSERT INTO edges(src_id, rel, dst_id, meta_json) VALUES (?, ?, ?, ?)",
                    (src_id, rel, dst_id, json.dumps(meta, sort_keys=True)),
                )
                edges_count += 1

            for cname, cref in curves.items():
                conn.execute(
                    "INSERT INTO curves(record_id, curve_name, path, description, conditions_json) VALUES (?, ?, ?, ?, ?)",
                    (rec.id, cname, cref.path, cref.description, json.dumps(cref.conditions, sort_keys=True)),
                )
                curves_count += 1

            for src in rec.sources:
                conn.execute(
                    "INSERT INTO sources(record_id, type, title, url, archive_url, sha256, accessed, notes) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        rec.id,
                        src.type,
                        src.title,
                        src.url,
                        src.archive_url,
                        src.sha256,
                        src.accessed.isoformat() if src.accessed else None,
                        src.notes,
                    ),
                )

            conn.execute(
                """
                INSERT INTO records_fts(id, name, manufacturer, model, aliases, tags, summary, body)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    rec.id,
                    rec.name,
                    manufacturer or "",
                    model or "",
                    " ".join(aliases),
                    " ".join(rec.tags),
                    summary or "",
                    body,
                ),
            )

            catalog_entries.append(
                {
                    "id": rec.id,
                    "record_type": rec.record_type,
                    "category": rec.category,
                    "name": rec.name,
                    "manufacturer": manufacturer,
                    "model": model,
                    "verification": rec.verification,
                    "origin": loaded.origin,
                    "path": loaded.rel_path,
                    "updated": rec.updated.isoformat(),
                    "headline": _headline_for_record(rec),
                    "tags": rec.tags,
                }
            )

        conn.commit()
    finally:
        conn.close()

    tmp_sqlite.replace(paths.sqlite_path)

    catalog_payload = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "include_local": include_local,
        "count": len(catalog_entries),
        "records": catalog_entries,
    }
    paths.catalog_path.write_text(json.dumps(catalog_payload, indent=2) + "\n", encoding="utf-8")
    paths.index_md_path.write_text(_render_index_md(records), encoding="utf-8")
    paths.manifest_path.write_text(
        json.dumps(_compute_manifest(paths, include_local=include_local), indent=2) + "\n",
        encoding="utf-8",
    )

    return BuildStats(
        records_indexed=len(records),
        edges_indexed=edges_count,
        curves_indexed=curves_count,
        community_count=community_count,
        local_count=local_count,
        sqlite_path=paths.sqlite_path,
        catalog_path=paths.catalog_path,
        index_md_path=paths.index_md_path,
    )


def _is_index_stale(paths: PrintDBPaths, include_local: bool) -> bool:
    if not paths.sqlite_path.is_file() or not paths.manifest_path.is_file():
        return True
    try:
        saved = json.loads(paths.manifest_path.read_text(encoding="utf-8"))
    except Exception:
        return True
    current = _compute_manifest(paths, include_local=include_local)
    return saved != current


# Safe AST-based evaluator for `--where` expressions (no eval/exec)
_CMP_OPS: dict[type[ast.cmpop], Callable[[Any, Any], bool]] = {
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
}


def _eval_where_expr(expr: str, env: dict[str, Any]) -> bool:
    tree = ast.parse(expr, mode="eval")

    def _eval(node: ast.AST) -> Any:
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.BoolOp):
            if isinstance(node.op, ast.And):
                return all(bool(_eval(v)) for v in node.values)
            if isinstance(node.op, ast.Or):
                return any(bool(_eval(v)) for v in node.values)
            raise ValueError(f"Unsupported boolean operator: {node.op}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            return not bool(_eval(node.operand))
        if isinstance(node, ast.Compare):
            left = _eval(node.left)
            for op, comp in zip(node.ops, node.comparators):
                right = _eval(comp)
                if left is None or right is None:
                    return False
                fn = _CMP_OPS.get(type(op))
                if fn is None:
                    raise ValueError(f"Unsupported comparison operator: {op}")
                if not fn(left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.Name):
            return env.get(node.id)
        if isinstance(node, ast.Constant):
            return node.value
        raise ValueError(f"Unsupported syntax in --where expression: {ast.dump(node)}")

    return bool(_eval(tree))


def _match_where_dict(where: dict[str, Any], env: dict[str, Any]) -> bool:
    ops: dict[str, Callable[[Any, Any], bool]] = {
        "eq": operator.eq,
        "ne": operator.ne,
        "lt": operator.lt,
        "lte": operator.le,
        "gt": operator.gt,
        "gte": operator.ge,
    }
    for raw_key, expected in where.items():
        if "__" in raw_key:
            field, op_name = raw_key.rsplit("__", 1)
            fn = ops.get(op_name)
            if fn is None:
                raise ValueError(f"Unknown filter operator {op_name!r} in {raw_key!r}")
        else:
            field, fn = raw_key, operator.eq
        actual = env.get(field)
        if actual is None or not fn(actual, expected):
            return False
    return True


def _sanitize_fts_query(query: str) -> str:
    tokens = [t.strip() for t in query.split() if t.strip()]
    if not tokens:
        return ""
    return " ".join(f'"{t.replace(chr(34), "")}"*' for t in tokens)


class PrintDB:
    """Fast local SQLite + FTS5 + graph reader for PrintDB."""

    def __init__(
        self,
        root: Path | str | None = None,
        include_local: bool = True,
        auto_rebuild: bool = True,
    ) -> None:
        self.paths = resolve_paths(root)
        self.include_local = include_local
        if auto_rebuild and _is_index_stale(self.paths, include_local=include_local):
            build_index(self.paths, include_local=include_local)
        self._conn = sqlite3.connect(self.paths.sqlite_path)
        self._conn.row_factory = sqlite3.Row

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> PrintDB:
        return self

    def __exit__(self, *_exc: Any) -> None:
        self.close()

    def _row_to_view(self, row: sqlite3.Row) -> RecordView:
        return RecordView(
            id=row["id"],
            record_type=row["record_type"],
            category=row["category"],
            name=row["name"],
            manufacturer=row["manufacturer"],
            model=row["model"],
            verification=row["verification"],
            origin=row["origin"],
            path=row["path"],
            updated=row["updated"],
            summary=row["summary"],
            data=json.loads(row["data_json"]),
            body=row["body"],
            _db=self,
        )

    def get(self, record_id: str) -> RecordView:
        """Fetch a single record by canonical ID."""
        row = self._conn.execute("SELECT * FROM records WHERE id = ?", (record_id,)).fetchone()
        if row is None:
            raise KeyError(f"Record not found: {record_id!r}")
        return self._row_to_view(row)

    def search(
        self,
        query: str | None = None,
        *,
        record_type: str | None = None,
        category: str | None = None,
        tags: list[str] | None = None,
        verification: list[str] | None = None,
        min_verification: str | None = None,
        where: str | dict[str, Any] | None = None,
        sort: str | None = None,
        limit: int = 50,
        community_only: bool = False,
    ) -> list[RecordView]:
        """Search records using FTS5 full-text matching, filters, and safe spec expressions."""
        clauses: list[str] = []
        params: list[Any] = []
        join_fts = False

        if query and query.strip():
            join_fts = True
            clauses.append("records_fts MATCH ?")
            params.append(_sanitize_fts_query(query))

        if record_type:
            clauses.append("r.record_type = ?")
            params.append(record_type)

        if category:
            clauses.append("r.category = ?")
            params.append(category)

        if community_only:
            clauses.append("r.origin = 'community'")

        if verification:
            placeholders = ",".join("?" for _ in verification)
            clauses.append(f"r.verification IN ({placeholders})")
            params.extend(verification)

        if min_verification:
            rank = VERIFICATION_RANK.get(min_verification)
            if rank is None:
                raise ValueError(f"Unknown verification tier: {min_verification!r}")
            clauses.append("r.verification_rank >= ?")
            params.append(rank)

        if tags:
            for tag in tags:
                clauses.append(
                    "EXISTS (SELECT 1 FROM record_tags rt WHERE rt.record_id = r.id AND rt.tag = ?)"
                )
                params.append(tag)

        if join_fts:
            sql = "SELECT r.* FROM records r JOIN records_fts ON records_fts.id = r.id"
        else:
            sql = "SELECT r.* FROM records r"

        if clauses:
            sql += " WHERE " + " AND ".join(clauses)

        if join_fts and not sort:
            sql += " ORDER BY bm25(records_fts), r.id"
        else:
            sql += " ORDER BY r.id"

        rows = self._conn.execute(sql, params).fetchall()
        results = [self._row_to_view(r) for r in rows]

        if where:
            filtered: list[RecordView] = []
            for item in results:
                env = dict(item.specs)
                env.update(
                    {
                        "id": item.id,
                        "name": item.name,
                        "manufacturer": item.manufacturer,
                        "verification": item.verification,
                        "origin": item.origin,
                    }
                )
                ok = _eval_where_expr(where, env) if isinstance(where, str) else _match_where_dict(where, env)
                if ok:
                    filtered.append(item)
            results = filtered

        if sort:
            field_name, _, direction = sort.partition(":")
            reverse = direction.lower() == "desc"

            def _sort_key(rv: RecordView) -> tuple[bool, Any]:
                val = rv.specs.get(field_name)
                if val is None:
                    val = getattr(rv, field_name, None)
                return (val is None, val if val is not None else "")

            results.sort(key=_sort_key, reverse=reverse)

        return results[:limit]

    def neighbors(
        self,
        record_id: str,
        *,
        rel: str | None = None,
        direction: Literal["out", "in", "both"] = "both",
        depth: int = 1,
    ) -> list[dict[str, Any]]:
        """Traverse the lightweight SQLite property graph up to `depth` hops."""
        if depth < 1:
            raise ValueError("depth must be >= 1")

        # Validate start node exists
        _ = self.get(record_id)

        rel_filter = "AND e.rel = :rel" if rel else ""
        if direction == "out":
            step_sql = f"""
                SELECT e.dst_id AS node_id, e.src_id AS from_id, e.rel, 'out' AS dir, e.meta_json, w.hop + 1
                FROM walk w
                JOIN edges e ON e.src_id = w.node_id
                WHERE w.hop < :depth {rel_filter}
            """
        elif direction == "in":
            step_sql = f"""
                SELECT e.src_id AS node_id, e.dst_id AS from_id, e.rel, 'in' AS dir, e.meta_json, w.hop + 1
                FROM walk w
                JOIN edges e ON e.dst_id = w.node_id
                WHERE w.hop < :depth {rel_filter}
            """
        else:
            step_sql = f"""
                SELECT e.dst_id AS node_id, e.src_id AS from_id, e.rel, 'out' AS dir, e.meta_json, w.hop + 1
                FROM walk w
                JOIN edges e ON e.src_id = w.node_id
                WHERE w.hop < :depth {rel_filter}
                UNION
                SELECT e.src_id AS node_id, e.dst_id AS from_id, e.rel, 'in' AS dir, e.meta_json, w.hop + 1
                FROM walk w
                JOIN edges e ON e.dst_id = w.node_id
                WHERE w.hop < :depth {rel_filter}
            """

        sql = f"""
            WITH RECURSIVE walk(node_id, from_id, rel, dir, meta_json, hop) AS (
                SELECT :start_id, NULL, NULL, NULL, '{{}}', 0
                UNION
                {step_sql}
            )
            SELECT DISTINCT w.node_id, w.from_id, w.rel, w.dir, w.meta_json, w.hop,
                            r.name, r.record_type, r.category, r.verification, r.origin
            FROM walk w
            JOIN records r ON r.id = w.node_id
            WHERE w.hop > 0 AND w.node_id != :start_id
            ORDER BY w.hop, w.rel, w.node_id
        """
        rows = self._conn.execute(
            sql,
            {"start_id": record_id, "rel": rel, "depth": depth},
        ).fetchall()

        return [
            {
                "id": r["node_id"],
                "from_id": r["from_id"],
                "rel": r["rel"],
                "direction": r["dir"],
                "hop": r["hop"],
                "meta": json.loads(r["meta_json"]),
                "name": r["name"],
                "record_type": r["record_type"],
                "category": r["category"],
                "verification": r["verification"],
                "origin": r["origin"],
            }
            for r in rows
        ]

    def resolve_bom(self, assembly_id: str) -> dict[str, Any]:
        """Resolve an assembly's BOM components, printed parts, and mass reconciliation."""
        rv = self.get(assembly_id)
        if rv.record_type != "assembly":
            raise ValueError(f"Record {assembly_id!r} is a {rv.record_type!r}, not an assembly")

        printed_parts = list(rv.data.get("printed_parts") or [])
        printed_sum = sum(float(p["mass_g"]) for p in printed_parts)

        resolved_bom: list[dict[str, Any]] = []
        bom_sum = 0.0
        for item in rv.data.get("bom") or []:
            cid = item["component_id"]
            qty = int(item.get("qty", 1))
            comp = self.get(cid)
            override = item.get("mass_override_g")
            unit_mass = override
            if unit_mass is None:
                for key in ("mass_g", "carriage_mass_g", "mass_with_motor_g", "mass_without_motor_g", "dressed_mass_g"):
                    if key in comp.specs:
                        unit_mass = float(comp.specs[key])
                        break
            subtotal = unit_mass * qty if unit_mass is not None else None
            if subtotal is not None:
                bom_sum += subtotal
            resolved_bom.append(
                {
                    "component_id": cid,
                    "name": comp.name,
                    "qty": qty,
                    "unit_mass_g": unit_mass,
                    "subtotal_mass_g": subtotal,
                    "verification": comp.verification,
                    "notes": item.get("notes"),
                }
            )

        misc = float(rv.specs.get("misc_mass_g", 0.0))
        dressed = float(rv.specs["dressed_mass_g"])
        effective_printed = printed_sum if printed_parts else float(rv.specs.get("printed_mass_g") or 0.0)
        reconciled = effective_printed + bom_sum + misc

        return {
            "id": rv.id,
            "name": rv.name,
            "verification": rv.verification,
            "printed_parts": printed_parts,
            "bom": resolved_bom,
            "mass_summary": {
                "printed_mass_g": round(effective_printed, 3),
                "bom_mass_g": round(bom_sum, 3),
                "misc_mass_g": round(misc, 3),
                "reconciled_total_g": round(reconciled, 3),
                "dressed_mass_g": round(dressed, 3),
                "delta_g": round(dressed - reconciled, 3),
            },
        }

    def load_curve(self, record_id: str, curve_name: str) -> dict[str, Any]:
        """Load a curve CSV referenced by `record_id`."""
        row = self._conn.execute(
            "SELECT path, description, conditions_json FROM curves WHERE record_id = ? AND curve_name = ?",
            (record_id, curve_name),
        ).fetchone()
        if row is None:
            raise KeyError(f"Curve {curve_name!r} not found on record {record_id!r}")
        curve_path = self.paths.root / row["path"]
        columns, data_rows = load_curve_csv(curve_path)
        return {
            "record_id": record_id,
            "curve_name": curve_name,
            "path": row["path"],
            "description": row["description"],
            "conditions": json.loads(row["conditions_json"]),
            "columns": columns,
            "rows": data_rows,
        }


def open_db(
    root: Path | str | None = None,
    *,
    include_local: bool = True,
    auto_rebuild: bool = True,
) -> PrintDB:
    """Open a local PrintDB query connection (auto-rebuilding the SQLite cache if stale)."""
    return PrintDB(root=root, include_local=include_local, auto_rebuild=auto_rebuild)
