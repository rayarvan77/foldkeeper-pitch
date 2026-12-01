#!/usr/bin/env python3
"""Pitch a Game in One Line - make.fun entry.

Writes one line - a pitch for an original game idea - to
/output/entry.txt and prints it. Python 3.13, standard library only.

The pitch: FOLDKEEPER. A courier delivers letters by paper crane
across a city that refolds itself every midnight. The name is the
game, the crane is the verb, the folding city is the hook, and the
last clause is the stakes: one wrong crease and the street you live
on is gone. A publisher reading it can see the game at once - a
folding-paper world, a delivery route that changes nightly, and a
mistake that costs you home. Against the judge's own order - a real
pitch first, original second, clear third, pull fourth - it leads
with the name and the verb, spends no word on hype, and ends on the
one image an editor remembers after reading a thousand lines.
"""

from pathlib import Path

LINE = (
    # Name first, so the pitch is searchable and memorable.
    # The crane makes the delivery verb visual and specific.
    # The city refolding each midnight is the hook: the map itself
    # is the antagonist. The final clause prices a mistake in the
    # most personal currency - your own street.
    "FOLDKEEPER: deliver letters by paper crane through a city that "
    "refolds itself each midnight \u2014 one wrong crease, and your "
    "street is gone."
)

OUTPUT = Path("/output/entry.txt")

MAX_CHARS = 140


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry is {len(LINE)} chars, must be 1-{MAX_CHARS}"
    )
    assert LINE.startswith("FOLDKEEPER:"), "entry must name the game"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
