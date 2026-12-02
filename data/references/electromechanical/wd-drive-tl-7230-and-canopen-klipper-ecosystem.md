---
schema_version: 1
id: references/electromechanical/wd-drive-tl-7230-and-canopen-klipper-ecosystem
record_type: reference
domain: electromechanical
title: WD DRIVE TL-7230 Ironless Tubular Linear Motor & CANopen CiA 402 / Klipper (wdd.py) Drive Ecosystem
summary: >-
  Complete electromechanical, dimensional, and control-protocol specification for the WD DRIVE
  (WEI DONG DRIVE) TL-7230 ironless tubular linear servo motor (TL-7230-300/400/500/600-13) and
  the shared CANopen CiA 402 / Klipper (wdd.py) firmware, object dictionary (tl-7230.eds),
  wddrive-studio, and wdd-maintain-cli ecosystem used across TL-7230 (lin) and STP-42-47-60 (stp42).
tags:
  - linear-motor
  - tubular-linear
  - ironless
  - direct-drive
  - foc
  - canopen
  - cia402
  - klipper
  - wd-drive
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
updated: "2026-12-02"
variables:
  - symbol: F_e
    unit: N
    description: Continuous thrust force at 25 C ambient (10.0 N datasheet; 11.0 N CiA 402 0x6076 default)
  - symbol: F_p
    unit: N
    description: Peak thrust force (34.0 N datasheet; 35.0 N CiA 402 0x6072 default)
  - symbol: k_F
    unit: N/A
    description: Force constant (4.34 N/A datasheet; 0x3011:05 default 4570)
  - symbol: \psi
    unit: mWb
    description: Permanent-magnet flux linkage (5.32 mWb datasheet)
  - symbol: \tau
    unit: mm
    description: Magnetic pole pitch (N-S pole spacing, 10 mm)
  - symbol: R, L
    unit: ohm, uH
    description: Phase resistance (2.3 ohm) and phase inductance (932 uH)
  - symbol: m_{\text{mover}}
    unit: g
    description: Moving coil carriage assembly mass (380 g datasheet; 470 g EDS 0x2110 default)
constants:
  tl7230_continuous_force_n: 10.0
  tl7230_peak_force_n: 34.0
  tl7230_continuous_current_a: 2.3
  tl7230_peak_current_a: 7.8
  tl7230_force_constant_n_per_a: 4.34
  tl7230_flux_linkage_mwb: 5.32
  tl7230_phase_resistance_ohm: 2.3
  tl7230_phase_inductance_mh: 0.932
  tl7230_pole_pitch_mm: 10.0
  tl7230_rod_diameter_mm: 13.0
  tl7230_rated_voltage_v: 48.0
  tl7230_max_voltage_v: 54.0
  tl7230_positioning_accuracy_mm: 0.005
  tl7230_max_acceleration_m_s2: 86.8
  tl7230_max_speed_400mm_m_s: 5.8
  tl7230_mover_mass_g: 380.0
  tl7230_eds_mover_mass_default_g: 470.0
  tl7230_total_mass_400mm_g: 1500.0
  tl7230_cross_section_width_mm: 67.76
  tl7230_cross_section_height_mm: 43.9
  tl7230_mover_length_mm: 72.0
  tl7230_mover_width_mm: 30.0
  tl7230_rail_mount_pitch_mm: 50.0
  tl7230_max_operating_temp_c: 100.0
  tl7230_max_ambient_temp_c: 70.0
  foc_current_loop_freq_hz: 20000
  default_current_bandwidth_hz: 1000
  default_velocity_bandwidth_lin_hz: 40
  default_velocity_bandwidth_stp42_hz: 50
  default_position_bandwidth_hz: 15
  can_bootloader_bitrate_kbps: 1000
related_ids:
  - components/motors/wd-drive-stp-42-47-60
  - components/boards/wd-drive-wd-uca-1
  - references/electromechanical/foc-closed-loop-stepper-servo-control
  - components/linear_rails/ldo-mgn12h
