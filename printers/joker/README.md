# Joker: second Voron 2.4 350

Dean's second Voron 2.4 build, a high speed 350 mm machine. Named after its Joker and Harley Quinn colour theme (pink, purple, peacock green, black).

Last updated: 2026-12-18. Items marked **TBC** are not confirmed.

## Spec

| Item | Spec |
|---|---|
| Gantry | Full TSCG CNC flying gantry: CNC AB motor mounts, CNC XY joiners, CNC X beam |
| Rails | MGN9H on Z (4x) and Y (2x), MGN12H on X |
| Belts | 6 mm Gates |
| Motors | LDO Speedy Power HT on AB, run current now 1.4 A RMS (was 1.2 A RMS) |
| Drivers | TMC5160 T Pro on AB, now at 24 V (was 48 V through the V_MOT jumpers). TMC2209 on Z and the extruder |
| Controller | BTT Manta M8P v2.0 with BTT CB2 v1.0 mounted on it |
| CAN | U2C adapter (gs_usb type) from the CB2 to the CAN bus. Linear daisy chain, 120 ohm termination at both ends, about 60 ohm measured across the bus |
| Toolboard | EBB36 v1.2 on CAN, with its onboard ADXL345 used for shaper tests |
| Toolhead | A4T on a Xol carriage, CHC hotend, LGX Lite or WWG2 extruder (TBC which), Badger 4010 blowers, 2510 hotend fan |
| Probe | Single Cartographer V3 (purple edition) on CAN |
| Bed | 600 W AC heater |
| Frame | Aluminium bottom and back panels, blind joint modifications for rigidity |
| Macros | Demon Klipper Essentials Unified (DKEU) |

## Mechanical build notes

- Frame squared to 0.5 mm.
- X and Y rails aligned using printed MGN jigs.
- Planned: convert from 2WD to AWD with four LDO Speedy Power motors with long shafts.

## Input shaper results

Details in [`runs/2026-10-01_01_shaper-calibrate/notes.md`](runs/2026-10-01_01_shaper-calibrate/notes.md).

| Axis | Shaper | Frequency | Max accel for that shaper |
|---|---|---|---|
| X | MZV | 65.4 Hz | about 12,500 mm/s² |
| Y | MZV | 44.6 Hz | about 5,800 mm/s² |

Y is the weak axis. Belts are about 98% similar (98.6% in Shake&Tune), the vibration profile is 100% symmetrical, SCV is 10, and there were no corner problems at 8,000 mm/s² acceleration. The main problem is the low input shaper frequency and so the usable acceleration.

## History and runs

- Changes: [`changelog.md`](changelog.md)
- Runs: [`runs/README.md`](runs/README.md)
