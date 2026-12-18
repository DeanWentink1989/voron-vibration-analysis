# Reports

Three reports, one per configuration. Each is written from the run folders in [`printers/red/runs`](../printers/red/runs/README.md), so every number can be checked against the raw data.

| Report | Configuration | Run folder label | Status |
|---|---|---|---|
| [`01-stock-frame-2wd`](01-stock-frame-2wd/report.md) | Stock frame, two-wheel drive | `stock-2wd` | Measured, data still to be added to the repo |
| [`02-stock-frame-awd`](02-stock-frame-awd/report.md) | Stock frame, all-wheel drive | `stock-awd` | Waiting for data |
| [`03-custom-frame-awd`](03-custom-frame-awd/report.md) | Custom 4040 PG20 frame, all-wheel drive | `custom-frame` | Waiting for the rebuild and data |

## How to read them

- Report 1 to 2: the same stock frame, only the drive changes. Any difference comes from the drive.
- Report 2 to 3: the same all-wheel-drive gantry, only the frame changes. Any difference comes from the frame.

## How a report is built

1. Copy [`templates/report.md`](../templates/report.md) into the report's `report.md` (already done for the three above).
2. Fill the results table from the run folder `notes.md` files. Use the toolhead mount for the shaper numbers and the frame-corner mount for the frame's own peaks.
3. Add the graphs from the run folders' `graphs/` folders, same axes for every report so they can be compared.
4. Describe what moved between runs and which change caused it. Only state what the data shows.
