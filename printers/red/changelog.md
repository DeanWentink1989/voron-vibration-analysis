# Red changelog

One entry per change, newest at the bottom. Log the change here before the next test run, and reference the run folder.

| Date | Change | Runs after the change |
|---|---|---|
| 2026-12-18 | Repo created. Baseline plan written. Frame still the old one, rebuild onto the 4040 PG20 frame not yet done | none yet |

## Build events before the repo

| Date | Event |
|---|---|
| 2026-12-06 | First power-on. 24 V and 48 V PSUs wired and tested, controller and Pi powered. Firmware not flashed yet |
| not recorded, after 2026-12-06 | Fault: CPAP (Eco Turbo kit) signal wires connected with reversed polarity on FAN0, jumper set to 5 V. The controller's 3.3 V rail died (3.3 V LED off, Klipper "mcu unable to connect"). Board powered down for diagnosis. Outcome to be confirmed |
| 2026-12-19 | Progress photos added to [`photos/`](photos/README.md): electronics bay wired and powered (indicator lights on), one side panel fitted, gantry and bed plate in place. Wiring is not finished in them (loose wires on the bed, mains terminals uncovered). Which frame is in the photos is for the owner to confirm |

## Notes carried over from the build so far

- Rails on the new frame are aligned with a dial indicator. Recheck after everything is fully tightened, clamping can shift a rail by a few hundredths.
- Frame squareness is within about 0.2 mm. Recheck after final bolt tightening.
- Motors ran hot with klipper_tmc_autotune, so TMC settings are being set by hand instead.
- 2026-12-18: milled slotted-channel X beam in hand, not fitted. Provisional mass reading 45 g on a 1 g scale, to be weighed again lying flat. See [`x-beam.md`](x-beam.md).
