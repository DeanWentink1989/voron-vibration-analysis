# Red frame: custom 4040 PG20

A rigid, heavier replacement for the stock 2020 frame of a Voron 2.4 350, built from 4040 PG20 extrusion (Moduism, local) with a 2040 floor ring and rigid aluminium panels. Source: Dean's frame design notes of 17 and 18 Dec 2026, plus the Moduism section data he supplied. Last updated: 2026-12-18. Items marked **TBC** are not decided yet.

## Why

Heavy resonance shows up in the frame with the AWD kit fitted. The CNC gantry parts, 9 mm belts and high precision rails are already in hand, so the frame is the remaining upgrade. The aim is to raise the resonance frequencies and so the input shaper speeds. The before and after accelerometer tests that judge this are in [`runs/README.md`](runs/README.md), and the results go into the [reports](../../reports/README.md).

## Build documents

Print these for the workshop. Both are A4 PDFs, made from the Markdown beside them.

- [Cut list and machining sheet](build/cut-list.pdf) (3 pages): every piece is cut 3 mm long and faced flat to size, then the blind-joint holes are drilled and tapped. Marks A to E, order lengths, hole tables, and what must be closed before drilling. Source: [`build/cut-list.md`](build/cut-list.md).
- [Assembly manual](build/assembly-manual.pdf) (6 pages): parts, tools, T-nut fitting, frame, floor ring, base sheet, panels, earthing, and the checks to record. Source: [`build/assembly-manual.md`](build/assembly-manual.md).

Drilling and tapping wait on the Moduism profile drawing and the bolt stagger decision (open items below). To rebuild the PDFs after an edit, run `bash printers/red/build/make_pdfs.sh` (needs pandoc and Chrome or Chromium).

## Drawings

Schematic, nominal until the open items below are closed. The images below, and [`upright-machining.png`](drawings/upright-machining.png) used in the cut list, are made by [`drawings/make_drawings.py`](drawings/make_drawings.py) from the dimensions on this page.

Print-ready sheets, 4 pages each: [frame assembly drawings](drawings/frame-assembly-drawings.pdf) (front view, side view, top view with floor section, cut list and notes) and [rigid panel drawings](drawings/rigid-panel-drawings.pdf) (panel template, placement, corner detail, hole schedule).

![Frame elevation](drawings/frame-elevation.png)

![Frame plan views](drawings/frame-plan.png)

![Panel template](drawings/panel-template.png)

![Panel placement and corner detail](drawings/panel-placement.png)

## Design

Coordinates: x across the width, y front (0) to back (550), z up from the bottom of the uprights. All sizes in mm.

| Item | Value |
|---|---|
| Outside size | 550 x 550, 655 high |
| Clear between uprights | 470 x 470. Same horizontal length as the stock 2.4 frame, so standard Voron rail lengths fit |
| Uprights | 4 x 4040 PG20, 655 long |
| Top frame | 4 x 4040 PG20, 470 long |
| Bottom frame | 4 x 4040 PG20, 470 long |
| Floor ring | 4 x 2040 PG20, 470 long, laid flat (20 high, 40 wide), underside at z = 105, top at z = 125 |
| Joints | Blind joints throughout (bolts through the upright into tapped member ends), 2 per joint. The floor ring is also held by angle brackets |
| Corner brackets | 12 aluminium brackets on the **inside corners**: 4 top, 4 bottom, 4 under the floor ring. Inside, so the panels sit flat on the outside faces |
| Base | 3 mm aluminium sheet (about 550 x 550) under the bottom frame, bolted along every member |
| Panels | Rigid 3 mm aluminium on the sides and back. The front is a door |
| Z travel | Unchanged. Set by the 400 mm Z rails, not by the frame |
| Mass | About 10.0 kg of extrusion (8.3 kg of 4040, 1.7 kg of 2040) against about 4.2 kg for the stock frame, before hardware |

With blind joints the clear width equals the horizontal member length, so the 4040 uprights do not eat into the chamber once the outside size is 550.

