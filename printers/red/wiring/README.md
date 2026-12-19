# Red: wiring

How Red is wired, part by part. Written so that someone building the same machine can check each connection before power goes on.

Last updated: 2026-12-19. Items marked **TBC** are not confirmed by the owner yet. Nothing here is a pinout copied from a maker. See the rules below. The machine is still on its original 2020 frame, so the physical layout of the electronics will change when it moves to the 4040 frame. The connections will not.

## Rules for this section

1. **Link, do not copy.** Every page links to the maker's own manual, pinout and repository. Their diagrams, datasheets and manual pages are not copied here, because most carry no licence or a restrictive one. [`NOTICE.md`](../../../NOTICE.md) records what each licence says.
2. **Own words, own drawing.** The tables say how *Red* is wired. The overview diagram is drawn for this project.
3. **Name the revision.** A pinout can change between board versions. Every page says which version Red uses.
4. **Check against the maker's current document before you wire.** The maker's page wins if it disagrees with this one. Tell us through an [issue](https://github.com/DeanWentink1989/voron-vibration-analysis/issues/new/choose) and we will fix this page.
5. **Nothing is "confirmed" until it is measured.** A connection becomes confirmed when it has been checked with a multimeter and the date is written in the [pin map](pin-map.md).

## Overview

![Red wiring overview: mains to two supplies, controller, toolboard, motors, fans](overview.png)

Solid lines are connections the owner has stated. Dashed lines and boxes marked TBC are not confirmed yet.

## Pages

| Page | What it covers | Status |
|---|---|---|
| [`power-and-safety.md`](power-and-safety.md) | Mains, the 24 V and 48 V supplies, bed heater and relay, earth, first power-on checklist | Partly confirmed |
| [`controller-leviathan.md`](controller-leviathan.md) | LDO Leviathan v1.3 and its extension board, drivers, host | Partly confirmed |
| [`toolboard-ebb36.md`](toolboard-ebb36.md) | BTT EBB36 v1.2 on CAN, hotend, extruder, part cooling | Partly confirmed |
| [`motors-and-drivers.md`](motors-and-drivers.md) | Four Kraken V3 motors, TMC5160 drivers, coil test | Partly confirmed |
| [`fans-and-cooling.md`](fans-and-cooling.md) | Every fan, and the Eco Turbo blower kit | Fans listed, headers TBC |
| [`sensors-and-host.md`](sensors-and-host.md) | Thermistors, accelerometer, Raspberry Pi, screen | Partly confirmed |
| [`pin-map.md`](pin-map.md) | One table of every connection, filled in from the printer configuration | To be filled in |

## Disclosure

LDO Motors supports this project, and several parts described here are LDO products (the Leviathan controller, the power supplies and the motors). See [`SPONSORS.md`](../../../SPONSORS.md).

## Safety in one paragraph

Red has mains electricity (a 650 W bed heater and two power supplies), a 48 V motor supply and hot parts. Mains wiring must follow your local rules, and if you are not sure, use a qualified electrician. Details and a first power-on checklist are in [`power-and-safety.md`](power-and-safety.md).
