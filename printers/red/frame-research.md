# Frame research: what others have published and what it means for Red

Read on 2026-12-19. Public pages only. Everything here is linked and summarised in our own words, nothing is copied. Items marked **TBC** are not confirmed. Numbers marked **estimate** come from [`tools/frame_estimates.py`](../../tools/frame_estimates.py) and are not measurements.

## Short answer

1. **No published resonance data for a Monolith on a 4040 frame turned up.** The Doom Cube and DoomCube-2 repositories are community Voron 2.4 modifications with 4040 verticals and 2020 door members. They give parts lists and CAD, and no stiffness or resonance numbers, and they do not mention the Monolith. Red's measurements will be new data, which is worth publishing.
2. **LDO's own Monolith README supports the rebuild.** It says AWD needs the frame, panels, toolhead and X rail to support the stiffer path, and calls 2WD the safer start on a frame that has not been stiffened.
3. **Joints, not the extrusion, are the likely weak point.** A 470 mm length of 4040 on its own bends at roughly 490 to 1,100 Hz (estimate), far above the 30 to 150 Hz band that input shaping works in. A published test on aluminium profile with hidden brackets measured about 22 Hz with one bracket and 45 Hz with two, against about 136 Hz predicted for rigid joints. So joint count, joint quality and bolt preload matter more than going from 4040 to something bigger.
4. **The 3 mm aluminium panels have their own modes in the shaper band.** About 41 to 75 Hz for a whole panel and 52 to 95 Hz for the span between screw lines, depending on how firmly the edges are held (estimate). One builder saw a frame resonance near 50 Hz that side panels reduced, and another a panel resonance near 90 Hz on a V0.2. The panels need firm fastening and, probably, damping, and the tests should measure them separately.
5. **The best data to collect is staged.** Measure the bare frame, then add one thing at a time (floor ring, brackets, base sheet, gantry, each panel, front). Each step then has its own number. The plan is in [What to measure](#what-to-measure).
6. **Hold the extrusion fill until last.** The one discussion found reported no measured benefit and noted that added mass lowers frequencies. It is already the last step in the test plan.

## What I could and could not look at

- **Discord: not read.** Discord servers need an account and an invite, and I will not join servers on your behalf. The [questions for the Discords](#questions-for-the-discords) are written so you can ask them yourself.
- **Reddit: not read.** The searches did not turn up a usable Reddit thread on Monolith frames.
- **Read:** GitHub repositories, the Voron forum, the Duet3D forum, a Klipper documentation page, one journal paper, one Carbide 3D forum thread, vendor pages.
- Some GitHub pages were read from stored copies dated 2026-10-13 to 2026-11-25, so a recent change may be missed.
- Guide-style websites that appeared in search results without an author or any data were not used.

## What has been published

| Source | What it is | What matters for Red |
|---|---|---|
| [Doom-Cube](https://github.com/natewalck/Doom-Cube) (GPL-3.0) | Community mod for the Voron 2.4 | 4040 square verticals with 2020 door members, for 350, 300 and 250 builds. Z drives and low-voltage parts on top, mains parts at the bottom, room for an insulation air gap. No stiffness or panel data. No Monolith mention |
| [DoomCube-2](https://github.com/FrankenVoron/DoomCube-2) (GPL-3.0) | Revised version | Square 4040 or rounded 404020 verticals, not mixed. Rounded verticals need the 2020 members drilled for blind joints. Gantries listed are Afterburner and Mantis, not Monolith. No panel, bracing or stiffness data |
| [Zen3D DoomCube build log](https://forum.zen3d.hu/d/41-v24-doomcube-carbonfiber) | One builder's conversion | Replaced the 2020 corner posts with 4040 (LDO corner kit), later chose 2040 for the horizontals so the door fits. Acrylic and multiwall polycarbonate panels for insulation. No resonance results |
| LDO DOOMCUBE frame kit (retailer page, [Printed Solid](https://www.printedsolid.com/products/ldo-voron-doomcube-frame-kit)) | Commercial frame kit | The page holds reviews only. Reviewers mention matched lengths and pre-tapped holes, and one reported a missing hole and one missing tap. No specifications or data |
| [LDO Monolith kit README](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits) (CC BY-NC-SA 4.0, see [`NOTICE.md`](../../NOTICE.md)) | Maker's page | AWD relies on frame, panels, toolhead and X rail all being stiff enough. 2WD is the safer start on an unstiffened frame. Y carriages are MGN9H, with no preload recommended on the Y rails. Frame and panel upgrades are not in the kit. Early kits have a documented stepper screw engagement problem, details in the repo's batch notes |
| [Voron forum: self-sourced 2.4 modified frame](https://forum.vorondesign.com/threads/self-sourced-2-4-modified-frame.2336/latest) | A 2.4 350 on lengthened 2040 members | Frame called very rigid once squared. A Y resonance near 50 Hz was reduced, not removed, by fitting side panels. A later Shake&Tune run looked much better |
| [Voron forum: panel resonances on a V0.2](https://forum.vorondesign.com/threads/panel-resonances-on-v0-2r1.1496) | One builder's problem | Large harmonics near 90 Hz with audible panel flapping, suspected at the side panels where they touch the Y rails and at the top panel. VHB tape and foam tape at the contact points were suggested. The thread does not report a confirmed fix |
| [Duet3D forum: frame design](https://forum.duet3d.com/post/309752) and [CoreXY frame rigidity](https://forum.duet3d.com/post/188223) | Builders' advice | Section data: 2040 is about 1.7 times as stiff as 3030 about its major axis. Larger profiles cost XY travel. Rigid panels add the most rigidity, but plastic sheet slid into the slot adds none. Few numbers |
| [Applied Sciences 12(9) 4514](https://mdpi.com/2076-3417/12/9/4514) (University of Udine) | Paper on aluminium profile structures | On a 380 mm 20 x 20 beam fixed at one end, rigid-joint theory gave about 136 Hz while tests gave about 22 Hz with one hidden bracket and about 45 Hz with two. The authors conclude that the profile can be treated as rigid and the joints set the low modes. I read the summary part of the paper, not the printer application at the end |
| [Carbide 3D forum: filling extrusions](https://community.carbide3d.com/t/filling-aluminum-extrusions/67952) | Discussion for a CNC router | Most stiffness is in the outer wall, and a fully solid section only about doubled it in one model. Added mass lowers frequencies. Sand damps at first and then acts as dead weight. Their own test of a filled machine showed no notable difference. No numbers |
| [Klipper: resonance compensation](https://www.klipper3d.org/Resonance_Compensation.html) (GPL-3.0) | Official documentation | Shaper length in time is a fixed factor divided by frequency. Below about 20 to 25 Hz the advice is to stiffen the printer or cut moving mass. Above about 50 to 60 Hz the 2HUMP_EI shaper is worth testing. Use the highest shaper frequency that still works |
| [Shake&Tune](https://github.com/Frix-x/klippain-shaketune) (GPL-3.0) | Analysis plugin for Klipper | Produces graphs from the accelerometer data and can keep raw files. The repository page does not say more, so details are in its own documentation, not read here |
| [3M panel bonding page](https://www.3m.co.uk/3M/en_GB/bonding-and-assembly-uk/applications/panel-to-frame-stiffener-to-panel/) | Vendor page | VHB tape and structural adhesives are used to bond panels to frames. The page does not claim stiffness or damping benefits, so none is assumed here |

## What the numbers say

Run `python3 tools/frame_estimates.py` to reproduce these. Assumptions: aluminium with E = 69 GPa and density 2,700 kg/m3, because the Moduism alloy and temper are **TBC**.

| Item | Result (estimate) | What it tells us |
|---|---|---|
| 470 mm 2020 member, first bending mode | 236 Hz pinned, 536 Hz clamped | Even the stock member is above the shaper band on its own |
| 470 mm 4040 member | 489 Hz pinned, 1,108 Hz clamped | Going to 4040 makes the member itself much stiffer, but the member was not the limit |
| 3 mm panel, whole 550 x 655 | 41 Hz if pinned at the edges, 75 Hz if clamped | A single panel mode can sit right in the band |
| 3 mm panel, 510 x 550 between the floor and top screw lines | 52 Hz pinned, 95 Hz clamped | Screws at about 100 mm pitch act closer to pinned than clamped, so expect the lower end unless the edge is bonded |
| Mass | 2.92 kg per panel, 2.45 kg base sheet, 11.2 kg for three panels plus base, 10.0 kg of extrusion | The panels and base add about 11 kg to the 10 kg of extrusion |
| Shaper length | 80 Hz: MZV 9.4 ms, 2HUMP_EI 18.8 ms. 50 Hz: MZV 15 ms, 2HUMP_EI 30 ms | Doubling the frequency halves the smoothing time, which is where the acceleration comes from |
| Scaling | Double the stiffness: frequency x1.41. Double the moving mass at the same stiffness: x0.71 | Moving mass and stiffness both count |

These are ideal-plate and ideal-beam figures. Real frequencies depend on the joints, which is the point of measuring.

## What this means for Red

**Already in the design. Keep.**

- 4040 verticals and horizontals, 2040 floor ring, 12 inside brackets, 3 mm base sheet, three rigid 3 mm panels, two bolts per blind joint, ends faced square.
- Hard feet on a heavy base ([`README.md`](README.md)).
- Fill last.

**Strengthen. Low cost, reasoned from the sources above and from the estimates, not proven.**

1. **Joint quality and preload.** Use the largest bolt the profile bore takes (thread is **TBC**, see [`frame.md`](frame.md)). Keep the 10 mm stagger. Tighten in stages. Mark the bolts and re-check them after the first few hours of heat cycling and again after a week. Log the checks.
2. **Close the weak face.** The front is a door and the design has no top panel, so the box is open on one side and on top. Before designing the door, measure what the open front costs by clamping a temporary 3 mm sheet over the door opening for one test. If the gain is large, design a rigid door with corner latches or a fixed lower front panel. Same idea for a temporary top sheet. This is reasoning, not a published result.
3. **Panel fixing.** Screws at about 100 mm pitch are in the design. Check each roll-in T-nut has seated and bitten, and use thread-locker on panel screws if any back out.
4. **Panel damping, to test.** A self-adhesive damping sheet on the *inner face of the panel, in the middle*, not on the fixed edges. This matches the note from the Joker build in [`frame.md`](frame.md): do not sandwich a soft layer between the panel and the extrusion. VHB strips at the screw lines are a second thing to try. Both are untested here, so measure each against the bare panels.
5. **Contact points.** Where a panel touches a rail or a printed part, check for rattle. The V0.2 thread points at exactly this.
6. **Moving mass.** The gantry reacts into the frame, and the frequency scales with the square root of stiffness over mass, so a lighter X beam (45 g milled channel, provisional) raises the gantry's own frequency as well.

**Hold until measured.** Extrusion fill, a bigger profile than 4040 (it costs travel and the member is not the limit), and any change that adds soft material between panel and frame.

## What to measure

Proposed staged plan. It splits runs 3 and 4 of [`runs/README.md`](runs/README.md) into smaller steps and needs Dean's agreement before the run list is changed.

| Stage | Configuration | What it shows |
|---|---|---|
| F0 | Bare frame: uprights, top and bottom frames, no floor ring, no gantry | The joints alone |
| F1 | Add floor ring | What the ring adds |
| F2 | Add the 12 inside brackets | What brackets add on top of blind joints |
| F3 | Add the 3 mm base sheet | Floor and base |
| F4 | Fit the gantry, AWD, panels off (run 3) | The real machine, bare |
| F5a, b, c | Add the back panel, then the left, then the right | Each panel's contribution |
| F6 | Temporary sheet over the door opening, then over the top | What an open front and top cost |
| F7 | Damping sheet on the panels, then VHB strips | Whether either helps |
| F8 | Door fitted as designed (run 4) | The finished machine |

At each stage record:

1. **Tap test.** The accelerometer fixed to a top corner, 3,200 Hz as in [`docs/test-procedure.md`](../../docs/test-procedure.md). Three taps at each of the four top corners with a plastic or rubber hammer, gantry parked in the centre. Record the peak frequencies with [`tools/analyse_resonance.py`](../../tools/analyse_resonance.py). Decay rate (damping) is not computed by the tool yet, and I can add it if you want it.
2. **Klipper resonance test** on X and Y at the centre and at the four corners of the bed, fans off or fixed. Wobblescope can record the toolhead and a frame corner in the same sweep ([`docs/wobblescope.md`](../../docs/wobblescope.md)).
3. **Static racking test** from F0 to F4. Apply a known sideways load at a top corner, for example weights over a pulley, and read a dial indicator at the same corner and at the base. Use enough load to move the dial by at least 10 divisions. Result in N per mm.
4. **Mass** on the scale at each stage.
5. **Diagonals and squareness** at each stage, and again a week later.
6. **Bolt torque log**, and which bolts moved.
7. **Setting:** table or floor, feet, belt tension in Hz, motor current, room temperature.

A cheap extra: build one **corner coupon** (two members and one upright) and tap-test it with and without a bracket, and with and without adhesive in the butt joint, before deciding on adhesive for the real frame. Nothing found in the sources tests adhesive in a butt joint, so treat it as an experiment.

## Questions for the Discords

For you to post if you decide to, in the Voron, LDO and Doom Cube channels. Share only what you want to, with no personal details.

1. Has anyone run a Monolith AWD gantry on a 4040 frame (Doom Cube or other)? What shaper frequencies did X and Y give, which shaper, and what acceleration do you run?
2. What joints did you use (blind, brackets, gussets) and which bolt size?
3. Panels: material and thickness, bolted or bonded? What changed in the graphs when you fitted them?
4. Did you see panel, door or top resonances, and what fixed them?
5. Any joints that loosened over weeks, or frame creep?
6. Did the feet or the table change your shaper results?
7. Has anyone measured the LDO DOOMCUBE kit against the stock frame?

## What is not confirmed

- Moduism alloy, temper, wall thickness, bore size and thread (frame.md open item 1). The estimates above change with these.
- How firmly the panel edges are held. The panel modes are bracketed between pinned and clamped, and only a tap test will tell.
- Whether adhesive, VHB or damping sheet helps at all. No source measured it.
- The paper's printer application and the Doom Cube repositories' own folders (CAD, docs) were not read, only the front pages.

## Sources

- [Doom-Cube](https://github.com/natewalck/Doom-Cube), [DoomCube-2](https://github.com/FrankenVoron/DoomCube-2), [Zen3D build log](https://forum.zen3d.hu/d/41-v24-doomcube-carbonfiber), [Printed Solid kit page](https://www.printedsolid.com/products/ldo-voron-doomcube-frame-kit)
- [LDO Monolith kit repository](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits)
- Voron forum: [modified frame](https://forum.vorondesign.com/threads/self-sourced-2-4-modified-frame.2336/latest), [panel resonances](https://forum.vorondesign.com/threads/panel-resonances-on-v0-2r1.1496)
- Duet3D forum: [frame design](https://forum.duet3d.com/post/309752), [CoreXY rigidity](https://forum.duet3d.com/post/188223)
- [Applied Sciences 12(9) 4514](https://mdpi.com/2076-3417/12/9/4514)
- [Carbide 3D: filling extrusions](https://community.carbide3d.com/t/filling-aluminum-extrusions/67952)
- [Klipper resonance compensation](https://www.klipper3d.org/Resonance_Compensation.html), [Shake&Tune](https://github.com/Frix-x/klippain-shaketune)
- [3M panel bonding](https://www.3m.co.uk/3M/en_GB/bonding-and-assembly-uk/applications/panel-to-frame-stiffener-to-panel/)
