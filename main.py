#!/usr/bin/env python3
"""Product Photo Prompt Formula: one reusable template plus a filled example."""

import os
from pathlib import Path

FORMULA = (
    "FORMULA: Studio product photo of [PRODUCT] on [SURFACE], "
    "[BACKGROUND] seamless backdrop, [ANGLE] view, [LENS] lens, "
    "[LIGHTING], soft contact shadow, true-to-life colour, crisp "
    "label text, no props, no hands, no watermark, square crop, "
    "e-commerce hero shot."
)
EXAMPLE = (
    "EXAMPLE: Studio product photo of a matte-black insulated bottle "
    "on wet slate, warm grey seamless backdrop, three-quarter view, "
    "85mm lens, large softbox camera-left plus a thin rim light, soft "
    "contact shadow, true-to-life colour, crisp label text, no props, "
    "no hands, no watermark, square crop, e-commerce hero shot."
)
ENTRY = FORMULA + "\n" + EXAMPLE


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "  " not in text, "entry must not contain double spaces"
    assert 1 <= len(text) <= 780, f"entry must be 1-780 characters, got {len(text)}"
    words = len(text.split())
    assert words < 120, f"entry must be under 120 words, got {words}"
    for slot in ("[PRODUCT]", "[SURFACE]", "[BACKGROUND]", "[ANGLE]", "[LENS]", "[LIGHTING]"):
        assert slot in FORMULA, f"formula is missing slot {slot}"
    assert "[" not in EXAMPLE and "]" not in EXAMPLE, "example must be fully filled in"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
    print(f"({len(text)} characters, {words} words)")


if __name__ == "__main__":
    main()
