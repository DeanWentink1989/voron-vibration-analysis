# Data standard

How results are stored so that anyone can check them, repeat them, and compare one run with another. The rule behind all of it: **every number in a report can be traced back to a raw file in this repo.**

## Principles

1. **Raw data is never edited.** The CSV files from Klipper go into the run folder as they came off the host. Graphs and tables are made from them, never the other way round.
2. **One run, one folder.** A run is one set of measurements on one machine in one state. Anything that changes the machine starts a new run.
3. **One change at a time.** Each run changes one thing from the run before it, and the notes say what.
4. **Repeat before you believe.** A number goes into a report only if it comes from at least 3 repeats of the same condition (see [Repeats](#repeats-and-what-counts-as-a-difference)).
5. **Write down what you did.** Mounting, belt tension, temperatures, current, software version. A result without its conditions can't be compared.

## Run folder

```
printers/<name>/runs/YYYY-MM-DD_NN_label/
  notes.md          front matter (machine-readable) plus the human notes, from templates/run-notes.md
  data/             raw Klipper CSV files, untouched
    SHA256SUMS      checksums of everything in data/, made once when the files are copied in
  graphs/           PNG graphs, made from data/
  analysis/         output of tools/analyse_resonance.py (peak tables as JSON, comparison graphs)
```

`NN` counts the runs on that day. `label` is short and lower case, for example `stock-2wd`, `custom-frame`, `x-beam-milled`.

### Checksums

Right after copying the files in:

```
cd data && sha256sum *.csv > SHA256SUMS
```

Later, `sha256sum -c SHA256SUMS` proves nothing has changed.

## File names

`<axis>_<mount>_<what>[_rNN].<ext>`

| Part | Values |
|---|---|
| axis | `x` or `y` |
| mount | `toolhead`, `frame-corner`, `x-beam-centre`, or `motor-<name>` (for example `motor-x1`) |
| what | `raw`, `resonances`, `calibration`, `shaper` (graph) |
| rNN | repeat number, `r01`, `r02`, `r03`, and so on |

Examples: `x_toolhead_raw_r01.csv`, `y_frame-corner_resonances_r03.csv`, `x_toolhead_shaper_r01.png`.

Keep Klipper's timestamp out of the name (it is in the file) so runs line up in a directory listing.

## Front matter in notes.md

The top of every `notes.md` is a block of `key: value` lines between two `---` lines. Tools and reviewers read it, so keep the key names. The full template is [`templates/run-notes.md`](../templates/run-notes.md).

| Key | Meaning |
|---|---|
| `printer`, `run`, `date` | Which machine, which folder, ISO 8601 date and time with offset (South Africa is `+02:00`) |
| `change` | The one thing changed since the previous run |
| `previous_run` | Folder name of the run it is compared against |
| `accelerometer` | Model, mount point, mounting method, sample rate in Hz |
| `belt_tension_hz` | Each belt, measured the same way every time |
| `rail_preload` | X and Y rail preload codes |
| `motor` | Motor model, run current in A RMS, supply voltage, TMC mode, microsteps, interpolation |
| `driver` | Driver chip, sense resistor, `GLOBALSCALER` from `DUMP_TMC`, and the chopper registers (TOFF, TBL, HSTRT, HEND, TPFD). Needed to compare motor and driver tests |
| `temperatures_c` | Ambient, bed, hotend, chamber, and motor temperatures if logged |
| `software` | Klipper commit, config commit |
| `analysis_tool` | The tool that made the graphs and shaper numbers, with its version, for example `wobblescope v0.4.4` or `klipper calibrate_shaper`. Compare only numbers from the same tool |
| `repeats` | How many repeats, and whether the sensor was removed and refitted between them |

## Units and conventions

| Quantity | Unit |
|---|---|
| Frequency | Hz |
| Acceleration | mm/s² (what Klipper logs) |
| Run current | A RMS (Klipper's `run_current`) |
| Voltage | V |
| Temperature | °C |
| Length | mm |
| Mass | g, with the scale's resolution written next to it |
| Belt tension | Hz of the belt's first mode, with the belt span length and the tool used |

Axes follow Klipper: X and Y are the toolhead axes, not the motor names.

## Repeats and what counts as a difference

Peak frequencies from one run have a spread caused by the measurement itself: the frequency step of the spectrum, noise, and how the sensor was fitted. So:

- Take **at least 3 repeats** of each condition. For at least one repeat, remove the accelerometer and refit it, so mounting variation is in the spread.
- For each condition report the **mean and the range** (lowest and highest) of the main peak frequency across the repeats.
- A change between two conditions is called **real** only if the difference in mean frequency is **larger than the biggest repeat range of the two conditions, and larger than one frequency step** of the spectrum. The analysis tool prints the frequency step.
- Anything smaller is reported as "no measurable change".
- Peak height (PSD) varies more than peak frequency between runs. Quote heights only as a comparison inside one run, or as a ratio between conditions with the same spread rule applied.

This rule is deliberately plain. If a better statistical test is wanted, that is a change to this page, made on its own, not slipped into a report.

## Analysis

[`tools/analyse_resonance.py`](../tools/README.md) reads the raw or processed Klipper CSV files and gives the same peak table and overlay graph every time. It does not choose input shaper settings. Take the shaper type and frequency from Klipper's `SHAPER_CALIBRATE` output and copy them into the notes.

## Before you publish anything

This repo is public. Check each of these before a commit:

- No names, addresses, phone numbers, email addresses or account names, in files or in photos. Look at labels, parcels, screens, and the background of every photo.
- Photos are re-saved without metadata (EXIF can hold a position). [`printers/red/photos/`](../printers/red/photos/) shows how they were prepared.
- No secrets: Wi-Fi or API keys, `moonraker.secrets`, tokens. The `.gitignore` blocks the usual names, but check anyway.
- Config files are trimmed to what is needed to repeat the test.
