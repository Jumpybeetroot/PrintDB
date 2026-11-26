"""Export Draft 2020-12 JSON Schemas from PrintDB's Pydantic v2 models."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Literal

from pydantic import create_model

from printdb.models import (
    CATEGORY_SPEC_MODELS,
    AssemblyRecord,
    ComponentRecord,
    MaterialRecord,
    ReferenceRecord,
)

JSON_SCHEMA_DRAFT = "https://json-schema.org/draft/2020-12/schema"
SCHEMA_BASE_URL = "https://printdb.org/schemas"

CATEGORY_SINGULAR_NAMES: dict[str, str] = {
    "motors": "motor",
    "fans": "fan",
    "linear_rails": "linear_rail",
    "belts": "belt",
    "pulleys": "pulley",
    "hotends": "hotend",
    "extruders": "extruder",
    "sensors": "sensor",
    "boards": "board",
    "fasteners": "fastener",
    "profiles": "profile",
    "z_drives": "z_drive",
    "bed_mounts": "bed_mount",
    "drivers": "driver",
    "bearings": "bearing",
    "nozzles": "nozzle",
    "heaters": "heater",
    "power_supplies": "power_supply",
}


def _finalize_schema(raw: dict[str, Any], rel_path: str) -> dict[str, Any]:
    out: dict[str, Any] = {
        "$schema": JSON_SCHEMA_DRAFT,
        "$id": f"{SCHEMA_BASE_URL}/{rel_path}",
    }
    out.update(raw)
    return out


def generate_schemas() -> dict[str, dict[str, Any]]:
    """Generate all Draft 2020-12 JSON Schemas mapped by relative path under `schemas/`."""
    schemas: dict[str, dict[str, Any]] = {
        "component.schema.json": _finalize_schema(
            ComponentRecord.model_json_schema(mode="validation"),
            "component.schema.json",
        ),
        "material.schema.json": _finalize_schema(
            MaterialRecord.model_json_schema(mode="validation"),
            "material.schema.json",
        ),
        "assembly.schema.json": _finalize_schema(
            AssemblyRecord.model_json_schema(mode="validation"),
            "assembly.schema.json",
        ),
        "reference.schema.json": _finalize_schema(
            ReferenceRecord.model_json_schema(mode="validation"),
            "reference.schema.json",
        ),
    }

    for category, spec_model in CATEGORY_SPEC_MODELS.items():
        singular = CATEGORY_SINGULAR_NAMES.get(category, category.rstrip("s"))
        rel = f"components/{singular}.schema.json"
        specialized = create_model(
            f"{spec_model.__name__.replace('Specs', '')}ComponentRecord",
            __base__=ComponentRecord,
            category=(Literal[category], category),  # type: ignore[valid-type]
            specs=(spec_model, ...),
        )
        schemas[rel] = _finalize_schema(
            specialized.model_json_schema(mode="validation"),
            rel,
        )

    return schemas


def render_schema_json(schema: dict[str, Any]) -> str:
    return json.dumps(schema, indent=2, sort_keys=True) + "\n"


def export_schemas(schemas_dir: Path) -> list[Path]:
    """Write all auto-generated JSON Schemas to `schemas_dir`."""
    written: list[Path] = []
    for rel_path, schema in generate_schemas().items():
        target = schemas_dir / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render_schema_json(schema), encoding="utf-8")
        written.append(target)
    return written


def check_schemas_in_sync(schemas_dir: Path) -> list[str]:
    """Return a list of schema relative paths that are missing or differ from Pydantic models."""
    drifted: list[str] = []
    for rel_path, schema in generate_schemas().items():
        target = schemas_dir / rel_path
        expected = render_schema_json(schema)
        if not target.is_file() or target.read_text(encoding="utf-8") != expected:
            drifted.append(rel_path)
    return drifted
