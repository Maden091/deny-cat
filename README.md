[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/Maden091/deny-cat/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/Maden091/deny-cat/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

# Deny Everything: The Cat on the Keyboard

Visual bounty entry (`entry.png`, `1024x1024` PNG, under `1 MiB`) depicting a marmalade tabby cat caught red-handed sitting squarely on a mechanical computer keyboard while dramatically denying everything.

## Artwork & Craft

- **Visual elements:** A chunky ginger-and-white tabby sitting across the keyboard with one front paw raised in a solemn courtroom oath, wide innocent eyes staring at the viewer, ink head-shake motion arcs, and a crooked golden halo of faux innocence—contradicted by its other paw still mashing the keys (popping a loose keycap into the air), a retro teal monitor firing off abstract gibberish scribbles via a bright red paper-plane send icon (zero readable text), a tipped crimson coffee mug spilling across the desk, and an accusing human finger entering from the right edge of the frame.
- **Medium & style:** Textured matte gouache and dip-pen ink editorial illustration with a deliberate limited palette (marmalade orange, warm ochre, deep Prussian teal, crimson, and ivory).
- **Honest production credit:** The base illustration was generated with **Nano Banana** image generation via **Antigravity**, reviewed at final size (`1024x1024` and thumbnail scale), cropped to clean full-bleed `1024x1024`, and adaptively quantized to an optimized PNG under `1 MiB`.

## Usage

Run from any working directory using standard-library Python 3 (works under isolated mode `python3 -P -s`):

```bash
python3 -P -s main.py
```

- If `MAKEFUN_OUTPUT_DIR` is set, `main.py` writes a verified, byte-identical copy of `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`.
- Otherwise, `main.py` writes `entry.png` into the current working directory.
- Before and after writing, `main.py` validates the PNG signature, `IHDR` dimensions (`1024x1024`), `IEND` trailer, size budget (`<= 1 MiB`), and SHA-256 byte identity.

## License

MIT — see [LICENSE](LICENSE).
