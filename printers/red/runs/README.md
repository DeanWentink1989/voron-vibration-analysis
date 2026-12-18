# Red test runs

Each run gets its own folder:

```
runs/YYYY-MM-DD_NN_short-label/
  notes.md      copy of templates/run-notes.md, filled in
  data/         raw CSV files from Klipper
  graphs/       PNG graphs
```

`NN` is a counter for that day (01, 02, ...). Example: `2026-12-20_01_baseline-old-frame`.

## Plan: change one thing at a time

Run the same test after each step, same mounting method every time.

1. `baseline-old-frame`: current frame, before the rebuild. Toolhead X and Y, then frame corner, then each motor.
2. `new-frame`: rebuilt on the 4040 PG20 frame, panels off.
3. `new-frame-panels`: panels bolted on.
4. `feet`: change to hard adjustable feet on a heavy solid base.
5. `belt-tension-a`, `belt-tension-b`: step the belt tension, note Hz each time.
6. `x-rail-preload`: Z0 vs Z1 on the X rail, if both are available.
7. `motor-current`: step run current from 1.4 A RMS, watch motor temperature.
8. `voltage`: 24 V vs 48 V on the XY motors.
9. `x-beam-tube`: swap to the hollow tube X beam if it goes ahead.
10. `damping-fill`: silicone and lead shot in the extrusion channels, last.

## Run index

| Run folder | Change from previous run | Result in one line |
|---|---|---|
| none yet | | |
