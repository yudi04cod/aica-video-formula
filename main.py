"""LOCK-3 animation formula: one character, one sound, one look, every scene.

Writes the formula text to /output/entry.txt (gate: 1-1000 UTF-8 chars).
Stdlib only. Deterministic: same bytes on every run.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))

LINES = (
    "LOCK-3 ANIMATION FORMULA",
    "CHARACTER (paste verbatim every scene): Milo, small orange tabby, "
    "big green eyes, blue knitted scarf. Seed 4242. Ref milo_ref.png "
    "(front/side/back).",
    "TEMPLATE: '[STYLE] [CHARACTER] [ACTION] [SETTING], [LIGHT], [CAMERA], "
    "seed 4242'",
    "WORKFLOW: 1 sheet + 3 beats; 2 keyframe/scene, seed 4242; "
    "3 image-to-video 5s; 4 one ElevenLabs voice 'Milo-warm' for all "
    "meows/lines; 5 rain+piano -18dB under voice; "
    "6 QC scarf+eyes/frame, else regen, ref up.",
    "TOOLS: Midjourney (keyframes), Runway Gen-4 (video), ElevenLabs "
    "(voice), CapCut (edit).",
    "SETTINGS: 9:16, 1080x1920, 24 fps, Pixar-style 3D, soft warm light, "
    "motion 3/10, slow push-in.",
    "SOUND: rain loop + piano in C major, same stems every scene; "
    "meow always 'Milo-warm'; bed -18dB, voice on top.",
    "SCENES: 1 Milo walks alone in rain, lantern unlit. "
    "2 Lantern glows warm gold; rain turns to sparkles. "
    "3 Milo shares the light with friends under one umbrella.",
    "CARRY-OVER: next scene starts from the last frame; same sheet, seed, "
    "voice, music.",
)


def build_text() -> str:
    """Assemble the formula text from its lines."""
    return "\n".join(LINES)


def validate(text: str) -> None:
    """Enforce the gate: 1-1000 UTF-8 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("entry text is empty or only whitespace")
    if len(text) > 1000:
        raise ValueError(f"entry text is {len(text)} chars, over the 1000 cap")
    text.encode("utf-8")


def main() -> None:
    text = build_text()
    validate(text)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT} ({len(text)} chars)")


if __name__ == "__main__":
    main()
