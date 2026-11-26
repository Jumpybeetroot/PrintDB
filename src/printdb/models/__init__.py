"""PrintDB Pydantic v2 schema models."""

from __future__ import annotations

from typing import Any

from printdb.models.assemblies import AssemblyRecord, AssemblySpecs, BomItem, PrintedPart
from printdb.models.common import (
    VERIFICATION_RANK,
    BaseRecord,
    CurveRef,
    GraphRelation,
    RelationType,
    SourceRef,
    SourceType,
    VerificationTier,
)
from printdb.models.components import (
    CATEGORY_SPEC_MODELS,
    BearingSpecs,
    BedMountSpecs,
    BeltSpecs,
    BoardSpecs,
    ComponentCategory,
    ComponentRecord,
    DriverSpecs,
    ExtruderSpecs,
    FanSpecs,
    FastenerSpecs,
    HeaterSpecs,
    HotendSpecs,
    LinearRailSpecs,
    MotorSpecs,
    NozzleSpecs,
    PowerSupplySpecs,
    ProfileSpecs,
    PulleySpecs,
    SensorSpecs,
    ZDriveSpecs,
)
from printdb.models.materials import CrossWlfParams, MaterialRecord, MaterialSpecs, TaitPvtParams
from printdb.models.references import ReferenceDomain, ReferenceRecord, VariableDef

AnyRecord = ComponentRecord | MaterialRecord | AssemblyRecord | ReferenceRecord


def parse_record(data: dict[str, Any]) -> AnyRecord:
    """Dispatch a raw dictionary into its validated Pydantic v2 record model."""
    rtype = data.get("record_type")
    if rtype == "component":
        return ComponentRecord.model_validate(data)
    if rtype == "material":
        return MaterialRecord.model_validate(data)
    if rtype == "assembly":
        return AssemblyRecord.model_validate(data)
    if rtype == "reference":
        return ReferenceRecord.model_validate(data)
    raise ValueError(f"Unknown or missing record_type: {rtype!r}")


__all__ = [
    "AnyRecord",
    "AssemblyRecord",
    "AssemblySpecs",
    "BaseRecord",
    "BearingSpecs",
    "BedMountSpecs",
    "BeltSpecs",
    "BoardSpecs",
    "BomItem",
    "CATEGORY_SPEC_MODELS",
    "ComponentCategory",
    "ComponentRecord",
    "CurveRef",
    "DriverSpecs",
    "ExtruderSpecs",
    "FanSpecs",
    "FastenerSpecs",
    "GraphRelation",
    "HotendSpecs",
    "LinearRailSpecs",
    "MaterialRecord",
    "MaterialSpecs",
    "MotorSpecs",
    "PrintedPart",
    "ProfileSpecs",
    "PulleySpecs",
    "ReferenceDomain",
    "ReferenceRecord",
    "RelationType",
    "SensorSpecs",
    "SourceRef",
    "SourceType",
    "VERIFICATION_RANK",
    "VariableDef",
    "VerificationTier",
    "ZDriveSpecs",
    "parse_record",
]