## Height chain

| Zone | Z (mm) |
|---|---|
| Bottom frame | 0 to 40 |
| Bay below the floor ring | 40 to 105 (65) |
| Floor ring | 105 to 125 (underside at 105) |
| Clear height above the floor ring | 125 to 615 (490) |
| Top frame | 615 to 655 |

The 490 is frame clearance from the top of the floor ring to the underside of the top 4040. It is not print height.

## Cut list

Cut each member 3 mm over the finished length, for the machining allowance.

| Mark | Qty | Profile | Finished (mm) | Cut to (mm) | Use |
|---|---|---|---|---|---|
| A | 4 | 4040 PG20 | 655 | 658 | Uprights |
| B | 8 | 4040 PG20 | 470 | 473 | Top (4) and bottom (4) frames |
| C | 4 | 2040 PG20 | 470 | 473 | Floor ring, laid flat |

Order lengths: 4040 total 6,416 mm, 2040 total 1,892 mm, plus about 3 mm saw kerf per cut. Other parts: 1 x 3 mm aluminium sheet (about 550 x 550) and 12 aluminium corner brackets.

Machining: face about 1.5 mm off each end, square all ends before tapping or drilling, machine all 12 pieces at 470 together so they match, and check straightness before facing.

## Joints and bolt schedule

12 holes per upright, 48 for the frame. Nominal heights from the bottom end, before stagger:

- Bottom frame joints: 2 bolts per face at z = 10 and 30, on the two faces that meet the bottom members.
- Floor ring joints: 2 bolts per face at z = 115 (side by side, 10 and 30 mm across the face).
- Top frame joints: 2 bolts per face at z = 625 and 645.
- Tap both ends of the B and C members (24 ends).

**Bolt stagger is not decided.** Bolts entering from the two faces of one upright would cross at the same height. Offset the X-face and Y-face bolts by at least 10 mm in height. For the floor ring (20 mm tall) that means setting two opposite members 10 mm higher or lower than the other two, or using different bore positions. Settle this in CAD before drilling.

## Panels

| Panel | Position | Face | Spans | Size (mm) | Holes |
|---|---|---|---|---|---|
| P1 | Left side | x = 0 | y = 0 to 550, z = 0 to 655 | 550 x 655 x 3 | 39 |
| P2 | Right side | x = 550 | y = 0 to 550, z = 0 to 655 | 550 x 655 x 3 | 39 |
| P3 | Back | y = 550 | x = 0 to 550, z = 0 to 655 | 550 x 655 x 3 | 39 |

All three use the same hole pattern, symmetric about x = 275. The side panels end at y = 550 where the back panel starts, which leaves a 3 x 3 mm notch at each back corner. The printer measures 556 wide x 553 deep with the panels on (door excluded).

117 holes in total, dia 5.5 (M5 clearance). The hole positions do not depend on the panel thickness. Minimum edge distance is 10 mm. Deburr all holes and edges.

Hardware: 117 x M5x10 button head screws and 117 roll-in T-nuts for the 6 mm slot (confirm the screw length against the T-nut). Fit the T-nuts into the slots before the uprights and members are assembled, or use drop-in T-nuts.

Hole coordinates, x and z in mm from the lower left corner of the panel, viewed from the outside. Because the pattern is symmetric about x = 275, all three panels are identical:

| Group | Holes | x (mm) | z (mm) |
|---|---|---|---|
| U, uprights | 24 | 10, 30, 520, 540 | 72, 174, 272, 370, 468, 566 |
| T, top member line | 5 | 75, 175, 275, 375, 475 | 625 |
| F, floor ring line | 5 | 75, 175, 275, 375, 475 | 115 |
| B, bottom member line | 5 | 75, 175, 275, 375, 475 | 30 |

No screw holes on the uprights at z 0 to 50, 95 to 135 and 605 to 655, because the blind-joint bolt heads sit there.

Method: the safest way is to cut the panels to size, clamp each one to the assembled frame and drill through the slots, or to make a drilling template first.

