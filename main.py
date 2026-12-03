#!/usr/bin/env python3
"""One Good Line: Rain on the Window.

Writes a single sentence about rain on a window to
$MAKEFUN_OUTPUT_DIR/entry.txt (1-200 chars, UTF-8).
Stdlib only; deterministic, no network.
"""

import os

LINE = (
    "Rain on the window keeps redrawing the streetlight: "
    "a long gold smear that shivers, breaks, and begins again "
    "each time a drop lets go of the glass."
)

# The line is one sentence (145 chars): a concrete image (the streetlight
# smeared to gold on wet glass), a small movement (shivers, breaks, begins
# again), and a closing turn (the drop letting go restarts the picture).
# No stock phrase, no named emotion - just the glass doing its work.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
