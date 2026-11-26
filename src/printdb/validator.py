"""Repository validation, BOM mass reconciliation, curve verification, and health linting."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

from pydantic import ValidationError

from printdb.loader import (
    LoadedRecord,
    discover_record_files,
    load_curve_csv,
    load_record_file,
)
from printdb.models import AssemblyRecord, ComponentRecord, ReferenceRecord
from printdb.paths import PrintDBPaths
from printdb.schema_export import check_schemas_in_sync
from printdb.units import is_valid_numeric_key

Severity = Literal["error", "warning"]

CURVE_REQUIRED_COLUMNS: dict[str, tuple[str, ...]] = {
    "torque_speed": ("rpm", "torque_nm"),
    "pq": ("airflow_cfm", "static_pressure_pa"),
    "rt": ("temp_c", "resistance_ohm"),
    "stress_strain": ("strain_pct", "tension_n"),
    "modulus_temp": ("temp_c", "storage_modulus_mpa"),
    "viscosity_shear": ("shear_rate_per_s", "viscosity_pa_s"),
    "flow_temp": ("temp_c", "max_flow_mm3_per_s"),
    "rpm_pwm": ("pwm_pct", "rpm"),
    "resonance_psd": ("freq_hz", "psd_mm2_per_s3"),
}

# Columns that label a test condition. A CSV may hold several curves (e.g. 24 V and 48 V torque-speed
# groups); rows are then grouped by these columns and must ascend in the primary column within each group.
CURVE_CONDITION_COLUMNS: frozenset[str] = frozenset(
    {"voltage_v", "current_a", "pwm_pct", "temp_c", "freq_hz", "nozzle_diameter_mm", "axis", "driver", "microsteps"}
)


@dataclass(frozen=True)
class ValidationIssue:
    severity: Severity
    code: str
    message: str
    record_id: str | None = None
    path: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "severity": self.severity,
            "code": self.code,
            "record_id": self.record_id,
            "path": self.path,
            "message": self.message,
        }


@dataclass
class ValidationReport:
    records_checked: int = 0
    issues: list[ValidationIssue] = field(default_factory=list)

    @property
    def errors(self) -> list[ValidationIssue]:
        return [i for i in self.issues if i.severity == "error"]

    @property
    def warnings(self) -> list[ValidationIssue]:
        return [i for i in self.issues if i.severity == "warning"]

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "records_checked": self.records_checked,
            "error_count": len(self.errors),
            "warning_count": len(self.warnings),
            "issues": [i.to_dict() for i in self.issues],
        }


def _extract_component_unit_mass(rec: Any) -> float | None:
    if isinstance(rec, ComponentRecord):
        specs = rec.specs_dict()
        for key in ("mass_g", "carriage_mass_g", "mass_with_motor_g", "mass_without_motor_g"):
            val = specs.get(key)
            if isinstance(val, (int, float)):
                return float(val)
    if isinstance(rec, AssemblyRecord):
        return float(rec.specs.dressed_mass_g)
    return None


def _check_numeric_unit_keys(
    specs: dict[str, Any],
    record_id: str,
    rel_path: str,
    issues: list[ValidationIssue],
) -> None:
    for key, val in specs.items():
        if isinstance(val, bool) or val is None:
            continue
        is_num = isinstance(val, (int, float)) or (
            isinstance(val, list)
            and len(val) > 0
            and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in val)
        )
        if is_num and not is_valid_numeric_key(key):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="invalid_unit_suffix",
                    record_id=record_id,
                    path=rel_path,
                    message=f"Numeric spec field {key!r} is missing a canonical unit suffix",
                )
            )


def _validate_curve(
    paths: PrintDBPaths,
    loaded: LoadedRecord,
    curve_name: str,
    curve_rel_path: str,
    issues: list[ValidationIssue],
) -> None:
    curve_path = paths.root / curve_rel_path
    if not curve_path.is_file():
        issues.append(
            ValidationIssue(
                severity="error",
                code="missing_curve_file",
                record_id=loaded.record.id,
                path=loaded.rel_path,
                message=f"Curve {curve_name!r} references missing file {curve_rel_path!r}",
            )
        )
        return

    try:
        columns, rows = load_curve_csv(curve_path)
    except Exception as exc:
        issues.append(
            ValidationIssue(
                severity="error",
                code="invalid_curve_csv",
                record_id=loaded.record.id,
                path=curve_rel_path,
                message=f"Failed to parse curve CSV: {exc}",
            )
        )
        return

    if not rows:
        issues.append(
            ValidationIssue(
                severity="error",
                code="empty_curve_csv",
                record_id=loaded.record.id,
                path=curve_rel_path,
                message="Curve CSV contains zero data rows",
            )
        )
        return

    required = CURVE_REQUIRED_COLUMNS.get(curve_name, ())
    for req_col in required:
        if req_col not in columns:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="missing_curve_column",
                    record_id=loaded.record.id,
                    path=curve_rel_path,
                    message=f"Curve {curve_name!r} CSV is missing required column {req_col!r}",
                )
            )

    if required and required[0] in columns:
        x_col = required[0]
        cond_cols = [c for c in columns if c in CURVE_CONDITION_COLUMNS and c not in required]
        groups: dict[tuple[Any, ...], list[float]] = {}
        for idx, row in enumerate(rows, start=2):
            val = row.get(x_col)
            if not isinstance(val, (int, float)):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="non_numeric_curve_cell",
                        record_id=loaded.record.id,
                        path=curve_rel_path,
                        message=f"Line {idx}: column {x_col!r} has non-numeric value {val!r}",
                    )
                )
            else:
                groups.setdefault(tuple(row.get(c) for c in cond_cols), []).append(float(val))
        if any(vals != sorted(vals) for vals in groups.values()):
            issues.append(
                ValidationIssue(
                    severity="warning",
                    code="unsorted_curve_csv",
                    record_id=loaded.record.id,
                    path=curve_rel_path,
                    message=(
                        f"Curve CSV is not sorted ascending by primary column {x_col!r}"
                        + (f" within each {'/'.join(cond_cols)} group" if cond_cols else "")
                    ),
                )
            )


def _reconcile_assembly_mass(
    assembly: AssemblyRecord,
    rel_path: str,
    records: dict[str, LoadedRecord],
    issues: list[ValidationIssue],
) -> None:
    if not assembly.bom and not assembly.printed_parts:
        return

    printed_sum = sum(p.mass_g for p in assembly.printed_parts)
    if assembly.specs.printed_mass_g is not None and assembly.printed_parts:
        delta_p = abs(printed_sum - assembly.specs.printed_mass_g)
        if delta_p > max(2.0, 0.05 * assembly.specs.printed_mass_g):
            issues.append(
                ValidationIssue(
                    severity="warning",
                    code="printed_mass_mismatch",
                    record_id=assembly.id,
                    path=rel_path,
                    message=(
                        f"printed_parts sum ({printed_sum:.1f} g) differs from "
                        f"specs.printed_mass_g ({assembly.specs.printed_mass_g:.1f} g)"
                    ),
                )
            )

    bom_sum = 0.0
    bom_complete = True
    for item in assembly.bom:
        if item.mass_override_g is not None:
            bom_sum += item.mass_override_g * item.qty
        elif item.component_id in records:
            unit_mass = _extract_component_unit_mass(records[item.component_id].record)
            if unit_mass is None:
                bom_complete = False
            else:
                bom_sum += unit_mass * item.qty
        else:
            bom_complete = False

    if bom_complete:
        effective_printed = printed_sum if assembly.printed_parts else (assembly.specs.printed_mass_g or 0.0)
        computed_total = effective_printed + bom_sum + assembly.specs.misc_mass_g
        dressed = assembly.specs.dressed_mass_g
        tol = max(10.0, 0.05 * dressed)
        if abs(computed_total - dressed) > tol:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    code="dressed_mass_mismatch",
                    record_id=assembly.id,
                    path=rel_path,
                    message=(
                        f"Reconciled mass ({computed_total:.1f} g = printed {effective_printed:.1f} + "
                        f"BOM {bom_sum:.1f} + misc {assembly.specs.misc_mass_g:.1f}) differs from "
                        f"dressed_mass_g ({dressed:.1f} g) beyond tolerance (+/-{tol:.1f} g)"
                    ),
                )
            )


def validate_repo(
    paths: PrintDBPaths,
    include_local: bool = True,
) -> tuple[ValidationReport, dict[str, LoadedRecord]]:
    """Run strict schema, path, unit, curve, cross-reference, and BOM validation."""
    report = ValidationReport()
    records: dict[str, LoadedRecord] = {}

    sources_to_scan: list[tuple[Path, Literal["community", "local"]]] = [(paths.data_dir, "community")]
    if include_local and paths.local_dir.is_dir():
        sources_to_scan.append((paths.local_dir, "local"))

    for base_dir, origin in sources_to_scan:
        for fpath in discover_record_files(base_dir):
            report.records_checked += 1
            rel_path = fpath.relative_to(paths.root).as_posix() if fpath.is_relative_to(paths.root) else str(fpath)
            try:
                loaded = load_record_file(fpath, base_dir, origin=origin)
            except ValidationError as exc:
                for err in exc.errors():
                    loc = ".".join(str(x) for x in err["loc"])
                    report.issues.append(
                        ValidationIssue(
                            severity="error",
                            code="schema_validation_error",
                            path=rel_path,
                            message=f"{loc}: {err['msg']}",
                        )
                    )
                continue
            except Exception as exc:
                report.issues.append(
                    ValidationIssue(
                        severity="error",
                        code="parse_error",
                        path=rel_path,
                        message=str(exc),
                    )
                )
                continue

            if loaded.record.id != loaded.expected_id:
                report.issues.append(
                    ValidationIssue(
                        severity="error",
                        code="id_path_mismatch",
                        record_id=loaded.record.id,
                        path=rel_path,
                        message=f"Record id {loaded.record.id!r} does not match path-derived id {loaded.expected_id!r}",
                    )
                )

            if not isinstance(loaded.record, ReferenceRecord):
                _check_numeric_unit_keys(
                    loaded.record.specs_dict(),
                    loaded.record.id,
                    rel_path,
                    report.issues,
                )

            records[loaded.record.id] = loaded

    # Cross-record checks: curves, edges, BOM reconciliation
    for loaded in records.values():
        rec = loaded.record
        if not isinstance(rec, ReferenceRecord):
            for curve_name, curve_ref in rec.curves.items():
                _validate_curve(paths, loaded, curve_name, curve_ref.path, report.issues)

        for src_id, rel, dst_id, _meta in rec.extract_edges():
            if dst_id not in records:
                report.issues.append(
                    ValidationIssue(
                        severity="error",
                        code="broken_reference",
                        record_id=src_id,
                        path=loaded.rel_path,
                        message=f"Relation '{rel}' targets unknown record id {dst_id!r}",
                    )
                )

        if isinstance(rec, AssemblyRecord):
            _reconcile_assembly_mass(rec, loaded.rel_path, records, report.issues)

    return report, records


_PLAIN_SCALAR_RE = re.compile(r"^\s*(?:- )?([A-Za-z_][A-Za-z0-9_]*):[ \t]+([^'\"|>\[{&*!#\s].*)$")


def _unquoted_hash_lines(path: Path) -> list[tuple[int, str]]:
    """Find plain (unquoted) YAML scalars whose text contains ' #', which YAML treats as a comment start.

    Only the first line of a value is checked; for Markdown references only the frontmatter is scanned.
    """
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return []
    lines = text.split("\n")
    if path.suffix == ".md":
        if not lines or lines[0].strip() != "---":
            return []
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), len(lines))
        lines = lines[:end]
    hits: list[tuple[int, str]] = []
    for idx, line in enumerate(lines, start=1):
        m = _PLAIN_SCALAR_RE.match(line)
        if not m or " #" not in m.group(2):
            continue
        before = m.group(2).split(" #", 1)[0].strip()
        if " " not in before:
            continue  # a single token such as `12.0  # note` is an intentional trailing comment
        hits.append((idx, m.group(1)))
    return hits


def lint_repo(paths: PrintDBPaths, include_local: bool = True) -> ValidationReport:
    """Run strict validation plus LLM-wiki / engineering health checks."""
    report, records = validate_repo(paths, include_local=include_local)

    # Track incoming & outgoing edges for orphan detection
    degree: dict[str, int] = {rid: 0 for rid in records}
    for loaded in records.values():
        for src_id, _rel, dst_id, _meta in loaded.record.extract_edges():
            if src_id in degree:
                degree[src_id] += 1
            if dst_id in degree:
                degree[dst_id] += 1

    for loaded in records.values():
        rec = loaded.record
        if loaded.origin == "community" and rec.verification == "unverified":
            report.issues.append(
                ValidationIssue(
                    severity="warning",
                    code="unverified_community_record",
                    record_id=rec.id,
                    path=loaded.rel_path,
                    message="Community record in data/ is still marked verification: unverified",
                )
            )

        for src in rec.sources:
            if src.type == "datasheet" and not src.url:
                report.issues.append(
                    ValidationIssue(
                        severity="warning",
                        code="datasheet_missing_url",
                        record_id=rec.id,
                        path=loaded.rel_path,
                        message=f"Datasheet source {src.title!r} is missing a vendor URL",
                    )
                )

        for line_no, key in _unquoted_hash_lines(loaded.path):
            report.issues.append(
                ValidationIssue(
                    severity="warning",
                    code="yaml_comment_truncation",
                    record_id=rec.id,
                    path=loaded.rel_path,
                    message=(
                        f"Line {line_no}: unquoted value of {key!r} contains ' #', which YAML reads as the start of a "
                        "comment, so the text after it is silently dropped; quote the value"
                    ),
                )
            )

        if isinstance(rec, ReferenceRecord) and degree.get(rec.id, 0) == 0:
            report.issues.append(
                ValidationIssue(
                    severity="warning",
                    code="orphan_reference",
                    record_id=rec.id,
                    path=loaded.rel_path,
                    message="Physics/math reference has no incoming or outgoing graph links",
                )
            )

    drifted = check_schemas_in_sync(paths.schemas_dir)
    for rel_schema in drifted:
        report.issues.append(
            ValidationIssue(
                severity="warning",
                code="schema_out_of_sync",
                path=f"schemas/{rel_schema}",
                message="Generated JSON Schema is missing or out of sync; run `printdb export-schemas`",
            )
        )

    return report
