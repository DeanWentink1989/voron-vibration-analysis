# Pin map

One row per connection on Red. This is the checklist for wiring and for checking the machine. It is filled in from the printer configuration and from a multimeter, and every row gets a date when it has been measured.

Last updated: 2026-12-19. Nothing below is confirmed yet. **TBC** means the owner has not supplied it.

## How to fill it in

1. Take the pin names from the printer configuration (`printer.cfg`). Remove passwords, keys and webhook URLs before sharing it.
2. Take the connector names from the board's own silk-screen and the maker's manual.
3. Write only the pins Red uses. Do not paste a maker's full pinout table, because that is their copyrighted document. Link to it instead.
4. When a connection has been checked with a multimeter, write the date in the last column.

## Table

| Function | Board | Connector or header | Klipper pin | Voltage or signal | Wire colour | Checked on |
|---|---|---|---|---|---|---|
| X motor | Controller | | | 48 V motor | | |
| Y motor | Controller | | | 48 V motor | | |
| X1 motor | Controller | | | 48 V motor | | |
| Y1 motor | Controller | | | 48 V motor | | |
| Z motors (4) | Controller | | | **TBC** | | |
| Bed heater control (SSR) | Controller | | | DC control | | |
| Hotend heater | EBB36 | | | **TBC** | | |
| Hotend thermistor | EBB36 | | | | | |
| Bed thermistor | Controller | | | | | |
| Chamber thermistor | Controller | | | | | |
| Motor thermistors (4) | Controller and extension | | | | | |
| Part-cooling blower control | **TBC** | | | PWM, FAN- is not ground | | |
| Hotend fan | EBB36 | | | **TBC** | | |
| Bed fans (4) | Controller | | | **TBC** | | |
| Exhaust fan | Controller | | | **TBC** | | |
| Electronics bay fans (4) | Controller | | | **TBC** | | |
| Driver cooling fans (4) | Controller | | | **TBC** | | |
| Controller MCU fan | Controller | | | **TBC** | | |
| CAN to toolboard | Controller and EBB36 | | | CAN, terminated at both ends | | |
| USB to Raspberry Pi | Controller | | | USB | | |
| Accelerometer | **TBC** | | | | | |
| Screen | Raspberry Pi | | | | | |
| 24 V in | Controller | | | 24 V | | |
| 48 V in | Controller and extension | | | 48 V | | |
| Earth, each metal part | Frame | | | Continuity | | |
