# Power and safety

Last updated: 2026-12-19. Items marked **TBC** are not confirmed yet.

> **Disclosure:** LDO Motors supports this project, and this page describes LDO power supplies. See [`SPONSORS.md`](../../../SPONSORS.md).

## What is on Red

| Item | What | Source |
|---|---|---|
| 24 V supply | LDO LCP300-24D5: 24 V and a separate 5 V output | Owner |
| 48 V supply | LDO LCP 48, 300 W, for the XY motors | Owner |
| Bed heater | 650 W, mains, switched by a solid-state relay (SSR) | Owner |
| Mains inlet and switch | An IEC inlet with a rocker switch on the rear upright | Read from a progress photo, 2026-12-19, confirm |
| Mains filter | A chassis filter module, label reads DA12-10A (10 A) | Read from a progress photo, 2026-12-19, confirm |
| Solid-state relay | Omron G3NB series, label reads like G3NB-210B-1 and about 10 A (small print, hard to read) | Read from a progress photo, 2026-12-19, confirm |
| Mains distribution | Orange lever-type connectors in the bottom trough, which look like Wago 221 | Read from a progress photo, 2026-12-19, confirm |
| Fuse or breaker | **TBC.** None is visible in the photos. The plug, the wall circuit or a fuse elsewhere may already protect the machine | |
| Earth | A dedicated earth lug for the extrusions and each metal panel | Design decision, see the [frame page](../frame.md) |

## Supply figures

From a retailer's listing of each LDO supply, read on 2026-12-19. The maker's own documents are at [docs.ldomotors.com](https://docs.ldomotors.com). Check the label on your own unit.

| | LCP300-24D5 | LCP300-48 |
|---|---|---|
| Input | 100 to 240 V AC, 50 to 60 Hz | 100 to 240 V AC, 50 to 60 Hz |
| Input current at 230 V | 2 A | 2 A |
| Output | 24 V up to 11.45 A (275 W), and 5 V up to 5 A (25 W) | 48 V up to 6.25 A (300 W) |
| Protections | Overload, overvoltage, over-temperature, auto-recovery | Overload, short circuit, overvoltage, over-temperature, auto-recovery |
| Size | 120 x 95 x 35 mm | 120 x 95 x 35 mm |

Listings: [LCP300-24D5](https://west3d.com/products/ldo-lcp300-24d5-compact-power-supply-psu) and [LCP300-48](https://west3d.com/products/ldo-lcp300-48-300w-48v-compact-power-supply-psu), both from a retailer, not the maker. The same listing says the 48 V unit can get very hot at full output and recommends airflow over its case and ferrules on the output wires.

## Check these two things

1. **Voltage selector.** The owner's notes said both supplies have a voltage selector set to 230 V. The retailer listings say the supplies take 100 to 240 V automatically and need no selector. In the 2026-12-19 progress photos the labels on both units read **Input 100-240V~ 50/60Hz**, and no selector switch is visible on either case. So no selector looks to be fitted. Confirm on the machine, with the power off and unplugged, and record it here. **Read from a photo, confirm**
2. **48 V against the driver rating.** The Leviathan main board's drivers are rated 24 to 48 V and the extension board's 24 to 55 V (see [the controller page](controller-leviathan.md)). A nominal 48 V supply can read a little over 48 V with no load. Measure the open-circuit output and write the number here before connecting it. If it is above the lowest rating on the board it feeds, do not connect it. **TBC**

## Planning estimate: mains current

Bed heater: 650 W / 230 V = 2.83 A. Each supply draws up to about 2 A at full load (from the listings). Worst case with everything at full load: 2.83 + 2 + 2 = 6.83 A. This is a planning figure, not a design: the real fuse or breaker rating and the cable sizes must be chosen by a competent person for your country. The 6.83 A worst case sits under the 10 A shown on the mains filter's label and under the relay's roughly 10 A, but a part's label rating is not a substitute for that choice. **TBC**

## First power-on checklist

Do these in order, with the machine unplugged until a step says otherwise.

1. Photograph every connection before closing anything up.
2. Check the earth: with a multimeter, measure the resistance from the mains earth pin to each metal panel, extrusion and the SSR heatsink. Write the readings in the [pin map](pin-map.md). Every one should be a very low resistance. If one is open, stop.
3. Check every jumper and switch against the maker's current manual: fan header voltage jumpers, the supply selectors, CAN termination.
4. With the supplies connected to nothing, power each one and measure its output. Write down the voltages.
5. Power off. Connect the logic side first (controller, host), then power on and check the board comes up.
6. Power off. Connect the toolboard, fans and sensors one group at a time.
7. Connect the motors only with power off. Never plug in or unplug a stepper motor while the machine is powered, because it can destroy a driver.
8. Heater test last, watched, with a thermal-runaway check configured in the firmware.

## Safety

Mains wiring must follow your local rules and be done by a competent person. If you are not sure, use a qualified electrician. Keep mains terminals covered. The SSR and the heater's connections are at mains voltage. Information here is supplied as it is, with no warranty: see [`NOTICE.md`](../../../NOTICE.md).
