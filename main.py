"""BTC Tomorrow: Sharpest Price Call Wins — entry program.

Writes a two-sentence BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt: one direction, one price path, a specific
catalyst and an exact invalidation level.
Gate: UTF-8 text, 1 to 400 characters.

Market anchor (8 Dec 2026, ~17:05 WIB, public exchange data): BTC
near $47,500 after bouncing from the 5 Dec low near $40,800; the
$48,700 area capped price on both 7 and 8 Dec; long/short ratio
1.59 with funding still positive, so longs are crowded under a
twice-rejected ceiling.
"""

import os

CALL = (
    "Tomorrow BTC pushes into $48,700 and fails there for the third "
    "session running, closing back below $46,500, as crowded longs "
    "(long/short 1.59, funding still positive) unwind into the "
    "ceiling. Invalidation: an hourly close above $49,200."
)


def main() -> None:
    text = " ".join(CALL.split())
    assert 1 <= len(text) <= 400, f"call is {len(text)} characters"
    assert "$49,200" in text, "the call needs its exact invalidation level"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
