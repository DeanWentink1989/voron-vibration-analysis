# Test procedure

How every run is measured. The aim is that two runs differ only in the one thing that was changed, and that someone else can repeat the test and get the same numbers. How the results are stored is in [`data-standard.md`](data-standard.md).

## Rules

1. Change one thing at a time, then rerun the same test.
2. Mount the accelerometer the same way every time: rigid, short screw, same position. Write the position in the run notes.
3. Same printer state every time: same temperatures, same chamber state, fans off or fixed, same belt tension unless that is the change.
4. Save every run to its own folder, raw data included.
5. At least 3 repeats of each condition. Refit the accelerometer for at least one of them.
6. Never edit raw files. Make graphs and tables from them.

## What to measure and where

| Mount point | What it shows | Use it for |
|---|---|---|
| Toolhead | The result Klipper's shaper tests use | Picking shaper type and frequency, acceleration limits |
| Frame, top corner of an upright | The frame's own resonance | Seeing whether the frame has its own peak |
| X beam, centre | The beam's own bending and twisting | Checking that a lighter or open-section beam has not added a peak |
| Motor housing | Each motor's own mode and the stepping vibration, which rises with speed | Comparing one motor against another, finding rough motors or loose mounts. **Do not pick shaper settings from motor data** |

## Instruments

Record these in every run's notes. They are part of the result.

- Accelerometer model and board, how it is wired, its sample rate. Klipper's ADXL345 support runs at 3200 Hz.
- Mounting: screw size, whether a printed mount or a direct bolt, and the position described well enough to put it back (distance from a named edge, which face).
- Cable routed so that it cannot pull or rattle against the part being measured.
- Belt tension in Hz, measured with the same method and the same belt span every time.
- Klipper commit and config commit, so the software state is known.
- The analysis tool and its version, for example Klipper's `calibrate_shaper` or Wobblescope v0.4.4. Numbers from different tools are never compared with each other, because their damping and shaper figures are worked out differently. See [`wobblescope.md`](wobblescope.md).

## Conditions

- Warm up the same way before every run (same bed and chamber temperatures, same soak time). Record ambient temperature as well.
- Fans fixed or off, as the run notes say. Panels on or off as the run says.
- Bed clear, nothing leaning on the frame, no one touching the machine during the sweep.
- Same time of day if the machine has been drifting thermally. At minimum, note the time.

## Steps (Klipper)

1. Wire the ADXL to the host or toolboard per the Klipper docs, add the `[adxl345]` and `[resonance_tester]` sections.
2. Check the sensor: `ACCELEROMETER_QUERY`, then `MEASURE_AXES_NOISE`. Write the noise numbers in the notes. If they are far above the previous run's, find out why before measuring.
3. Run the test per axis for the shaper numbers: `SHAPER_CALIBRATE AXIS=X`, then `AXIS=Y`.
4. For raw data, run `TEST_RESONANCES AXIS=X OUTPUT=raw_data` (and `AXIS=Y`). Raw data lets this repo's tool compute the spectrum itself and compare runs on equal terms.
5. Copy the files from `/tmp` on the host (`raw_data_x_*.csv`, `resonances_x_*.csv`, `calibration_data_x_*.csv`) into the run's `data/` folder, rename them per [`data-standard.md`](data-standard.md), and make `SHA256SUMS`.
6. Repeat steps 3 and 4 at least twice more. Refit the accelerometer before one of the repeats.
7. Make the graph on the host, for example: `~/klipper/scripts/calibrate_shaper.py /tmp/resonances_x_*.csv -o shaper_calibrate_x.png`. Put the PNGs in `graphs/`. Optional: import the same raw files into Wobblescope for a second view, following [`wobblescope.md`](wobblescope.md), and record its version.
8. Run the repo's tool for the peak table and the overlay against the previous run:
   `python3 tools/analyse_resonance.py compare <previous> <this> --labels previous this -o analysis/compare_x.png --json analysis/peaks_x.json`
9. Fill in `notes.md` from `templates/run-notes.md`: what changed, mount point, belt tension in Hz, rail preload, run current and voltage, shaper results and peaks.
10. Add a row to `printers/<name>/runs/README.md` and to the printer's `changelog.md`.

## What goes in a report

- Mean and range of the main peak frequency per axis and mount point, over the repeats.
- Klipper's recommended shaper and frequency, and the maximum acceleration it gives, for the toolhead mount.
- The overlay graph with the same axes in every report.
- A change is stated as real only if it passes the rule in [`data-standard.md`](data-standard.md#repeats-and-what-counts-as-a-difference).
- A short list of limits: what was not controlled, and what the data cannot show.

## File naming

Keep names consistent so runs line up: `<axis>_<mount>_<what>[_rNN].<ext>`, for example `x_toolhead_raw_r01.csv`, `y_frame-corner_resonances_r02.csv`, `x_motor-x1_raw_r01.csv`. Axis is `x` or `y`. Mount is `toolhead`, `frame-corner`, `x-beam-centre` or `motor-<name>`.

## Safety

- Test with the bed clear.
- Watch motor temperature on the first hard runs. Do not raise run current past the motor's rating.
- Check any new TMC or voltage settings against the board documentation before powering up.
- Mains wiring is checked by a qualified person before first power-up, and all extrusions and metal panels are earthed with a dedicated lug.
