# Test procedure

## Rules

1. Change one thing at a time, then rerun the same test.
2. Mount the accelerometer the same way every time: rigid, short screw, same position. Write the position in the run notes.
3. Same printer state every time: same temperatures, same chamber state, fans off or fixed, same belt tension unless that is the change.
4. Save every run to its own folder, raw data included.

## What to measure and where

| Mount point | What it shows | Use it for |
|---|---|---|
| Toolhead | The result Klipper's shaper tests use | Picking shaper type and frequency, acceleration limits |
| Frame, top corner of an upright | The frame's own resonance | Seeing whether the frame has its own peak |
| Motor housing | Each motor's own mode and the stepping vibration, which rises with speed | Comparing one motor against another, finding rough motors or loose mounts. **Do not pick shaper settings from motor data** |

## Steps (Klipper)

1. Wire the ADXL to the host or toolboard per the Klipper docs, add the `[adxl345]` and `[resonance_tester]` sections.
2. Check the sensor: `ACCELEROMETER_QUERY`, then `MEASURE_AXES_NOISE`.
3. Run the test per axis: `SHAPER_CALIBRATE AXIS=X`, then `AXIS=Y`. For raw data, `TEST_RESONANCES AXIS=X OUTPUT=raw_data`.
4. Copy the files from `/tmp` on the host (`resonances_x_*.csv`, `calibration_data_x_*.csv`) into the run's `data/` folder.
5. Make the graph on the host, for example: `~/klipper/scripts/calibrate_shaper.py /tmp/resonances_x_*.csv -o shaper_calibrate_x.png`. Put the PNGs in `graphs/`.
6. Fill in `notes.md` from `templates/run-notes.md`: what changed, mount point, belt tension in Hz, rail preload, run current and voltage, shaper results and peaks.
7. Add a row to `printers/<name>/runs/README.md` and to the printer's `changelog.md`.

## File naming

Keep names consistent so runs line up: `<axis>_<mount>_<what>.<ext>`, for example `x_toolhead_resonances.csv`, `y_frame-corner_shaper.png`, `x_motor-x1_resonances.csv`. Axis is `x` or `y`. Mount is `toolhead`, `frame-corner` or `motor-<name>`.

## Safety

- Test with the bed clear.
- Watch motor temperature on the first hard runs. Do not raise run current past the motor's rating.
- Check any new TMC or voltage settings against the board documentation before powering up.
