# Assembly manual: custom 4040 PG20 frame

Voron 2.4 350 "Monolith 2.4". This manual covers the frame, the floor ring, the base sheet and the rigid panels. The gantry, rails, electronics and door are not covered here. Last updated: 2026-12-18.

Left, right, front and back are as seen from the front of the printer, the door side. Sizes are in mm. Hole positions are nominal until the items in section 1 are closed.

![Frame elevation](../drawings/frame-elevation.png)

## 1. Before you start

Do not drill, tap or assemble until these are closed. The cut list and machining steps are in [`cut-list.pdf`](cut-list.pdf).

| # | Item | Status |
|---|---|---|
| 1 | Moduism PG20 profile drawing: slot width, bore diameter and positions, thread size, wall thickness, tolerances | Open |
| 2 | Bolt stagger at the uprights, settled in CAD | Open |
| 3 | Rail spacing checked against the Monolith CAD (about 490 mm on the inner slots, same as stock) | Open, confirm |
| 4 | Top corner brackets checked against the AB drives, Z drives and Monolith travel | Open |
| 5 | Floor height measured on the current printer (the top of the floor sits 530 mm below the top of the uprights) | Open |
| 6 | 65 mm bay checked for the PSU, relay, wiring and bend radii | Open |

## 2. Parts

| Part | Qty | Notes |
|---|---|---|
| A, 4040 PG20, 655 | 4 | Uprights |
| B, 4040 PG20, 470 | 8 | Top frame (4) and bottom frame (4) |
| C, 2040 PG20, 470 | 4 | Floor ring, laid flat |
| D, aluminium sheet, 3 mm | 1 | About 550 x 550, under the bottom frame |
| E, aluminium corner bracket | 12 | 4 top, 4 bottom, 4 under the floor ring |
| Blind-joint bolts | 48 | 2 per joint, 24 joints. Size TBC from the profile drawing |
| P1, P2, P3 rigid panels | 3 | 550 x 655 x 3 aluminium, left, right, back |
| M5x10 button head screws | 117 | Panels |
| Roll-in T-nuts for the 6 mm slot | 117 | Panels. Drop-in T-nuts can be used instead |
| Bracket and base sheet fasteners | TBC | Sizes and quantities depend on the brackets and the slot |

## 3. Tools

- A flat, true reference surface
- Engineer's square, and a steel rule or tape for the diagonals
- Callipers, and a 105 mm spacer or height gauge for the floor ring
- Drill, drill bits, and taps and a tap guide to suit the thread (TBC)
- Deburring tool, clamps, hex keys
- A marker for labelling the pieces

## 4. Prepare the pieces

1. Cut, face, drill, tap, deburr and mark every piece as set out in [`cut-list.pdf`](cut-list.pdf).
2. **Dry-fit one corner.** Join one upright to one member with its two bolts. Check the bolts go in freely and the tapped holes line up. Fix any problem before the rest are machined.
3. **Fit the roll-in T-nuts for the panels now**, before the uprights and members are assembled. Roll-in T-nuts can only be added from a slot end, and the joints close those ends. Slide them into the slots and park each one near its hole position from the table below. Skip this step if you are using drop-in T-nuts.

| Where | T-nuts each | Pieces | Total |
|---|---|---|---|
| Front uprights, outer face under a side panel | 12 | 2 | 24 |
| Back uprights, two panel faces | 24 | 2 | 48 |
| Left, right and back members: top, floor ring and bottom lines | 5 | 9 | 45 |
| **Total** | | | **117** |

The T-nuts on the uprights sit in the slots 10 and 30 from the face, at heights z = 72, 174, 272, 370, 468 and 566. The bolt-head bands, where the panels have no screws, are z 0 to 50, 95 to 135 and 605 to 655, so the T-nuts at z = 72 sit between the bottom and floor ring joints. The panel hole pattern is in section 7.

## 5. Build the frame

![Frame plan views](../drawings/frame-plan.png)

