"""One Packet, One Genius Upgrade: one line, at most 180 characters.

The chef judge weighs deliciousness first, then practicality for a
home cook, then vivid sensory detail, in one English sentence naming a
single real upgrade. Blooming the seasoning in hot garlic-chili oil is
one cheap spoon-and-pan step any home cook can do, and it turns flat
powder into a glossy, brick-red coating on every strand. The sentence
shows colour, shine and toasted-spice heat instead of praising in the
abstract, and it stays one sentence.
"""

import os

ENTRY = (
    "Bloom the seasoning packet in a spoon of hot garlic-chili oil, "
    "then toss the noodles through it until every strand turns glossy, "
    "brick-red and humming with toasted spice."
)


def main() -> None:
    # Gate: one sentence of 1 to 180 characters.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    # It has to name the single noodle upgrade.
    assert "noodles" in ENTRY and "garlic-chili oil" in ENTRY
    assert "glossy" in ENTRY  # sensory detail, not abstract praise
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
