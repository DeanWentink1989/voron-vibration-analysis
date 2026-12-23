# Motor and driver tuning for Red

Last updated: 2026-12-19. Items marked **TBC** are not confirmed. Numbers marked **simulated** come from [`tools/chopper_sim.py`](../../tools/chopper_sim.py) and numbers marked **estimate** from [`tools/stepper_estimates.py`](../../tools/stepper_estimates.py). Neither is a measurement.

> **Disclosure:** LDO Motors supports this project, and this page covers LDO motors. See [`SPONSORS.md`](../../SPONSORS.md). The page says what the published documents and the arithmetic show, whatever the result for any product.

## Short answer

Maximum torque, cool motors and silence cannot all be had at once. Torque goes with current. Copper heat goes with current squared. What can be done is to spend current where it buys acceleration, keep the supply high enough that the current is still there at speed, and set the chopper so it neither hums nor whines.

1. **Current is the torque, and it costs heat.** Kraken V3 base (LDO-42STH48-2504AH), estimate: 1.4 A RMS gives 56 % of rated torque for 4.7 W of copper heat per motor. 2.0 A gives 80 % for 9.6 W. The planning table on the [Kraken page](components/kraken-v3-motors.md) says 100,000 mm/s² needs about 0.284 N·m per motor at low speed. 1.4 A gives 0.302 N·m, which leaves almost nothing for friction, belt stretch or the droop at speed. 2.0 A gives 0.431 N·m, which is the margin the simulation asks for (a 0.95 kg toolhead that has not been weighed, 67 % of the torque usable).
2. **48 V is what keeps the torque at speed.** Simulated pull-out torque at 2.0 A, 1,400 mm/s belt speed, 20T pulley: 0.376 N·m at 48 V, 0.324 N·m at 36 V, 0.231 N·m at 24 V. At 24 V the torque has already dropped to 71 % of ideal by 1,000 mm/s.
3. **The chopper registers move torque by a few percent, not tens of percent.** Across nine register sets at 48 V and 2.0 A the torque at 1,400 mm/s varied from 0.376 to 0.395 N·m. What they change is the chopper frequency, the current ripple and the smoothness at low speed, which is where whine and hum live.
4. **Whine at speed is the chopper running out of headroom.** In the simulation the chopper frequency falls from about 55 kHz at low speed to about 13 to 19 kHz near 1,400 to 1,800 mm/s at 48 V, and to 4 to 10 kHz at 24 V, which is audible. A shorter off time (TOFF 2) keeps it at about 25 kHz or more to 1,400 mm/s.
5. **Low-speed hum and VFA: raise the end hysteresis first.** Klipper's TMC5160 default (HSTRT 5, HEND 2) has an end hysteresis of zero in the model, and the datasheet says too little hysteresis hums at 100 to 400 full steps per second (20 to 80 mm/s on a 20T pulley). A first sweep of HEND from 6 to 12 with HSTRT 0 is the cheapest test. The model says the direction is right. The size of the effect depends on a unit the datasheet does not give in amperes.
6. **The 2804AH on 48 V is the harder case for a TMC5160.** Its inductance is 0.4 times the 2504's on community figures (0.6 mH against 1.5 mH), so the current ripple at the same settings comes out about 2.3 times larger in the model (294 mA against 126 mA peak to peak at 1.4 A). It holds its torque to higher speed than the 2504, but the chopper needs more care.
7. **Nothing here is measured yet.** The starting set below is a method for finding the best settings on Red's own motors, not a claim that it is best.

## What this is based on

