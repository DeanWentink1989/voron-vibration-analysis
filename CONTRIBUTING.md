# Contributing

Measurements from your own printer, corrections with a source, and build notes are all welcome. Please read these rules first. They keep the project safe to publish and the data worth trusting.

## What helps most

- **Data** from your own machine, stored the way [`docs/data-standard.md`](docs/data-standard.md) says: raw files unedited, checksums, notes, at least 3 repeats per condition.
- **Corrections** to a dimension, a spec or a link, with the source.
- **Build notes and photos** from someone who has followed the [build guide](docs/build-guide.md).

## Rules

1. **Only submit what is yours, or what you have the right to share.** If it came from somewhere else, say where, and what licence it is under.
2. **Do not copy other projects' manuals, CAD, drawings or datasheets.** Link to them. Many carry non-commercial or share-alike terms, or no licence at all. [`NOTICE.md`](NOTICE.md) lists what is used here and how.
3. **No personal information.** No names, home or work addresses, email addresses, phone numbers, serial numbers, Wi-Fi names, IP or MAC addresses, or photos showing people or identifying places. Remove photo metadata (location, camera, owner) before you submit. Crop or blur anything on a screen or label.
4. **No secrets.** Klipper and Moonraker configuration can hold API keys, passwords and webhook URLs. Remove them. Never paste a webhook URL anywhere public.
5. **Say if you are connected to a maker.** If you work for, or are supported by, the maker of a part you tested, say so in the run notes.
6. **Keep the method.** One change per run, repeats, raw data untouched. A change is real only if it is bigger than the repeat spread and one frequency step.
7. **Your contribution carries the repository's licence.** Once a licence is chosen (see [`NOTICE.md`](NOTICE.md)), what you submit is released under it.

## How

1. Fork the repository and make a branch.
2. Make one change. Use British spelling. Run `python3 tools/selftest.py` if you touched `tools/`.
3. Open a pull request that says what changed and where the information came from.

Questions, ideas and results you are not sure about can go in an issue or a discussion.

## Behaviour

Be kind and be specific. Disagree with the measurement, not the person. No harassment, no sharing of other people's private information. Reports of bad behaviour go to the owner, and he can remove content and block people.
