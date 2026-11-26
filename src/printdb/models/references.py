"""Pydantic v2 models for Markdown + YAML frontmatter physics & math references."""

from __future__ import annotations

import datetime as dt
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from printdb.models.common import (
    RECORD_ID_RE,
    TAG_RE,
    GraphRelation,
    SourceRef,
    VerificationTier,
)

ReferenceDomain = Literal[
    "kinematics",
    "dynamics",
    "electromechanical",
    "thermal",
    "fluid_cooling",
    "materials_mechanics",
    "numerical_methods",
    "metrology",
]


class VariableDef(BaseModel):
    model_config = ConfigDict(extra="forbid")

    symbol: str = Field(min_length=1)
    unit: str = Field(min_length=1)
    description: str = Field(min_length=1)


class ReferenceRecord(BaseModel):
    """Physics & math reference parsed from Markdown with YAML frontmatter."""

    model_config = ConfigDict(extra="forbid")

    id: str
    schema_version: int = Field(default=1, ge=1)
    record_type: Literal["reference"] = "reference"
    domain: ReferenceDomain
    title: str = Field(min_length=1)
    summary: str = Field(min_length=1)
    tags: list[str] = Field(default_factory=list)
    verification: VerificationTier
    used_by: list[str] = Field(default_factory=list)
    variables: list[VariableDef] = Field(default_factory=list)
    constants: dict[str, Any] = Field(default_factory=dict)
    related_ids: list[str] = Field(default_factory=list)
    relations: list[GraphRelation] = Field(default_factory=list)
    sources: list[SourceRef] = Field(min_length=1)
    updated: dt.date
    body: str = Field(default="", description="Markdown body following the YAML frontmatter")

    @property
    def name(self) -> str:
        return self.title

    @property
    def category(self) -> str:
        return self.domain

    @field_validator("id")
    @classmethod
    def _validate_id(cls, v: str) -> str:
        if not RECORD_ID_RE.match(v):
            raise ValueError(f"Invalid reference id {v!r}")
        return v

    @field_validator("tags")
    @classmethod
    def _validate_tags(cls, tags: list[str]) -> list[str]:
        seen: set[str] = set()
        for tag in tags:
            if not TAG_RE.match(tag):
                raise ValueError(f"Invalid tag {tag!r}")
            if tag in seen:
                raise ValueError(f"Duplicate tag {tag!r}")
            seen.add(tag)
        return tags

    @field_validator("related_ids")
    @classmethod
    def _validate_related_ids(cls, ids: list[str]) -> list[str]:
        for rid in ids:
            if not RECORD_ID_RE.match(rid):
                raise ValueError(f"Invalid related_id {rid!r}")
        return ids

    @model_validator(mode="after")
    def _check_id_matches_domain(self) -> ReferenceRecord:
        expected_prefix = f"references/{self.domain}/"
        if not self.id.startswith(expected_prefix):
            raise ValueError(f"Reference id {self.id!r} must start with {expected_prefix!r}")
        return self

    def specs_dict(self) -> dict[str, Any]:
        return dict(self.constants)

    def to_si(self) -> dict[str, Any]:
        return dict(self.constants)

    def extract_edges(self) -> list[tuple[str, str, str, dict[str, Any]]]:
        edges: list[tuple[str, str, str, dict[str, Any]]] = []
        for rel in self.relations:
            meta = {"notes": rel.notes} if rel.notes else {}
            edges.append((self.id, rel.rel, rel.target_id, meta))
        for rid in self.related_ids:
            edges.append((self.id, "related_to", rid, {}))
        return edges
