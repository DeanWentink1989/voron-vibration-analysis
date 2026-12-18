# Build guide: Red, a Voron 2.4 350 with a rigid frame and an AWD gantry

How the machine is built, in order, and how far each step is documented. This is the map: each step links to the page that holds the detail.

Last updated: 2026-12-18. The build is in progress. Where something is not decided yet, the page says **TBC**. Nothing here is guessed to fill a gap.

## What you are building

A Voron 2.4 350 with:

- a custom **4040 PG20 aluminium frame** (550 x 550 mm outside, 655 mm high) with a 2040 floor ring and rigid 3 mm aluminium panels,
- the **LDO Monolith CNC gantry** in all-wheel-drive (AWD) form, four motors on 9 mm belts,
- **LDO Kraken V3 motors** on 48 V,
- a milled lightweight **X beam** to be tested after the frame.

The point of the build is to **measure** what a stiffer frame and drive do to the machine's resonance and input shaper, with data anyone can check. See the [three reports](../reports/README.md).

## Before you start

You need to be comfortable with: a Voron 2.4 build (Klipper, CAN or USB toolboards, TMC drivers), cutting and tapping aluminium extrusion, and mains wiring done safely. **Have mains wiring checked by a qualified person before first power-up, and earth every extrusion and metal panel with a dedicated lug.** Anodised aluminium is not a reliable earth path.

Tools: flat reference surface, engineer's square, callipers, drill and taps, dial indicator, hex keys, a scale, an accelerometer (ADXL) and a way to mount it rigidly.

## The stages

| Stage | What | Where it is written down | Status |
|---|---|---|---|
| 1 | **Baseline**: measure the stock frame with 2WD, then with AWD | [`docs/test-procedure.md`](test-procedure.md), reports [1](../reports/01-stock-frame-2wd/report.md) and [2](../reports/02-stock-frame-awd/report.md) | Stock 2WD measured, data to be added. AWD to do |
| 2 | **Decide the details the frame depends on**: Moduism profile drawing, bolt stagger, rail spacing against the Monolith CAD, top brackets against the drives | [`frame.md`](../printers/red/frame.md#open-items-before-cutting-or-drilling) | Open. Drilling waits on these |
| 3 | **Cut and machine the frame**: cut 3 mm long, face to size, drill and tap the blind joints | [`cut-list.pdf`](../printers/red/build/cut-list.pdf) | Written, gated by stage 2 |
| 4 | **Assemble the frame**: bottom frame, uprights, floor ring, top frame, base sheet, panels | [`assembly-manual.pdf`](../printers/red/build/assembly-manual.pdf) | Written, gated by stage 2 |
| 5 | **Gantry**: build the Monolith AWD gantry on the frame | [`monolith-awd-gantry.md`](../printers/red/components/monolith-awd-gantry.md) and LDO's own manuals | Documented, layout and batch **TBC** |
| 6 | **Motors and drivers**: four Kraken V3, hand-tuned TMC settings, 48 V | [`kraken-v3-motors.md`](../printers/red/components/kraken-v3-motors.md), [Red README](../printers/red/README.md#motors-and-drivers) | Documented, thermistor type and shaft **TBC** |
| 7 | **Electronics and wiring**: controller, PSUs, bed, fans, thermistors | [Red README](../printers/red/README.md#electronics), [`bom.md`](../printers/red/bom.md) | Partly decided, thermistor count and one board **TBC** |
| 8 | **Toolhead** | [Red README](../printers/red/README.md#toolhead-parts-on-hand) | Undecided |
| 9 | **Measure the rebuilt machine**: frame without panels, then with panels | [`runs/README.md`](../printers/red/runs/README.md), report [3](../reports/03-custom-frame-awd/report.md) | To do |
| 10 | **X beam**: test the milled channel as its own run | [`x-beam.md`](../printers/red/x-beam.md) | Planned, mass **TBC** |
| 11 | **Tune one thing at a time**: feet, belt tension, preload, motor current, voltage | [`runs/README.md`](../printers/red/runs/README.md) | Planned |
| 12 | **Damping fill** in the extrusion channels, last, after the shaper tests | [`frame.md`](../printers/red/frame.md#later-ideas) | Idea |

## Reading order if you want to build your own

1. This page, then the [glossary](glossary.md) if a term is new.
2. [`frame.md`](../printers/red/frame.md): the design and why.
3. The [cut list](../printers/red/build/cut-list.pdf) and the [assembly manual](../printers/red/build/assembly-manual.pdf).
4. [LDO's Monolith documents](../printers/red/components/monolith-awd-gantry.md#official-documents-ldo--monolith3d), then [the motors](../printers/red/components/kraken-v3-motors.md).
5. [Test procedure](test-procedure.md) and [data standard](data-standard.md), so your results can be compared with these.

## If you change something

Copy the idea, not the numbers. Every dimension here was chosen for one machine. Change a length and the height chain, the panel holes and the cut list all change with it: the drawing script [`printers/red/drawings/make_drawings.py`](../printers/red/drawings/make_drawings.py) has the dimensions in one block and redraws everything from them.

## Credits

The 2.4 is the [Voron Design](https://vorondesign.com/) printer. The gantry and motors are LDO's, see [`SPONSORS.md`](../SPONSORS.md) for the thanks that belong here.
