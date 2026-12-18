# Your first measurement

Goal: a resonance measurement on your own printer that someone else can repeat and check. Allow about an hour the first time. This page is the short version. The full rules are in the [test procedure](test-procedure.md) and the [data standard](data-standard.md).

## What you need

- A printer running Klipper, with an ADXL345 (or compatible) accelerometer wired in and set up as in [Klipper's guide to measuring resonances](https://www.klipper3d.org/Measuring_Resonances.html).
- A computer with Python 3. The printer's host (Raspberry Pi or similar) works, so does a PC.
- A copy of this repository: `git clone https://github.com/DeanWentink1989/voron-vibration-analysis`, or download the ZIP from the green **Code** button.
- Then, once: `pip install -r tools/requirements.txt` and `python3 tools/selftest.py`. The self-test should end with every check passing.

## The steps

1. **Pick one thing to change.** Write down what it is before you start, for example "belt tension from 110 Hz to 120 Hz". If you change two things you cannot tell which one did it.
2. **Mount the sensor.** Rigid, short screw, same place every time. Write the position down so you can put it back, and photograph it (see [`CONTRIBUTING.md`](../CONTRIBUTING.md) before sharing photos).
3. **Check the sensor.** Run `ACCELEROMETER_QUERY`, then `MEASURE_AXES_NOISE`. Note the noise numbers. If they are far higher than last time, find out why before measuring.
4. **Warm up and stand clear.** Same warm-up every time, bed clear, fans as the notes say, nobody touching the machine during the sweep.
5. **Record the raw data.** Run `TEST_RESONANCES AXIS=X OUTPUT=raw_data`, then the same for `AXIS=Y`. The machine shakes and sounds harsh. That is normal.
6. **Repeat at least 3 times.** Take the sensor off and refit it before one repeat. This tells you how much the result moves by chance, and without it you cannot call a change real.
7. **Copy the files off the printer.** They are in `/tmp` on the host: `raw_data_x_*.csv`, `raw_data_y_*.csv`. Use `scp`, or an SFTP program such as WinSCP.
8. **Store them properly.** Put them in a new run folder (`printers/<name>/runs/YYYY-MM-DD_NN_label/data/`), name them as the data standard says (for example `x_toolhead_raw_r01.csv`), and make the checksum file with `sha256sum *.csv > SHA256SUMS`. Never edit a raw file.
9. **Look at the peaks.** `python3 tools/analyse_resonance.py peaks x_toolhead_raw_r01.csv --plot peaks.png` prints the resonance peaks and draws them.
10. **Make the change, measure again, compare.** `python3 tools/analyse_resonance.py compare before.csv after.csv --labels before after -o compare_x.png`
11. **Decide if it is real.** A change counts only if it is bigger than the spread between your repeats and bigger than one frequency step (the tool prints the step). Otherwise the honest answer is "no measurable change".
12. **Share it.** Fill in the run notes from [`templates/run-notes.md`](../templates/run-notes.md), then open an issue with the **Share measurement data** form or send a pull request.

## Common mistakes

- **A loose sensor mount.** It makes peaks that are not the machine's. Tighten it and measure again.
- **Changing belt tension, temperature or fans between runs** and not writing it down.
- **Measuring once.** One run cannot show how much the result varies.
- **Editing or renaming raw files without keeping the originals.**
- **A cable that tugs or rattles** against the part you are measuring.
- **Sending configuration files with secrets in them.** Remove passwords, keys and webhook URLs first.

## What the numbers mean

A peak is a frequency at which the machine rings. A higher main peak usually lets Klipper's input shaper allow a higher acceleration. This repository's tool finds and compares peaks. It does not choose a shaper: use Klipper's `SHAPER_CALIBRATE` for that. Terms are explained in the [glossary](glossary.md).
