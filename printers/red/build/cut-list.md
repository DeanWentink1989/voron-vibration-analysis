# Cut list and machining sheet

Voron 2.4 350 "Monolith 2.4", custom 4040 PG20 frame. Material: Moduism PG20 extrusion. Last updated: 2026-12-18.

Every extrusion is cut **3 mm longer** than its finished length. The extra 3 mm is machined off, about 1.5 mm from each end, so every end is flat and square and every piece comes to exactly the right size. The holes for the blind joints are drilled and tapped after that.

Left, right, front and back are as seen from the front of the printer, the door side. Sizes are in mm.

## Cut list

| Mark | Qty | Profile | Finished | Cut to | Use |
|---|---|---|---|---|---|
| A | 4 | 4040 PG20 | 655 | **658** | Uprights |
| B | 8 | 4040 PG20 | 470 | **473** | Top frame (4) and bottom frame (4) |
| C | 4 | 2040 PG20 | 470 | **473** | Floor ring, laid flat |
| D | 1 | Aluminium sheet, 3 mm | about 550 x 550 | trim to suit | Base, under the bottom frame |
| E | 12 | Aluminium corner bracket | | | Inside corners: 4 top, 4 bottom, 4 under the floor ring |

## Order lengths

| Profile | Pieces | Total of the cut lengths | With about 3 mm saw kerf per cut |
|---|---|---|---|
| 4040 PG20 | 12 (4 x 658, 8 x 473) | 6,416 mm | about 6,452 mm |
| 2040 PG20 | 4 (4 x 473) | 1,892 mm | about 1,904 mm |

Extrusion mass from the datasheet (1.3 kg/m for 4040, 0.9 kg/m for 2040): 6.38 m of 4040 is 8.3 kg and 1.88 m of 2040 is 1.7 kg, about 10.0 kg in total before hardware.

## Machining steps

Do these in order, for every piece.

1. **Check straightness** before facing. Set aside any piece that is visibly bowed.
2. **Face about 1.5 mm off each end**, so the piece comes to its finished length with both ends flat and square to the sides.
3. **Machine matching pieces together.** Machine all 12 pieces at 470 (marks B and C) together so they match each other. Do the same for the four uprights at 655.
4. **Measure and record** the finished length of every piece. Pieces of the same mark must match.
5. **Square all ends** before any tapping or drilling.
6. **Drill and tap the blind-joint holes** (next section).
7. **Deburr** all edges and holes, then **mark** each piece with its mark and position, for example `A front-left`, `B top-back`, `B bottom-left`, `C right`.

## Blind-joint holes

In a blind joint a bolt goes through the upright, from its outer face, into a tapped hole in the end of the member that butts the upright. Every joint has 2 bolts. There are 8 joints at each of three levels (bottom frame, floor ring, top frame), so 24 joints and **48 bolts** in total.

![Upright machining](../drawings/upright-machining.png)

### Uprights (mark A), drill 12 holes in each

Drill each hole straight through the upright from the outer face to the opposite face, square to the face. Each upright has two outer faces. Each carries 6 holes, so 12 per upright and 48 for the frame. Heights are measured from the bottom end of the upright, before stagger.

| Joint level | Holes per outer face | Height z (mm) | Position across the face |
|---|---|---|---|
| Bottom frame | 2 | 10 and 30 | TBC from the profile drawing |
| Floor ring | 2 | 115 for both, side by side | 10 and 30 |
| Top frame | 2 | 625 and 645 | TBC from the profile drawing |

### Members (marks B and C), tap both ends

Tap 2 holes in each end, in line with the bolts above. That is 24 ends and 48 tapped holes.

| Mark | Pieces | Ends tapped | Holes per end | Position in the end face |
|---|---|---|---|---|
| B | 8 | both, 16 ends | 2 | 10 and 30 up from the face that will be at the bottom. Position across the face TBC from the profile drawing |
| C | 4 | both, 8 ends | 2 | At mid height (10 from each 20 mm face), 10 and 30 across the 40 mm face |

Hole diameter, thread size, thread depth and bore position all come from the Moduism profile drawing. **TBC.**

### Stagger

Bolts entering from the two outer faces of one upright would cross inside it if they sit at the same height. Offset the X-face and Y-face bolts by at least 10 mm in height. For the floor ring, which is only 20 mm tall, that means setting two opposite members 10 mm higher or lower than the other two, or using different bore positions. **This is not decided.** The tapped holes in the members move with it, so do not drill or tap until it is settled in CAD.

## Close these before drilling and tapping

| Item | Why it matters |
|---|---|
| Moduism PG20 profile drawing | Slot width, bore diameter and positions, thread size, wall thickness, alloy and temper, straightness and length tolerance |
| Bolt stagger at each upright | Sets every drilled and tapped height |
| Dry-fit of one corner | Confirms the bolt fit and the bore positions before the rest are machined |
| Rail spacing against the Monolith CAD | With 470 mm members the rail spacing on the inner slots is about 490 mm, the same as stock |
| Top corner brackets against the AB drives, Z drives and Monolith travel | Decides whether the top brackets fit |
| Floor height measured on the current printer | The top of the floor sits 530 mm below the top of the uprights (655 - 125) |

The lengths on the cut list come from the design. The items above mainly decide hole positions and brackets. The full list of open items is in [`printers/red/frame.md`](../frame.md).
