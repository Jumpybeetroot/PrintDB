---
id: references/materials_mechanics/monolith-gantry-cad-configurations
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Monolith Gantry CAD - Printed vs Sheet-Metal Configurations, Print Settings, Plate Gauges and Stepper Shafts
summary: Facts from the Monolith3D/Monolith_Gantry CAD repository (commit 5a614aa, 2026-11-30, CC BY-NC-SA 4.0) - the 2WD/AWD, 6 mm and 9/10 mm belt, V2/Trident, Full Travel/No Protrusion and stepper-orientation configurations, the FAQ print settings and chamber-temperature material list for printed parts, the laser-cut aluminium plate gauges named in the DXFs, Z-joint options, printed-vs-sheet-metal trade-offs and minimum stepper shaft lengths.
tags:
  - monolith
  - gantry
  - corexy
  - awd
  - sheet-metal
  - printed-parts
  - xy-joint
  - cad
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "t_{\\text{XY}}"
    unit: mm
    description: Laser-cut XY-joint plate thickness (DXF gauge 3-3.2 mm)
  - symbol: "t_{\\text{mount}}"
    unit: mm
    description: Laser-cut motor-mount and tensioner plate thickness (DXF gauge 4.7-5 mm)
  - symbol: "L_{\\text{shaft,min}}"
    unit: mm
    description: Minimum stepper shaft length that reaches the double-shear bearing
constants:
  print_walls_count: 8
  print_top_bottom_layers_count: 8
  print_infill_pct: 40.0
  chamber_tier_abs_asa_max_c: 65.0
  chamber_tier_pet_pc_max_c: 100.0
  chamber_tier_pps_pekk_psu_max_c: 150.0
  xy_joint_plate_min_mm: 3.0
  xy_joint_plate_max_mm: 3.2
  motor_mount_tensioner_plate_min_mm: 4.7
  motor_mount_tensioner_plate_max_mm: 5.0
  spacer_9mm_belt_mm: 5.0
  spacer_9mm_belt_stacked_sheet_mm: 2.5
  spacer_6mm_belt_min_mm: 2.0
  spacer_6mm_belt_max_mm: 2.5
  full_travel_protrusion_mm: 4.0
  standard_stepper_shaft_mm: 24.0
  min_stepper_shaft_9mm_belt_mm: 37.0
  min_stepper_shaft_6mm_belt_mm: 35.0
related_ids:
  - assemblies/gantries/monolith-sheet-metal-v2-awd-300
  - assemblies/gantries/monolith-printed-xy-joints-9mm-mgn9h-pair
  - assemblies/gantries/monolith-sheet-metal-xy-joints-9mm-mgn9h-pair
  - assemblies/gantries/monolith-printed-xy-joints-6mm-mgn9h-pair
  - assemblies/gantries/monolith-sheet-metal-xy-joints-6mm-mgn9h-pair
  - assemblies/gantries/ldo-monolith-cnc-awd-9mm-gantry-kit
  - assemblies/gantries/ldo-monolith-milled-z-joints-v2
  - materials/aluminum-5052-h32
  - materials/aluminum-6061-t6
  - materials/aluminum-7075-t6
  - materials/generic-abs
  - components/motors/ldo-42sth48-2504ah-s45r
  - references/dynamics/monolith-awd-scaling-and-m0-benchmarks
  - references/materials_mechanics/bearing-press-fit-cte-thermal-loss
sources:
  - type: cad
    title: Monolith3D/Monolith_Gantry - README.md, FAQ.md, CAD/README.md and CAD/DXF file names (commit 5a614aa053e91d6348939f447ec03b974694527a)
    url: https://github.com/Monolith3D/Monolith_Gantry/tree/5a614aa053e91d6348939f447ec03b974694527a
    accessed: "2026-11-30"
    notes: Commit dated 2026-11-30 ("Update README.md"). LICENSE file is Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (GitHub reports it as NOASSERTION). FAQ written by Renovic; its materials list is credited there to Scarecrow. CAD/README.md changelog 04.11.2026 adds per-station STEP files (Front_left, Front_right, Rear_left, Rear_right, XY_left, XY_right, Z_joint). Read with gh api repos/Monolith3D/Monolith_Gantry/contents/<path>?ref=<commit>.
updated: "2026-11-30"
---

## Scope

This record holds what the Monolith Gantry CAD repository itself says, at commit `5a614aa` (2026-11-30), so that printed and sheet-metal Monolith records in PrintDB, and the PrintSim bolted-assembly bakes made from the same STEPs, cite one place. Masses of particular stations live in the assembly records listed in `related_ids`, not here. The repository is licensed CC BY-NC-SA 4.0; no CAD is copied into PrintDB.

## Configurations (README and file names)

