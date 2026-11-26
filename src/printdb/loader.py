"""File discovery, YAML/Markdown frontmatter loading, CSV curves, and overlay merging."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

import yaml

from printdb.models import AnyRecord, parse_record
from printdb.paths import PrintDBPaths

Origin = Literal["community", "local"]

_FRONTMATTER_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", re.DOTALL)


@dataclass(frozen=True)
class LoadedRecord:
    record: AnyRecord
    origin: Origin
    path: Path
    rel_path: str
    expected_id: str


def parse_markdown_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Split a Markdown file with YAML frontmatter into `(frontmatter_dict, body_markdown)`."""
    match = _FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("Markdown reference is missing valid YAML frontmatter delimited by '---'")
    raw_yaml, body = match.group(1), match.group(2)
    meta = yaml.safe_load(raw_yaml)
    if not isinstance(meta, dict):
        raise ValueError("YAML frontmatter must parse to a mapping")
    return meta, body.strip()


def expected_id_for_path(file_path: Path, base_dir: Path) -> str:
    """Compute canonical PrintDB record ID from a file path relative to `data/` or `local/`."""
    return file_path.relative_to(base_dir).with_suffix("").as_posix()


def discover_record_files(base_dir: Path) -> list[Path]:
    """Return all canonical record files under a `data/` or `local/` root."""
    if not base_dir.is_dir():
        return []

    found: list[Path] = []
    for subdir in ("components", "materials", "assemblies"):
        root = base_dir / subdir
        if root.is_dir():
            found.extend(sorted(p for p in root.rglob("*.yaml") if p.is_file()))

    refs_dir = base_dir / "references"
    if refs_dir.is_dir():
        found.extend(sorted(p for p in refs_dir.rglob("*.md") if p.is_file()))

    return found


def load_record_file(file_path: Path, base_dir: Path, origin: Origin) -> LoadedRecord:
    """Parse and Pydantic-validate a single YAML or Markdown+frontmatter record file."""
    text = file_path.read_text(encoding="utf-8")
    if file_path.suffix == ".md":
        data, body = parse_markdown_frontmatter(text)
        data["body"] = body
    else:
        data = yaml.safe_load(text)
        if not isinstance(data, dict):
            raise ValueError(f"YAML file {file_path} must contain a top-level mapping")

    record = parse_record(data)
    rel_path = file_path.relative_to(base_dir.parent).as_posix()
    expected_id = expected_id_for_path(file_path, base_dir)
    return LoadedRecord(
        record=record,
        origin=origin,
        path=file_path,
        rel_path=rel_path,
        expected_id=expected_id,
    )


def load_all_records(
    paths: PrintDBPaths,
    include_local: bool = True,
) -> dict[str, LoadedRecord]:
    """Load all community records and optionally overlay `local/` records."""
    records: dict[str, LoadedRecord] = {}

    for fpath in discover_record_files(paths.data_dir):
        loaded = load_record_file(fpath, paths.data_dir, origin="community")
        records[loaded.record.id] = loaded

    if include_local and paths.local_dir.is_dir():
        for fpath in discover_record_files(paths.local_dir):
            loaded = load_record_file(fpath, paths.local_dir, origin="local")
            records[loaded.record.id] = loaded

    return records


def _coerce_csv_cell(value: str) -> float | int | str:
    stripped = value.strip()
    if stripped == "":
        return ""
    try:
        if "." not in stripped and "e" not in stripped.lower():
            return int(stripped)
        return float(stripped)
    except ValueError:
        return stripped


def load_curve_csv(curve_path: Path) -> tuple[list[str], list[dict[str, Any]]]:
    """Load a tidy CSV curve file into `(columns, rows)` with numeric coercion."""
    with curve_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"Curve CSV {curve_path} is missing a header row")
        columns = [c.strip() for c in reader.fieldnames if c is not None]
        rows: list[dict[str, Any]] = []
        for raw_row in reader:
            if not any((v or "").strip() for v in raw_row.values()):
                continue
            rows.append({k.strip(): _coerce_csv_cell(v or "") for k, v in raw_row.items() if k is not None})
    return columns, rows
