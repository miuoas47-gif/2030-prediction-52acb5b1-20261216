#!/usr/bin/env python3
"""Write one funny, realistic, wholesome one-line prediction about 2030.

The joke is built as a tightening list of three: two plausible
near-future conveniences -- a video call that auto-translates speech
and auto-lights the room -- then the one thing no upgrade has ever
fixed, a beloved relative's finger drifting over half the camera lens.
Parallel verbs keep it punchy read aloud, the humor lands on the
gadget and the routine, and the warmth comes from the call itself.
"""

import os
from pathlib import Path

# 112 characters: comfortably inside the 1-160 character gate.
LINE = (
    "In 2030, Grandma's video calls will auto-translate, auto-light, "
    "and still feature one finger over half the lens."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
