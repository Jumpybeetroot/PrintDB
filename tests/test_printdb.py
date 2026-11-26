"""End-to-end test suite for PrintDB models, schemas, units, validation, SQLite/FTS5/graph, and overlays."""

from __future__ import annotations

import json
import math
import shutil
from pathlib import Path

import pytest

import printdb
from printdb.cli import main as cli_main
from printdb.db import build_index, open_db
from printdb.paths import resolve_paths
from printdb.schema_export import check_schemas_in_sync, export_schemas
from printdb.units import is_valid_numeric_key, specs_to_si
from printdb.validator import lint_repo, validate_repo

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_units_conversion_to_si() -> None:
    raw = {
        "mass_g": 350.0,
        "body_length_mm": 48.0,
        "step_angle_deg": 1.8,
        "phase_inductance_mh": 1.5,
        "rotor_inertia_g_cm2": 84.5,
        "max_temp_c": 130.0,
        "max_airflow_cfm": 5.36,
        "max_rpm": 6000.0,
        "density_g_per_cm3": 2.7,
        "tensile_modulus_mpa": 68900.0,
        "cte_um_per_mk": 23.6,
        "dimensions_mm": [50.0, 50.0, 15.0],
        "frame_size": "NEMA17",
    }
    si = specs_to_si(raw)

    assert math.isclose(si["mass_kg"], 0.35, rel_tol=1e-9)
    assert math.isclose(si["body_length_m"], 0.048, rel_tol=1e-9)
    assert math.isclose(si["step_angle_rad"], math.radians(1.8), rel_tol=1e-9)
    assert math.isclose(si["phase_inductance_h"], 0.0015, rel_tol=1e-9)
    assert math.isclose(si["rotor_inertia_kg_m2"], 8.45e-6, rel_tol=1e-9)
    assert math.isclose(si["max_temp_k"], 403.15, rel_tol=1e-9)
    assert math.isclose(si["max_airflow_m3_per_s"], 5.36 * 4.719474e-4, rel_tol=1e-9)
    assert math.isclose(si["max_rpm_rad_per_s"] if "max_rpm_rad_per_s" in si else si["max_rad_per_s"], 6000.0 * 2 * math.pi / 60.0, rel_tol=1e-9)
    assert math.isclose(si["density_kg_per_m3"], 2700.0, rel_tol=1e-9)
    assert math.isclose(si["tensile_modulus_pa"], 6.89e10, rel_tol=1e-9)
    assert math.isclose(si["cte_per_k"], 23.6e-6, rel_tol=1e-9)
    assert si["dimensions_m"] == [0.05, 0.05, 0.015]
    assert si["frame_size"] == "NEMA17"

    assert is_valid_numeric_key("mass_g")
    assert is_valid_numeric_key("teeth")
    assert not is_valid_numeric_key("weight")


def test_repo_validation_and_lint_pass() -> None:
    paths = resolve_paths(REPO_ROOT)
    report, records = validate_repo(paths, include_local=False)
    assert report.ok, f"Validation failed: {[i.to_dict() for i in report.errors]}"
    assert len(records) >= 15

    # Exported schemas must stay in sync with Pydantic v2 models
    assert check_schemas_in_sync(paths.schemas_dir) == []

    lint = lint_repo(paths, include_local=False)
    assert lint.ok, f"Lint errors: {[i.to_dict() for i in lint.errors]}"
    # `unverified_community_record` is an advisory: `unverified` is a legitimate tier for records whose
    # constants have no traceable source yet. Every other lint warning still fails the suite.
    unexpected = [i for i in lint.warnings if i.code != "unverified_community_record"]
    assert unexpected == [], f"Unexpected lint warnings: {[i.to_dict() for i in unexpected]}"


