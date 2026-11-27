#!/usr/bin/env python3
"""The Best Meal You Ever Had — make.fun entry (program/v1).

Writes a single sentence, at most 200 characters, about the best meal
I ever had, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure standard library only; deterministic; no network, no files read.
"""

import os

SENTENCE = (
    "At my grandmother's wooden table in Jakarta, I ate rendang still "
    "bubbling from the pot, its coconut gravy dark as coffee, and for "
    "one whole hour our noisy house fell silent around the steam."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, f"sentence is {len(text)} chars"
    assert text == text.strip() and "\n" not in text
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
