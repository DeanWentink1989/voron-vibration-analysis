# Sensors, host and screen

Last updated: 2026-12-19. Items marked **TBC** are not confirmed yet.

## Thermistors

Seven are wanted: four motors, bed, chamber, hotend. Where each one goes:

| Sensor | Board | Port | Status |
|---|---|---|---|
| Hotend | EBB36 | | **TBC** |
| Bed | Controller | | **TBC** |
| Chamber (also controls the exhaust fan) | Controller | | **TBC** |
| Motor X | | | **TBC** |
| Motor Y | | | **TBC** |
| Motor X1 | | | **TBC** |
| Motor Y1 | | | **TBC** |

**Inconsistency to resolve.** The Red README says the ports are 4 on the Leviathan, 2 on the extension and 1 on the EBB, which adds up to 7, yet it also says the build is one port short. Count the free thermistor ports on the boards as built, because some may be used or reserved, and write the real number here. Options if short: drop one motor thermistor, or add a Pico as an extra MCU. **TBC**

Check each thermistor type against the type set in the firmware configuration. A wrong type gives wrong temperatures.

## Accelerometer

| Item | Value |
|---|---|
| Sensor | ADXL, model and board **TBC**. Record it in every run |
| Connected to | **TBC** (which board, which header) |
| Mount | Bolted rigidly with a short screw. Mount point recorded in every run |

Klipper's guide: [Measuring Resonances](https://www.klipper3d.org/Measuring_Resonances.html). The test method is in [`docs/first-test.md`](../../../docs/first-test.md).

## Host

Raspberry Pi 4B, 4 GB, mounted on the controller with USB to it. Maker's page: [Raspberry Pi 4 Model B](https://www.raspberrypi.com/products/raspberry-pi-4-model-b/). How the Pi is powered (from the controller or separately): **TBC**. The 5 V output of the 24 V supply is unused for now.

## Screen

BTT 5 inch touchscreen. Model **TBC**. How it connects (HDMI and USB, or the Pi's display connector) and how it is powered: **TBC**. If it runs KlipperScreen, the project's documentation is at [klipperscreen.readthedocs.io](https://klipperscreen.readthedocs.io/).