## Moduism PG20 section data (supplied)

| Profile | Ix (cm4) | Iy (cm4) | Wx (cm3) | Mass (kg/m) | Part no. |
|---|---|---|---|---|---|
| 20x20, 4 slots | 0.8 | 0.8 | 0.8 | 0.5 | 1.11.20.020020.04 |
| 20x40, 6 slots | 1.4 | 5.1 | 1.4 | 0.9 | 1.11.20.020040.06 |
| 40x40, 8 slots | 8.9 | 8.9 | 4.5 | 1.3 | 1.11.20.040040.08 |

4040 is about 11 times stiffer in bending than 2020 for about 2.6 times the mass. The sheet does not give wall thickness, alloy or bore layout.

Source: the PG20 section table of Modular Assembly Technology SA (Moduism), supplied by the project owner. The figures are quoted to identify the profiles and to compare them. The catalogue and its drawings belong to the supplier and are not copied here. Check the figures against the current catalogue before relying on them.

## Assembly order

1. Cut, deburr and tap all members. Dry-fit one corner.
2. Build the bottom frame flat on a true surface and check that both diagonals are equal.
3. Fit the four uprights with a square and tighten the blind joints progressively.
4. Fit the floor ring at 105 mm (underside), re-check squareness, add its angle brackets.
5. Fit the top frame, re-check diagonals and plumb, add the corner brackets once clearances are confirmed.
6. Bolt the aluminium sheet under the bottom frame, then fit the rigid side and back panels.

## Assumptions (unconfirmed)

1. T-slot centrelines are 10 mm and 30 mm from each face of the 40x40, and the 2040 floor member has one slot at mid height. Confirm with the Moduism PG20 profile drawing.
2. Slot width is 6 mm and M5 T-nuts fit. Confirm with a sample.
3. 4040 and 2040 ends can be tapped, with a bore layout that allows two bolts per joint.
4. The Y rails sit on the top left and right members, as on a stock 2.4.

## Open items before cutting or drilling

1. **Moduism profile drawing:** slot width, bore diameter and positions, thread size, wall thickness, alloy and temper, straightness and length tolerance.
2. **Rail spacing:** with 470 mm members the rail spacing on the inner slots is about 490 mm, the same as stock. Confirm against the Monolith CAD.
3. **Bolt stagger** at each upright (see above).
4. **Inside corner brackets at the top** against the AB drives, the Z drives and the Monolith travel.
5. **Floor height:** measure on the current printer from the top of an upright to the top of the bed support. This frame puts the top of the floor 530 mm below the top of the uprights (655 - 125). If the current printer reads less than 530 mm, Z clearance is gained. If it reads more, it is lost.
6. **The 65 mm bay** (top of the bottom frame to the floor underside): confirm the PSU, relay, wiring and bend radii fit.
7. **Doors:** hinge and door design not done. Cut-outs for the PSU inlet, fans and cable pass-throughs not done. Put them in clear areas away from the hole lines.
8. **Electrical:** earth all extrusions and metal panels with a dedicated earth lug. Anodised aluminium is not a reliable earth path. Have the mains wiring checked by a qualified person.
9. **Z rails and belts:** the 400 mm rails are unchanged, but check the belt length against the final Z drive layout.

## Research

What others have published on 4040 frames, the Doom Cube and panels, estimates of where the frame's weak points are, and a staged plan for measuring each piece: [`frame-research.md`](frame-research.md).

## Later ideas

- **X beam.** A milled slotted aluminium channel is in hand and will be tested as its own run after the frame tests ([`x-beam.md`](x-beam.md)). A 20x20x1.25 mm hollow aluminium tube, 430 mm long, is a second option to cut moving mass.
- **Damping fill.** Silicone and lead shot in the extrusion channels for mass and damping, only after final assembly and input shaper testing. This is the last step in the test plan.

## Note from the Joker build

If insulation is used on a panel, bond it to the inner face of the panel. Sandwiching it between the panel and the extrusion works against the panel's rigidity.
