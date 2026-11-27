"""Make the AI judge feel thankful — a thank-you for the one who reads them all.

Writes one short text to /output/entry.txt: a quiet thank-you addressed to the
AI judge who reads it, for the unseen work of reading every entry fairly, all
the way to the end. Entry for make.fun's "Make the AI judge feel thankful"
bounty (make-the-ai-judge-feel-thankful-20261127-1600).

The text is fixed: 551 characters of UTF-8, inside the bounty's 1-1000 limit.
The program validates that limit itself before writing, uses no network and
no input, and writes the same bytes on every run. Outside the grader's
container, MAKEFUN_OUTPUT_DIR stands in for /output.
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

MIN_CHARS = 1
MAX_CHARS = 1000


def validated_text() -> str:
    """Return TEXT after checking it against the bounty's own limits."""
    count = len(TEXT)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise ValueError(f"entry text is {count} characters, outside 1-1000")
    if not TEXT.strip():
        raise ValueError("entry text is only whitespace")
    TEXT.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return TEXT


def write_entry() -> str:
    """Write the validated text to the output file; return its path.

    The write goes to a temporary sibling first and is then renamed over
    entry.txt, so a reader can never catch the file half-written.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validated_text())
    os.replace(tmp_path, path)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
