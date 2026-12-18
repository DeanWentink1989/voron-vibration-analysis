# Run notes

- Printer: Joker
- Run folder: 2026-10-01_01_shaper-calibrate
- Date and time: 2026-10-01, time not recorded
- Change since the previous run (one thing only): none known, first recorded run

Raw CSV files and graphs from this run are **not in the repo**. Add them to `data/` and `graphs/` if they still exist.

## Setup

- Accelerometer mount point (toolhead / frame corner / motor name): toolhead, EBB36 v1.2 onboard ADXL345
- Mounting method: not recorded
- Belt tension (Hz, each belt): not recorded. Belt similarity 98.6% in Shake&Tune
- X rail preload / Y rail preload: not recorded
- Motor run current (A RMS) and supply voltage: not recorded for this run. Current config is 1.4 A RMS at 24 V, earlier it was 1.2 A RMS at 48 V
- TMC mode (spreadCycle or stealthChop), microsteps: not recorded
- Feet / base: not recorded
- Panels on or off: not recorded
- Hotend and bed temperatures: not recorded
- Klipper and config version (commit): not recorded

## Results

| Axis | Main peak (Hz) | Second peak (Hz) | Recommended shaper | Frequency (Hz) | Max accel for that shaper |
|---|---|---|---|---|---|
| X | not recorded | not recorded | MZV | 65.4 | about 12,500 |
| Y | not recorded | not recorded | MZV | 44.6 | about 5,800 |

## Observations

- Y is the weak axis. The low shaper frequency limits usable acceleration.
- Belts about 98% similar (98.6% in Shake&Tune).
- Vibration profile 100% symmetrical.
- SCV 10, no corner problems at 8,000 mm/s² acceleration.

## Files

- data/: none saved
- graphs/: none saved
