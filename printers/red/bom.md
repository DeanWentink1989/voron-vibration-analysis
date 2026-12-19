# Red: bill of materials

Everything that goes into the machine, by system. Specs and settings are in the [README](README.md), this page is the shopping and checking list.

Last updated: 2026-12-19. Status: **Specified** means decided. **TBC** means not confirmed. **In hand** is something already owned.

> **Disclosure:** LDO Motors, Phaetus and Mellow support this project. Where a part below is made by one of them, the maker column says so. See [`SPONSORS.md`](../../SPONSORS.md).

## Frame

Cut lengths and machining: [`build/cut-list.pdf`](build/cut-list.pdf). Drawings and open items: [`frame.md`](frame.md).

| Part | Qty | Spec | Maker / source | Status |
|---|---|---|---|---|
| Upright, mark A | 4 | 4040 PG20, 655 mm finished, cut 658 | Moduism (local) | Specified |
| Top and bottom frame, mark B | 8 | 4040 PG20, 470 mm finished, cut 473 | Moduism | Specified |
| Floor ring, mark C | 4 | 2040 PG20, 470 mm finished, cut 473, laid flat | Moduism | Specified |
| Base sheet, mark D | 1 | Aluminium, 3 mm, about 550 x 550 | | Specified |
| Corner bracket, mark E | 12 | Aluminium, inside corners (4 top, 4 bottom, 4 under the floor ring) | | Specified, type **TBC** |
| Rigid panel P1, P2, P3 | 3 | Aluminium, 550 x 655 x 3 mm, 39 holes dia 5.5 each | | Specified |
| Blind-joint bolt | 48 | 2 per joint, 24 joints | | Size and thread **TBC** (profile drawing) |
| Panel screw | 117 | M5 x 10 button head | | Specified |
| Roll-in T-nut | 117 | M5, for the 6 mm slot | | Specified, fit **TBC** on a sample |
| Bracket and base-sheet fasteners | | | | **TBC** |

PG20 section data (supplied): 2020 Ix 0.8 cm⁴ and 0.5 kg/m, 2040 Ix 1.4 cm⁴ and Iy 5.1 cm⁴ and 0.9 kg/m, 4040 Ix 8.9 cm⁴ and 1.3 kg/m. Order lengths: 6,416 mm of 4040 and 1,892 mm of 2040, plus saw kerf.

## Motion

| Part | Qty | Spec | Maker / source | Status |
|---|---|---|---|---|
| Gantry kit | 1 | Monolith CNC, AWD. Layout and batch **TBC**. [Details](components/monolith-awd-gantry.md) | LDO Motors | Specified |
| XY motor | 4 | Kraken V3, based on LDO-42STH48-2504AH. [Details](components/kraken-v3-motors.md) | LDO / Devil Design | Specified |
| Gantry belt | | 9 mm Gates RF. Length **TBC** | Gates | Specified |
| Z belt | | 9 mm Gates RF. Length **TBC** | Gates | Specified |
| Pulleys | | 20T | The kit includes Gates pulleys | **TBC** |
| X beam | 1 | Milled channel, or the stock 2020 beam. [Details](x-beam.md) | | In hand, test planned |
| Linear rails | | Standard Voron MGN12H, aligned to the frame with a dial indicator | | Specified |
| Feet | | Hard adjustable feet on a heavy solid base such as a concrete paver. No soft rubber | | Specified |

Belts, motors, toolhead, probe, electronics and firmware are not in the gantry kit.

## Electronics

| Part | Qty | Spec | Maker / source | Status |
|---|---|---|---|---|
| Controller | 1 | Leviathan v1.3 with the extension board | LDO Motors | Specified, board state **TBC** (see README) |
| Host | 1 | Raspberry Pi 4B, 4 GB, on the controller, USB to it | | Specified |
| Toolboard | 1 | EBB36 v1.2 on CAN. An earlier note said Gen 2, the latest statement is v1.2 | BTT | In hand |
| 24 V PSU | 1 | LDO LCP300-24D5, also has a 5 V output | LDO Motors | Specified |
| 48 V PSU | 1 | LDO LCP 48, 300 W | LDO Motors | Specified |
| Bed heater | 1 | 650 W AC, switched by an SSR | | Specified |
| Bed fan | 4 | 5015 | | Specified |
| Exhaust fan | 1 | 4025 axial, controlled from the chamber thermistor. Maker **TBC**: written as "Meanwell", but Mean Well is known for power supplies, so confirm the make and model. An earlier note said 6020 | | In hand |
| Part-cooling blower (CPAP) | 1 | Eco Turbo kit | BTT / BIQU | In hand |
| Electronics bay fan | 4 | MagLev. Size **TBC**. An earlier note said 2 electronics fans | Sunon | In hand |
| Driver cooling fan | 4 | Blowing directly over the stepper drivers. Make and size **TBC** | | In hand |
| Controller MCU fan | 1 | | | Specified |
| Thermistors | 7 | Four motors, bed, chamber, hotend. One more than the ports available. Options: drop one motor thermistor, or add a Pico as an extra MCU | | **TBC** |
| Earth lug | | Dedicated, for the extrusions and each metal panel | | Specified |
| Screen | 1 | 5 inch touchscreen. Model **TBC** | BTT | In hand |

## Toolhead

Undecided. In hand: Sherpa Mini extruder, Triangle Labs CHC XL hotend (air cooled), CPAP, EBB36 v1.2 toolboard. Monolith toolheads that list Sherpa Mini support include A4T, Burninator and Xol. See [LDO's toolhead list](https://github.com/Monolith3D/Toolheads_for_Monolith).

## Measurement

| Part | Qty | Spec | Status |
|---|---|---|---|
| Accelerometer | 1 | ADXL, bolted rigidly. Model and board **TBC**, record it in every run | In hand |
| Scale | 1 | For moving-mass figures. Resolution and calibration written next to every reading | **TBC**, current one is 1 g |
| Belt tension meter | | Method and span recorded every time | **TBC** |
| Dial indicator | | Rail alignment and frame squareness | In hand |
| Callipers, straight edge, feeler gauges | | Beam and extrusion checks | **TBC** |

## Mass figures

| Item | Mass | Source |
|---|---|---|
| Frame extrusion | about 10.0 kg (8.3 kg 4040, 1.7 kg 2040) | Datasheet figures times cut lengths, before hardware |
| Stock frame extrusion | about 4.2 kg | Same method |
| Milled X beam | 45 g, **provisional** | [`x-beam.md`](x-beam.md) |
| Moving mass | 950 g, a planning figure | Not weighed yet |
