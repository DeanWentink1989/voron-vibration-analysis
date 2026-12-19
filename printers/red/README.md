# Red: Voron 2.4 350 "Monolith 2.4"

Owner: Dean (South Africa). Red is the first printer in this repo.

Goal: the highest acceleration and velocity the machine can hold without resonance artefacts, found by testing and tuning to measured data, one change at a time.

Last updated: 2026-12-19. Items marked **TBC** are not confirmed yet.

## Build in one line

Old Voron 2.4 350 being rebuilt into a custom, much stiffer 4040 frame, running the LDO Monolith CNC AWD gantry with 9 mm belts and LDO Kraken V3 motors.

## Documents for this printer

| Document | What it is |
|---|---|
| [`bom.md`](bom.md) | Bill of materials by system, with what is decided and what is not |
| [`frame.md`](frame.md) | The custom frame: design, drawings, open items |
| [`frame-research.md`](frame-research.md) | Published 4040 and Doom Cube frames, where the weak points are likely to be, and the staged tests |
| [`build/cut-list.pdf`](build/cut-list.pdf), [`build/assembly-manual.pdf`](build/assembly-manual.pdf) | Workshop sheets for the frame |
| [`components/monolith-awd-gantry.md`](components/monolith-awd-gantry.md) | The LDO Monolith AWD gantry: specs, official documents, what to check |
| [`components/kraken-v3-motors.md`](components/kraken-v3-motors.md) | The four motors: datasheet, how to identify them, planning estimates |
| [`motor-driver-tuning.md`](motor-driver-tuning.md) | Driver and motor settings for torque, heat and noise: simulation, starting sets, test order |
| [`x-beam.md`](x-beam.md) | The milled X beam and the test planned for it |
| [`wiring/`](wiring/README.md) | How Red is wired: overview diagram, power and safety, one page per board, fans, sensors, and a pin map |
| [`photos/`](photos/README.md) | Progress photos with captions, and how each one is prepared before it goes in a public repo |
| [`runs/README.md`](runs/README.md) | Test plan and run index |
| [`changelog.md`](changelog.md) | Every change to the machine |

The whole build in order, with its status: [`docs/build-guide.md`](../../docs/build-guide.md).

## Targets

From the earlier planning of the 100k acceleration build. These are goals to prove by test, not measured results.

| Target | Value |
|---|---|
| Acceleration | 100,000 mm/s² |
| Velocity | 750 mm/s |
| Moving mass | 950 g (planning figure, not weighed yet) |

That plan also listed 20T pulleys, 9 mm Gates belts, and 3 mm panels with a 1 mm cork gasket. Its controller (BTT Manta M8P v2 with a CM5) and drivers (BTT TMC5160 T Pro v1.0) have since changed to the Leviathan setup below.

## Frame (custom 4040 PG20, extrusion from Moduism, local)

Full cut list, height chain, panel sizes, drawings and open items are in [`frame.md`](frame.md). Workshop PDFs: [cut list and machining sheet](build/cut-list.pdf) and [assembly manual](build/assembly-manual.pdf).

| Item | Spec |
|---|---|
| Uprights | 4040 PG20, 655 mm long |
| Top and bottom frames | 4040 PG20 horizontals, 470 mm, 550 x 550 outside. Same length as the stock 2.4 horizontals, so the standard Voron rail lengths fit |
| Floor ring | 2040 PG20 laid flat, 470 mm |
| Height | 655 mm; floor ring underside at 105 mm, 490 mm clear to the top frame. Z travel stays on the 400 mm Z rails |
| Joints | Blind joints plus 12 aluminium corner brackets on the **inside corners**, so the panels sit flat on the outside faces |
| Panels | 3 mm rigid aluminium panels, bolted on with M5 button head screws into roll-in T-nuts. Sides and back, front is a door. 3 mm aluminium sheet under the bottom frame |
| Squareness | Within about 0.2 mm, from the owner's earlier notes. The 4040 frame is not built yet, so which frame this was measured on is **TBC**. Measure again on the 4040 frame and recheck after final tightening |
| Rails | Standard Voron linear rails (MGN12H), to be aligned to the frame with a dial indicator when the 4040 frame is built |
| Cut allowance | Each member cut +3 mm for machining |
| Possible later | Silicone and lead shot in the extrusion channels, only after final assembly and shaper testing |

