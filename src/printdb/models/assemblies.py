"""Pydantic v2 models for composable assemblies (dressed toolheads, gantries, printers)."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from printdb.models.common import RECORD_ID_RE, BaseRecord, VerificationTier

AssemblyCategory = Literal["toolheads", "gantries", "printers", "beds"]


class PrintedPart(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1)
    material_id: str
    walls: int | None = Field(default=None, gt=0)
    infill_pct: float | None = Field(default=None, ge=0, le=100)
    layer_height_mm: float | None = Field(default=None, gt=0)
    mass_g: float = Field(gt=0)
    verification: VerificationTier = "cad_estimate"
    notes: str | None = None

    @field_validator("material_id")
    @classmethod
    def _validate_material_id(cls, v: str) -> str:
        if not v.startswith("materials/") or not RECORD_ID_RE.match(v):
            raise ValueError(f"Invalid material_id {v!r}: must be a valid 'materials/<slug>' ID")
        return v


class BomItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    component_id: str
    qty: int = Field(default=1, gt=0)
    mass_override_g: float | None = Field(default=None, gt=0)
    notes: str | None = None

    @field_validator("component_id")
    @classmethod
    def _validate_component_id(cls, v: str) -> str:
        if not RECORD_ID_RE.match(v):
            raise ValueError(f"Invalid BOM component_id {v!r}")
        return v


class AssemblySpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    mount_interface: str | None = None
    printed_mass_g: float | None = Field(default=None, ge=0)
    hardware_mass_g: float | None = Field(default=None, ge=0)
    misc_mass_g: float = Field(default=0.0, ge=0)
    dressed_mass_g: float = Field(gt=0)
    cg_datum: str | None = None
    cg_offset_mm: list[float] | None = Field(default=None, min_length=3, max_length=3)
    inertia_g_cm2: list[float] | None = Field(default=None, min_length=3, max_length=3)
    kinematics: Literal["corexy", "corexz", "cartesian", "bedslinger", "delta", "hybrid_corexy", "other"] | None = (
        Field(default=None, description="Motion system, for printers")
    )
    build_volume_mm: list[float] | None = Field(
        default=None, min_length=3, max_length=3, description="Printable X, Y, Z travel, for printers"
    )
    plate_dimensions_mm: list[float] | None = Field(
        default=None, min_length=3, max_length=3, description="Bed plate X, Y, thickness, for beds"
    )
    heater_power_w: float | None = Field(default=None, gt=0, description="Bed heater rated power, for beds")
    heater_voltage_v: float | None = Field(default=None, gt=0, description="Bed heater rated voltage, for beds")


class AssemblyRecord(BaseRecord):
    """Composable hardware assembly record stored under data/assemblies/<category>/."""

    record_type: Literal["assembly"] = "assembly"
    category: AssemblyCategory
    specs: AssemblySpecs
    printed_parts: list[PrintedPart] = Field(default_factory=list)
    bom: list[BomItem] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_id_matches_category(self) -> AssemblyRecord:
        expected_prefix = f"assemblies/{self.category}/"
        if not self.id.startswith(expected_prefix):
            raise ValueError(f"Assembly id {self.id!r} must start with {expected_prefix!r}")
        return self

    def extract_edges(self) -> list[tuple[str, str, str, dict[str, Any]]]:
        edges = super().extract_edges()
        for item in self.bom:
            meta: dict[str, Any] = {"qty": item.qty}
            if item.mass_override_g is not None:
                meta["mass_override_g"] = item.mass_override_g
            if item.notes:
                meta["notes"] = item.notes
            edges.append((self.id, "uses_component", item.component_id, meta))
        seen_materials: set[str] = set()
        for part in self.printed_parts:
            if part.material_id not in seen_materials:
                seen_materials.add(part.material_id)
                edges.append((self.id, "made_of", part.material_id, {}))
        return edges
