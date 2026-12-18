# Analysis tools

Small scripts that make the same peak table and graph from the same data every time.

## `analyse_resonance.py`

Reads Klipper accelerometer CSV files and reports resonance peaks. It understands two kinds of file, found from the header line:

| File | Where it comes from | Header |
|---|---|---|
| Raw data | `TEST_RESONANCES AXIS=X OUTPUT=raw_data` | `#time,accel_x,accel_y,accel_z` |
| Processed response | `SHAPER_CALIBRATE` (`calibration_data_*.csv`) or `TEST_RESONANCES` (`resonances_*.csv`) | `freq,psd_x,psd_y,psd_z,psd_xyz` |

For raw data it computes the power spectral density with Welch's method (Hann window, 50 % overlap, 4096-sample segments by default, so about 0.8 Hz per frequency step at 3200 Hz). It does not correct for the sweep's excitation, so use it to compare runs made the same way, not as an absolute transfer function.

It does **not** recommend an input shaper. Use Klipper's own `SHAPER_CALIBRATE` output for that.

### Install

```
pip install -r tools/requirements.txt
```

Only numpy and matplotlib are needed.

### Peak table

```
python3 tools/analyse_resonance.py peaks runs/.../data/x_toolhead_raw_r01.csv --plot peaks.png
```

Prints a table: peak frequency (refined between spectrum bins), PSD, and full width at half height (FWHM). The header of the table gives the frequency step, so you can tell what the numbers are good to.

### Compare runs

```
python3 tools/analyse_resonance.py compare stock.csv custom.csv \
    --labels "stock frame, AWD" "custom frame, AWD" -o compare_x.png --json peaks_x.json
```

One graph, one colour per run, main peak marked. The colours are colour-blind safe. Use `--column psd_x` (processed) or `--column x` (raw) to look at a single axis of the sensor, `--fmin` and `--fmax` to change the band, `--linear` for a linear y axis.

### Reading the numbers

- Peak frequency is good to about one frequency step plus noise. A single run is not enough to call a small shift real: see [`docs/data-standard.md`](../docs/data-standard.md#repeats-and-what-counts-as-a-difference).
- FWHM is a width in Hz. Use it to compare runs, not as a damping value.
- A peak is only listed if it stands clear of its surroundings: at least 30 % of its own height above the valleys on each side (`--min-prominence`, lower it to see the small bumps). Bumps on the shoulder of a big peak are mostly noise. Repeats show which peaks come back every time.

## `selftest.py`

```
python3 tools/selftest.py
```

Checks the analysis against synthetic signals whose peaks, widths and shifts are known exactly: it must find the peaks within 1 Hz, rank them correctly, recover the sample rate and measure a +10 % shift as +10 %. Nothing in it is measured data. Run it after any change to the analysis script.
