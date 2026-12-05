"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single fixed line -- an alarm clock's resignation letter --
to ``entry.txt`` inside the output directory given by the
``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``).

Python 3.13, standard library only. No network, no randomness, no file
reads outside this program. Deterministic: the same line every run.
"""

import os

LINE = (
    "Effective immediately, I resign: five years of 6 a.m. alarms, "
    "nine snoozes a morning, and not one thank-you. "
    "My replacement starts Monday \u2014 good luck waking it up."
)

MAX_CHARS = 199


def validate(text: str) -> None:
    """Check *text* against the competition gate.

    The gate requires UTF-8 text of 1 to 199 characters, not only
    whitespace, exactly one line, with no leading or trailing
    whitespace except the single trailing newline. Characters are
    counted as Unicode code points, not bytes: the em-dash in the
    line is one character (three bytes in UTF-8).
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text.strip() == "":
        raise ValueError("line must not be only whitespace")
    if text != text.strip() + "\n":
        raise ValueError(
            "line must have no leading/trailing whitespace except "
            "the single trailing newline"
        )
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("line must be exactly one line ending in a newline")
    for char in text:
        if char != "\n" and ord(char) < 0x20:
            raise ValueError(f"control character U+{ord(char):04X} not allowed")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8


def main() -> None:
    """Write the resignation line to entry.txt and re-validate it."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    content = LINE + "\n"
    validate(content)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(content.encode("utf-8"))

    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    validate(written)
    if written != content:
        raise ValueError("re-read entry.txt does not match the line")


if __name__ == "__main__":
    main()
