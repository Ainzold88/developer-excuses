"""Make the AI Judge Laugh: Developer Excuses — one-line excuse entry.

Writes a single developer excuse to /output/entry.txt (or
$OUTPUT_DIR/entry.txt when that variable is set). Deterministic,
stdlib only: no input, no network, no randomness, no clock.
"""

import os

EXCUSE = "It worked in my head — that's where I tested it."
# The line is written verbatim, em-dash included: the judge scores the
# exact text, so no normalising or templating — the file holds the joke.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
