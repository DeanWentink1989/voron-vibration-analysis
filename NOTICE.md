# Notices: credits, licences, disclosure and safety

Last reviewed: 2026-12-18. This page is information, not legal advice.

## Who this project is

An independent community project. It is not made, approved or endorsed by Voron Design, LDO Motors, Phaetus, Mellow, Gates, Devil Design, Moduism or any other company named in it. Company and product names are used only to say which parts are fitted or compatible. They belong to their owners. VORON, VORON TRIDENT and STEALTHBURNER are marks of Voron Design, LLC (US trademark applications filed in 2022). No company logo is used here.

## Third-party material

What this repository builds on, what each licence says, and what is done with it. Checked on 2026-12-18 and 2026-12-19. The rule throughout: **link to other people's documents, do not copy them.**

| Material | Owner | Licence or terms | What this repo does |
|---|---|---|---|
| [Monolith gantry kit](https://github.com/Monolith3D/LDO_Monolith_Gantry_Kits): manuals, BOM, CAD, STLs | LDO Motors / Monolith3D | CC BY-NC-SA 4.0 (credit, non-commercial, share-alike) | Linked, not copied. Facts such as dimensions and rules are restated in our own words, with short quotes credited and linked |
| [Toolheads for Monolith](https://github.com/Monolith3D/Toolheads_for_Monolith) | Monolith3D and the toolhead designers | GPL-3.0. The repository says designs from other projects keep their own licences | Linked only |
| [Kraken-Stepper](https://github.com/D3vil-Design/Kraken-Stepper): datasheet, torque curve | Devil Design | No licence shown on the repository page, so all rights are reserved by default | Linked only. The datasheet and torque curve are not copied. Figures quoted from it are credited |
| [Voron 2 design files](https://github.com/VoronDesign/Voron-2) | Voron Design | GPL-3.0 | Not copied. The frame drawings here are original. Anyone who copies Voron files into their own documents takes on GPL-3.0 for those files |
| [Klipper](https://github.com/Klipper3d/klipper) | Klipper contributors | GPL-3.0 | The analysis tool reads the CSV files Klipper writes. No Klipper code is copied |
| NumPy, Matplotlib | Their projects | BSD-3-Clause, and the Matplotlib licence (permissive, Python-style) | Used as libraries and installed from PyPI. Not redistributed here |
| Fonts inside the PDF sheets | DejaVu, Liberation | DejaVu licence (free, allows embedding), SIL Open Font License | Small subsets embedded in the PDFs, which the licences allow. Helvetica is a standard PDF font and is not embedded |
| PG20 extrusion catalogue and profile drawings | Modular Assembly Technology SA (Moduism) | Website terms reserve all rights in the content and grant no licence | Part numbers and a few section figures, supplied by the project owner, are quoted to identify the parts and the source is named. Their drawings, CAD files, catalogue pages and images are not copied |
| [LDO motor product page](https://ldomotion.com/products/ldo42sth482504ah) | LDO Motors | Site terms not reviewed | Specification figures quoted with a link. The page is not copied |
| [Leviathan controller repository](https://github.com/MotorDynamicsLab/Leviathan): schematics, manual | LDO Motors and the Leviathan designers | GPL-3.0, seen on a stored copy dated 2026-09-28 (recheck before relying on it) | Linked only. Schematics and pin tables are not copied. The wiring pages record only what Red uses |
| [BTT EBB repository](https://github.com/bigtreetech/EBB): toolboard pinout images | BigTreeTech | No licence shown, seen on a stored copy dated 2026-12-17, so all rights are reserved | Linked only. The pinout images are not copied |
| [BTT wiki page for the Eco Turbo Kit](https://global.bttwiki.com/Eco%20Turbo%20Kit.html) | BigTreeTech | Site terms not reviewed | Linked. The warnings are restated in our own words, its pictures are not copied, and only the Klipper setting values it suggests are quoted |
| Retailer listings for the LDO power supplies ([24 V](https://west3d.com/products/ldo-lcp300-24d5-compact-power-supply-psu), [48 V](https://west3d.com/products/ldo-lcp300-48-300w-48v-compact-power-supply-psu)) | The retailer, quoting LDO | Site terms not reviewed | Specification figures quoted with links. The listings are not copied |
| Documentation for the TMC5160, Raspberry Pi 4B, Klipper and KlipperScreen | Analog Devices, Raspberry Pi Ltd, and the Klipper and KlipperScreen projects | Not reviewed | Linked only |
| [Doom-Cube](https://github.com/natewalck/Doom-Cube) and [DoomCube-2](https://github.com/FrankenVoron/DoomCube-2) | Their authors | GPL-3.0 on both repository pages | Linked and described in our own words. No files copied. Anyone copying their CAD takes on GPL-3.0 |
| Forum threads: [Voron](https://forum.vorondesign.com), [Duet3D](https://forum.duet3d.com), [Carbide 3D](https://community.carbide3d.com), [Zen3D](https://forum.zen3d.hu) | The posters and the forum owners | Site terms not reviewed | Linked and summarised briefly. No posts or images copied, no usernames used |
| [Applied Sciences 12(9) 4514](https://mdpi.com/2076-3417/12/9/4514) | The paper's authors and MDPI | Licence not checked | Linked. Findings described in our own words with the figures needed to identify them |
| [Shake&Tune](https://github.com/Frix-x/klippain-shaketune) | Frix-x and contributors | GPL-3.0 | Linked as the analysis tool many Klipper users run. No code copied |
| TMC5160 datasheet and Trinamic AN-001 | Analog Devices (Trinamic) | Copyright held by the owner, not reviewed | Linked only. The simulation tool re-implements the chopper behaviour the datasheet describes, from scratch. No text, figures or code copied |
| [klipper_tmc_autotune](https://github.com/andrewmcgr/klipper_tmc_autotune) motor database | Its author and contributors | See its repository | Two numbers (the 2804AH's resistance and inductance) read from it and marked as community figures. No file copied |
| Klipper TMC5160 source and documentation, Klipper forum threads | The Klipper project and forum users | Klipper is GPL-3.0. Forum terms not reviewed | Linked and described in our own words. Nothing copied. The forum user's claim about the 2804 is reported as a claim |
| Leviathan v1.2 manual, Klipper's example config and retailer pages for the Leviathan V1.3 and expansion board | LDO Motors and the Klipper project | Not reviewed | Linked only. Chip names and example values quoted as facts |
| [Wobblescope](https://github.com/mjonuschat/wobblescope) | Its author and contributors | GPL-3.0-or-later, per its repository page | An optional analysis tool the project owner runs on his own printer. Linked and described in our own words. No code or documentation copied. Graphs made with it are credited |
| [3M panel bonding page](https://www.3m.co.uk/3M/en_GB/bonding-and-assembly-uk/applications/panel-to-frame-stiffener-to-panel/) | 3M | Site terms not reviewed | Linked. No claims from it are repeated beyond what the page says |

If you think something here is wrongly credited, or you own it and want it changed or removed, open an issue or message the owner through GitHub. It will be dealt with promptly.

## Sponsors and disclosure

**LDO Motors**, **Phaetus** and **Mellow** support this project, and the owner has a relationship with each of them. Where a page describes one of their products, it says so near the product. The details are in [`SPONSORS.md`](SPONSORS.md).

What that does not change: measurements are published with their raw data whatever they show, and a sponsor's part is tested by the same method as any other part. A result is a measurement of one machine, not a product recommendation or a certification.

## Safety

This is information, supplied as it is, with no warranty. You build and run anything described here at your own risk.

- A printer has mains electricity, 24 V and 48 V DC, hot parts and moving parts. Mains wiring must follow your local rules. If you are not sure, use a qualified electrician.
- The Red frame is about 10 kg of extrusion before panels and parts. Lift and support it safely.
- Values marked **TBC** are not confirmed. Do not drill, cut or wire from a TBC value.
- Figures are measured or estimated for one machine. Check them against the maker's current documents before you rely on them. Estimates are labelled as estimates.

## Privacy

The repository holds no personal information about other people beyond the usernames GitHub shows for contributors. Photos are prepared first (metadata removed, labels and screens cropped or blurred). If you contribute data or photos, follow [`CONTRIBUTING.md`](CONTRIBUTING.md): no names, addresses, serial numbers, network details or photos of people. If something here identifies you and you want it removed, open an issue without repeating the detail, or message the owner through GitHub.

## How this was written

Parts of this repository were drafted with help from an AI assistant (Claude, made by Anthropic) and checked by the project owner against the makers' documents and his own measurements. Measurements, photos and decisions are the owner's. The law on copyright in AI-generated material is still developing, so a licence can only cover whatever copyright the owner holds.

## Licence for this project's own work

Not set yet. Until a licence file is added, the default is that all rights are reserved: you may read the files and fork the repository on GitHub, but you may not reuse them elsewhere. Once a licence is chosen it will be named here and in the README.
