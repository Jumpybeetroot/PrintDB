"""Shared Pydantic v2 models, enums, provenance, and graph relation primitives."""

from __future__ import annotations

import datetime as dt
import re
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from printdb.units import specs_to_si

VerificationTier = Literal[
    "measured",
    "datasheet",
    "cad_estimate",
    "calculated",
    "community_reported",
    "unverified",
]

VERIFICATION_RANK: dict[str, int] = {
    "measured": 6,
    "datasheet": 5,
    "cad_estimate": 4,
    "calculated": 3,
    "community_reported": 2,
    "unverified": 1,
}

SourceType = Literal[
    "datasheet",
    "measurement",
    "product_page",
    "cad",
    "paper",
    "github",
    "slicer",
]

RelationType = Literal[
    "uses_component",
    "made_of",
    "default_motor",
    "mounts_to",
    "compatible_with",
    "governed_by",
    "related_to",
    "variant_of",
    "supersedes",
]

RECORD_ID_RE = re.compile(
    r"^(components/[a-z0-9_]+|materials|assemblies/[a-z0-9_]+|references/[a-z0-9_]+)/[a-z0-9]+(?:-[a-z0-9]+)*$"
)
TAG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SHA256_RE = re.compile(r"^[a-f0-9]{64}$")


class SourceRef(BaseModel):
    """Provenance citation for a hardware spec, measurement, or physics reference."""

    model_config = ConfigDict(extra="forbid")

    type: SourceType
    title: str = Field(min_length=1)
    url: str | None = None
    archive_url: str | None = None
    sha256: str | None = None
    accessed: dt.date | None = None
    notes: str | None = None

    @field_validator("sha256")
    @classmethod
    def _validate_sha256(cls, v: str | None) -> str | None:
        if v is None or v == "":
            return None
        if not SHA256_RE.match(v.lower()):
            raise ValueError("sha256 must be a 64-character lowercase hex digest")
        return v.lower()


class CurveRef(BaseModel):
    """Reference to a tidy CSV sidecar curve table."""

    model_config = ConfigDict(extra="forbid")

    path: str = Field(min_length=1, description="Repo-relative path to curve CSV, e.g. data/curves/...")
    description: str = Field(min_length=1)
    conditions: dict[str, Any] = Field(default_factory=dict)


class GraphRelation(BaseModel):
    """Explicit directed knowledge-graph edge between PrintDB records."""

    model_config = ConfigDict(extra="forbid")

    rel: RelationType
    target_id: str = Field(min_length=1)
    notes: str | None = None

    @field_validator("target_id")
    @classmethod
    def _validate_target_id(cls, v: str) -> str:
        if not RECORD_ID_RE.match(v):
            raise ValueError(f"Invalid target_id format: {v!r}")
        return v


class BaseRecord(BaseModel):
    """Common envelope shared across all YAML records in PrintDB."""

    model_config = ConfigDict(extra="forbid")

    id: str
    schema_version: int = Field(default=1, ge=1)
    record_type: Literal["component", "material", "assembly", "reference"]
    name: str = Field(min_length=1)
    manufacturer: str | None = None
    model: str | None = None
    aliases: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    verification: VerificationTier
    field_provenance: dict[str, VerificationTier] = Field(default_factory=dict)
    curves: dict[str, CurveRef] = Field(default_factory=dict)
    relations: list[GraphRelation] = Field(default_factory=list)
    sources: list[SourceRef] = Field(min_length=1)
    notes: str | None = None
    updated: dt.date

    @field_validator("id")
    @classmethod
    def _validate_id(cls, v: str) -> str:
        if not RECORD_ID_RE.match(v):
            raise ValueError(
                f"Invalid record id {v!r}. Expected '<kind>[/<category>]/<lowercase-hyphen-slug>'."
            )
        return v

    @field_validator("tags")
    @classmethod
    def _validate_tags(cls, tags: list[str]) -> list[str]:
        seen: set[str] = set()
        for tag in tags:
            if not TAG_RE.match(tag):
                raise ValueError(f"Invalid tag {tag!r}: must be lowercase alphanumeric hyphen-separated")
            if tag in seen:
                raise ValueError(f"Duplicate tag {tag!r}")
            seen.add(tag)
        return tags

    def specs_dict(self) -> dict[str, Any]:
        """Return specs as a plain dictionary (overridden by record subclasses with specs)."""
        specs = getattr(self, "specs", None)
        if specs is None:
            return {}
        return specs.model_dump(exclude_none=True)

    def to_si(self) -> dict[str, Any]:
        """Convert this record's specs to pure SI units for printsim physics equations."""
        return specs_to_si(self.specs_dict())

    def extract_edges(self) -> list[tuple[str, str, str, dict[str, Any]]]:
        """Extract all directed knowledge-graph edges `(src_id, rel, dst_id, meta)`."""
        edges: list[tuple[str, str, str, dict[str, Any]]] = []
        for rel in self.relations:
            meta = {"notes": rel.notes} if rel.notes else {}
            edges.append((self.id, rel.rel, rel.target_id, meta))
        return edges
