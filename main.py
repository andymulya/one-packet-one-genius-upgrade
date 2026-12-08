"""Write one noodle-upgrade sentence for make.fun's "One Packet, One Genius
Upgrade" bounty.

Standard library only. Fully deterministic: the same bytes on every run.

The sentence names a single kitchen-tested upgrade: bloom the packet's own
seasoning in hot oil (the tadka/tempering move) before the water goes in.
A home cook can do it tonight with a spoonful of oil, and it genuinely
lifts the bowl the way a chef would respect -- the dry spices wake up in
the fat instead of drowning raw in water. The payoff is written so a food
writer can feel it: sizzling oil (sound and heat), nutty and deep (aroma
and taste), glossy (texture and look), and a broth that reads as if it had
simmered for hours. No egg, no cheese, no chilli oil.
"""

import os
from pathlib import Path

LINE = (
    "Bloom the packet's seasoning in a spoonful of sizzling oil before "
    "the water goes in, and the noodles turn nutty, deep and glossy, "
    "as if the broth had simmered for hours."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-180")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
