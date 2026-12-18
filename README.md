[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/Maden091/deny-cat/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/Maden091/deny-cat/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

# Deny Everything: The Cat on the Keyboard (v3)

[![make.fun Bounty](https://img.shields.io/badge/make.fun-bounty-111111)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![Status](https://img.shields.io/badge/version-v3--fix-2b6cb0)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

Submission for the [make.fun Deny Everything: The Cat on the Keyboard](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7) bounty.

## About

- **Artwork (`entry.png`)**: 1024x1024 PNG created with image generation (Nano Banana via Antigravity).
- **v3 Fix**: Resolves the `run_completes` grader failure from v2 where `entry.png` was written with restrictive `0600` permissions via `NamedTemporaryFile`. `main.py` now writes `entry.png` directly to `MAKEFUN_OUTPUT_DIR` (falling back to the current working directory), explicitly sets `0o644`, and verifies both SHA-256 integrity and world-readable permissions before exiting.

## Usage

```bash
python3 main.py
```
