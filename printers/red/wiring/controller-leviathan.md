# Controller: LDO Leviathan v1.3 and extension board

Last updated: 2026-12-19. Items marked **TBC** are not confirmed yet.

> **Disclosure:** LDO Motors supports this project, and this page describes an LDO product. See [`SPONSORS.md`](../../../SPONSORS.md).

## Which board

| Item | Value | Source |
|---|---|---|
| Controller | LDO Leviathan v1.3 with the Leviathan extension board | Owner, 2026-12-18 |
| Drivers | TMC5160, four in total: 2 on the main board (rated 24 to 48 V) and 2 on the extension (rated 24 to 55 V, 3 A each) | Owner's notes |
| Host | Raspberry Pi 4B, mounted on the board, USB to the controller | Owner |
| Toolboard | BTT EBB36 v1.2 on CAN, see [`toolboard-ebb36.md`](toolboard-ebb36.md) | Owner |

## Maker's documents

- Repository: [MotorDynamicsLab/Leviathan](https://github.com/MotorDynamicsLab/Leviathan). It shows a GPL-3.0 licence (checked 2026-09-28 from a stored copy, recheck before relying on it) and has schematic, manual and Klipper configuration folders.
- LDO's documentation site: [docs.ldomotors.com](https://docs.ldomotors.com).

This repository links to those and does not copy them. The pin tables the maker publishes are theirs; here we record only what Red uses.

## How Red uses it

Fill these rows in from the printer configuration. The finished list goes in the [pin map](pin-map.md).

| Function | Header on the board | Notes | Status |
|---|---|---|---|
| X motor | | | **TBC** |
| Y motor | | | **TBC** |
| X1 motor | | | **TBC** |
| Y1 motor | | | **TBC** |
| Z motors (4) | | Driver type and headers not stated yet | **TBC** |
| 48 V motor power in | | Whether the extension has its own input | **TBC** |
| 24 V logic and fan power in | | | **TBC** |
| Bed SSR control | | | **TBC** |
| Thermistor ports | 4 on the main board and 2 on the extension per the owner's notes | See [`sensors-and-host.md`](sensors-and-host.md) | **TBC** |
| CAN to the toolboard | | Termination at each end, see the toolboard page | **TBC** |
| USB to the Raspberry Pi | | | Stated |
| Controller MCU fan | | | **TBC** |

## Read from the 2026-12-19 progress photos

Small print read from a photo. Confirm each point on the machine.

- The extension board's silkscreen reads "Leviathan expansion board V1.1".
- The main board has two blade fuses near its power input. Their markings look like 7.5 and 10. What each protects is in the maker's documents.
- About eight motor cables run to headers along the top edge. Silkscreen labels such as STEPPER-0, STEPPER-1, STEPPER-2 and HV-STEPPER can be seen, but the photo does not show which motor goes to which header. The motor rows above stay **TBC** until the printer configuration is added to the [pin map](pin-map.md).
- The Raspberry Pi sits on the board with a USB cable to it, as stated.
- The photos are in [`../photos/`](../photos/README.md).

## History worth knowing

Earlier, the controller's 3.3 V rail failed (3.3 V LED off, Klipper "mcu unable to connect") after the Eco Turbo blower's signal wires were connected with reversed polarity on fan header FAN0, with the header's voltage jumper set to 5 V. Whether that board was repaired or replaced, and that the board in the machine now is the v1.3 in the table above, is **TBC**. The BTT wiki warns that the blower kit's signal input is not a ground: see [`fans-and-cooling.md`](fans-and-cooling.md). Whether that is related is not known.

## Before you wire it

- Read the maker's current manual for the board revision you hold.
- Check the voltage jumper of every fan header against the fan's rating.
- Measure the 3.3 V and 5 V rails on a bare board after power-on, before anything is connected to it.
