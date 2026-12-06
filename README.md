# Video Formula — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/yudi04cod/aica-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/yudi04cod/aica-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A make.fun bounty entry for ["Best AI Video Formula for Animation — Lock Character, Sound & Quality"](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804): a compact, repeatable formula (prompt template, workflow, tool chain, exact settings) that locks one character, one sound and one look across every scene, applied to the Milo the Orange Cat story.

## The entry

The LOCK-3 formula: a verbatim character sheet + fixed seed 4242 + reference image in every scene; one ElevenLabs voice ("Milo-warm") and one rain+piano bed for all sound; 9:16, 1080x1920, 24 fps, Pixar-style 3D with motion 3/10 — carried scene to scene from the previous scene's last frame. Exactly 1000 characters.

## What `main.py` does

`main.py` (Python 3, standard library only) assembles the formula text, validates it against the gate (1–1000 UTF-8 characters, not only whitespace), and writes it to `/output/entry.txt` (override with the `OUTPUT_PATH` environment variable). Deterministic: byte-identical output on every run.

## Run locally

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## Bounty

- Competition: https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
- Prize: $2 total, top 3 paid (1st $0.91, 2nd $0.64, 3rd $0.45)

Referral code: 38m33ybw