sources:
  - type: product_page
    title: "WD DRIVE Tubular Linear Motor (TL-7230-400-13) Product Page"
    url: "https://www.wd-drive.com/en/products/tubular-linear"
    accessed: "2026-12-02"
    notes: "Official force, electrical, travel, thermal, and control specs at 25 C."
  - type: cad
    title: "WD DRIVE TL-7230-400-13 2D Engineering Dimension Sheet"
    url: "https://www.wd-drive.com/downloads/tubular-linear-drawing.pdf"
    sha256: "4e481e4c0c9356bdbed439c21fd3508ae1bc62af59ae3c766448c929ec4578e2"
    accessed: "2026-12-02"
    notes: "Cross-section 67.76 x 43.9 mm, M3x8 top carriage, M3x4 PCB-side flange, 50 mm base rail pitch."
  - type: datasheet
    title: "WD DRIVE TL-7230 CANopen EDS (tl-7230.eds, EDS v4.0)"
    url: "https://www.wd-drive.com/downloads/eds/tl-7230.eds"
    sha256: "b730cf428bf8807e25fbd6240c3dec34f96f9b3367e394fd080e529a0bf98575"
    accessed: "2026-12-02"
    notes: "Vendor WEI DONG DRIVE, ProductName WD-DRIVE_TL7230_V1, ProductCode 0x00001F81, complete OD."
  - type: datasheet
    title: "WD DRIVE CiA 402 Operating Modes & Object Dictionary Reference"
    url: "https://www.wd-drive.com/en/docs/modes/cia402"
    accessed: "2026-12-02"
    notes: "State machine, 8 CiA 402 modes + calibration mode (-1), scaling, faults, and lin vs stp42 defaults."
  - type: datasheet
    title: "WD DRIVE Klipper Integration Guide & wdd.py Module"
    url: "https://www.wd-drive.com/downloads/klipper/wdd.py"
    sha256: "eb02ecb2d642a7f872b59f973713189d7a831588650fb4fabf463ad12e24caf6"
    accessed: "2026-12-02"
    notes: "Official Klipper extras module mapping [wdd <stepper>] options to CANopen OD registers via wdd_set/wdd_get."
---

## TL-7230 Tubular Linear Motor Architecture & Ratings

The WD DRIVE **TL-7230** (`TL-7230-<travel>-13`, e.g. `TL-7230-400-13`) is an **ironless moving-coil tubular linear servo motor** with a 360-degree ring winding riding over a Ø13 mm permanent-magnet shaft (`pole pitch tau = 10 mm`), guided by an integrated **MGN12** linear rail with magnetic-scale + encoder closed-loop feedback and an onboard 20 kHz FOC CAN 2.0B servo driver.

- **Naming rule**: `TL` (Tubular Linear) · `7230` (mover `72 x 30 mm`) · `300/400/500/600` (effective travel `S` in mm) · `13` (magnetic rod diameter `13 mm`).
- **Force & Electrical (25 C)**: `Fe_max = 10.0 N`, `Fp_max = 34.0 N`, `Ie_max = 2.3 A`, `Ip_max = 7.8 A`, `kF = 4.34 N/A`, `psi = 5.32 mWb`, `R = 2.3 ohm`, `L = 932 uH`, rated `48 V DC` (max `< 54 V DC`), zero cogging force, zero iron attraction force.
- **Dynamics & Mass (S = 400 mm)**: effective travel `300 / 400 / 500 / 600 mm`, positioning accuracy `+/- 0.005 mm` (`+/- 5 um`), `ae_max = 86.8 m/s^2`, `ve_max = 5.8 m/s` (increases with `S`), mover mass `380 g` (note: EDS `0x2110` firmware default is `470 g`), total mass `1.5 kg` (increases with `S`), operating temp `-20 to +100 C`, recommended ambient `-20 to +70 C`.
- **Envelope & Mounting (`tubular-linear-drawing.pdf`)**: overall cross-section `67.76 mm` wide x `43.9 +/- 0.25 mm` high (`37 +/- 0.2 mm` body side, `20 +/- 0.2 mm` base); mover length `72 mm` with `M3x8` top carriage pattern (`30 +/- 0.15 mm` + `6 +/- 0.15 mm` gap + `30 mm` longitudinal x `20 mm` transverse) and `M3x4` PCB-side flange (`66 mm` x `14 +/- 0.2 mm`); base rail `M3` mounting pitch `50 +/- 0.2 mm`, end blocks `M3x4` (`5 mm` edge, `10 mm` pitch, `15 +/- 0.15 mm` transverse).
- **Wiring**: dual `XT30(2+2) PB-M` in/out connectors (`VIN`, `GND`, `CAN_H`, `CAN_L`) supporting single-cable multi-axis daisy-chain.

## CANopen CiA 402 State Machine, Modes & Defaults (`lin` vs `stp42`)

Both `lin` (TL-7230) and `stp42` (STP-42-47-60) boot directly into **NMT Operational** and CiA 402 **Switch on disabled (`0x0020`)** at factory defaults **Node ID 1, 1 Mbit/s** (configurable via CiA 305 LSS or `wdd-maintain-cli`). All 8 CiA 402 modes (`PP=1, PV=3, PT=4, HM=6, IP=7, CSP=8, CSV=9, CST=10`) plus vendor calibration mode (`-1`, controlled via `0x3000–0x3015`) are supported; `VL=2` is not supported.

