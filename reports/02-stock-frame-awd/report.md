# Report 2: stock frame, all-wheel drive

**Status:** waiting for data.

## Configuration

Same standard Voron 2.4 350 frame as report 1, with the gantry changed to all-wheel drive (LDO Monolith CNC gantry, four XY motors). Only the drive changes from report 1.

## Runs compared

| Run | Change | Date |
|---|---|---|
| `stock-2wd` | Starting point, from report 1 | |
| `stock-awd` | Drive changed from two-wheel to all-wheel | |

## Results

| Run | Axis | Main peak (Hz) | Shaper | Shaper Hz | Max accel |
|---|---|---|---|---|---|
| `stock-2wd` | X | | | | |
| `stock-2wd` | Y | | | | |
| `stock-awd` | X | | | | |
| `stock-awd` | Y | | | | |

## What changed between runs

Which peaks moved, appeared or disappeared after the drive change.

## Graphs

Add the shaper graphs and raw data from the run folders here.

## Recommended settings

```
[input_shaper]
# paste the settings
```

## Disclosure

The LDO Monolith CNC gantry in this report is made by LDO Motors, which supports this project. See [`SPONSORS.md`](../../SPONSORS.md). The result is published with its raw data whatever it shows.

## Method and data

Measured as set out in [`docs/test-procedure.md`](../../docs/test-procedure.md): at least 3 repeats per condition, the accelerometer refitted for one of them, mean and range reported. A difference is called real only under the rule in [`docs/data-standard.md`](../../docs/data-standard.md#repeats-and-what-counts-as-a-difference). Raw files and checksums are in the run folders. Peak tables and overlays come from [`tools/analyse_resonance.py`](../../tools/README.md).
