# voron-vibration-analysis

How much does a stiffer frame change the resonance and input shaper of a Voron 2.4 350?

The parts of a standard Voron 2.4 350 are rebuilt into a custom frame made from 4040 PG20 extrusion, with a 2040 floor ring and rigid aluminium panels, and run on an LDO Monolith CNC gantry in all-wheel drive. The machine is measured with an accelerometer at each stage, the same way every time, so each change can be traced to the resonance it moved.

This repo holds the measured results, the frame drawings, and the reports to show full results. It is also a build guide: everything needed to build the same machine, with its status written down honestly.

Maintained by a Category II vibration analyst. That is a personal qualification, and the measurements themselves are not certified or accredited: every result comes with its raw data so you can check it.

![Frame front view with dimensions](printers/red/drawings/frame-elevation.png)

## Start here

| I want to | Go to |
|---|---|
| Build the same machine | [`docs/build-guide.md`](docs/build-guide.md) |
| See the results and the raw data | [Results](#results) below, and [`reports/`](reports/README.md) |
| Measure my own printer the same way | [`docs/first-test.md`](docs/first-test.md) |
| Share data or fix a mistake | [`CONTRIBUTING.md`](CONTRIBUTING.md), or open an issue and pick a form |
| Support the project or supply parts | [`SPONSORS.md`](SPONSORS.md) |
| Look up a term | [`docs/glossary.md`](docs/glossary.md) |

## Status

As of 2026-12-19.

| Area | Where it stands | Next |
|---|---|---|
| Frame | Designed and drawn. Cut list and assembly manual written | Confirm the extrusion profile drawing and the bolt stagger, then cut and drill |
| Gantry and motors | Documented | Fit once the frame is built |
| X beam | Milled beam in hand, not fitted. Mass is provisional | Weigh it flat, three times, then test it |
| Analysis tool | Written and self-tested | |
| Measurements | Report 1 measured | Add its raw data, then reports 2 and 3 |
| Licence for this project's own work | Not set yet | See [`NOTICE.md`](NOTICE.md) |

## Results

Three configurations, measured the same way. Comparing neighbours separates what the drive change does from what the frame does.

| Report | Configuration | Shows | Status |
|---|---|---|---|
| [1](reports/01-stock-frame-2wd/report.md) | Stock frame, two-wheel drive | The starting point | Measured, data to be added |
| [2](reports/02-stock-frame-awd/report.md) | Stock frame, all-wheel drive | What the drive change does (compare 1 and 2) | To do |
| [3](reports/03-custom-frame-awd/report.md) | Custom 4040 frame, all-wheel drive | What the frame does (compare 2 and 3) | Waiting for the rebuild |

How reports are built: [`reports/README.md`](reports/README.md). No result is quoted here until its raw data is in the repo.

## The machine: Red

A Voron 2.4 350 named "Monolith 2.4".

| | |
|---|---|
| Frame | 4040 PG20 uprights and top and bottom frames, 2040 floor ring, 550 x 550 mm outside, 655 mm high, rigid 3 mm aluminium panels. About 10.0 kg of extrusion against about 4.2 kg for the stock frame |
| Gantry | LDO Monolith CNC, all-wheel drive, 9 mm Gates belts |
| Motors | Four LDO Kraken V3, on 48 V, TMC settings set by hand |
| Target | 100,000 mm/s² acceleration and 750 mm/s, to be proved by test, not claimed |
| Parts, specs, open items | [`printers/red/README.md`](printers/red/README.md) |

## Build it yourself

Start at [`docs/build-guide.md`](docs/build-guide.md): the build in twelve stages, each linked to the page that holds the detail, with its status.

| What | Where |
|---|---|
| Frame design, drawings, open items | [`printers/red/frame.md`](printers/red/frame.md) |
| Workshop sheets (A4 PDF) | [cut list and machining sheet](printers/red/build/cut-list.pdf), [assembly manual](printers/red/build/assembly-manual.pdf) |
| Gantry and motors | [Monolith AWD gantry](printers/red/components/monolith-awd-gantry.md), [Kraken V3 motors](printers/red/components/kraken-v3-motors.md) |
| Every part, with its status | [`printers/red/bom.md`](printers/red/bom.md) |
| How it is wired, and a first power-on checklist | [`printers/red/wiring/`](printers/red/wiring/README.md) |
| Lightweight X beam | [`printers/red/x-beam.md`](printers/red/x-beam.md) |
| Terms explained | [`docs/glossary.md`](docs/glossary.md) |

Items marked **TBC** are not confirmed. The frame sheets say plainly what must be settled before drilling and tapping.

## How it is measured

- One change per run, then the same test again. The test and mounting are fixed in [`docs/test-procedure.md`](docs/test-procedure.md).
- At least 3 repeats of each condition, the sensor refitted for one of them. A difference counts as real only if it is bigger than the repeat spread and bigger than one frequency step.
- Raw data is never edited, and is stored with checksums: [`docs/data-standard.md`](docs/data-standard.md).
- The same tables and graphs come out of the same data every time: [`tools/`](tools/README.md). The tool is tested against synthetic signals with known answers (`python3 tools/selftest.py`).

## Sponsors

Thank you to **LDO Motors**, **Phaetus** and **Mellow** for supporting this project. [`SPONSORS.md`](SPONSORS.md) says where each fits and what the project gives back.

Disclosure: these companies support the project, and pages that describe their products say so. Results are published with their raw data whatever they show.

## Notices and licences

This is an independent project, not endorsed by Voron Design or any company named in it. [`NOTICE.md`](NOTICE.md) lists the licences of everything built on, how sponsors are disclosed, the safety notes and the privacy rules. The licence for this project's own work is not set yet; until it is, all rights are reserved. Contributing: [`CONTRIBUTING.md`](CONTRIBUTING.md). Reporting a leak or a dangerous error: [`SECURITY.md`](SECURITY.md).

## Layout

```
reports/                  the three customer reports, one folder each
printers/
  red/                    Voron 2.4 350 "Monolith 2.4", the project printer
    README.md             spec, targets, open items
    bom.md                bill of materials
    frame.md              custom 4040 PG20 frame: design, drawings, cut list, panels
    components/           Monolith AWD gantry and Kraken V3 motors
    x-beam.md             the milled X beam and its test
    photos/               photos, prepared for a public repo
    drawings/             frame and panel drawings, and the script that makes them
    build/                cut list and assembly manual (Markdown and PDF), and the script that makes the PDFs
    changelog.md          every mechanical or config change
    runs/
      README.md           test plan and run index
      YYYY-MM-DD_NN_label/
        notes.md          front matter and filled-in run notes
        data/             raw CSV from Klipper, with SHA256SUMS
        graphs/           PNG graphs
        analysis/         peak tables and comparison graphs
  joker/                  earlier build, reference results only, same layout
  first-build/            earlier build, reference results only, same layout
docs/
  build-guide.md          the build in order, with status
  test-procedure.md       how to measure
  data-standard.md        how data is stored, repeats, what counts as a difference
  glossary.md             terms in plain words
  first-test.md           your first measurement, from wiring to a graph
  wobblescope.md          using Wobblescope with the test method, and how to install it safely
  assets/                 images used by the repository itself: the social preview card and simulation figures
  maintenance.md          weekly and monthly checks to keep the project accurate and legal to publish
tools/
  analyse_resonance.py    peak tables and overlay graphs from Klipper CSV files
  selftest.py             tests the tools against synthetic signals and known physics
  chopper_sim.py          simulation of motor current, chopper frequency and torque against speed (a model, not data)
  stepper_estimates.py    hand calculations for a motor on a belt drive (estimates)
  frame_estimates.py      frame member and panel mode estimates
templates/
  run-notes.md            copy into each run folder as notes.md
  report.md               report template
SPONSORS.md               thanks, disclosure, and what the project gives back
NOTICE.md                 credits, licences of what is built on, safety, privacy
CONTRIBUTING.md           rules for sharing data, photos and corrections
SECURITY.md               how to report a leak or a dangerous error privately
.github/                  issue forms (share data, report a mistake, ask a question) and the pull request checklist
```

## Workflow

1. Change one thing, log it in the printer's `changelog.md`.
2. Run the same test, same accelerometer mounting, same printer state, at least 3 repeats.
3. Save the data and graphs in a new run folder and fill in `notes.md`.
4. Add a row to the printer's `runs/README.md` index.
5. Update the matching report in `reports/`.

## Printers

| Name | Machine | Folder |
|---|---|---|
| Red | Voron 2.4 350 "Monolith 2.4", custom 4040 PG20 frame, Monolith CNC AWD gantry, 9 mm belts, LDO Kraken V3 motors | [`printers/red`](printers/red) |
| Joker | Voron 2.4 350, TSCG CNC flying gantry, 6 mm belts, LDO Speedy Power HT motors on AB. Earlier build, reference results | [`printers/joker`](printers/joker) |
| First build | Voron 2.4 350, aTinyShellScript 2WD CNC gantry plates, Gates GQL belts. Earlier build, reference results | [`printers/first-build`](printers/first-build) |

To add a printer, copy `printers/red/` to `printers/<name>/`, then clear the changelog and run index and rewrite the spec.