def test_build_search_graph_bom_and_curves(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    build_dir = tmp_path / "build"
    local_dir = tmp_path / "local"
    monkeypatch.setenv("PRINTDB_BUILD_DIR", str(build_dir))
    monkeypatch.setenv("PRINTDB_LOCAL_DIR", str(local_dir))

    paths = resolve_paths(REPO_ROOT)
    stats = build_index(paths, include_local=True)
    assert stats.records_indexed >= 15
    assert stats.edges_indexed >= 10
    assert stats.curves_indexed >= 1
    assert paths.sqlite_path.is_file()
    assert paths.catalog_path.is_file()
    assert paths.index_md_path.is_file()
    assert "components/motors/ldo-42sth48-2504ac" in paths.index_md_path.read_text(encoding="utf-8")

    with printdb.open(REPO_ROOT) as db:
        # FTS5 search (resilient as catalog grows)
        fans = db.search("5015 24v", category="fans")
        assert "components/fans/gdstime-gdb5015-24v-dual-ball" in [f.id for f in fans]

        # Structured numeric filtering + SI conversion (resilient as catalog grows)
        motors = db.search(
            category="motors",
            where="mass_g <= 400 and holding_torque_nm >= 0.5",
            sort="holding_torque_nm:desc",
        )
        motor_ids = [m.id for m in motors]
        assert "components/motors/moons-ms17hd6p420i-04" in motor_ids
        assert "components/motors/ldo-42sth48-2504ac" in motor_ids
        assert motor_ids.index("components/motors/moons-ms17hd6p420i-04") < motor_ids.index(
            "components/motors/ldo-42sth48-2504ac"
        )
        ldo = db.get("components/motors/ldo-42sth48-2504ac")
        si = ldo.to_si()
        assert math.isclose(si["mass_kg"], 0.35, rel_tol=1e-9)
        assert math.isclose(si["rotor_inertia_kg_m2"], 8.45e-6, rel_tol=1e-9)

        # Physics reference full-text search (matches markdown body prose)
        refs = db.search("Steinhart-Hart MPC", record_type="reference")
        assert any(r.id == "references/thermal/hotend-lumped-thermal-model" for r in refs)

        # Graph traversal (reverse backlinks: which assemblies use the pancake motor?)
        incoming = db.neighbors(
            "components/motors/ldo-36sth20-1004ahg",
            rel="uses_component",
            direction="in",
        )
        assert any(n["id"] == "assemblies/toolheads/voron-stealthburner-cw2-revo-baseline" for n in incoming)

        # Graph traversal (forward: physics references governing the LDO 2504AC motor)
        physics = db.neighbors(
            "components/motors/ldo-42sth48-2504ac",
            rel="governed_by",
            direction="out",
        )
        assert {n["id"] for n in physics} == {
            "references/electromechanical/stepper-torque-bemf",
            "references/kinematics/corexy-motion",
        }

        # BOM resolution & mass reconciliation
        bom = db.resolve_bom("assemblies/toolheads/voron-stealthburner-cw2-revo-baseline")
        assert bom["mass_summary"]["delta_g"] == 0.0
        assert bom["mass_summary"]["dressed_mass_g"] == 382.0

        # Curve CSV loading
        sensor = db.get("components/sensors/atc-semitec-104nt-4")
        rows = sensor.load_curve("rt")
        assert len(rows) == 3
        assert rows[0]["temp_c"] == 25.0
        assert rows[0]["resistance_ohm"] == 100000.0


def test_local_overlay_and_auto_rebuild_and_promote(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Copy repo data/schemas into an isolated temp workspace to test local overlay + promote safely
    work = tmp_path / "repo"
    shutil.copytree(REPO_ROOT / "data", work / "data")
    shutil.copytree(REPO_ROOT / "schemas", work / "schemas")
    monkeypatch.delenv("PRINTDB_BUILD_DIR", raising=False)
    monkeypatch.delenv("PRINTDB_LOCAL_DIR", raising=False)

    # First open auto-builds community index
    with open_db(work) as db:
        baseline = len(db.search(category="fasteners", limit=1000))
        with pytest.raises(KeyError):
            db.get("components/fasteners/overlay-test-din912-m3x8-steel")

    # Drop a personal measured fastener into local/ -> next open auto-rebuilds!
    local_file = work / "local" / "components" / "fasteners" / "overlay-test-din912-m3x8-steel.yaml"
    local_file.parent.mkdir(parents=True, exist_ok=True)
    local_file.write_text(
        """id: components/fasteners/overlay-test-din912-m3x8-steel
schema_version: 1
record_type: component
category: fasteners
name: Generic DIN 912 M3x8 Socket Head Cap Screw (Steel)
manufacturer: Generic
tags:
  - m3
  - fastener
verification: measured
specs:
  standard: DIN912
  thread: M3
  length_mm: 8.0
  material: alloy_steel
  mass_g: 0.72
sources:
  - type: measurement
    title: Bench scale average of 20x DIN912 M3x8 black oxide screws
    accessed: "2026-11-26"
updated: "2026-11-26"
""",
        encoding="utf-8",
    )

    with open_db(work) as db:
        fasteners = db.search(category="fasteners", limit=1000)
        assert len(fasteners) == baseline + 1
        assert db.get("components/fasteners/overlay-test-din912-m3x8-steel").origin == "local"
        community = db.search(category="fasteners", community_only=True, limit=1000)
        assert len(community) == baseline
        assert all(f.origin == "community" for f in community)

    # Promote via CLI -> moves to data/ and validates cleanly
    rc = cli_main(["--root", str(work), "promote", "components/fasteners/overlay-test-din912-m3x8-steel"])
    assert rc == 0
    assert not local_file.exists()
    assert (work / "data" / "components" / "fasteners" / "overlay-test-din912-m3x8-steel.yaml").is_file()

    with open_db(work) as db:
        promoted = db.get("components/fasteners/overlay-test-din912-m3x8-steel")
        assert promoted.origin == "community"


def test_cli_json_outputs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv("PRINTDB_BUILD_DIR", str(tmp_path / "build"))
    monkeypatch.setenv("PRINTDB_LOCAL_DIR", str(tmp_path / "local"))

    assert cli_main(["--root", str(REPO_ROOT), "build", "--json"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["records_indexed"] >= 15

    assert cli_main(["--root", str(REPO_ROOT), "get", "components/motors/ldo-42sth48-2504ac", "--si", "--json"]) == 0
    got = json.loads(capsys.readouterr().out)
    assert math.isclose(got["specs_si"]["mass_kg"], 0.35, rel_tol=1e-9)


def test_mcp_server_instantiates() -> None:
    pytest.importorskip("mcp")
    from printdb.mcp_server import create_mcp_server

    server = create_mcp_server(REPO_ROOT)
    assert server.name == "PrintDB"


def test_kalico_exporters(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv("PRINTDB_BUILD_DIR", str(tmp_path / "build"))
    monkeypatch.setenv("PRINTDB_LOCAL_DIR", str(tmp_path / "local"))

    # Motor export (TMC5160)
    rc = cli_main(
        [
            "--root",
            str(REPO_ROOT),
            "export",
            "kalico",
            "components/motors/ldo-42sth48-2804ah",
            "--section",
            "stepper_y",
            "--driver",
            "tmc5160",
        ]
    )
    assert rc == 0
    motor_cfg = capsys.readouterr().out
    assert "[stepper_y]" in motor_cfg
    assert "full_steps_per_rotation: 200" in motor_cfg
    assert "[tmc5160 stepper_y]" in motor_cfg
    assert "L=0.6 mH" in motor_cfg

    # Thermistor export (includes built-in sensor_type + 3-point curve comments)
    rc = cli_main(["--root", str(REPO_ROOT), "export", "kalico", "components/sensors/atc-semitec-104nt-4"])
    assert rc == 0
    sensor_cfg = capsys.readouterr().out
    assert "sensor_type: ATC Semitec 104NT-4-R025H42G" in sensor_cfg
    assert "temperature1: 25.0" in sensor_cfg

    # Dense R-T curves: calibration points are the rows nearest 25 / 150 / 250 C, not the curve ends
    rc = cli_main(["--root", str(REPO_ROOT), "export", "kalico", "components/sensors/epcos-b57560g104f"])
    assert rc == 0
    dense_cfg = capsys.readouterr().out
    assert "# temperature1: 25.0" in dense_cfg
    assert "# temperature2: 150.0" in dense_cfg
    assert "# temperature3: 250.0" in dense_cfg
    assert "-55.0" not in dense_cfg

    # Non-thermistor sensors without a mass do not print "Mass: None g"
    rc = cli_main(["--root", str(REPO_ROOT), "export", "kalico", "components/sensors/maxim-max31855k"])
    assert rc == 0
    tc_cfg = capsys.readouterr().out
    assert "None" not in tc_cfg
    assert "Type: thermocouple" in tc_cfg

    # RTD export (platinum sensors use built-in types; no Steinhart-Hart block)
    rc = cli_main(["--root", str(REPO_ROOT), "export", "kalico", "components/sensors/generic-pt1000-cartridge"])
    assert rc == 0
    rtd_cfg = capsys.readouterr().out
    assert "sensor_type: PT1000" in rtd_cfg
    assert "[thermistor" not in rtd_cfg
    rc = cli_main(["--root", str(REPO_ROOT), "export", "kalico", "components/sensors/generic-pt100-cartridge"])
    assert rc == 0
    rtd_cfg = capsys.readouterr().out
    assert "sensor_type: MAX31865" in rtd_cfg
    assert "rtd_nominal_r: 100" in rtd_cfg

    # Filament material export for Kalico MPC (converts J/(kg*K) -> J/(g*K))
    rc = cli_main(["--root", str(REPO_ROOT), "export", "kalico", "materials/generic-pla"])
    assert rc == 0
    mat_cfg = capsys.readouterr().out
    assert "control: mpc" in mat_cfg
    assert "filament_density: 1.24" in mat_cfg
    assert "filament_heat_capacity: 1.800" in mat_cfg


def test_new_component_categories_material_blocks_and_units() -> None:
    from printdb.models import parse_record
    from printdb.units import is_valid_numeric_key
    from printdb.validator import CURVE_REQUIRED_COLUMNS

    base = {
        "schema_version": 1,
        "record_type": "component",
        "name": "Test part",
        "verification": "datasheet",
        "sources": [{"type": "datasheet", "title": "Test datasheet", "url": "https://example.com/ds"}],
        "updated": "2026-11-26",
    }
    cases = {
        "drivers": {"driver_ic": "TMC0000", "package_type": "ic", "control_interface": "uart", "rds_on_ls_ohm": 0.2},
        "bearings": {
            "bearing_type": "deep_groove",
            "designation": "625-2Z",
            "bore_mm": 5.0,
            "outer_diameter_mm": 16.0,
            "width_mm": 5.0,
        },
        "nozzles": {"nozzle_standard": "V6", "orifice_diameter_mm": 0.4, "material": "brass"},
        "heaters": {"heater_type": "cartridge", "voltage_v": 24.0, "power_w": 40.0},
        "power_supplies": {"output_voltage_v": 24.0, "rated_current_a": 14.6, "rated_power_w": 350.4},
    }
    for category, specs in cases.items():
        rec = parse_record({**base, "id": f"components/{category}/test-part", "category": category, "specs": specs})
        assert rec.category == category
        for key, val in rec.specs_dict().items():
            if isinstance(val, (int, float)) and not isinstance(val, bool):
                assert is_valid_numeric_key(key), key
        with pytest.raises(ValueError):
            parse_record(
                {**base, "id": f"components/{category}/test-part", "category": category, "specs": {**specs, "bogus": 1}}
            )

    # A nozzle material_id becomes a made_of graph edge
    nozzle = parse_record(
        {
            **base,
            "id": "components/nozzles/test-part",
            "category": "nozzles",
            "specs": {**cases["nozzles"], "material_id": "materials/brass-c360"},
        }
    )
    assert ("components/nozzles/test-part", "made_of", "materials/brass-c360", {}) in nozzle.extract_edges()

    # Milliohm-class on-resistance stays in ohms through SI conversion
    driver = parse_record({**base, "id": "components/drivers/test-part", "category": "drivers", "specs": cases["drivers"]})
    assert driver.to_si()["rds_on_ls_ohm"] == 0.2

    # Board mass is optional so it can be omitted instead of estimated
    board = parse_record(
        {**base, "id": "components/boards/test-part", "category": "boards", "specs": {"board_type": "mcu"}}
    )
    assert "mass_g" not in board.specs_dict()

    # Seeded Tait pvT block converts 1:1 and reproduces room-temperature density
    paths = resolve_paths(REPO_ROOT)
    _report, records = validate_repo(paths, include_local=False)
    tait = records["materials/generic-abs"].record.to_si()["tait_pvt"]
    v25 = tait["b1s_m3_per_kg"] + tait["b2s_m3_per_kgk"] * (298.15 - tait["b5_k"])
    assert 1 / v25 == pytest.approx(1043, abs=1)

    # Printer / bed assembly fields and the new curve standards are registered
    bed = parse_record(
        {
            **base,
            "record_type": "assembly",
            "id": "assemblies/beds/test-bed",
            "category": "beds",
            "specs": {"dressed_mass_g": 2000.0, "plate_dimensions_mm": [300.0, 300.0, 8.0], "heater_power_w": 600.0},
        }
    )
    assert bed.to_si()["plate_dimensions_m"] == pytest.approx([0.3, 0.3, 0.008])
    for curve in ("modulus_temp", "viscosity_shear", "flow_temp", "rpm_pwm", "resonance_psd"):
        assert curve in CURVE_REQUIRED_COLUMNS
    for key in ("d1_pa_s", "latent_heat_j_per_kg", "electrical_resistivity_ohm_m", "b6_k_per_pa", "b4m_per_k"):
        assert is_valid_numeric_key(key)


def test_multi_condition_curve_groups_are_sorted_per_group() -> None:
    paths = resolve_paths(REPO_ROOT)
    report, _records = validate_repo(paths, include_local=False)
    assert not [i for i in report.issues if i.code == "unsorted_curve_csv"]

    with open_db(REPO_ROOT) as db:
        rows = db.get("components/motors/kraken-motor-v2-60mm").load_curve("torque_speed")
    by_voltage: dict[float, list[float]] = {}
    for row in rows:
        by_voltage.setdefault(row["voltage_v"], []).append(row["rpm"])
    assert len(by_voltage) == 3
    for rpms in by_voltage.values():
        assert rpms == sorted(rpms)


def test_lint_flags_unquoted_hash_truncation(tmp_path: Path) -> None:
    from printdb.validator import _unquoted_hash_lines

    record = tmp_path / "x.yaml"
    record.write_text(
        "notes: pinned in VzBoT #stepper-motors for speed.\n"
        "  - title: \"quoted #fine\"\n"
        "  url: https://example.com/page#anchor\n"
        "  mass_g: 12.0  # intentional trailing comment\n",
        encoding="utf-8",
    )
    assert _unquoted_hash_lines(record) == [(1, "notes")]

    paths = resolve_paths(REPO_ROOT)
    lint = lint_repo(paths, include_local=False)
    assert not [i for i in lint.issues if i.code == "yaml_comment_truncation"]
