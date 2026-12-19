# Using Wobblescope for Red's resonance tests

Last updated: 2026-12-19. Read from [the project page](https://github.com/mjonuschat/wobblescope) and its release list, using page copies dated 2026-11-30 to 2026-12-04, so check the repository before relying on any detail here. Items marked **TBC** are not confirmed.

## Short answer

Use it, next to Klipper's own raw files, not instead of them.

- **Why:** it records several accelerometers in one sweep, fits Klipper's input shapers to each chip, and adds a belt comparison, a vibrations profile across speed and angle, an axis check and a live spectrum. It is free software (GPL-3.0-or-later) and builds on Shake&Tune.
- **For the frame tests:** one sweep can record the toolhead and a frame corner at the same moment, so both see exactly the same excitation. That suits the staged frame plan in [`frame-research.md`](../printers/red/frame-research.md#what-to-measure).
- **Cautions:** it is very new, its numbers differ on purpose from Klipper's and Shake&Tune's, it installs a service on the printer's host, and what it saves as raw data is not confirmed yet. The rules below deal with each.

## What it is

A resonance testing and analysis service for Klipper and Kalico, with the analysis shown in a web page. It runs on the printer's host and talks to Klipper through Moonraker. It supports ADXL345, LIS2DW and Beacon sensors. It can also import Klipper's raw CSV files.

| Tool | What it does |
|---|---|
| Resonance test | One test records several accelerometers. It recommends a shaper for each chip and one for all chips, and prints `[input_shaper]` lines |
| Belt comparison | Compares the two belts of a CoreXY or limited CoreXY printer |
| Vibrations profile | Records the toolhead across speeds and angles, and finds motor resonance and good or bad speed ranges |
| Axis map | Checks that each accelerometer axis matches a printer axis |
| Live view | Shows the spectrum as the machine moves |

Age and activity, from the release list: first release 2026-11-18, eight releases by 2026-12-02 (v0.4.4 was the latest then), none marked pre-release, and the page copy showed 1 star and no forks. Treat it as promising and still settling.

## What it gives Red

1. **Same-sweep, several mount points.** Toolhead, frame corner and beam centre can be measured together. That removes one source of difference between a toolhead run and a frame run. The accelerometers cannot all be on one board: each needs its own connection (for example one on the EBB36 and one on the Leviathan or the Pi). Which board gets which is **TBC**.
2. **Per-chip shaper fits.** A shaper picked from the toolhead sensor only is still the rule (see below).
3. **Vibrations profile.** Useful for the motor runs in [`runs/README.md`](../printers/red/runs/README.md), such as comparing the motors and the 24 V against 48 V run.
4. **Belt comparison.** Its page covers CoreXY and limited CoreXY. Whether it makes sense for an AWD belt path is **TBC**. Try it, and record what it says without acting on it until it is understood.

## Rules for Red

1. **Klipper's raw files stay the primary record.** [`data-standard.md`](data-standard.md) says raw data is never edited and every number traces to a raw file. So the default workflow is: run `TEST_RESONANCES AXIS=X OUTPUT=raw_data` as in [`test-procedure.md`](test-procedure.md), copy the CSV files into the run's `data/` folder, make `SHA256SUMS`, then **import those files into Wobblescope** for the graphs and shaper fits. If a multi-sensor Wobblescope session is used instead, its saved session is the raw record: copy it into `data/` untouched and checksum it, but only after the first-session check below has shown what it contains.
2. **Record the tool and version in every run.** New front matter key `analysis_tool`, for example `wobblescope v0.4.4`. Pin the version for a whole series of runs. Do not update in the middle of a series. If it has to change, start a new run and say so.
3. **Compare like with like.** Its shaper and damping figures differ from Klipper's `calibrate_shaper` and from Shake&Tune on purpose. Main differences, from its own notes: damping is measured at half the peak height instead of 70%, so lightly damped resonances give a lower damping ratio; the shaper search goes past 150 Hz when the test range does, where Shake&Tune stops at 150 Hz; less smoothing is applied, so more weak peaks show above about 100 Hz; and the belt health score also checks relative strength. Never put a Wobblescope number and a Klipper or Shake&Tune number in the same comparison. Report each tool's numbers separately.
4. **The repo's own peak table decides "real change".** [`tools/analyse_resonance.py`](../tools/README.md) works from the raw spectrum and applies the rule in [`data-standard.md`](data-standard.md#repeats-and-what-counts-as-a-difference). Wobblescope's graphs and shaper picks sit beside it.
5. **Shaper settings come from the toolhead sensor only.** Frame, beam and motor data are for finding problems, as in [`test-procedure.md`](test-procedure.md).
6. **Fix the sweep settings.** A test starts from the settings in the Klipper config and they can be changed per test. Write the sweep range, acceleration per Hz and speed in Hz per second in the run notes, and write down any override. Files imported without sweep settings are assumed to start at 5 Hz.
7. **Write down its before-test and after-test commands, and the "input shaping during a hold" setting,** if they are used. They change what the machine is doing during a run.
8. **The usual repeat rule applies.** At least 3 repeats of each condition, with the sensor refitted for one. Several sensors in one sweep do not replace repeats.

## Installing it safely

This is done on your own printer's host, not here. The project is new, so go slowly.

1. **Read before running.** The install command is a short script that downloads the real installer from the latest GitHub release and checks it against a checksum published in the same release. That catches a corrupted download. It does not protect against a compromised release, and there is no signature. Download the script and the installer, read them, and only then run them.
2. **Pin a version** with `--version`, for example the latest at the time, and write it in the run notes.
3. **Back up the host first.** Make an image of the SD card or disk. Install with the printer idle. The tool refuses to run during a print.
4. **Keep its config file private.** It stores the Moonraker API key in plain text, so the file should be readable only by you (mode 0600). **Never copy that file, a log or a screenshot showing the key into this repository.** The repo's `.gitignore` blocks the usual secret names, but check.
5. **Network.** Access follows Moonraker's `trusted_clients`. Keep the host off the public internet. The web page and the API key travel over plain http on your network.
6. **Storage.** Old sessions are deleted once the total passes a cap (default 2,048 MiB). Pin the sessions you need, or raise the cap, and copy each run into the repo straight away.
7. **Motion.** A test moves the toolhead. Home first, bed clear, emergency stop in reach.

## First-session check

Do this once, before relying on it. About half an hour.

1. Run `ACCELEROMETER_QUERY` and `MEASURE_AXES_NOISE` and write the noise numbers down.
2. Run one X test with Wobblescope, toolhead sensor only. Write down the version, the sweep settings and the shaper it recommends.
3. Look in its storage folder (by default a `wobblescope` folder next to Moonraker's `config` folder). Write down which files a session contains and whether the raw samples are in them and in what format. **TBC**
4. Run the same test with `TEST_RESONANCES AXIS=X OUTPUT=raw_data`, import the CSV into Wobblescope, and run `python3 tools/analyse_resonance.py peaks` on it. The main peak should agree with Wobblescope's within one frequency step. A different damping ratio or shaper recommendation is expected, for the reasons above.
5. Record the result in this page under a new heading, "First-session results", and then confirm or change rule 1.

## Licence and credit

Wobblescope is GPL-3.0-or-later. It is used here as a tool: none of its code or documentation is copied into this repository, and the graphs in reports are of our own data. A graph made by it is credited "Analysed with Wobblescope vX.Y.Z (GPL-3.0-or-later)". Listed in [`NOTICE.md`](../NOTICE.md).

## What is not confirmed

- What a saved session contains, and whether its raw samples can be exported unchanged (first-session check, step 3).
- Whether its belt comparison means anything on an AWD belt path.
- What the downloaded installer itself does. Only the short script that fetches it was read.
- How the project develops. It had one release a day or so in its first two weeks, so check the release notes before pinning a version.

## Sources

- [Wobblescope repository](https://github.com/mjonuschat/wobblescope) and its [releases](https://github.com/mjonuschat/wobblescope/releases)
- Its notes on the [differences from Shake&Tune](https://github.com/mjonuschat/wobblescope/blob/main/docs/differences-from-shaketune.md) and its [install script](https://github.com/mjonuschat/wobblescope/blob/main/install.sh)
- [Klipper: measuring resonances](https://www.klipper3d.org/Measuring_Resonances.html) and [resonance compensation](https://www.klipper3d.org/Resonance_Compensation.html)
- [Shake&Tune](https://github.com/Frix-x/klippain-shaketune)
