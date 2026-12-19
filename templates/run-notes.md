---
printer: red
run: YYYY-MM-DD_NN_label
date: 2026-12-20T10:30:00+02:00
change: the one thing changed since the previous run
previous_run: YYYY-MM-DD_NN_label or none
accelerometer:
  model:
  sample_rate_hz: 3200
  mount_point: toolhead | frame-corner | x-beam-centre | motor-<name>
  mounting: screw size, mount used, position (distance from a named edge)
belt_tension_hz:
  belt_a:
  belt_b:
  belt_a1:
  belt_b1:
  method: tool, belt span length in mm
rail_preload:
  x:
  y:
motor:
  model: 2504 | 2804 | other
  run_current_a_rms:
  supply_v:
  tmc_mode: spreadCycle | stealthChop
  microsteps:
  interpolate: true | false
driver:
  chip: tmc5160 | tmc2209
  sense_resistor_ohm:
  globalscaler:        # from DUMP_TMC
  chopper: {toff: , tbl: , hstrt: , hend: , tpfd: }
temperatures_c:
  ambient:
  bed:
  hotend:
  chamber:
panels: on | off
feet_base:
x_beam: stock | milled | tube
software:
  klipper_commit:
  config_commit:
analysis_tool: klipper calibrate_shaper | wobblescope vX.Y.Z | shake&tune vX.Y.Z
repeats:
  count: 3
  sensor_refitted_between: yes | no
---

# Run notes

Fill in the front matter above first. Key names are described in [`docs/data-standard.md`](../docs/data-standard.md).

## Noise check

`MEASURE_AXES_NOISE` output (x, y, z):

## Results

Per axis, over all repeats. Frequencies from [`tools/analyse_resonance.py`](../tools/README.md), shaper from Klipper's `SHAPER_CALIBRATE`.

| Axis | Main peak, mean (Hz) | Range over repeats (Hz) | Second peak (Hz) | Recommended shaper | Frequency (Hz) | Max accel for that shaper |
|---|---|---|---|---|---|---|
| X | | | | | | |
| Y | | | | | | |

## Observations

-

## Compared with the previous run

Main peak shift per axis, and whether it passes the rule in [`docs/data-standard.md`](../docs/data-standard.md#repeats-and-what-counts-as-a-difference) (bigger than the repeat range and bigger than one frequency step):

-

## Files

- `data/`:
- `graphs/`:
- `analysis/`:
