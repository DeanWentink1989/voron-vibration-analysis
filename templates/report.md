# Resonance report: <configuration>, <date>

**Status:** draft | measured | reviewed

## Summary

One short paragraph: what was changed, what moved, by how much, and what to do next. Numbers carry their unit and their spread.

## Machine and configuration

What is in the machine for this report: frame, gantry and drive, belts and pulleys, motors and drivers, supply voltage, toolhead and its mass if known, panels on or off. Link to the printer page.

## Disclosure

Name every part in this report that was supplied or supported by its maker or a sponsor (see [`SPONSORS.md`](../SPONSORS.md)), and any other connection you have to a maker of a part tested. If there is none, say so. State that the result is published whatever it shows.

## Method

How it was measured, in a few lines. Link to [`docs/test-procedure.md`](../docs/test-procedure.md) and [`docs/data-standard.md`](../docs/data-standard.md), and say anything that differs from them.

- Accelerometer, sample rate, mount points
- Number of repeats per condition, and whether the sensor was refitted
- Analysis: `tools/analyse_resonance.py` (version = repo commit)

## Runs compared

| Run | Change | Date | Folder |
|---|---|---|---|
| | | | |

## Results

Per axis and mount point. Mean of the repeats, with the range.

| Run | Axis | Mount | Main peak mean (Hz) | Range (Hz) | Shaper | Shaper Hz | Max accel |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## What changed between runs

Which peaks moved, appeared or disappeared, and which change caused it. A shift counts only if it is larger than the repeat range and larger than one frequency step. Everything else is "no measurable change".

## Repeatability and limits

- Repeat range for each condition, and the frequency step of the spectrum
- What was not controlled (temperature drift, belt wear, cable position)
- What the data can't show

## Recommended settings

```
[input_shaper]
# paste the settings
```

## Data

Run folders and the checksum files, so every number can be checked:

- `printers/<name>/runs/<folder>/data/SHA256SUMS`

## To repeat this

The commands, in order, that turn the raw files into the tables and graphs above.

## Next change to test

One thing only.
