# LDO Monolith CNC gantry (AWD)

The gantry on Red. It is the part of the machine that moves the toolhead, and the reason this project exists: LDO recommends all-wheel drive only when the frame, panels, toolhead and X rail can handle the extra stiffness. This repo measures that.

Last updated: 2026-12-18. Items marked **TBC** are not confirmed yet.

> **Disclosure:** LDO Motors supports this project, and this page describes LDO products. See [`SPONSORS.md`](../../../SPONSORS.md).

## What it is

The Monolith is a milled aluminium gantry kit made by LDO Motors for the Voron 2.4 and the Voron Trident. LDO publishes the CAD, bill of materials and assembly manuals openly, and this page summarises them with links. It does not copy them. Always build from LDO's current documents for your batch.

| Item | What LDO states |
|---|---|
| Machines | Voron 2.4 and Voron Trident |
| Variants | 2WD and AWD. LDO recommends 2WD for stock or lightly modified machines, and AWD only when the frame, panels, toolhead and X rail can handle the extra stiffness |
| Bed sizes | Standard 250 to 350 mm |
| Layouts | NP (No Protrusion) and FT (Full Travel). Travel figures are in the manuals, not the README |
| Belts | 9 or 10 mm belt support, depending on toolhead compatibility |
| Pulleys and idlers | Genuine Gates pulleys and press-fit live-shaft idlers |
| Y carriages | MGN9H, with Z0 (no preload) recommended on the Y rails |
| Motors | LDO 2504 Speedy Power is the known-good baseline. Other motors need a 5 mm shaft at least 37 mm long to be supported on both sides ("double shear"). An 8 mm shaft works only supported on one side ("single shear") |

### Not in the kit

Belts, steppers, toolhead, probe, electronics, frame and panel upgrades, and firmware changes. Plan and buy these separately: see [`../bom.md`](../bom.md).

## Official documents (LDO / Monolith3D)

- [Kit repository](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits): README, with folders for the documents below
- [Assembly manuals (PDF)](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits/tree/main/Docs)
- [Bill of materials](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits/tree/main/BOM)
- [CAD](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits/tree/main/CAD)
- [Printed parts (STL)](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits/tree/main/STLs)
- [Batch notes](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits/blob/main/Docs/batch_notes.md): read before assembly, and find out which batch you have
- [Monolith Builder](https://build.monolith3d.xyz/): the interactive assembly guide that is replacing the PDFs
- [Toolheads for Monolith](https://github.com/Monolith3D/Toolheads_for_Monolith): which toolheads fit

The kit's files belong to LDO. This repo links to them so that you always get the current version. LDO's repository is licensed CC BY-NC-SA 4.0 (credit, non-commercial, share-alike), so nothing is copied from it here: the facts above are restated in our own words and the few short quotes are credited. See [`NOTICE.md`](../../../NOTICE.md).

## On Red

| Item | Red | Status |
|---|---|---|
| Variant | AWD, four XY motors, all mounted pointing up | Specified |
| Layout (NP or FT) | | **TBC** |
| Batch | Batch 1 or 2. LDO's batch notes list a hole-depth fix in batch 1 and an M3 washer requirement for motors with shallow threaded holes, and say live-shaft bearings come pre-installed in batch 2 | **TBC** |
| Belts | 9 mm Gates, length depends on the frame and layout | Specified, length **TBC** |
| Pulleys | 20T | **TBC** |
| Motors | LDO Kraken V3, see [`kraken-v3-motors.md`](kraken-v3-motors.md) | Specified |
| X rail preload | Z1 preferred (LDO suggests the highest preload on X). Z0 is the fallback if drag is a problem | Specified |
| Y rail preload | Z0, since belt tension preloads them | Specified |
| X beam | Milled slotted channel to be tested after the frame runs, see [`../x-beam.md`](../x-beam.md) | Planned |
| Frame | Custom 4040 PG20, see [`../frame.md`](../frame.md) | In design |

## Checks before ordering or building

1. **Motor shafts against LDO's rule.** Check the shaft diameter and length of the motors you have against the table above. A 5 mm shaft needs to be at least 37 mm long. An 8 mm shaft is allowed, but supported on one side only. Confirm in the manual for your batch.
2. **Rail spacing against the CAD.** The custom frame has 470 mm horizontals, which puts the rail spacing on the inner slots at about 490 mm, the same as stock. Confirm against the Monolith CAD before cutting.
3. **Toolhead.** The kit supports 9 or 10 mm belts "depending on toolhead compatibility". Pick the toolhead from LDO's toolhead list before choosing the belt width.
4. **Frame and panels.** Stiffer gantry, stiffer frame: the frame is the part this project replaces. See [`../frame.md`](../frame.md).

## Why this matters for the test results

LDO's guidance ties AWD to stiffness. The three reports compare the stock frame with 2WD, the stock frame with AWD, and the custom frame with AWD, so the drive change and the frame change are separated. See [`../../../reports/README.md`](../../../reports/README.md).