- **Drive:** 2WD or AWD.
- **Belt width:** 6 mm or 9/10 mm.
- **Build material:** printed, sheet metal, or the LDO milled kits (a separate repository).
- **Frame:** V2 (Voron 2.4, flying gantry) or VT (Trident, fixed gantry). The per-station STEPs are named `<Printed|Sheet_metal>_<2WD|AWD>_<V2|VT>_<6mm|9mm>[_<0|1>]_<FT|NP>`.
- **Full Travel (FT) / No Protrusion (NP):** in FT the front and rear motor mounts stick 4 mm out of the frame perimeter for full travel (needs spaced-out Monolith panels or 4040 verticals); NP keeps them inside the frame. The FAQ lists overtravel against stock Voron's +10 mm: +13 mm in the default spaced-panel config; with stock frame and panels VT 2WD +9, VT AWD +5, V2 2WD +7, V2 AWD +1 mm.
- **Stepper orientation (6 mm belts only):** the 6 mm AWD mount and rear-mount STEPs come in `_0` and `_1` variants; 9 mm comes only as `_0`. The FAQ says 9 mm needs long-shaft steppers, while for 6 mm regular steppers work in "crazy ivan" mode (up on one side, down on the other), which does not work for the Trident front mounts because the leadscrews hit the motors. So `_0` is the long-shaft layout shared with 9 mm and `_1` is the standard-shaft crazy-ivan layout; the repository does not spell out this mapping in words.
- **Z joints (V2 only):** `CAD/Z_joint/` holds printed, hybrid and SLM joints, each single (`S`) or double (`D`), FT or NP. The FAQ says to use printed Z joints on printed gantries and hybrid or SLM on sheet metal, and recommends double Z joints for rigidity.

## Printed parts (FAQ)

- **Print settings:** 8 walls, 8 top/bottom layers, 40 % infill. Line width and layer height are not given.
- **Filament:** use filled filament for 9/10 mm belts (recommended for 6 mm too); unfilled ABS can crack or split under high belt tension.
- **By chamber temperature:**
  - below 65 °C: ABS (not blends with many additives), ASA, ABS/PC, ABS-CF/GF, ASA-CF/GF;
  - below 100 °C: PET-CF/GF (annealed), PC-PBT-GF/CF (annealing raises temperature resistance), EZPC-CF, PC-CF (usually needs a 100 °C chamber to print well);
  - below 150 °C: PPS-CF (annealed), PEKK-CF (written "PEKKA-CF" in the FAQ), PSU;
  - above 150 °C: PPSU, PEI, TPI or LCP, but the FAQ says realistically use sheet metal.

## Sheet-metal plates (DXF file names)

The DXF names give the plate gauge; they do not name an alloy. No Monolith gantry is steel: PrintDB and PrintSim take the plates as aluminium, default `materials/aluminum-5052-h32` (the grade laser-cutting services commonly stock in these gauges), with `materials/aluminum-6061-t6` and `materials/aluminum-7075-t6` as the other common grades. (A user mod under `UserMods/` cuts K1 Max panels and a gantry reinforcement from A36 steel; that is not the Monolith gantry.)

| Part | DXF gauge |
| :--- | :--- |
| XY-joint plates (`XY_joint_a/b`, belt-specific `XY_joint_c`) | 3-3.2 mm |
| V2 and VT front motor, front motorless and rear motor mounts | 4.7-5 mm |
| Belt tensioners (6 mm and 9 mm sets) | 4.7-5 mm |
| Spacers, 9 mm belts | 2 x 2.5 mm or 5 mm |
| Spacers, 6 mm belts | 2 or 2.5 mm |

## Printed vs sheet metal (FAQ)

- Both have roughly the same performance.
- Sheet metal draws heat away from the motors and does not melt, allowing higher motor currents or hotter chambers.
- Sheet metal is more work (reaming bearing holes, countersinking, harder assembly), and the README warns it is harder to build than most users are used to.
- Sheet metal is noisier because it transmits more vibration.

## Stepper shafts (FAQ)

Double shear is needed to tension the belts without bending the shaft. A regular 24 mm shaft does not reach the double-shear bearing with 9 mm belts. Minimum shaft length is 37 mm (S37) for 9 mm belts and 35 mm (S35) for 6 mm belts. Recommended motors include the LDO 42STH48-2504AH-S45R Monolith edition (`components/motors/ldo-42sth48-2504ah-s45r`).

## Simulation notes (`printsim`)

- Printed bodies should be meshed with the FAQ wall, skin and infill settings, not as solid plastic; the PrintDB XY-joint pair records state the line width and layer height assumed.
- For printed parts in 9/10 mm builds, the FAQ's filled-filament advice means ABS is a lower bound for stiffness, not the recommended build.
- Sheet-metal plates are aluminium, with a CTE close to the CNC 6061-T6 joints, so the bearing press-fit loss in `references/materials_mechanics/bearing-press-fit-cte-thermal-loss` applies to them too.
