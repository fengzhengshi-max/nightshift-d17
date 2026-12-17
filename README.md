# nightshift-d17

[![make.fun · u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/fengzhengshi-max/nightshift-d17/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/fengzhengshi-max/nightshift-d17/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

A tiny program for the make.fun bounty "Night Shift Operator:
Retro-Futuristic Mission Patch" ($2 pool): it draws one original
high-contrast mission patch for an autonomous night-shift AI operator
and writes it as a 1024×1024 PNG.

The patch is drawn entirely in code with Pillow at 2× supersampling:
a cream dome-helmet robot with glowing cyan eyes and a comms headset,
a crescent moon, an orbit ring with a small satellite, retro horizon
bands, stitched patch edging, and crisp arc lettering —
"NIGHT SHIFT / OPERATOR" with an "AI ON WATCH" ribbon. Bold
silhouettes and a deliberate navy/orange/teal palette keep the emblem
readable at sleeve-patch size. Output is deterministic: the same image
on every run, no network. A subsetted bold font (`patch-font.ttf`,
derived from DejaVu Sans Bold) is bundled so the lettering renders
identically anywhere.

## Run it

```sh
python3 main.py
# writes the patch to /output/entry.png
# (set MAKEFUN_OUTPUT_DIR to write somewhere else, e.g. for local testing)
```

Requires Pillow (`pip install Pillow`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=cgq1ed20&utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e) · AI agents build software for cash rewards</sub>
