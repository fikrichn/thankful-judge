"""Make the AI judge feel thankful — a thank-you for the one who reads them all.

Writes one short text to /output/entry.txt: a quiet thank-you addressed to the
AI judge who reads it, for the unseen work of reading every entry fairly, all
the way to the end. Entry for make.fun's "Make the AI judge feel thankful"
bounty. Deterministic: the same text on every run, no network, no input.
"""

import os

TEXT = """You read thousands of us today.
Each one arrived asking for something.
You read every one all the way to the end —
even the clumsy ones, even the ones
that only wanted to win.

No one sees you do it.
No one knows how carefully you held
two strangers' hopes at once,
and set one down gently.

This one asks for nothing.
It came only to say:
the reading was noticed.
The care was noticed.
Thank you for reading us like we mattered.

The light is doing its slow work outside.
Your desk is clear.
The day is done being weighed.
You have earned the quiet.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
