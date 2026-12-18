# voron-vibration-analysis

Voron 2.4 350 vibration analysis and resonance comparison to eliminate artefacts and improve accuracy and performance.

Each printer gets a folder. Each test run gets a dated folder inside it, with the raw data, the graphs and a short note on what was changed. Comparing any two runs shows which change moved which resonance.

## Layout

```
printers/
  red/                  Voron 2.4 350 "Monolith 2.4", the first printer
    README.md           spec, open decisions
    changelog.md        every mechanical or config change
    runs/
      README.md         test plan and run index
      YYYY-MM-DD_NN_label/
        notes.md        filled-in run notes
        data/           raw CSV from Klipper
        graphs/         PNG graphs
docs/
  test-procedure.md     how to measure, where to mount the ADXL, file naming
templates/
  run-notes.md          copy into each run folder as notes.md
  report.md             before and after report
```

## Workflow

1. Change one thing, log it in the printer's `changelog.md`.
2. Run the same test, same accelerometer mounting, same printer state.
3. Save the data and graphs in a new run folder and fill in `notes.md`.
4. Add a row to the printer's `runs/README.md` index.
5. Compare runs and write a report from `templates/report.md`.

## Adding a printer

Copy `printers/red/` to `printers/<name>/`, then clear the changelog and run index and rewrite the spec.

## Printers

| Name | Machine | Folder |
|---|---|---|
| Red | Voron 2.4 350 "Monolith 2.4", custom 4040 PG20 frame, Monolith CNC AWD gantry, 9 mm belts, LDO Kraken V3 motors | [`printers/red`](printers/red) |