Moduism PG20 section data (supplied, from the supplier's catalogue, quoted to identify the profiles): 2020 Ix 0.8 cm4, 0.5 kg/m. 2040 Ix 1.4 / Iy 5.1 cm4, 0.9 kg/m. 4040 8-slot Ix 8.9 cm4, 1.3 kg/m.

Open: bolt stagger at the uprights, the Moduism PG20 profile drawing before cutting, and the rail spacing check against the Monolith CAD.

## Motion

| Item | Spec |
|---|---|
| Gantry | LDO Monolith CNC, all-wheel drive (AWD), four XY motors all mounted pointing up. See [`components/monolith-awd-gantry.md`](components/monolith-awd-gantry.md) |
| Belts | 9 mm Gates RF on the gantry and on Z. Monolith publishes no fixed Hz figure for 9 mm. They point to the Luke's Lab belt tension calculator. Start near 110 Hz (the standard Voron figure for 6 mm belts, a starting point only) and tune from tests |
| Pulleys | 20T (TBC) |
| X rail preload | Z1 preferred. Monolith suggests the highest preload on X. Z0 is the fallback if drag is a problem |
| Y rail preload | Z0, since belt tension preloads them |
| X beam | A milled slotted aluminium channel is in hand and will be tested as its own run after the frame tests, see [`x-beam.md`](x-beam.md). The hollow 20x20 tube (1.25 to 1.5 mm wall, about 0.3 kg/m vs about 0.5 kg/m for 2020 T-slot) is a second option. Check straightness and rail mounting flatness first |
| Feet | Hard adjustable feet on a heavy solid base such as a concrete paver. No soft rubber |

## Motors and drivers

| Item | Spec |
|---|---|
| Motors | 4x LDO Kraken V3, 42STH48-2504AH (S55). See [`components/kraken-v3-motors.md`](components/kraken-v3-motors.md) |
| Motor data | 2.5 A per phase rated (about 1.77 A RMS), 1.2 ohm, 1.5 mH, 5.5 kg-cm holding torque, 80 degree C max temperature rise |
| Drivers | TMC5160, four in total. The Leviathan v1.3 main board has 2 (rated 24 to 48 V), the Leviathan extension board adds 2 more (24 to 55 V, 3 A each). One driver per AWD motor, all four can run at 48 V |
| Supply | 48 V for the XY motors, 24 V for everything else |
| Tuning | Manual TMC settings, **no klipper_tmc_autotune** (motors ran hot with it) |
| Starting point | spreadCycle on (stealthChop off), 16 microsteps with interpolation, run current about 1.4 A RMS. Raise only if shaper tests show the torque is needed. Never above the motor's rated current |
| Sense resistor | Check the value in the config against the board documentation, a wrong value means real current is not what is typed |

## Electronics

| Item | Spec |
|---|---|
| Controller | LDO Leviathan v1.3 with the Leviathan extension board (confirmed 2026-12-18) |
| Host | Raspberry Pi 4B (4 GB), mounted on the Leviathan, USB to the controller |
| Toolboard | BTT EBB36 v1.2 on CAN (owner, 2026-12-19). An earlier note said Gen 2, the latest statement is v1.2 |
| PSUs | LDO LCP300-24D5 for 24 V (also has a 5 V output, unused for now, may power LEDs later) and an LDO LCP 48 300 W for 48 V. The labels in the 2026-12-19 photos read 100-240 V input and no selector is visible, so there is probably nothing to set (earlier note said "both selectors set to 230 V"; confirm on the machine) |
| Mains side | From the 2026-12-19 photos, confirm: IEC inlet with a rocker switch, a 10 A filter module (label DA12-10A), an Omron G3NB-series SSR for the bed, orange lever connectors for distribution. No fuse is visible, **TBC**. See [`wiring/power-and-safety.md`](wiring/power-and-safety.md) |
| Bed | 650 W AC heater, switched by an SSR |
| Fans | 4x 5015 bed fans, 1 exhaust fan (4025 axial, make TBC, to be controlled from the chamber thermistor), CPAP (BTT/BIQU Eco Turbo kit), 4 Sunon MagLev fans on the electronics bay, 4 driver cooling fans blowing directly over the drivers, plus a fan on the controller MCU. Fans are fixed or off during resonance tests |
| Screen | BTT 5 inch touchscreen (model TBC) |
| Accelerometer | ADXL, bolted rigidly for each test, mount point recorded in every run |
| Thermistors needed | 7: four motors, bed, chamber, hotend. Ports as noted: 4 on the Leviathan, 2 on the extension, 1 on the EBB. That adds up to 7, which matches the 7 needed, yet an earlier note said one short. **TBC:** count the ports that are really free. If one is short, the options are to drop one motor thermistor or add a Pico as an extra MCU |

**TBC:** the controller's 3.3 V rail failed earlier after the CPAP signal wires were connected with reversed polarity on FAN0 (jumper set to 5 V). Confirm whether that board was repaired or replaced, and that the Leviathan in the table above is the board in the machine now.

## Photos

Progress photos from 2026-12-19, part way through the wiring. **They show the original 2020 frame. The 4040 frame described above is not built yet**, and the electronics will move onto it. They are a record of where the build was, not a reference design: mains terminals are uncovered in them.

![Front view of Red on its original 2020 frame, with the gantry at mid height and no panel fitted on this side](photos/2026-12-19_frame-and-gantry-front.jpg)

![Rear electronics bay with the Leviathan, Raspberry Pi, two LDO supplies, relay and mains filter, powered up](photos/2026-12-19_rear-electronics-bay-powered.jpg)

All photos, with captions and how they were prepared, are in [`photos/`](photos/README.md).

## Toolhead parts on hand

Toolhead is **undecided**. Parts on hand: Sherpa Mini extruder, Triangle Labs CHC XL hotend (air cooled), CPAP, EBB36 v1.2 toolboard. Monolith compatible toolheads that list Sherpa Mini support include A4T, Burninator and Xol. The CHC XL is not confirmed on any of them.

## Test plan

See [`runs/README.md`](runs/README.md) for the run order, and [`../../docs/test-procedure.md`](../../docs/test-procedure.md) for how to measure.

Change history of the machine is in [`changelog.md`](changelog.md). Log every mechanical or config change there before the run that follows it.