| Source | What was taken from it | Read? |
|---|---|---|
| [TMC5160A datasheet rev 1.17](https://www.analog.com/media/en/technical-documentation/data-sheets/tmc5160a_datasheet_rev1.17.pdf) | Chopper timing formulas, hysteresis offsets, tuning flow, RMS current formula | Most of the text. The register chapter and the sense resistor table were cut off in the copies I could read |
| [Trinamic AN-001, parameterization of spreadCycle](https://www.analog.com/en/resources/app-notes/an-001.html) | Tuning steps, chopper frequency target (20 to 50 kHz), causes of noise, worked example | Read from a stored copy. Its example gives no supply voltage or clock |
| [Klipper TMC5160 source](https://github.com/KevinOConnor/klipper/blob/master/klippy/extras/tmc5160.py) | Defaults, current maths, 12 MHz clock | Read |
| [Klipper TMC docs](https://www.klipper3d.org/TMC_Drivers.html) and [pull request 4977](https://github.com/Klipper3d/klipper/pull/4977) | spreadCycle and interpolation advice | Read |
| [Klipper forum: TMC5160.py hard sets CS to 31](https://klipper.discourse.group/t/tmc5160-py-hard-sets-cs-to-31-causing-chopper-hysteresis-issues/17655) | A forum user's claim about the 2804 at 48 V | Read. One user's claim, disputed in the thread |
| [Leviathan v1.2 manual](https://cdn.shopify.com/s/files/1/1477/4314/files/Leviathan_V1.2_Manual.pdf), a copy of [Klipper's example V1.2 config](https://the-tk.com/cgit/kutter/plain/config/generic-ldo-leviathan-v1.2.cfg), and retailer pages for the [V1.3](https://www.filastruder.com/products/ldo-leviathan-control-board) and the [expansion board](https://www.fabreeko.com/collections/ldo-bfcm/products/ldo-leviathan-expansion-board-adds-2-more-tmc5160) | Which chips are on the board, example settings | Read. The V1.2 manual is for an older revision. No sense resistor value or current limit is published in any of them |
| [klipper_tmc_autotune motor database](https://raw.githubusercontent.com/andrewmcgr/klipper_tmc_autotune/main/motor_database.cfg) | 2804AH resistance and inductance | Read. Community figures, not LDO's |
| Other forum threads and a tuning guide | Context only | See Sources |
| A chopper auto-tuning project on GitHub and a Klipper issue on chopper registers | | **Not read.** The fetch service was rate-limited |

### What is known about the Leviathan

| Item | Value | Source |
|---|---|---|
| Version on Red | Leviathan v1.3 with the expansion board, per the owner (see the [Red README](README.md)). The exact revision (1.3 or 1.3.1) and the board's state after the earlier 3.3 V fault are **TBC** | Owner |
| Microcontroller | V1.3: STM32H743 (a retailer's feature list). The V1.2 manual says STM32F446. Clock not stated | Retailer page, V1.2 manual. **TBC** on the board itself |
| Drivers | V1.3 main board: 2 x TMC5160 (24 to 48 V) and 5 x TMC2209 (24 V). The expansion board adds two more TMC5160, so four in all, one per XY motor | Retailer pages, owner |
| Sense resistor | Not published in the manuals or pages I read. Klipper's example config for the V1.2 writes `0.075` for X and Y, which is also Klipper's default | **TBC.** Confirm from the board or LDO, for the main board and the expansion board separately |
| Example config (V1.2) | spreadCycle (`stealthchop_threshold: 0`), 32 microsteps, `interpolate: False`, `run_current: 0.8`, no `driver_` chopper fields | Klipper example config |

**Open point:** which motor is on which driver, and whether the main board and the expansion board use the same sense resistor. The sense resistor decides the real current for a given `run_current`. **TBC.** The V1.2 manual and example config describe an older revision: use them for the shape of the settings, not as facts about Red's board.

Klipper's TMC5160 code sets `GLOBALSCALER` from `run_current` and the sense resistor, then picks `IRUN`. With a 0.075 ohm resistor that gives `GLOBALSCALER` of about 117 at 1.4 A, 167 at 2.0 A and 209 at 2.5 A, and `IRUN` comes out at 31. A forum author recommends keeping `GLOBALSCALER` above 128. I could not confirm that figure in the datasheet. It is one reason, among others, to prefer 2.0 A to 1.4 A.

## The simulation

[`tools/chopper_sim.py`](../../tools/chopper_sim.py) steps two motor phases in time at the driver's clock rate. Each phase is a resistance, an inductance and a back-EMF, driven by an ideal H-bridge on a chopper built the way the datasheet describes: on until the upper threshold, slow decay for TOFF, fast decay until the lower threshold, slow decay again, on again, with the blank time and the hysteresis decrement. The rotor is driven at a fixed speed, and the pull-out torque is the best average torque over a sweep of the current-vector lead angle.

**Checked against Trinamic's own worked example** (AN-001, a 0.5 ohm, 0.6 mH motor). The note does not give its supply voltage or clock, so both were scanned. At a 12 MHz clock and 24 V the model's chopper frequency is 27.5 kHz for the default settings (the note: 27 kHz) and 54 kHz for the short-off-time settings (the note: 60 kHz). The model's current ripple is about 2.5 times smaller than the note's (117 mA against 300 mA). **So the ripple figures below are lower bounds. Compare them with each other, not with a scope.** The trend with TBL matches, the effect of TOFF on ripple does not.

**Not modelled:** passive fast decay (TPFD), comparator delay, FET resistance and dead time, magnetic saturation, iron loss, resonance of the rotor and load, and the mechanical side. The hysteresis register unit is taken as the peak current divided by 248. The datasheet does not give a unit in amperes, so `--unit-scale` lets you try other values. A third of that unit makes the HEND sweep almost irrelevant at low speed and three times that makes it matter a lot. That uncertainty is why the hysteresis result is a direction, not a number.

Parameters used: 2504 from [LDO's page](https://ldomotion.com/products/ldo42sth482504ah) (1.2 ohm, 1.5 mH, 5.5 kg·cm, 2.5 A); 2804 from a retailer's listing (2.8 A, 4.2 kg·cm) and the community database (0.7 ohm, 0.6 mH). A further 0.275 ohm in series stands for the sense resistor and the driver FETs (**TBC**). The torque constant comes from the holding torque.

## Results

### Torque against speed

Simulated pull-out torque in N·m (percentage of the ideal torque, Kt times peak current), 20T pulley, belt speed. Chopper set to TOFF 3, TBL 2, HSTRT 0, HEND 6. Each figure is good to a few percent.

**Kraken V3 base (LDO-42STH48-2504AH):**

| Supply | Run current | Ideal | 250 mm/s | 700 mm/s | 1000 mm/s | 1400 mm/s | 1800 mm/s |
|---|---|---|---|---|---|---|---|
| 24 V | 1.4 A | 0.302 | 0.300 (99 %) | 0.293 (97 %) | 0.253 (84 %) | 0.196 (65 %) | 0.160 (53 %) |
| 24 V | 2.0 A | 0.431 | 0.429 (100 %) | 0.392 (91 %) | 0.305 (71 %) | 0.231 (54 %) | 0.189 (44 %) |
| 24 V | 2.5 A | 0.539 | 0.537 (100 %) | 0.435 (81 %) | 0.326 (60 %) | 0.239 (44 %) | 0.185 (34 %) |
| 36 V | 1.4 A | 0.302 | 0.301 (100 %) | 0.295 (98 %) | 0.289 (96 %) | 0.258 (86 %) | 0.223 (74 %) |
| 36 V | 2.0 A | 0.431 | 0.430 (100 %) | 0.425 (98 %) | 0.395 (92 %) | 0.324 (75 %) | 0.268 (62 %) |
| 36 V | 2.5 A | 0.539 | 0.537 (100 %) | 0.528 (98 %) | 0.455 (84 %) | 0.359 (67 %) | 0.289 (54 %) |
| **48 V** | **1.4 A** | 0.302 | 0.303 (100 %) | 0.296 (98 %) | 0.292 (97 %) | 0.286 (95 %) | 0.265 (88 %) |
| **48 V** | **2.0 A** | 0.431 | 0.431 (100 %) | 0.425 (99 %) | 0.422 (98 %) | 0.376 (87 %) | 0.332 (77 %) |
| **48 V** | **2.5 A** | 0.539 | 0.538 (100 %) | 0.533 (99 %) | 0.528 (98 %) | 0.438 (81 %) | 0.357 (66 %) |

![Simulated torque against speed for the 2504](../../docs/assets/sim-torque-speed-2504-20T.png)

**LDO-42STH48-2804AH (resistance and inductance from community figures):**

| Supply | Run current | Ideal | 250 mm/s | 700 mm/s | 1000 mm/s | 1400 mm/s | 1800 mm/s |
|---|---|---|---|---|---|---|---|
| 24 V | 2.8 A | 0.412 | 0.409 (99 %) | 0.402 (98 %) | 0.382 (93 %) | 0.325 (79 %) | 0.275 (67 %) |
| 36 V | 2.8 A | 0.412 | 0.411 (100 %) | 0.403 (98 %) | 0.399 (97 %) | 0.394 (96 %) | 0.353 (86 %) |
| **48 V** | **1.4 A** | 0.206 | 0.209 (102 %) | 0.200 (97 %) | 0.195 (94 %) | 0.188 (91 %) | 0.182 (88 %) |
| **48 V** | **2.0 A** | 0.294 | 0.296 (101 %) | 0.287 (98 %) | 0.282 (96 %) | 0.276 (94 %) | 0.270 (92 %) |
| **48 V** | **2.8 A** | 0.412 | 0.413 (100 %) | 0.405 (98 %) | 0.400 (97 %) | 0.394 (96 %) | 0.387 (94 %) |

The 102 % and 101 % entries are numerical noise from a short run.

What it shows:

- **The torque drop at speed comes from the voltage the inductance needs, not from the supply alone.** The 2504's 1.5 mH needs far more voltage at speed than the 2804's 0.6 mH, so it falls off earlier on any supply. Raising the current makes it worse, because the voltage needed goes up with the current.
- **At the same copper heat the two motors are close.** The 2504 at 2.0 A (9.6 W) gives 0.431 N·m at low speed and 0.376 at 1,400 mm/s. The 2804 at 2.8 A (11.0 W) gives 0.413 and 0.394. The 2804 is flatter at speed. The 2504 is stronger per watt at low speed. This rests on community figures for the 2804 and should be repeated with measured resistance and inductance.
- **Belt speed is the toolhead speed on an axis move and up to 1.41 times it on a diagonal.** 750 mm/s toolhead is at most about 1,060 mm/s of belt.

### Acceleration from those curves

Simulated torque, 67 % of it usable, 0.95 kg moving mass shared by four motors (a planning figure, not weighed), TOFF 2, TBL 1, HSTRT 0, HEND 6. The 2804 uses the 2504's rotor inertia as a placeholder because its own is unknown. Accelerations are in mm/s².

| Motor | Supply | Run current | Copper heat per motor | At 250 mm/s | At 850 mm/s | At 1,400 mm/s |
|---|---|---|---|---|---|---|
| 2504 | 24 V | 1.4 A | 4.7 W | 71,000 | 65,000 | 46,000 |
| 2504 | 24 V | 2.0 A | 9.6 W | 101,000 | 83,000 | 55,000 |
| 2504 | 48 V | 1.4 A | 4.7 W | 71,000 | 70,000 | 68,000 |
| 2504 | 48 V | 2.0 A | 9.6 W | 102,000 | 101,000 | 93,000 |
| 2504 | 48 V | 2.5 A | 15 W | 127,000 | 126,000 | 106,000 |
| 2804 | 48 V | 1.4 A | 2.7 W | 49,000 | 47,000 | 46,000 |
| 2804 | 48 V | 2.0 A | 5.6 W | 69,000 | 68,000 | 66,000 |
| 2804 | 48 V | 2.8 A | 11.0 W | 97,000 | 96,000 | 94,000 |

The motors are not the whole story: friction, belt stretch and the frame's modes limit what the toolhead can use, and the 67 % usable fraction is an assumption. Add 20 % to the copper heat when the windings are hot.

### What the chopper registers change

48 V, 2.0 A, 20T, Kraken V3 base. Simulated torque in N·m and chopper frequency.

| TOFF | TBL | HSTRT | HEND | 250 mm/s | 1000 mm/s | 1400 mm/s | 1800 mm/s |
|---|---|---|---|---|---|---|---|
| 3 | 2 | 5 | 2 (Klipper default) | 0.432, 58 kHz | 0.418, 27 kHz | 0.377, 20 kHz | 0.338, 14 kHz |
| 3 | 2 | 0 | 6 | 0.431, 57 kHz | 0.422, 28 kHz | 0.376, 19 kHz | 0.332, 13 kHz |
| 3 | 2 | 0 | 12 | 0.426, 36 kHz | 0.425, 25 kHz | 0.389, 18 kHz | 0.329, 18 kHz |
| 4 | 2 | 0 | 6 | 0.429, 49 kHz | 0.415, 23 kHz | 0.392, 18 kHz | 0.327, 16 kHz |
| 3 | 1 | 0 | 6 | 0.430, 62 kHz | 0.419, 29 kHz | 0.387, 20 kHz | 0.337, 15 kHz |
| 2 | 2 | 0 | 6 | 0.432, 63 kHz | 0.423, 34 kHz | 0.387, 25 kHz | 0.336, 17 kHz |
| 2 | 1 | 0 | 3 | 0.431, 82 kHz | 0.423, 39 kHz | 0.391, 28 kHz | 0.337, 20 kHz |
| 2 | 1 | 0 | 6 | 0.431, 78 kHz | 0.424, 37 kHz | 0.395, 27 kHz | 0.333, 29 kHz |
| 2 | 1 | 0 | 9 | 0.428, 49 kHz | 0.426, 35 kHz | 0.394, 25 kHz | 0.335, 16 kHz |

The torque differences are within a few percent and partly numerical noise. The chopper frequency differences are large: TOFF 2 keeps it at about 25 kHz or more to 1,400 mm/s, TOFF 3 lets it fall to 18 to 20 kHz. A higher chopper frequency means less audible whine and also more switching loss in the driver, which the model does not include. **Watch the driver temperature when you shorten TOFF.** On the 2804 the same change from TOFF 3, TBL 2 to TOFF 2, TBL 1 raised the chopper frequency from 43 kHz to 59 kHz at 1,400 mm/s and changed the torque by under 3 %.

### Low speed: ripple and hum

60 mm/s belt speed, 20T, 48 V, TOFF 3, TBL 2. "Slow torque ripple" is the part of the torque wave that remains after the chopper ripple is averaged out over 100 µs, peak to peak over mean.

| Motor | Current | HSTRT, HEND | Current ripple, peak to peak | Slow torque ripple |
|---|---|---|---|---|
| 2504 | 1.4 A | 5, 2 (Klipper default) | 126 mA | 1.0 % |
| 2504 | 1.4 A | 0, 6 | 137 mA | 0.7 % |
| 2504 | 1.4 A | 0, 12 | 161 mA | 0.2 % |
| 2804 | 1.4 A | 5, 2 (Klipper default) | 294 mA | 2.2 % |
| 2804 | 1.4 A | 0, 6 | 305 mA | 2.0 % |
| 2804 | 1.4 A | 0, 12 | 329 mA | 1.7 % |

With the hysteresis unit taken three times larger, the 2804's slow torque ripple falls from 2.2 % to 0.7 % as HEND goes from 3 to 12. With a third of the unit it stays at about 2 %. The other lever is the blank time: TOFF 2 with TBL 1 brings the 2804's current ripple from 294 to 206 mA and its slow torque ripple from 2.2 % to 1.8 % before any hysteresis change.

Three things follow:

- **Hysteresis trades smoothness for ripple.** More end hysteresis smooths the low-speed torque, enlarges the current ripple and lowers the chopper frequency, as the datasheet says.
- **The motor itself has a floor.** The 2504's detent torque is 20 mN·m against 539 mN·m holding, about 3.7 %. It repeats every electrical cycle (0.8 mm of belt on 20T, 0.88 on 22T), the same pitch as VFA from a current-wave error. If the VFA does not change when HEND and TBL change, it is the motor or the mechanics, not the chopper.
- **Copper heat barely depends on the chopper for the 2504.** Its simulated copper loss with the ripple included is within about 3 % of the plain I²R figure for every setting tried. The 2804's ran up to 10 % above it at 1.4 A (3.0 W against 2.7 W), which is what current overshoot on a low-inductance motor adds in the model. Heat that rises with chopper settings in practice comes from the driver and the motor's iron, which the model does not have.

## Starting settings (to be confirmed by measurement)

For the four XY motors on TMC5160, 48 V, spreadCycle. Set A is the datasheet-guided baseline and set B the candidate from the model.

```
# set A                         # set B
run_current: 2.0                run_current: 2.0       # ladder: 1.4, 1.7, 2.0, 2.3
sense_resistor: 0.075           sense_resistor: 0.075  # TBC: confirm on the board
stealthchop_threshold: 0        stealthchop_threshold: 0
microsteps: 32                  microsteps: 32
interpolate: False              interpolate: False
driver_TOFF: 3                  driver_TOFF: 2
driver_TBL: 2                   driver_TBL: 1
driver_HSTRT: 0                 driver_HSTRT: 0
driver_HEND: 6                  driver_HEND: 6         # then sweep 9 and 12
driver_TPFD: 4                  driver_TPFD: 4
```

Reasoning, so each line can be challenged:

- `run_current`: the model says about 2.0 A for 100,000 mm/s². The datasheet's rated 2.5 A is the ceiling, not a target. Climb the ladder only while the motor temperature stays acceptable.
- `stealthchop_threshold: 0`: spreadCycle gives more torque and, per Klipper's own measurement, stealthChop adds about 0.75 of a full step of positional lag. This is also Klipper's advice for accuracy.
- `microsteps: 32`, `interpolate: False`: Klipper's documentation says the best accuracy is spreadCycle with interpolation off and 64 or 128 microsteps. A maintainer in the discussion was concerned that turning interpolation off can make steppers noisier. Test 16 with interpolation, 32 and 64 without. At 750 mm/s toolhead the worst-case step rate per motor on 20T is about 170,000 steps/s at 32 microsteps and 339,000 at 64 (estimate). Whether the Leviathan's microcontroller (an STM32H743 on the V1.3, per a retailer) manages 64 at that speed is not confirmed: run it and watch for "Timer too close".
- `HSTRT 0, HEND 6`: the datasheet's effective hysteresis of about 4. Sweep HEND to 9 and 12 while watching chopper noise.
- `TOFF`, `TBL`: the datasheet says TBL 1 or 2 for most uses and lowering TOFF raises the chopper frequency. Set B is the model's choice for staying near 25 kHz at speed.
- `hold_current`: leave unset. Klipper's documentation says it is usually not worth it on the XY axes.
- CoolStep and the autotune plugin: not for these motors while the aim is torque. The plugin's author warns that it can run drivers hotter.

**Nobody has shown that either set is best on Red.** The sweeps below decide that.

## What the forum says about the 2804 on 48 V

One forum user (July 2024) reported that Klipper's current setting left the chopper hysteresis out of range for the LDO 2804 at 48 V, and that low-speed VFAs, noise and a motor temperature above 120 °C went to 65 to 70 °C after changing the current scale (CS) and the sense resistor assumption. In the thread the claim was not independently verified, a maintainer questioned the approach, and the user's setup ran two motors on one driver, which the driver's maker discourages. The mainline Klipper source I read has no `tmc_cs` option, so the change in that thread is not in the stock firmware I looked at (a fork may have it). I mention it because the model points the same way for this motor: a low-inductance motor on 48 V needs more hysteresis and a shorter blank time than the default. It is a lead to test, not a finding.

## Test order

One change at a time, each with the repeats the [data standard](../../docs/data-standard.md) asks for. Return to the baseline between tests. Log the driver and motor settings in each run's notes (the keys are in the [run-notes template](../../templates/run-notes.md)).

1. **Basics.** Measure each motor's resistance, and inductance if there is an LCR meter. Measure the supply voltage at the driver. Read the sense resistor on the board. Record `DUMP_TMC STEPPER=stepper_x` for every XY motor: `GLOBALSCALER`, `CS_ACTUAL`, `CHOPCONF`. Check that `DUMP_TMC` shows no `ot`, `otpw` or `s2g` flags after a hard run.
2. **Baseline** with set A at 1.4 A. Record motor temperature at the end of a fixed 30-minute move pattern, driver temperature, the sound, vibration at constant speeds, and the VFA print.
3. **Hysteresis sweep:** HSTRT 0 with HEND 3, 6, 9, 12.
4. **Chopper time:** with the best HEND, TOFF 3 and 2, TBL 2 and 1.
5. **Microsteps and interpolation:** 16 with interpolation, 32 and 64 without.
6. **Current ladder:** 1.4, 1.7, 2.0, 2.3 A. At each step record the temperature rise, the highest acceleration that completes a fixed pattern without a lost step, and the sound.
7. **Voltage:** 24 V against 48 V on the same settings, if both supplies are to hand.
8. **Last:** a hybrid stealthChop threshold at low speed for idle noise. It puts the motor into stealthChop exactly where the VFAs are, so expect it to change them.

### What to record

- **Temperature.** Motor thermistor and driver reading after the same warm-up, in a cold chamber and a hot one. The temperature rise goes with current squared: measure it at 1.4 A, then expect about (I/1.4)² times that rise at the same duty.
- **VFA.** A tall thin-walled print at several constant speeds, same slicer settings. Measure the ripple pitch. A pitch that stays the same in millimetres at every speed (0.8 mm or 0.88 mm, or a fraction of it) belongs to the motor and driver. A pitch that moves with speed is a resonance, and the accelerometer data decides which part is resonating.

| Pitch | 20T | 22T |
|---|---|---|
| One full step | 0.20 mm | 0.22 mm |
| One electrical cycle (four full steps) | 0.80 mm | 0.88 mm |
| One pulley turn | 40 mm | 44 mm |

- **Sound.** A phone placed at the same spot, 30 cm from the motor, with a spectrum app. Write down the pitch of any whine. A whine whose pitch tracks speed is the chopper frequency falling. A fixed pitch is something else.
- **Vibration.** An accelerometer on the motor housing (mount `motor-<name>`, see [`test-procedure.md`](../../docs/test-procedure.md)) during constant-speed passes, for example with the vibrations profile in [`wobblescope.md`](../../docs/wobblescope.md). Do not pick shaper settings from motor data.
- **Torque margin.** The highest acceleration that completes a fixed back-and-forth pattern without a lost step, checked by homing afterwards and reading the position difference.

## What is not confirmed

- The Leviathan's exact revision, the sense resistor on the main board and on the expansion board, the driver clock, and which motor is on which driver.
- The 2804AH's resistance, inductance and rotor inertia. The figures used are from a community database.
- The hysteresis unit in amperes (a factor of three either way changes the low-speed conclusion from "irrelevant" to "important").
- Whether lowering TOFF to 2 and TBL to 1 raises driver heat enough to matter. The model has no switching loss.
- The torque constant (derived from the holding torque), the 0.95 kg moving mass, the 67 % usable fraction, and the extra 0.275 ohm in series.
- That the datasheet's low-hysteresis hum is what causes anyone's VFAs. It is a lead.
- Two pages could not be read because the fetch service was rate-limited: the [chopper-autotune project](https://github.com/anton-vinogradov/chopper-autotune), which describes an accelerometer-driven search for the quietest chopper settings, and a Klipper issue on tuning chopper registers. Both are worth reading before the sweep.
- Part of the datasheet's register chapter was not readable, so the hysteresis unit and the `GLOBALSCALER` guidance come from forum posts.

## Sources

- [TMC5160A datasheet, rev 1.17](https://www.analog.com/media/en/technical-documentation/data-sheets/tmc5160a_datasheet_rev1.17.pdf) and [Trinamic AN-001](https://www.analog.com/en/resources/app-notes/an-001.html)
- [TMC2209 datasheet, rev 1.09](https://www.analog.com/media/en/knowledge-bundles/tmc2209_datasheet_rev1.09.md)
- Klipper: [TMC drivers](https://www.klipper3d.org/TMC_Drivers.html), [benchmarks](https://www.klipper3d.org/Benchmarks.html), [TMC5160 source](https://github.com/KevinOConnor/klipper/blob/master/klippy/extras/tmc5160.py), [pull request 4977](https://github.com/Klipper3d/klipper/pull/4977)
- Klipper forum: [CS fixed at 31 and chopper hysteresis](https://klipper.discourse.group/t/tmc5160-py-hard-sets-cs-to-31-causing-chopper-hysteresis-issues/17655), [classic chopper and fast decay](https://klipper.discourse.group/t/tmc5160-classic-constant-off-time-chopper-with-fast-decay-time/4359), [CS and vsense](https://klipper.discourse.group/t/tmc5160-cs-and-vsense/4913), [what the extra settings do](https://klipper.discourse.group/t/what-do-these-additional-settings-do-for-tmc-drivers/15905)
- [Voron forum: 48 V steppers comparing results](https://forum.vorondesign.com/threads/48v-steppers-comparing-results.188) (sound only, no torque data)
- [klipper_tmc_autotune](https://github.com/andrewmcgr/klipper_tmc_autotune) and its [motor database](https://raw.githubusercontent.com/andrewmcgr/klipper_tmc_autotune/main/motor_database.cfg)
- [TMC driver tuning guide (MakerBogans wiki)](https://github.com/MakerBogans/docs/wiki/TMC-Driver-Tuning)
- [Leviathan v1.2 manual](https://cdn.shopify.com/s/files/1/1477/4314/files/Leviathan_V1.2_Manual.pdf) and [Klipper's example config for it](https://the-tk.com/cgit/kutter/plain/config/generic-ldo-leviathan-v1.2.cfg); retailer pages for the [Leviathan V1.3](https://www.filastruder.com/products/ldo-leviathan-control-board) and the [expansion board](https://www.fabreeko.com/collections/ldo-bfcm/products/ldo-leviathan-expansion-board-adds-2-more-tmc5160)
- [LDO-42STH48-2504AH](https://ldomotion.com/products/ldo42sth482504ah) and a [retailer's page for the 2804AH](https://west3d.com/en-au/products/ldo-motors-42sth48-2804ah-super-speedy-super-power-high-temp-nema-17-stepper-motor-high-performance-high-temperature)
