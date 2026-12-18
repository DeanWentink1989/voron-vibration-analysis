# Report 3: custom 4040 frame, all-wheel drive

**Status:** waiting for the rebuild and data.

## Configuration

Custom frame from 4040 PG20 extrusion with a 2040 floor ring, 470 mm members and rigid aluminium panels, running the same all-wheel-drive gantry as report 2. Only the frame changes from report 2. Frame drawings and spec: [`printers/red/frame.md`](../../printers/red/frame.md).

## Runs compared

| Run | Change | Date |
|---|---|---|
| `stock-awd` | Starting point, from report 2 | |
| `custom-frame` | Rebuilt on the 4040 PG20 frame, panels off | |
| `custom-frame-panels` | Panels bolted on | |

## Results

| Run | Axis | Main peak (Hz) | Shaper | Shaper Hz | Max accel |
|---|---|---|---|---|---|
| `stock-awd` | X | | | | |
| `stock-awd` | Y | | | | |
| `custom-frame` | X | | | | |
| `custom-frame` | Y | | | | |
| `custom-frame-panels` | X | | | | |
| `custom-frame-panels` | Y | | | | |

## What changed between runs

Which peaks moved, appeared or disappeared after the frame change, and after the panels went on. Include the frame-corner measurement, which shows whether the frame has a peak of its own.

## Graphs

Add the shaper graphs and raw data from the run folders here.

## Recommended settings

```
[input_shaper]
# paste the settings
```

## Disclosure

The LDO Monolith CNC gantry and the LDO Kraken V3 motors in this report are made by LDO Motors, which supports this project. See [`SPONSORS.md`](../../SPONSORS.md). The result is published with its raw data whatever it shows.

## Method and data

Measured as set out in [`docs/test-procedure.md`](../../docs/test-procedure.md): at least 3 repeats per condition, the accelerometer refitted for one of them, mean and range reported. A difference is called real only under the rule in [`docs/data-standard.md`](../../docs/data-standard.md#repeats-and-what-counts-as-a-difference). Raw files and checksums are in the run folders. Peak tables and overlays come from [`tools/analyse_resonance.py`](../../tools/README.md).
