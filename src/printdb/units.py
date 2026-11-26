"""Canonical PrintDB unit suffixes, validation, and lossless SI conversions."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class UnitSpec:
    suffix: str
    si_suffix: str
    scale: float
    offset: float = 0.0
    unit_label: str = ""

    def to_si(self, value: float) -> float:
        return value * self.scale + self.offset


# Canonical YAML suffix -> SI target suffix and affine conversion (value * scale + offset)
UNIT_SPECS: tuple[UnitSpec, ...] = (
    UnitSpec("_g_per_cm3", "_kg_per_m3", 1e3, 0.0, "g/cm^3"),
    UnitSpec("_g_per_m", "_kg_per_m", 1e-3, 0.0, "g/m"),
    UnitSpec("_g_cm2", "_kg_m2", 1e-7, 0.0, "g*cm^2"),
    UnitSpec("_g", "_kg", 1e-3, 0.0, "g"),
    UnitSpec("_mm3_per_s", "_m3_per_s", 1e-9, 0.0, "mm^3/s"),
    UnitSpec("_mm_per_s2", "_m_per_s2", 1e-3, 0.0, "mm/s^2"),
    UnitSpec("_mm_per_s", "_m_per_s", 1e-3, 0.0, "mm/s"),
    UnitSpec("_mm4", "_m4", 1e-12, 0.0, "mm^4"),
    UnitSpec("_mm2", "_m2", 1e-6, 0.0, "mm^2"),
    UnitSpec("_mm", "_m", 1e-3, 0.0, "mm"),
    UnitSpec("_n_per_strain", "_n", 1.0, 0.0, "N"),
    UnitSpec("_n_per_m_mm", "_n_per_m2", 1e3, 0.0, "N/(m*mm)"),
    UnitSpec("_n_per_um", "_n_per_m", 1e6, 0.0, "N/um"),
    UnitSpec("_n_per_mm", "_n_per_m", 1e3, 0.0, "N/mm"),
    UnitSpec("_nm", "_nm", 1.0, 0.0, "N*m"),
    UnitSpec("_n", "_n", 1.0, 0.0, "N"),
    UnitSpec("_mpa", "_pa", 1e6, 0.0, "MPa"),
    UnitSpec("_pa", "_pa", 1.0, 0.0, "Pa"),
    UnitSpec("_v", "_v", 1.0, 0.0, "V"),
    UnitSpec("_a", "_a", 1.0, 0.0, "A"),
    UnitSpec("_ohm", "_ohm", 1.0, 0.0, "ohm"),
    UnitSpec("_mh", "_h", 1e-3, 0.0, "mH"),
    UnitSpec("_w_per_mk", "_w_per_mk", 1.0, 0.0, "W/(m*K)"),
    UnitSpec("_j_per_kgk", "_j_per_kgk", 1.0, 0.0, "J/(kg*K)"),
    UnitSpec("_um_per_mk", "_per_k", 1e-6, 0.0, "um/(m*K)"),
    UnitSpec("_um", "_m", 1e-6, 0.0, "um"),
    UnitSpec("_w", "_w", 1.0, 0.0, "W"),
    UnitSpec("_c", "_k", 1.0, 273.15, "degC"),
    UnitSpec("_k", "_k", 1.0, 0.0, "K"),
    UnitSpec("_cfm", "_m3_per_s", 4.719474e-4, 0.0, "CFM"),
    UnitSpec("_rpm", "_rad_per_s", 2.0 * math.pi / 60.0, 0.0, "RPM"),
    UnitSpec("_hz", "_hz", 1.0, 0.0, "Hz"),
    UnitSpec("_deg", "_rad", math.pi / 180.0, 0.0, "deg"),
    UnitSpec("_dba", "_dba", 1.0, 0.0, "dBA"),
    UnitSpec("_j_per_kg", "_j_per_kg", 1.0, 0.0, "J/kg"),
    UnitSpec("_pa_s", "_pa_s", 1.0, 0.0, "Pa*s"),
    UnitSpec("_ohm_m", "_ohm_m", 1.0, 0.0, "ohm*m"),
    UnitSpec("_k_per_pa", "_k_per_pa", 1.0, 0.0, "K/Pa"),
    UnitSpec("_m3_per_kgk", "_m3_per_kgk", 1.0, 0.0, "m^3/(kg*K)"),
    UnitSpec("_m3_per_kg", "_m3_per_kg", 1.0, 0.0, "m^3/kg"),
    UnitSpec("_per_pa", "_per_pa", 1.0, 0.0, "1/Pa"),
    UnitSpec("_per_k", "_per_k", 1.0, 0.0, "1/K"),
)

# Longest suffix first so e.g. _g_per_cm3 matches before _g, _mm_per_s2 before _mm
_SORTED_SPECS: tuple[UnitSpec, ...] = tuple(
    sorted(UNIT_SPECS, key=lambda u: len(u.suffix), reverse=True)
)

# Dimensionless suffixes and explicit count/ratio keys allowed on numeric fields
DIMENSIONLESS_SUFFIXES: tuple[str, ...] = ("_pct", "_count", "_ratio")
DIMENSIONLESS_KEYS: frozenset[str] = frozenset(
    {
        "schema_version",
        "teeth",
        "walls",
        "qty",
        "steps_per_rev",
        "poles",
        "microsteps",
    }
)


def match_unit(field_name: str) -> UnitSpec | None:
    """Return the canonical UnitSpec matching `field_name`, or None if unmatched."""
    for spec in _SORTED_SPECS:
        if field_name.endswith(spec.suffix):
            return spec
    return None


def is_valid_numeric_key(field_name: str) -> bool:
    """Check whether a numeric field name uses a canonical unit suffix or allowed dimensionless name."""
    if field_name in DIMENSIONLESS_KEYS:
        return True
    if any(field_name.endswith(s) for s in DIMENSIONLESS_SUFFIXES):
        return True
    return match_unit(field_name) is not None


def convert_key_value_to_si(key: str, value: Any) -> tuple[str, Any]:
    """Convert a single canonical key/value pair into SI units when applicable."""
    if value is None or isinstance(value, bool):
        return key, value

    spec = match_unit(key)
    if spec is None:
        return key, value

    si_key = key[: -len(spec.suffix)] + spec.si_suffix
    if isinstance(value, (int, float)):
        return si_key, spec.to_si(float(value))
    if isinstance(value, list) and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in value):
        return si_key, [spec.to_si(float(v)) for v in value]
    return key, value


def specs_to_si(specs: dict[str, Any]) -> dict[str, Any]:
    """Convert a dictionary of canonical PrintDB specs to pure SI units."""
    out: dict[str, Any] = {}
    for key, value in specs.items():
        if isinstance(value, dict):
            out[key] = specs_to_si(value)
        else:
            si_key, si_val = convert_key_value_to_si(key, value)
            out[si_key] = si_val
    return out
