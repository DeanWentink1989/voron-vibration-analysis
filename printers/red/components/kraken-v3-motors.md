# LDO Kraken V3 motors (AWD, four XY motors)

Four stepper motors, one on each belt drive of the AWD gantry. Last updated: 2026-12-18. Items marked **TBC** are not confirmed yet.

> **Disclosure:** LDO Motors supports this project, and this page describes motors built on LDO products. See [`SPONSORS.md`](../../../SPONSORS.md).

## What is fitted

| Item | Value | Source |
|---|---|---|
| Motor | LDO Kraken V3, based on the LDO-42STH48-2504AH | Build notes |
| Shaft variant | S55 | Build notes. **TBC**: confirm shaft diameter and length from the motor or its label |
| Quantity | 4, all mounted pointing up | Build notes |
| Thermistor | One in each motor | Build notes. **TBC**: the type (see below) |
| Supply | 48 V for the XY motors, 24 V for everything else | Build notes |

The "Kraken" is a motor range sold by Devil Design, built on LDO motors (the Kraken models carry LDO part numbers). LDO's published datasheet for the base motor is below. LDO's page does not mention the Kraken name, the S55 shaft or the thermistor, so those come from the build notes until the motor's own label or paperwork confirms them.

## Electrical and mechanical data

From [LDO's product page for the LDO-42STH48-2504AH](https://ldomotion.com/products/ldo42sth482504ah).

| Item | Value |
|---|---|
| Phases, step angle | 2 phase, 1.8° ± 5 % (200 full steps per revolution) |
| Rated current | 2.5 A per phase (DC) |
| Rated voltage | 3.0 V per phase (DC), which is 2.5 A × 1.2 Ω |
| Phase resistance | 1.2 Ω ± 20 % |
| Phase inductance | 1.5 mH ± 20 % |
| Holding torque | 5.5 kg·cm (0.54 N·m) |
| Detent torque | 20 mN·m |
| Rotor inertia | 84.5 g·cm² (8.45 × 10⁻⁶ kg·m²) |
| Body length | 48 mm |
| Weight | about 0.35 kg |
| Insulation | Class H, 180 °C |
| Leads | 4 |
| Insulation resistance | 100 MΩ at 500 V DC |
| Dielectric strength | 600 V AC for 1 s at 1 mA |

The page lists no maximum temperature rise. The Red README carries a figure of 80 °C rise from earlier notes. **TBC** against the datasheet before it is quoted anywhere.

### Related Kraken models

Listed so that people can tell which motor they have. These come from the retailer and the Kraken repository, not from LDO.

| Model | Body | Rated current | Holding torque | Shaft | Thermistor |
|---|---|---|---|---|---|
| Kraken V1, LDO 3004AC S40 | 60 mm | not stated | not stated | 40 mm D-cut | PT1000 |
| Kraken V2, LDO-42STH60-3004AH S37 / S55 | 60 mm | 3.0 A | 8.0 kg·cm | S37: 5 mm, 37 mm. S55: 8 mm, 55 mm | ATC Semitec 104GT-2 |
| Kraken V3 on Red, based on LDO-42STH48-2504AH S55 | 48 mm | 2.5 A | 5.5 kg·cm | S55, **TBC** | **TBC** |

Sources: [Devil Design Kraken repository](https://github.com/D3vil-Design/Kraken-Stepper) (V1 and V2, operating range 24 V to 60 V, up to 3 A; the repository shows no licence, so its datasheet and torque curve are linked, not copied) and [a retailer's V2 listing](https://west3d.com/products/kraken-motors-from-devil-design-ldo-42sth60-3004ah-s37-and-s55-extreme-stepper-motor).

## Before you configure it

1. **Find the thermistor type.** The Kraken range has used both PT1000 and ATC Semitec 104GT-2. The `sensor_type` in the Klipper config must match, or the temperature readings are wrong. Check the paperwork, or measure the resistance at room temperature: a PT1000 reads about 1 kΩ at 0 °C and about 1.1 kΩ at room temperature. The 104GT-2 reads about 100 kΩ at 25 °C.
2. **Check the shaft against the gantry.** LDO's Monolith rule is a 5 mm shaft at least 37 mm long, supported on both sides, or an 8 mm shaft supported on one side. See [`monolith-awd-gantry.md`](monolith-awd-gantry.md).
3. **Set the TMC current by hand.** Klipper's `run_current` is RMS. The motors on Red ran hot with `klipper_tmc_autotune`, so settings are set manually: spreadCycle, 16 microsteps with interpolation, about 1.4 A RMS to start, raised only if tests show the torque is needed, never above the rated current. See the Red README, and [`../motor-driver-tuning.md`](../motor-driver-tuning.md) for the simulated torque and heat from 1.4 to 2.5 A and the order to test settings in.
4. **Check the sense resistor value** in the driver config against the board documentation. A wrong value means the real current is not what is typed.

## Planning estimates for the 100,000 mm/s² target

These are calculations from the datasheet and the targets, **not measurements**. They show why the motor, voltage and moving mass matter, and they will be compared with test results.

Assumptions: 950 g moving mass (a planning figure, not weighed), 100,000 mm/s² acceleration, 20T pulleys with 2 mm belt pitch, 750 mm/s speed, the load shared equally by the four motors, no belt, idler or friction losses, pulley inertia ignored.

| Quantity | Working | Result |
|---|---|---|
| Force to accelerate the toolhead | 0.95 kg × 100 m/s² | 95 N |
| Belt force per motor | 95 N ÷ 4 | 23.8 N |
| Pulley radius | 20 teeth × 2 mm ÷ 2π | 6.37 mm |
| Torque per motor to move the toolhead | 23.8 N × 6.37 mm | 0.151 N·m (1.54 kg·cm) |
| Angular acceleration | 100 m/s² ÷ 6.37 mm | 15,700 rad/s² |
| Torque per motor to accelerate its own rotor | 8.45 × 10⁻⁶ kg·m² × 15,700 rad/s² | 0.133 N·m (1.35 kg·cm) |
| Total torque per motor | 0.151 + 0.133 | 0.284 N·m (2.9 kg·cm), about 53 % of the holding torque |
| Shaft speed at 750 mm/s | 750 mm/s ÷ (20 × 2 mm) | 18.75 rev/s |
| Electrical frequency | 18.75 rev/s × 50 electrical cycles per revolution (200 steps ÷ 4) | 937.5 Hz |
| Winding reactance at that frequency | 2π × 937.5 Hz × 1.5 mH | 8.8 Ω, so about 8.9 Ω with the 1.2 Ω resistance |
| Phase voltage to drive 1.4 A RMS | 1.4 A × 8.9 Ω | 12.5 V RMS, 17.6 V peak, before back-EMF |

What it says:

- At the target acceleration the motor's own rotor takes about as much torque as the whole toolhead does. A heavier-rotor motor costs acceleration.
- Holding torque is the stand-still figure. Available torque falls as speed rises, so the real margin is smaller than 47 %. The torque-speed curve for this supply voltage is what to check: a simulated one is on [`../motor-driver-tuning.md`](../motor-driver-tuning.md), to be compared with measurement.
- The voltage needed at speed is a lower bound: the datasheet gives no back-EMF constant, and back-EMF adds to it. That is why the XY motors run from 48 V.

## Used by

Report 3 and the AWD runs: [`../runs/README.md`](../runs/README.md).
