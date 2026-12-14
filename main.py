#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes a reusable fill-in-the-slot AI image prompt formula for product
photos (background, lighting, camera angle, lens and style locked as
slots, composition and quality terms fixed), plus one filled example
that answers every slot. Stdlib only, deterministic.
"""
import os
import sys

ENTRY = (
    "FORMULA: single hero shot of [PRODUCT + key detail] centered on "
    "[BACKGROUND] with negative space above, [LIGHTING], [CAMERA ANGLE], "
    "shot on [LENS], [STYLE], sharp focus, true colors, no text, no hands.\n"
    "EXAMPLE: single hero shot of a matte sage ceramic mug with speckled "
    "glaze and a thin curl of steam centered on "
    "warm beige linen with negative space above, soft window light from "
    "the left casting one gentle shadow, 45-degree angle, shot on 85mm "
    "lens at f/4, minimalist editorial style, sharp focus, true colors, "
    "no text, no hands."
)


def validate(text):
    # Gate checks run before any file is written.
    assert text == text.strip() and text, "entry must be non-empty, unpadded"
    assert 1 <= len(text) <= 780, "entry must be 1-780 characters"
    assert len(text.split()) < 120, "entry must be under 120 words"
    for slot in ("[BACKGROUND]", "[LIGHTING]", "[CAMERA ANGLE]",
                 "[LENS]", "[STYLE]"):
        assert slot in text, f"formula is missing the {slot} slot"
    assert "EXAMPLE:" in text, "entry must include a filled example"
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    )
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
