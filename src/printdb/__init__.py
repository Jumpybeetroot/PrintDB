"""PrintDB — 3D printer hardware, assembly, material, curve, and physics reference database."""

from __future__ import annotations

from printdb.db import BuildStats, PrintDB, RecordView, build_index, open_db
from printdb.exporters import export_kalico_snippet
from printdb.paths import PrintDBPaths, resolve_paths
from printdb.schema_export import export_schemas
from printdb.units import specs_to_si
from printdb.validator import ValidationIssue, ValidationReport, lint_repo, validate_repo

open = open_db  # noqa: A001 — idiomatic `printdb.open()` public API

__all__ = [
    "BuildStats",
    "PrintDB",
    "PrintDBPaths",
    "RecordView",
    "ValidationIssue",
    "ValidationReport",
    "build_index",
    "export_kalico_snippet",
    "export_schemas",
    "lint_repo",
    "open",
    "open_db",
    "resolve_paths",
    "specs_to_si",
    "validate_repo",
]
