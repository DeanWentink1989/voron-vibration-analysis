# Sponsors and thanks

This project is supported by three companies. Thank you to **LDO Motors**, **Phaetus** and **Mellow** for backing it.

| Sponsor | Who they are | Where they fit in this project |
|---|---|---|
| **[LDO Motors](https://ldomotion.com/)** | Maker of stepper motors and Voron kits | The Monolith CNC AWD gantry, the Kraken V3 motors, the Leviathan controller and the LCP power supplies. The core of the machine is LDO's: see [the gantry](printers/red/components/monolith-awd-gantry.md) and [the motors](printers/red/components/kraken-v3-motors.md) |
| **[Phaetus](https://www.phaetus.com/)** | Describes itself as a supplier of high-end core parts for 3D printers, hotends among them | Hotends. The toolhead for Red is still being chosen, see [the toolhead notes](printers/red/README.md#toolhead-parts-on-hand) |
| **[Mellow](https://mellow-3d.github.io/)** | Maker of the FLY range of controller and toolhead boards | Electronics. The controller and toolboard choices are in [the electronics notes](printers/red/README.md#electronics) |

The gantry and motors also come with LDO's published CAD, manuals and datasheets, which this repo links to instead of copying. The 2.4 itself is the [Voron Design](https://vorondesign.com/) printer.

## Disclosure

LDO Motors, Phaetus and Mellow support this project, and the owner has a relationship with each of them. Any page that describes one of their products says so near the product. The same applies to every report: a sponsor's part used in a test is named in the report's disclosure section.

- Measurements are published with their raw data whatever they show.
- A sponsor's part is tested by the same method as any other part.
- Nothing here is a paid review, a product recommendation or a certification. It is a measurement of one machine.
- No sponsor logo is used. This project is independent and is not endorsed by its sponsors: see [`NOTICE.md`](NOTICE.md).

## What this project gives back

- **Measurements that can be checked.** Every number in a report traces to raw files with checksums, taken by a fixed method: [test procedure](docs/test-procedure.md) and [data standard](docs/data-standard.md).
- **Analysis that anyone can rerun.** [`tools/`](tools/README.md) turns the raw files into the same tables and graphs every time, and tests itself against signals with known answers.
- **One change at a time.** A part is tested by changing it and nothing else, repeating the run, and reporting the change with its spread. A shift smaller than the repeat spread is reported as "no measurable change".
- **A build others can follow.** The [build guide](docs/build-guide.md), the bill of materials and the workshop sheets are written so that someone else can build the same machine.

## About the maintainer

The project is run by a Category II vibration analyst. That is a personal qualification in machinery vibration analysis. It does not make this project's measurements certified or accredited, which is why every result is published with its raw data, checksums and repeat spread so that anyone can check it.

## Working with the project

If you make parts, boards, motors or materials and would like to see how they behave in a rigid, well-instrumented machine, open an issue or a discussion on this repository. A part is tested the same way as everything else here, and the method and raw data are in the repository.
