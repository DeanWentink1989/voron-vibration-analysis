# First build: Voron 2.4 350

Dean's first Voron 2.4 350. Results here are carried over from earlier tuning sessions. The raw CSV files and graphs from those sessions are **not in this repo yet**, and the dates were not recorded.

Last updated: 2026-12-18. Items marked **TBC** are not confirmed.

## Spec

| Item | Spec |
|---|---|
| Frame | 350 mm Voron 2.4, stainless steel backers on the extrusion (see findings below, they hurt more than they helped) |
| Gantry | aTinyShellScript 2WD CNC gantry plates |
| Belts | Gates GQL |
| Controller | BTT Octopus Pro v1.1 |
| Host | Raspberry Pi 4B (4 GB) |
| Firmware and macros | Demon Klipper, Klippain |
| Toolboard | EBB36 Gen 2 v1 on CAN through a U2C adapter |
| Toolhead | Xol toolhead, Dragon HF hotend, Sherpa Mini extruder |
| Probe | Cartographer V4 in touch mode |
| Bed | 600 W AC heater, switched by an SSR |

## Input shaper results

| Axis | Resonance | Shaper | Max accel for that shaper |
|---|---|---|---|
| X | stable at about 62.5 Hz | MZV | about 11,290 mm/s² |
| Y | 47 to 52 Hz | EI | about 5,500 to 6,000 mm/s² |

Machine capability from Ellis speed testing: max accel 25,000 mm/s² and max velocity 440 mm/s. Print acceleration is limited by the shaper, so it is lower than that.

## Findings

- Y is the weak axis. The asymmetry traced back to a mass-limited Y axis.
- The stainless steel extrusion backers were a net negative. The added mass cost more than the stiffness gained.
- A lightweight X beam is the highest priority mechanical upgrade.

## Other notes

- The USB peripheral on the Octopus Pro was likely damaged by a 5 V RGB signal on a 3.3 V GPIO. Fixed by moving Klipper communication to UART (PA9 and PA10).

## History and runs

- Changes: [`changelog.md`](changelog.md)
- Runs: [`runs/README.md`](runs/README.md)
