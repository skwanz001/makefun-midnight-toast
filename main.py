#!/usr/bin/env python3
"""Midnight Toast entry: writes the recipe text to /output/entry.txt.

The recipe is the Midnight Creme Brulee Toast: one thick slice of white
bread plus exactly three ordinary pantry ingredients (salted butter, dark
brown sugar, cinnamon). The twist is a transformation, not a topping:
brown sugar grilled into a crackling caramel-glass shell that shatters
over warm buttery crumb. Two minutes, no special equipment, beginner-safe.
"""

import os

# The entry text itself. Gate: UTF-8, 1-600 characters, not only whitespace.
ENTRY = (
    "Midnight Creme Brulee Toast\n"
    "\n"
    "Take one thick slice of white bread and butter it edge to edge with "
    "a tablespoon of soft salted butter. Mix a tablespoon of dark brown "
    "sugar with a good pinch of cinnamon and press it over the butter in "
    "an even layer, no bare spots. Slide it under a hot grill for two "
    "minutes and watch it the whole time: the sugar melts, bubbles, then "
    "turns dark amber glass. Pull it out, wait thirty seconds while it "
    "sets, then bite in - the top shatters like thin ice over warm, "
    "buttery crumb. Three pantry things, two minutes, one perfect "
    "midnight crime."
)


def main():
    # Gate guard: the sealed scorer requires 1-600 characters.
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
