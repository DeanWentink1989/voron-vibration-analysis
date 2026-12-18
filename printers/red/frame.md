# Red frame: custom 4040 PG20

Source: Dean's frame handoff brief of 17 Dec 2026, plus the Moduism section data he supplied. Extrusion is from Moduism (local). Last updated: 2026-12-18. Items marked **TBC** are not decided yet.

## Why

Heavy resonance shows up in the frame with the AWD kit fitted. The CNC gantry parts, 9 mm belts and high precision rails are already in hand, so the frame is the remaining upgrade. The aim is to raise the resonance frequencies and so the input shaper speeds. The before and after accelerometer tests that judge this are steps 1 to 3 in [`runs/README.md`](runs/README.md).

## Design (490 mm version, from the brief)

| Item | Value |
|---|---|
| Outside size | 570 x 570 mm, 655 mm high |
| Uprights | 4040 PG20, 655 mm |
| Top and bottom frames | 4040 PG20, 490 mm members |
| Floor ring | 2040 PG20 laid flat, 490 mm members |
| Joints | Blind joints plus 12 aluminium corner brackets (outside faces only) |
| Base | 3 mm aluminium sheet under the bottom frame |
| Panels | Rigid 3 mm aluminium, sides and back. Front is a door |

## Cut list (490 mm version)

Cut each member 3 mm over the length shown, for the machining allowance.

| Qty | Profile | Length (mm) | Use |
|---|---|---|---|
| 4 | 4040 PG20 | 655 | Uprights |
| 8 | 4040 PG20 | 490 | Top and bottom frames |
| 4 | 2040 PG20 | 490 | Floor ring |

If 470 mm horizontals are chosen instead (550 mm outside), the 8 frame members and the 4 floor ring members become 470 mm, and the panels need resizing to match. Recheck the panel sizes and hole counts before ordering.

## Height chain

| Zone | Z (mm) |
|---|---|
| Bottom frame | 0 to 40 |
| Bay below the floor ring | 40 to 105 |
| Floor ring | 105 to 125 (underside at 105) |
| Clear height above the floor ring | 490 (125 to 615) |
| Top frame | 615 to 655 |

## Panels

| Panel | Position | Size (mm) | Holes |
|---|---|---|---|
| P1 | Side | 570 x 655 x 3 | 39 |
| P2 | Side | 570 x 655 x 3 | 39 |
| P3 | Back | 570 x 655 x 3 | 39 |

117 holes in total. M5 button head screws into roll-in T-nuts.

## Moduism PG20 section data (supplied)

| Profile | Ix (cm4) | Iy (cm4) | Mass (kg/m) |
|---|---|---|---|
| 2020 | 0.8 | not supplied | 0.5 |
| 2040 | 1.4 | 5.1 | 0.9 |
| 4040 8-slot | 8.9 | not supplied | 1.3 |

## Open decisions

- **470 mm or 490 mm horizontals.** Leaning 470 (550 outside). The old Voron is being rebuilt onto this frame with standard Voron linear rails, so standard 470 sizing suits the rail lengths and the Monolith CNC AWD gantry kit. Final call depends on the Monolith CAD Y-rail spacing.
- **Bolt stagger at the uprights** is not decided.
- **Moduism PG20 profile drawing** is needed before cutting.
- **Panel material.** The 17 Dec brief says rigid 3 mm aluminium. Earlier planning said 3 mm ACM mounted directly with a 1 mm cork gasket for damping. Confirm which is going on.
- **X beam.** Considering a 20x20x1.25 mm hollow aluminium tube, 430 mm long, instead of 2020 T-slot, to cut moving mass.
- **Damping fill.** Silicone and lead shot in the extrusion channels for mass and damping, only after final assembly and input shaper testing. This is the last step in the test plan.

## Note from the Joker build

If insulation is used on a panel, bond it to the inner face of the panel. Sandwiching it between the panel and the extrusion works against the panel's rigidity.
