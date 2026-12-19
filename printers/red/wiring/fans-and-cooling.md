# Fans and cooling

Last updated: 2026-12-19. Items marked **TBC** are not confirmed yet.

## Every fan on Red

| Fan | Qty | Where | Voltage | Control | Header | Status |
|---|---|---|---|---|---|---|
| Bed fan, 5015 | 4 | Chamber, over the bed | **TBC** | **TBC** | **TBC** | Listed by owner |
| Exhaust, 4025 axial | 1 | Chamber exhaust. Make **TBC**: written as "Meanwell" (Mean Well is known for power supplies, so confirm the make and model). An earlier note said 6020 | **TBC** | From the chamber thermistor | **TBC** | Listed by owner |
| Electronics bay, Sunon MagLev | 4 | Electronics bay. Size **TBC**. An earlier note said 2 electronics fans | **TBC** | **TBC** | **TBC** | Listed by owner |
| Driver cooling | 4 | Blowing directly over the stepper drivers. Make and size **TBC** | **TBC** | **TBC** | **TBC** | Listed by owner |
| Controller MCU fan | 1 | On the controller | **TBC** | **TBC** | **TBC** | Earlier note |
| Hotend cooling fan | 1 | Toolhead | **TBC** | **TBC** | EBB, **TBC** | |
| Part-cooling blower, Eco Turbo kit | 1 | Toolhead | See below | PWM signal | **TBC** | In hand |

In the 2026-12-19 progress photos, four round parts with blue labels sit one in each corner of the electronics bay frame. They look like the four Sunon MagLev fans, but the photos do not show the size or the voltage. A photo of the Eco Turbo control board, not published here, shows terminals marked TURBO, +FAN and POWER-. Match every wire to the maker's wiki below before powering it. **Read from photos, confirm**

**Check the voltage on every fan label.** A 12 V fan on a 24 V header burns out within moments, and a 24 V fan on 12 V barely turns. MagLev fans come in several voltages, so do not assume.

## The Eco Turbo blower kit

BTT's wiki page for the kit: [Eco Turbo Kit](https://global.bttwiki.com/Eco%20Turbo%20Kit.html), read 2026-12-19. This page is not copied here. The points that matter for wiring:

- The kit has its own small control board. It is powered from **24 V DC**, and the blower plugs into that board.
- The board takes a **PWM control signal** of 5 V to 24 V from a fan header on the controller.
- BTT warns that **the FAN- terminal of the signal input is not ground.** Do not treat it as ground, and do not tie it to ground.
- BTT says the blower and the main board should share a power-supply ground, or the grounds of the two supplies should be joined.
- BTT says not to connect the blower to the main board through the kit's "turbo" interface.
- Wire colours and pin order are shown only in pictures on the wiki. Read them there.
- BTT's suggested Klipper settings: `max_power: 1`, `off_below: 0.15`. Treat them as a starting point.

Red's earlier fault, a reversed-polarity connection on fan header FAN0 with a 5 V jumper that killed the controller's 3.3 V rail, involved this kit. It is not known whether the warning above is related. Before reconnecting, with everything off, check the signal wires against BTT's pictures, check the header's voltage jumper, and measure.

## During resonance tests

Every fan is set to a fixed speed or off, and the state is recorded in the run notes, because a fan changes both the airflow and the vibration. See [`docs/test-procedure.md`](../../../docs/test-procedure.md).
