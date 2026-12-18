# Security and private reports

## What to report privately

- A leaked secret: a token, key, password, or a Discord webhook URL.
- Personal information that should not be public: an email address, a phone number, a home address, a serial number, an IP or MAC address, a photo showing a person or a place.
- A flaw in the scripts under `tools/`.
- A wrong dimension or instruction that could cause injury or damage if followed (a drilling position, a wiring step).

## How

1. Open the **Security** tab of this repository and choose **Report a vulnerability**, if the button is there.
2. If it is not, open an issue titled "Private report needed" and write **no details** in it. The owner will contact you.

Please do not post the secret or the personal detail in a public issue, a discussion or the Discord server. If you find one that is already public, say where, without repeating it.

## What the owner does

A leaked secret is revoked or rotated first, then removed from the files. Anything that remains in Git history is dealt with afterwards. Wrong instructions are corrected and the change is logged. Replies are best effort.

## Scope

This repository is documents, drawings and one offline analysis script. `tools/analyse_resonance.py` and `tools/selftest.py` make no network connections and start no other programs. They read the files you point them at and write only to the folder you choose.