**Bottom frame and uprights**

4. Stand the four uprights at the corners on the flat surface, lower ends down, and clamp or support them so they stay upright. Set the four bottom B members between them with their bottom faces on the surface. Fit the 16 bottom bolts finger-tight.
5. Measure both diagonals of the bottom frame, corner to corner. **They must be equal before you tighten.** Adjust until they are.
6. Check each upright is square to the surface with the engineer's square, looking from the front and from the side. Tighten the bottom joints progressively: go round all of them a little at a time, not one joint fully tight at once.
7. Fit the four bottom corner brackets in the inside corners.

**Floor ring**

8. Set the underside of the ring at z = 105, using the 105 mm spacer or height gauge on the surface. Fit the four C members flat between the uprights with their 16 bolts. Apply the stagger that was settled for the floor ring.
9. Fit the four angle brackets under the ring. Re-check squareness, then tighten progressively.

**Top frame**

10. Fit the four top B members between the upright tops, with their top faces flush with the upright ends at z = 655, and their 16 bolts.
11. Re-check both diagonals at the top and that all four uprights are plumb. Tighten progressively.
12. Fit the four top corner brackets, once item 4 in section 1 confirms they clear the AB drives, the Z drives and the Monolith travel.

**Final pass**

13. Go round every joint again and tighten fully. Re-check the diagonals at the bottom, the floor ring and the top. Measure the clear height, top of the floor ring to underside of the top frame: **490**.

Aim for the squareness in the Red README spec, within about 0.2 mm. Log the finished frame, with the diagonal differences, in the printer changelog, [`printers/red/changelog.md`](../changelog.md), before the first test run.

## 6. Base sheet

14. Bolt the 3 mm aluminium sheet under the bottom frame, along every member.

## 7. Panels

The three panels are identical: 550 x 655 x 3 mm aluminium with 39 holes of dia 5.5. Minimum edge distance is 10 mm. Deburr all holes and edges.

![Panel template](../drawings/panel-template.png)

![Panel placement and corner detail](../drawings/panel-placement.png)

15. Cut each panel to size.
16. Either **clamp each panel to the assembled frame and drill through the slots**, or make a drilling template first. Hole positions are in the [panel template](../drawings/panel-template.png) and the hole table in [`printers/red/frame.md`](../frame.md). The panels have no screw holes at z 0 to 50, 95 to 135 and 605 to 655 on the uprights.
17. Fit each panel with M5x10 button head screws. Move each T-nut under its hole first.
    - P1 on the left face, at x = 0, spanning y 0 to 550.
    - P2 on the right face, at x = 550, spanning y 0 to 550.
    - P3 on the back face, at y = 550, spanning x 0 to 550.
18. The side panels end at y = 550, where the back panel starts, which leaves a 3 x 3 notch at each back corner. With the panels on, the printer measures 556 wide and 553 deep, door excluded.

## 8. Electrical safety

19. Earth all extrusions and metal panels with a dedicated earth lug. Anodised aluminium is not a reliable earth path.
20. Have the mains wiring checked by a qualified person before first power-up.

## 9. Checks to record

| Check | At step | Record |
|---|---|---|
| Bottom frame diagonals equal | 5 | The two diagonals, and the difference |
| Uprights square to the surface | 6 | Pass or fail, front and side |
| Floor ring underside at 105 | 8 | Measured height |
| Top frame diagonals equal, uprights plumb | 11 | The two diagonals, and the difference |
| Clear height 490 | 13 | Measured height |
| Squareness after final tightening | 13 | The two diagonals again |

## 10. Not covered yet

- The front door: hinges and door design are not done.
- Cut-outs for the PSU inlet, fans and cable pass-throughs. Put them in clear areas away from the hole lines.
- The gantry, rails, electronics and toolhead. Follow the Monolith instructions for these, then run the `custom-frame` test in [`printers/red/runs/README.md`](../runs/README.md).
