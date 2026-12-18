# X beam

The X beam carries the toolhead across the gantry, so every gram of it is moving mass and every flex in it shows up in the toolhead's resonance. Last updated: 2026-12-18. Items marked **TBC** are not confirmed yet.

## Candidates

| Beam | Status |
|---|---|
| Stock beam (2020 T-slot extrusion) | In the machine for runs 1 to 4, the frame tests |
| **Milled slotted aluminium channel** | In hand. Planned as its own run straight after the frame tests, see below |
| 20 x 20 hollow aluminium tube, 1.25 to 1.5 mm wall, about 430 mm long | Considered. Run `x-beam-tube` stays in the plan only if it goes ahead |

For scale, the 2020 T-slot extrusion is about 0.5 kg/m and the hollow tube about 0.3 kg/m (Red README, [`frame.md`](frame.md#later-ideas)).

## The milled channel

![Milled aluminium X beam, open channel with long lightening slots, rotated so it lies level](photos/x-beam-milled-channel.jpg)

What can be seen in the photos: a machined open channel in aluminium, with a row of long rounded slots through the face to take out weight, a row of small holes and shallower pockets along the other edge, a counterbored hole and a small hole at each end, and square-cut ends.

| Item | Value |
|---|---|
| Mass | **45 g, provisional** (see below) |
| Length | **TBC** |
| Section (width, height, wall) | **TBC** |
| Material and finish | **TBC**. Looks like a machined, brushed aluminium alloy |
| Maker | **TBC** |

![The beam standing on a kitchen scale reading 45 g](photos/x-beam-on-scale-provisional.jpg)

**The 45 g reading is provisional.** It was taken on a kitchen scale with 1 g resolution, with the beam standing on its end, and the top of it was not supported in a way that can be seen in the photo. A reading taken that way can be wrong by more than a gram. Weigh it lying flat, three times, before the number is used anywhere.

Photos had the courier tube, its label and the background removed before they were added, and carry no metadata. See [`photos/README.md`](photos/README.md).

## What has to be measured first

Do these before the run, so the report can state the moving-mass change with its uncertainty:

1. Weigh the stock X beam, lying flat, 3 times, on the same scale. Write the scale's resolution next to the result.
2. Weigh the milled beam the same way.
3. Measure its length, and its section with callipers at three places.
4. Check it is straight (a straight edge and feeler gauges) and that the rail mounting face is flat. A linear rail follows whatever it is bolted to.
5. Note how the carriage rail, end mounts and belt path fit it. The Monolith kit is built around its own beam, so the fit needs checking against LDO's CAD ([`components/monolith-awd-gantry.md`](components/monolith-awd-gantry.md)).

## The run: `x-beam-milled`

Planned as run 5, directly after `custom-frame-panels` (see [`runs/README.md`](runs/README.md)), so the frame comparison stays clean: the frame runs use the stock beam, and the beam is the only change in this one.

- Swap the beam and nothing else. Re-measure the belt tension in Hz after the swap and set it back to the value used in the previous run.
- Record the beam mass change in the run notes (`x_beam: milled` in the front matter).
- Measure at the usual toolhead mount, and also at the **centre of the beam** (`x-beam-centre`). An open channel is less stiff in twisting than a closed tube, so look for a new peak that belongs to the beam, not to the frame.
- Three repeats, the sensor refitted for one. See [`docs/test-procedure.md`](../../docs/test-procedure.md).

What counts as a good result: a lower moving mass with no new peak below the toolhead's main resonance, and a shaper frequency that is the same or higher. The numbers decide, not the weight alone.

Runs after this one use whichever beam is kept. The run notes record which.
