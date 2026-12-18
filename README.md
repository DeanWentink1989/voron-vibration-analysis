# voron-vibration-analysis

How much does a stiffer frame change the resonance and input shaper of a Voron 2.4 350?

The parts of a standard Voron 2.4 350 are rebuilt into a custom frame made from 4040 PG20 extrusion, with a 2040 floor ring and rigid aluminium panels, and run on an LDO Monolith CNC gantry. The machine is measured with an accelerometer at each stage, the same way every time, so each change can be traced to the resonance it moved.

This repo holds the measured results, the frame drawings, and the reports to show full results.

## Reports

Three configurations, measured the same way. Comparing neighbours separates what the drive change does from what the frame does.

| Report | Configuration | Shows |
|---|---|---|
| [1](reports/01-stock-frame-2wd/report.md) | Stock frame, two-wheel drive | The starting point |
| [2](reports/02-stock-frame-awd/report.md) | Stock frame, all-wheel drive | What the drive change does (compare 1 and 2) |
| [3](reports/03-custom-frame-awd/report.md) | Custom 4040 frame, all-wheel drive | What the frame does (compare 2 and 3) |

Status and how the reports are built: [`reports/README.md`](reports/README.md).

## The frame

Drawings, cut list, panel hole pattern and open items: [`printers/red/frame.md`](printers/red/frame.md). Workshop PDFs: [cut list](printers/red/build/cut-list.pdf) and [assembly manual](printers/red/build/assembly-manual.pdf).

## Layout

```
reports/                  the three customer reports, one folder each
printers/
  red/                    Voron 2.4 350 "Monolith 2.4", the project printer
    README.md             spec, targets, open items
    frame.md              custom 4040 PG20 frame: drawings, cut list, panels
    drawings/             frame and panel drawings, and the script that makes them
    build/                cut list and assembly manual (Markdown and PDF), and the script that makes the PDFs
    changelog.md          every mechanical or config change
    runs/
      README.md           test plan and run index
      YYYY-MM-DD_NN_label/
        notes.md          filled-in run notes
        data/             raw CSV from Klipper
        graphs/           PNG graphs
  joker/                  earlier build, reference results only, same layout
  first-build/            earlier build, reference results only, same layout
docs/
  test-procedure.md       how to measure, where to mount the ADXL, file naming
templates/
  run-notes.md            copy into each run folder as notes.md
  report.md               report template
```

## Workflow

1. Change one thing, log it in the printer's `changelog.md`.
2. Run the same test, same accelerometer mounting, same printer state.
3. Save the data and graphs in a new run folder and fill in `notes.md`.
4. Add a row to the printer's `runs/README.md` index.
5. Update the matching report in `reports/`.

## Adding a printer

Copy `printers/red/` to `printers/<name>/`, then clear the changelog and run index and rewrite the spec.

## Printers

| Name | Machine | Folder |
|---|---|---|
| Red | Voron 2.4 350 "Monolith 2.4", custom 4040 PG20 frame, Monolith CNC AWD gantry, 9 mm belts, LDO Kraken V3 motors | [`printers/red`](printers/red) |
| Joker | Voron 2.4 350, TSCG CNC flying gantry, 6 mm belts, LDO Speedy Power HT motors on AB. Earlier build, reference results | [`printers/joker`](printers/joker) |
| First build | Voron 2.4 350, aTinyShellScript 2WD CNC gantry plates, Gates GQL belts. Earlier build, reference results | [`printers/first-build`](printers/first-build) |
