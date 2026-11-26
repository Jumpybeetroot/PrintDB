"""Pydantic v2 models for materials (filaments, metals, composites)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from printdb.models.common import BaseRecord


class MaterialSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    material_class: Literal["filament", "metal", "composite", "polymer"]
    polymer_or_alloy: str = Field(min_length=1)
    density_g_per_cm3: float = Field(gt=0)
    tensile_modulus_mpa: float | None = Field(default=None, gt=0)
    flexural_modulus_mpa: float | None = Field(default=None, gt=0)
    shear_modulus_mpa: float | None = Field(default=None, gt=0)
    poissons_ratio: float | None = Field(default=None, gt=0, lt=0.5)
    yield_strength_mpa: float | None = Field(default=None, gt=0)
    creep_limit_n: float | None = Field(default=None, gt=0)
    damping_ratio: float | None = Field(default=None, ge=0, le=0.5)
    hd_temp_c: float | None = Field(default=None, gt=0)
    glass_transition_c: float | None = Field(default=None)
    melt_temp_c: float | None = Field(default=None, gt=0)
    print_temp_c: float | None = Field(default=None, gt=0)
    bed_temp_c: float | None = Field(default=None, ge=0)
    power_law_index_ratio: float | None = Field(default=None, gt=0, le=1.5)
    thermal_conductivity_w_per_mk: float | None = Field(default=None, gt=0)
    specific_heat_j_per_kgk: float | None = Field(default=None, gt=0)
    cte_um_per_mk: float | None = Field(default=None)


class MaterialRecord(BaseRecord):
    """Canonical material record stored under data/materials/."""

    record_type: Literal["material"] = "material"
    category: Literal["materials"] = "materials"
    specs: MaterialSpecs

    @model_validator(mode="after")
    def _check_id_prefix(self) -> MaterialRecord:
        if not self.id.startswith("materials/"):
            raise ValueError(f"Material id {self.id!r} must start with 'materials/'")
        return self