- **User Units (`0x6091=1:1`, `0x6092=1000:1`)**:
  - `lin`: position `0.001 mm` (1 um), velocity `0.001 mm/s`, accel `0.001 mm/s^2`, force `mN`, current `mA`.
  - `stp42`: position `0.001 rev`, velocity `0.001 rev/s` (`5000 = 300 rpm`), accel `0.001 rev/s^2`, torque `mN*m`, current `mA`.
- **Key Firmware Defaults (`lin` vs `stp42`)**:
  - `0x6072` Max force/torque: `35000 mN` (`lin`) vs `720 mN*m` (`stp42`)
  - `0x6073` Max current: `8000 mA` (`lin`) vs `3000 mA` (`stp42`)
  - `0x6076` Rated force/torque: `11000 mN` (`lin`) vs `600 mN*m` (`stp42`)
  - `0x607D:02` Max software position limit: `395000` (395 mm) vs `100000` (100 rev)
  - `0x607F` / `0x6080` Max velocity/speed: `2000000` (2000 mm/s) vs `8000` (8 rev/s)
  - Load model: `lin` uses `0x2110` mover mass (`470 g`) + `0x2111` load mass (`0 g`); `stp42` uses `0x2210` rotor inertia (`320 g*cm^2`) + `0x2211` load inertia ratio (permille, `1000 = 1.0`).
- **Cascaded 20 kHz FOC Loops & Filters**:
  - `0x2112:01` Current loop bandwidth `1000 Hz` (`0x60F6` Kp/Ki), `0x2113:01` Velocity loop `40 Hz` (`lin`) / `50 Hz` (`stp42`) (`0x60F9` Kp/Ki + FF), `0x2114:01` Position loop `15 Hz` (`0x60FB` Kp + velocity/accel FF), `0x2115:01` Encoder PLL (`4000 Hz` EDS / `1000 Hz` CiA402 docs), `0x2116` harmonic compensation (`C1,C2,D1,D2,C4,D4`), `0x2117–0x211A` dual notch filters (default 200 Hz, BW 20 Hz, depth 700), `0x3012` encoder linearization LUT (`0x0400` entries), `0x3015` cogging LUT (`0x0168` entries).
- **Protection & Faults (`0x603F`)**:
  - `0x2001` Voltage: OV fault `54.0 V` (`0x3210`), OV warn `52.0 V`, UV fault `18.0 V` (`0x3220`), UV warn `22.0 V`, filter `100 ms`.
  - `0x2002` Current/I2t: short circuit (`0x2320`), over-current (`0x2310`), I2t thermal overload (`0x2350`, default level `100%`).
  - `0x2003` Motor temp: fault `0x4310` (`85.0 C` CiA402 docs / `100.0 C` EDS `tl-7230.eds`), live reading at `0x2000:0C` (INT16, `0.1 C`).
- **Homing on Block (`0x2130`)**: force limit `:01` (`1000 mA`), collision current threshold `:02` (`700 mA`), following error threshold `:03` (`2000` user units / `2.0 mm`), filter time `:04` (`50 ms`), retract distance `:05` (`3000` / `3.0 mm`). `stp42` ships all-zero and must be configured before homing.

## Klipper Integration (`wdd.py`) & Host Software

- **Klipper Setup**: Put USB-CAN adapter in **Bridge mode** (`candleLight`/`gs_usb`), bring up `can0` at `1000000` bps with `txqueuelen 1024`, query CAN UUID via `canbus_query.py`, install `wdd.py` to `~/klipper/klippy/extras/wdd.py`, and declare one `[mcu <name>]` + `[stepper_*]` + `[wdd <stepper>]` per daisy-chained motor.
- **`wdd.py` Pass-Through**: Sends `config_wdd oid=%c microsteps=%u` and `wdd_set oid=%c index=%u sub_index=%u value=%u` at connect; supports runtime `WDD_SET` / `WDD_GET` G-code commands (by parameter name or raw `INDEX`/`SUB_INDEX`), automatic bandwidth vs manual `kp`/`ki` loop tuning, optional `motor_temperature: True` (polls `0x2000:0C` every `0.3 s` as `temperature_sensor wdd <stepper>`), and `homing_*` defaults.
- **Host Tools**: `wddrive-studio` (v0.1.2, Windows/macOS/Linux; requires Master mode over USB VCP) provides SDO/OD browser with auto EDS match (`0x1018`), RPDO/TPDO editor, TPDO oscilloscope, Scratch block sequencer, CiA 305 LSS renumbering, and `MAINT` IAP firmware updates. Bundled `wdd-maintain-cli` (ratatui TUI + one-shot CLI over SocketCAN/`gs_usb` in Bridge mode) runs `interfaces`, `scan`, `monitor`, `firmware list/fetch`, `update <uuid|all>`, `settings get/set/save --can-id --baudrate --protocol 0|1` (`0=CiA402`, `1=KLIPPER`), and `jump <uuid>`.
