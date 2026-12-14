"""Emit a compact, reusable prompt recipe for shop listings."""

import os
from pathlib import Path

# A bracketed pattern first, then the same pattern filled in once.
# Defaults sit inside the brackets, so a seller can keep them as-is
# and change only the item being photographed.
PROMPT_RECIPE = (
    "Formula: Studio e-commerce photo of [product: name, material, color], "
    "centered on [surface: matte stone] before a seamless "
    "[background: warm-white] backdrop; [lighting: big softbox upper-left, "
    "white fill card right]; [angle: 45-degree three-quarter, item fills "
    "70% of frame]; [lens: 85mm, f/8, tack-sharp]; [style: clean minimal], "
    "true color, gentle shadow, no hands, props or text, square crop.\n"
    "Example: Studio e-commerce photo of an amber glass candle jar, "
    "centered on matte stone before a seamless warm-white backdrop; "
    "big softbox upper-left, white fill card right; 45-degree "
    "three-quarter, item fills 70% of frame; 85mm, f/8, tack-sharp; "
    "clean minimal, true color, gentle shadow, no hands, props or text, "
    "square crop."
)

# The contest gate allows at most 780 characters; the brief also
# asks for the whole formula plus example to stay under 120 words.
CHARACTER_CEILING = 780
WORD_CEILING = 120


def check_recipe(text):
    """Guard both ceilings before anything reaches the output file."""
    if not 1 <= len(text) <= CHARACTER_CEILING:
        raise ValueError(f"character count out of range: {len(text)}")
    word_total = len(text.split())
    if word_total > WORD_CEILING:
        raise ValueError(f"word count out of range: {word_total}")
    return word_total


def main():
    words = check_recipe(PROMPT_RECIPE)
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(PROMPT_RECIPE, encoding="utf-8")
    print(f"wrote {len(PROMPT_RECIPE)} characters, {words} words")


if __name__ == "__main__":
    main()
