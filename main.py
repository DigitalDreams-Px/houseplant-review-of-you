# Output file: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
# Output is fully deterministic: the same fixed LINE every run.
"""Houseplant's one-line review of its caretaker.

Writes a single line (at most 199 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt — the review the houseplant
would give its human, in the plant's own voice.
"""

import os

LINE = (
    "Two stars. He waters me on his guilt's schedule, then drowns me "
    "in apology. I've learned to ration the damp between floods. "
    "Lovely light, unreliable management."
)


def main():
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
