"""Pydantic v2 models for materials (filaments, metals, composites)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from printdb.models.common import BaseRecord


class CrossWlfParams(BaseModel):
    """Cross-WLF melt viscosity coefficients (see references/fluid_cooling/melt-viscosity-cross-wlf-carreau-yasuda)."""

    model_config = ConfigDict(extra="forbid")

    n_ratio: float = Field(ge=0, lt=1, description="Power-law index n")
    tau_star_pa: float = Field(gt=0, description="Critical shear stress at the Newtonian/shear-thinning transition")
    d1_pa_s: float = Field(gt=0, description="Zero-shear viscosity at the reference temperature D2")
    d2_k: float = Field(gt=0, description="Reference temperature D2 (absolute, usually Tg)")
    d3_k_per_pa: float = Field(default=0.0, ge=0, description="Pressure shift of the reference temperature")
    a1_ratio: float = Field(gt=0, description="WLF constant A1")
    a3_k: float = Field(gt=0, description="WLF constant A3 (A2 at zero pressure)")


class TaitPvtParams(BaseModel):
    """Two-domain Tait pvT coefficients (see references/thermal/thermal-properties-vs-temperature-pvt)."""

    model_config = ConfigDict(extra="forbid")

    b5_k: float = Field(gt=0, description="Transition temperature at zero pressure (absolute)")
    b6_k_per_pa: float = Field(ge=0, description="Pressure shift of the transition temperature")
    b1m_m3_per_kg: float = Field(gt=0)
    b2m_m3_per_kgk: float = Field(gt=0)
    b3m_pa: float = Field(gt=0)
    b4m_per_k: float = Field(gt=0)
    b1s_m3_per_kg: float = Field(gt=0)
    b2s_m3_per_kgk: float = Field(gt=0)
    b3s_pa: float = Field(gt=0)
    b4s_per_k: float = Field(gt=0)
    b7_m3_per_kg: float = Field(default=0.0, ge=0, description="Crystallisation step volume (0 for amorphous)")
    b8_per_k: float = Field(default=0.0, ge=0)
    b9_per_pa: float = Field(default=0.0, ge=0)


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
    tensile_strength_mpa: float | None = Field(default=None, gt=0, description="Ultimate tensile strength (XY for filaments)")
    z_tensile_strength_mpa: float | None = Field(default=None, gt=0, description="Printed interlayer (Z) tensile strength")
    z_tensile_modulus_mpa: float | None = Field(
        default=None,
        gt=0,
        description="Printed interlayer (Z) tensile modulus, from the same test series as tensile_modulus_mpa",
    )
    z_modulus_ratio: float | None = Field(
        default=None,
        gt=0,
        le=1.5,
        description=(
            "Representative printed Z / X-Y tensile modulus ratio for a generic grade; "
            "cite the datasheets it is taken from in sources"
        ),
    )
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
    emissivity_ratio: float | None = Field(default=None, gt=0, le=1, description="Total hemispherical emissivity; state the surface finish in notes")
    latent_heat_j_per_kg: float | None = Field(default=None, gt=0, description="Heat of fusion of the crystalline fraction as tested")
    crystallinity_pct: float | None = Field(default=None, ge=0, le=100)
    water_absorption_pct: float | None = Field(default=None, ge=0, le=100, description="Mass gain; state method and conditions in notes")
    electrical_resistivity_ohm_m: float | None = Field(default=None, gt=0)
    cross_wlf: CrossWlfParams | None = None
    tait_pvt: TaitPvtParams | None = None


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
