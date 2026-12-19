# Toolboard: BTT EBB36 v1.2 on CAN

Last updated: 2026-12-19. Items marked **TBC** are not confirmed yet.

## Which board

BTT EBB36 v1.2, on a CAN bus to the controller (owner, 2026-12-19). An earlier note said Gen 2, and the latest statement is v1.2. Check the silk-screen on the board and write what it says here: **TBC**.

BTT's repository names this revision "EBB CAN V1.1 and V1.2 (STM32G0B1)", so it is a different board from the older V1.0, and the pinouts are not interchangeable.

## Maker's documents

- Repository: [bigtreetech/EBB](https://github.com/bigtreetech/EBB). The page showed no licence (checked 2026-12-17 from a stored copy, recheck before relying on it), which means all rights are reserved. Its hardware images are therefore linked here and not copied. Look in the folder for your revision.
- Klipper's guide to running a toolboard over CAN: [klipper3d.org/CANBUS.html](https://www.klipper3d.org/CANBUS.html).

## How Red uses it

| Function | Connector on the board | Notes | Status |
|---|---|---|---|
| CAN to the controller | | Needs termination at each end of the bus | **TBC** |
| 24 V power in | | | **TBC** |
| Hotend heater (Triangle Labs CHC XL) | | | **TBC** |
| Hotend thermistor | | Counts as 1 of the 7 thermistors needed | **TBC** |
| Hotend cooling fan | | | **TBC** |
| Extruder motor (Sherpa Mini) | | Toolhead body is still undecided | **TBC** |
| Part-cooling blower (Eco Turbo kit) | | Where its control signal comes from is not stated yet, see [`fans-and-cooling.md`](fans-and-cooling.md) | **TBC** |
| Accelerometer | | Where it is wired for tests is not stated yet | **TBC** |

## Notes

- **CAN termination.** A CAN bus needs a 120 ohm terminator at each of its two ends, and only there. With one controller and one toolboard, both ends are in use. Check which jumper or switch sets the terminator on each side and record the setting.
- **Heater voltage.** Check the heater cartridge's rating against the voltage it is wired to.
- **Wire the toolboard last** and measure its supply pins with the harness unplugged from the toolboard first.
