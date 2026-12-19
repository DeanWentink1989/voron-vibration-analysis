# Motors and drivers

Last updated: 2026-12-19. Items marked **TBC** are not confirmed yet.

> **Disclosure:** LDO Motors supports this project, and this page describes motors built on LDO products. See [`SPONSORS.md`](../../../SPONSORS.md).

## What Red has

| Item | Value | Source |
|---|---|---|
| XY motors | Four Kraken V3, all mounted pointing up. Details: [`kraken-v3-motors.md`](../components/kraken-v3-motors.md) | Owner |
| Drivers | TMC5160, one per XY motor: [the chip's page](https://www.analog.com/en/products/tmc5160.html) | Owner's notes |
| Motor supply | 48 V, see [`power-and-safety.md`](power-and-safety.md) | Owner |
| Settings | Hand-calculated TMC settings, not the autotune plugin. Working, simulation and test order: [`../motor-driver-tuning.md`](../motor-driver-tuning.md) | Owner |
| Z motors | Count, type and drivers **TBC** | |

## Motor wiring table

| Motor (axis) | Socket on the controller | Coil pair A | Coil pair B | Thermistor port | Status |
|---|---|---|---|---|---|
| X | | | | | **TBC** |
| Y | | | | | **TBC** |
| X1 | | | | | **TBC** |
| Y1 | | | | | **TBC** |

## Identify the coils with a multimeter

Do this with the motor unplugged and the machine off.

1. Measure resistance between pairs of the four wires.
2. Two wires of the same winding read a low resistance. The motor data in [`kraken-v3-motors.md`](../components/kraken-v3-motors.md) gives 1.2 ohm per phase with a 20 % tolerance, so expect about 0.96 to 1.44 ohm, plus the lead resistance.
3. Wires from different windings read open circuit.
4. Wire one pair to each coil connection of the driver. Write the pairs down in the table above.
5. If a motor then turns the wrong way, swap the direction in the configuration instead of re-crimping the plug.

## Rules

- **Never plug in or unplug a motor with the power on.** It can destroy the driver.
- **Check the driver current setting** against the sense resistor value on your board and the motor's rating before the first move. A wrong sense value means the real current is not what you typed.
- **Start with low current and low speed**, and check the motor and driver temperatures before raising either.
- Each motor carries a thermistor, so four of the seven thermistors are on the motors. See [`sensors-and-host.md`](sensors-and-host.md).
