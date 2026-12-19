# Keeping the project in order

A short routine so the repository stays accurate, legal to publish and safe. Dates are ISO 8601. This is a checklist, not legal advice.

## Every week (about 15 minutes)

1. What changed in the last 7 days: commits, issues, pull requests, discussions. Anything waiting for a reply?
2. Build stages in [`docs/build-guide.md`](build-guide.md) against [`printers/red/changelog.md`](../printers/red/changelog.md): does the status still match what was actually done?
3. Count the items marked **TBC** in `printers/red/`. Which one blocks the next stage? Say so.
4. Runs: every `data/` folder has `SHA256SUMS`, every run has notes, every run is in the index.
5. Reports: does each claim trace to raw data? Is any number quoted before its data is in the repo?
6. New files: any personal detail, secret or photo metadata?

## Every month

1. **Upstream licences.** Open each licence in the table in [`NOTICE.md`](../NOTICE.md) and confirm it has not changed. Add anything newly used.
2. **Nothing copied.** No manual, CAD, drawing, datasheet, pinout, schematic or image from another project or maker has been added to this repository. The wiring pages (`printers/red/wiring/`) must hold only our own tables and our own drawing, with links to the makers' documents.
3. **Sponsors.** Each sponsor line is still true. A disclosure sits near every page that describes a sponsor's product. The nature of each sponsor's support is stated if the owner has confirmed it.
4. **Names and logos.** No company logo has been added. The no-affiliation statement is still in `NOTICE.md`.
5. **Secrets and privacy.** Search the files and history for tokens, webhook URLs, email addresses and addresses. Check photo metadata. Confirm the owner's account settings (two-factor sign-in, email privacy, secret scanning and push protection).
6. **Terms.** Skim GitHub's and Discord's terms and guidelines for changes that touch this project.
7. **Links.** Every relative link and anchor resolves. Every external link still loads.
8. **Sheets.** PDFs match their sources (`bash printers/red/build/make_pdfs.sh`).
9. Update "Last reviewed" in `NOTICE.md`.

## Before any of these

- Publishing a new report: raw data in, checksums in, disclosure section filled in, self-test passes.
- Adding third-party material: check its licence first and write the result in `NOTICE.md`.
- Selling or giving a customer a report: check the terms the customer sees, and where the customer's own data goes.
- Signing anything with a sponsor: read it for approval rights, embargoes and logo use, and match the repository to it.
