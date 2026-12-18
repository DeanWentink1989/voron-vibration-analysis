# Glossary

Terms used in this repo, in plain words.

| Term | Meaning |
|---|---|
| **2WD / AWD** | Two-wheel drive and all-wheel drive. On a CoreXY gantry, 2WD has two motors on the belts and AWD has four, so each belt is pulled from both ends |
| **Accelerometer (ADXL)** | A small sensor bolted to the machine that records how it shakes. Klipper reads it during the resonance test |
| **Resonance** | A frequency at which the machine shakes much more than at others. It rings like a bell when something excites it, and shows up as ghosting on prints |
| **Input shaper** | A Klipper feature that changes the motion commands so they do not excite the main resonance. A higher resonance frequency allows a higher shaper frequency and so higher acceleration |
| **Shaper types (ZV, MZV, EI, 2HUMP_EI, 3HUMP_EI)** | Different filters. Stronger types cancel ringing over a wider range but slow the motion more. Klipper recommends one for each axis |
| **PSD (power spectral density)** | A graph of how much of the shaking is at each frequency. Peaks are resonances |
| **Frequency step (bin width)** | The spacing of the points in the PSD, in Hz. A peak frequency is good to about one step plus noise |
| **FWHM** | Width of a peak at half its height, in Hz. A wide peak is damped more than a narrow one, other things equal |
| **Repeat** | The same test run again, to see how much the result moves on its own. A change smaller than that is not a result |
| **Mount point** | Where the accelerometer is bolted: the toolhead, a corner of the frame, the middle of the X beam, or a motor |
| **Moving mass** | Everything that accelerates with the toolhead: carriage, toolhead, part of the beam and belts. Less moving mass means less force for the same acceleration |
| **Run current (A RMS)** | The motor current Klipper's TMC driver is told to use. It is an RMS figure |
| **spreadCycle / stealthChop** | Two TMC driver modes. spreadCycle holds torque better at speed. stealthChop is quieter |
| **TMC** | The family of stepper driver chips Klipper configures directly |
| **Belt tension (Hz)** | The frequency a plucked belt vibrates at. The same pluck method and span give a comparable number from one run to the next |
| **Rail preload (Z0, Z1)** | How tightly a linear rail's carriage holds its balls. Z1 is heavier than Z0: stiffer, with more drag |
| **PG20** | A 20 mm series of aluminium T-slot extrusion with a 6 mm slot, here in 20x20, 20x40 and 40x40 sections |
| **4040 / 2040** | Extrusion sections, 40 x 40 mm and 20 x 40 mm |
| **Blind joint** | A joint where a bolt goes through the side of one extrusion into a tapped hole in the end of the next. The bolt head sits in the slot and nothing shows on the outside |
| **T-nut** | A nut that slides or drops into the slot of an extrusion to take a screw. Roll-in T-nuts go in from the side |
| **Floor ring** | The 2040 frame laid flat inside the 4040 frame at the bed height, tying the four uprights together and carrying the bed |
| **Cut list** | The list of pieces to cut, with finished and cut lengths |
| **Machining allowance** | Extra length (here 3 mm) cut off again when the ends are faced flat and square |
| **Run** | One set of measurements on one machine in one state, stored in its own folder |
| **Baseline** | The starting measurement that later runs are compared against |
| **TBC** | To be confirmed: not decided or not checked yet |
