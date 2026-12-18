# Red test runs

Each run gets its own folder:

```
runs/YYYY-MM-DD_NN_short-label/
  notes.md      copy of templates/run-notes.md, filled in (front matter plus notes)
  data/         raw CSV files from Klipper, untouched, with SHA256SUMS
  graphs/       PNG graphs
  analysis/     peak tables and comparison graphs from tools/analyse_resonance.py
```

`NN` is a counter for that day (01, 02, ...). Example: `2026-12-20_01_stock-2wd`.

## Plan: change one thing at a time

Run the same test after each step, same mounting method every time. Steps 1 to 3 are the three configurations compared in the [reports](../../../reports/README.md).

1. `stock-2wd`: standard frame, two-wheel drive. Toolhead X and Y, then frame corner, then each motor.
2. `stock-awd`: standard frame, all-wheel drive.
3. `custom-frame`: rebuilt on the 4040 PG20 frame, AWD, panels off.
4. `custom-frame-panels`: panels bolted on.
5. `x-beam-milled`: swap to the milled slotted-channel X beam, nothing else. Also measure at the beam centre. Details and the checks before it: [`../x-beam.md`](../x-beam.md). Runs 6 onwards use whichever beam is kept, and the notes say which.
6. `feet`: change to hard adjustable feet on a heavy solid base.
7. `belt-tension-a`, `belt-tension-b`: step the belt tension, note Hz each time.
8. `x-rail-preload`: Z0 vs Z1 on the X rail, if both are available.
9. `motor-current`: step run current from 1.4 A RMS, watch motor temperature.
10. `voltage`: 24 V vs 48 V on the XY motors.
11. `x-beam-tube`: swap to the hollow tube X beam, only if it goes ahead.
12. `damping-fill`: silicone and lead shot in the extrusion channels, last.

Every run follows [`docs/test-procedure.md`](../../../docs/test-procedure.md): at least 3 repeats, the accelerometer refitted for one, and the data stored as in [`docs/data-standard.md`](../../../docs/data-standard.md).

## Earlier results from Dean's other Voron builds

Shaper results from [`first-build`](../../first-build/README.md) and [`joker`](../../joker/README.md) are in their own folders for reference. If the old machine being rebuilt into Red is one of them, its numbers are a rough pre-rebuild baseline, but run `stock-2wd` and `stock-awd` anyway so the data is measured the same way as every later run.

## Run index

| Run folder | Change from previous run | Result in one line |
|---|---|---|
| none yet | | |
