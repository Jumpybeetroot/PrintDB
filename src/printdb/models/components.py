"""Pydantic v2 models for hardware components across all PrintDB categories."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from printdb.models.common import BaseRecord

ComponentCategory = Literal[
    "motors",
    "fans",
    "linear_rails",
    "belts",
    "pulleys",
    "hotends",
    "extruders",
    "sensors",
    "boards",
    "fasteners",
    "profiles",
    "z_drives",
    "bed_mounts",
    "drivers",
    "bearings",
    "nozzles",
    "heaters",
    "power_supplies",
]


class MotorSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    frame_size: Literal["NEMA8", "NEMA11", "NEMA14", "NEMA17", "NEMA23", "other"]
    body_length_mm: float | None = Field(default=None, gt=0)
    step_angle_deg: Literal[0.9, 1.8, 7.5]
    holding_torque_nm: float | None = Field(default=None, gt=0)
    rated_current_a: float | None = Field(default=None, gt=0)
    rated_voltage_v: float | None = Field(default=None, gt=0)
    phase_resistance_ohm: float | None = Field(default=None, gt=0)
    phase_inductance_mh: float | None = Field(default=None, gt=0)
    rotor_inertia_g_cm2: float | None = Field(default=None, gt=0)
    detent_torque_nm: float | None = Field(default=None, ge=0)
    max_temp_c: float | None = Field(default=None, ge=40)
    shaft_diameter_mm: float | None = Field(default=None, gt=0)
    shaft_length_mm: float | None = Field(default=None, gt=0)
    mass_g: float = Field(gt=0)


class FanSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    size_code: str = Field(min_length=2, description="Common size code, e.g. 5015, 4010, 4028")
    fan_type: Literal["axial", "blower"]
    dimensions_mm: list[float] | None = Field(default=None, min_length=3, max_length=3)
    voltage_v: float = Field(gt=0)
    rated_current_a: float | None = Field(default=None, gt=0)
    power_w: float | None = Field(default=None, gt=0)
    max_rpm: float | None = Field(default=None, gt=0)
    max_airflow_cfm: float | None = Field(default=None, gt=0)
    max_static_pressure_pa: float | None = Field(default=None, gt=0)
    bearing_type: str | None = None
    pwm_control: bool | None = None
    tach_output: bool | None = None
    noise_dba: float | None = Field(default=None, ge=0)
    mass_g: float = Field(gt=0)


class LinearRailSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    profile: Literal[
        "MGN7",
        "MGN9",
        "MGN12",
        "MGN15",
        "MGW7",
        "MGW9",
        "MGW12",
        "MGW15",
        "HGH15",
        "LM8UU",
        "LM10UU",
        "LM12UU",
        "other",
    ]
    carriage_type: Literal["C", "H", "CA", "UU", "other"]
    preload: Literal["Z0", "Z1", "ZF", "ZA", "ZB", "unknown"] = "unknown"
    rail_length_mm: float | None = Field(default=None, gt=0)
    rail_mass_g_per_m: float | None = Field(default=None, gt=0)
    carriage_mass_g: float = Field(gt=0)
    stack_height_mm: float | None = Field(default=None, gt=0)
    dynamic_load_n: float | None = Field(default=None, gt=0)
    static_load_n: float | None = Field(default=None, gt=0)
    ball_diameter_mm: float | None = Field(default=None, gt=0)
    roll_half_span_mm: float | None = Field(default=None, gt=0)
    ball_rows_count: int | None = Field(default=None, gt=0)
    effective_block_length_mm: float | None = Field(default=None, gt=0)
    seal_drag_n: float | None = Field(default=None, ge=0)
    mass_g: float | None = Field(default=None, gt=0, description="Total kit mass if rail_length_mm is fixed")


class BeltSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    profile: Literal["2GT", "2MGT", "3GT", "5GT", "MXL", "HTD3M", "AT3", "AT5", "other"]
    pitch_mm: float = Field(gt=0)
    width_mm: float = Field(gt=0)
    total_height_mm: float | None = Field(default=None, gt=0)
    tooth_height_mm: float | None = Field(default=None, gt=0)
    core_material: Literal["fiberglass", "steel", "aramid", "other"]
    body_material: str | None = None
    mass_g_per_m: float = Field(gt=0)
    tensile_stiffness_n_per_strain: float | None = Field(default=None, gt=0)
    dynamic_stiffening_ratio: float | None = Field(default=None, gt=0)
    tooth_stiffness_n_per_m_mm: float | None = Field(default=None, gt=0)
    min_pulley_diameter_mm: float | None = Field(default=None, gt=0)
    max_working_tension_n: float | None = Field(default=None, gt=0)
    breaking_strength_n: float | None = Field(default=None, gt=0)


class PulleySpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    pulley_type: Literal["toothed_pulley", "toothed_idler", "smooth_idler"]
    profile: Literal["2GT", "2MGT", "3GT", "5GT", "MXL", "HTD3M", "AT3", "AT5", "other"]
    teeth: int | None = Field(default=None, gt=0)
    belt_width_mm: float = Field(gt=0)
    bore_mm: float = Field(gt=0)
    pitch_diameter_mm: float | None = Field(default=None, gt=0)
    mass_g: float = Field(gt=0)
    inertia_g_cm2: float | None = Field(default=None, gt=0)


class HotendSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    max_temp_c: float = Field(gt=0)
    max_flow_mm3_per_s: float | None = Field(default=None, gt=0)
    heater_power_w: float | None = Field(default=None, gt=0)
    heater_voltage_v: float | None = Field(default=None, gt=0)
    thermistor_type: str | None = None
    nozzle_standard: str | None = None
    meltzone_length_mm: float | None = Field(default=None, gt=0)
    overall_length_mm: float | None = Field(default=None, gt=0)
    mount_pattern: str | None = None
    tip_stiffness_n_per_mm: float | None = Field(default=None, gt=0)
    block_mass_g: float | None = Field(default=None, gt=0)
    mass_g: float = Field(gt=0)


class ExtruderSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    drive_type: Literal["dual_gear", "planetary", "single_gear", "direct", "bowden"]
    gear_ratio: str = Field(min_length=1, description="Nominal ratio, e.g. '50:10' or '7.5:1'")
    filament_diameter_mm: float = Field(default=1.75, gt=0)
    max_push_force_n: float | None = Field(default=None, gt=0)
    mass_without_motor_g: float | None = Field(default=None, gt=0)
    mass_with_motor_g: float | None = Field(default=None, gt=0)
    default_motor_id: str | None = None


class SensorSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sensor_type: Literal[
        "probe",
        "thermistor",
        "rtd",
        "thermocouple",
        "accelerometer",
        "loadcell",
        "endstop",
        "filament_sensor",
        "other",
    ]
    interface: Literal["usb", "can", "spi", "i2c", "analog", "gpio", "other"]
    kalico_sensor_type: str | None = None
    nominal_resistance_ohm: float | None = Field(default=None, gt=0)
    beta_k: float | None = Field(default=None, gt=0)
    min_temp_c: float | None = None
    max_temp_c: float | None = None
    mass_g: float | None = Field(default=None, gt=0)


class BoardSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    board_type: Literal["mcu", "toolhead_board", "driver", "other"]
    mcu: str | None = None
    bus: Literal["usb", "can", "usb_can", "spi", "uart", "other"] | None = None
    onboard_driver: str | None = None
    onboard_accel: str | None = None
    mount_pattern: str | None = None
    mass_g: float | None = Field(default=None, gt=0)


class FastenerSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    standard: str = Field(min_length=1, description="e.g. DIN912, ISO7380, heatset-m3x5x4")
    thread: str = Field(min_length=2, description="e.g. M3, M5")
    length_mm: float = Field(gt=0)
    material: str = Field(min_length=1)
    mass_g: float = Field(gt=0)


class ProfileSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    profile_type: Literal["extrusion", "tube", "cnc_beam", "rail", "rod", "flat_bar", "other"]
    outer_width_mm: float = Field(gt=0)
    outer_height_mm: float = Field(gt=0)
    wall_thickness_mm: float | None = Field(default=None, gt=0)
    area_mm2: float = Field(gt=0)
    iy_mm4: float = Field(gt=0)
    iz_mm4: float = Field(gt=0)
    j_mm4: float = Field(gt=0)
    mass_g_per_m: float | None = Field(default=None, gt=0)
    default_material_id: str | None = None


class ZDriveSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    drive_kind: Literal["leadscrew", "ballscrew", "belted_z", "other"]
    lead_mm: float | None = Field(default=None, gt=0)
    diameter_mm: float | None = Field(default=None, gt=0)
    root_area_mm2: float | None = Field(default=None, gt=0)
    nut_stiffness_n_per_um: float | None = Field(default=None, gt=0)
    thrust_stiffness_n_per_um: float | None = Field(default=None, gt=0)
    drive_stiffness_n_per_um: float | None = Field(default=None, gt=0)
    backlash_um: float | None = Field(default=None, ge=0)
    mass_g_per_m: float | None = Field(default=None, gt=0)


class BedMountSpecs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    mount_points_count: int = Field(gt=0)
    kinematic_type: Literal["kinematic", "semi_kinematic", "rigid", "compliant"]
    axial_stiffness_n_per_mm: float = Field(gt=0)
    lateral_stiffness_n_per_mm: float = Field(gt=0)
    thermal_restraint_n_per_mm: float = Field(ge=0)
    standoff_height_mm: float = Field(gt=0)
    damping_delta_ratio: float | None = Field(default=None)


class DriverSpecs(BaseModel):
    """Stepper driver IC or plug-in driver module (electrical limits for loss and current models)."""

    model_config = ConfigDict(extra="forbid")

    driver_ic: str = Field(min_length=1, description="Driver chip, e.g. TMC2209, TMC5160")
    package_type: Literal["ic", "module", "external"]
    control_interface: Literal["uart", "spi", "step_dir", "standalone", "other"]
    integrated_mosfets: bool | None = None
    supply_voltage_min_v: float | None = Field(default=None, gt=0)
    supply_voltage_max_v: float | None = Field(default=None, gt=0)
    max_rms_current_a: float | None = Field(default=None, gt=0)
    peak_current_a: float | None = Field(default=None, gt=0)
    rds_on_hs_ohm: float | None = Field(default=None, gt=0, description="High-side FET on-resistance at 25 C")
    rds_on_ls_ohm: float | None = Field(default=None, gt=0, description="Low-side FET on-resistance at 25 C")
    sense_resistor_ohm: float | None = Field(default=None, gt=0)
    max_microsteps_count: int | None = Field(default=None, gt=0)
    stealthchop: bool | None = None
    spreadcycle: bool | None = None
    stall_detection: str | None = Field(default=None, description="e.g. StallGuard2, StallGuard4")
    kalico_config_section: str | None = Field(default=None, description="Klipper/Kalico config section, e.g. tmc2209")
    mass_g: float | None = Field(default=None, gt=0)


class BearingSpecs(BaseModel):
    """Rotary rolling-element bearing (idlers, pulley shafts, extruder gears)."""

    model_config = ConfigDict(extra="forbid")

    bearing_type: Literal[
        "deep_groove", "flanged_deep_groove", "angular_contact", "thrust", "needle", "spherical_plain", "other"
    ]
    designation: str = Field(min_length=1, description="Basic designation, e.g. 625-2Z, F695ZZ, MR85ZZ")
    bore_mm: float = Field(gt=0)
    outer_diameter_mm: float = Field(gt=0)
    width_mm: float = Field(gt=0)
    flange_diameter_mm: float | None = Field(default=None, gt=0)
    dynamic_load_n: float | None = Field(default=None, gt=0)
    static_load_n: float | None = Field(default=None, gt=0)
    limiting_speed_rpm: float | None = Field(default=None, gt=0)
    radial_stiffness_n_per_um: float | None = Field(default=None, gt=0)
    seal_type: str | None = None
    mass_g: float | None = Field(default=None, gt=0)


class NozzleSpecs(BaseModel):
    """Hotend nozzle geometry and material (feeds nozzle pressure-drop and wear models)."""

    model_config = ConfigDict(extra="forbid")

    nozzle_standard: str = Field(min_length=1, description="e.g. V6, Volcano, Revo, MK8, Bambu")
    orifice_diameter_mm: float = Field(gt=0)
    material: str = Field(min_length=1, description="e.g. brass, hardened_steel, tungsten_carbide_tip")
    material_id: str | None = Field(default=None, description="Optional materials/<slug> for a made_of edge")
    land_length_mm: float | None = Field(default=None, gt=0, description="Length of the straight orifice bore")
    inlet_diameter_mm: float | None = Field(default=None, gt=0)
    cone_angle_deg: float | None = Field(default=None, gt=0, lt=180, description="Included angle of the inlet cone")
    overall_length_mm: float | None = Field(default=None, gt=0)
    thread: str | None = None
    max_temp_c: float | None = Field(default=None, gt=0)
    mass_g: float | None = Field(default=None, gt=0)


class HeaterSpecs(BaseModel):
    """Resistive heating element: hotend cartridge, bed mat, or chamber heater."""

    model_config = ConfigDict(extra="forbid")

    heater_type: Literal[
        "cartridge", "ptc_ceramic", "silicone_mat", "polyimide_film", "ptc_fan_heater", "other"
    ]
    voltage_v: float = Field(gt=0)
    power_w: float = Field(gt=0)
    ac_powered: bool | None = None
    resistance_ohm: float | None = Field(default=None, gt=0)
    diameter_mm: float | None = Field(default=None, gt=0)
    length_mm: float | None = Field(default=None, gt=0)
    dimensions_mm: list[float] | None = Field(default=None, min_length=2, max_length=3)
    max_temp_c: float | None = Field(default=None, gt=0)
    mass_g: float | None = Field(default=None, gt=0)


class PowerSupplySpecs(BaseModel):
    """AC-DC power supply unit for the printer DC bus."""

    model_config = ConfigDict(extra="forbid")

    output_voltage_v: float = Field(gt=0)
    rated_current_a: float = Field(gt=0)
    rated_power_w: float = Field(gt=0)
    efficiency_pct: float | None = Field(default=None, gt=0, le=100)
    input_voltage_min_v: float | None = Field(default=None, gt=0)
    input_voltage_max_v: float | None = Field(default=None, gt=0)
    output_adjust_min_v: float | None = Field(default=None, gt=0)
    output_adjust_max_v: float | None = Field(default=None, gt=0)
    fanless: bool | None = None
    full_load_max_ambient_c: float | None = Field(default=None, description="Ambient above which output derates")
    dimensions_mm: list[float] | None = Field(default=None, min_length=3, max_length=3)
    mass_g: float | None = Field(default=None, gt=0)


CATEGORY_SPEC_MODELS: dict[str, type[BaseModel]] = {
    "motors": MotorSpecs,
    "fans": FanSpecs,
    "linear_rails": LinearRailSpecs,
    "belts": BeltSpecs,
    "pulleys": PulleySpecs,
    "hotends": HotendSpecs,
    "extruders": ExtruderSpecs,
    "sensors": SensorSpecs,
    "boards": BoardSpecs,
    "fasteners": FastenerSpecs,
    "profiles": ProfileSpecs,
    "z_drives": ZDriveSpecs,
    "bed_mounts": BedMountSpecs,
    "drivers": DriverSpecs,
    "bearings": BearingSpecs,
    "nozzles": NozzleSpecs,
    "heaters": HeaterSpecs,
    "power_supplies": PowerSupplySpecs,
}

AnyComponentSpecs = (
    MotorSpecs
    | FanSpecs
    | LinearRailSpecs
    | BeltSpecs
    | PulleySpecs
    | HotendSpecs
    | ExtruderSpecs
    | SensorSpecs
    | BoardSpecs
    | FastenerSpecs
    | ProfileSpecs
    | ZDriveSpecs
    | BedMountSpecs
    | DriverSpecs
    | BearingSpecs
    | NozzleSpecs
    | HeaterSpecs
    | PowerSupplySpecs
)


class ComponentRecord(BaseRecord):
    """Canonical hardware component record stored under data/components/<category>/."""

    record_type: Literal["component"] = "component"
    category: ComponentCategory
    specs: AnyComponentSpecs

    @model_validator(mode="before")
    @classmethod
    def _coerce_category_specs(cls, data: Any) -> Any:
        if isinstance(data, dict):
            cat = data.get("category")
            raw_specs = data.get("specs")
            spec_cls = CATEGORY_SPEC_MODELS.get(cat)
            if spec_cls is not None and isinstance(raw_specs, dict):
                data = dict(data)
                data["specs"] = spec_cls.model_validate(raw_specs)
        return data

    @model_validator(mode="after")
    def _check_id_matches_category(self) -> ComponentRecord:
        expected_prefix = f"components/{self.category}/"
        if not self.id.startswith(expected_prefix):
            raise ValueError(f"Component id {self.id!r} must start with {expected_prefix!r}")
        expected_cls = CATEGORY_SPEC_MODELS[self.category]
        if not isinstance(self.specs, expected_cls):
            raise ValueError(
                f"Category {self.category!r} requires {expected_cls.__name__}, got {type(self.specs).__name__}"
            )
        return self

    def extract_edges(self) -> list[tuple[str, str, str, dict[str, Any]]]:
        edges = super().extract_edges()
        if isinstance(self.specs, ExtruderSpecs) and self.specs.default_motor_id:
            edges.append((self.id, "default_motor", self.specs.default_motor_id, {}))
        if isinstance(self.specs, ProfileSpecs) and self.specs.default_material_id:
            edges.append((self.id, "made_of", self.specs.default_material_id, {}))
        if isinstance(self.specs, NozzleSpecs) and self.specs.material_id:
            edges.append((self.id, "made_of", self.specs.material_id, {}))
        return edges
