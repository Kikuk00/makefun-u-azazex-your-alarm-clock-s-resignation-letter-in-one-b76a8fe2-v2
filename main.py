"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single fixed line -- an alarm clock's formal resignation letter --
to ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (falling back to ``/output``).

The program is fully deterministic: no network, no randomness, no file
reads, no clock. The line is a constant baked into this file.

Gate (see the competition rules): the written file must be UTF-8 text of
1 to 199 characters, not only whitespace.
"""

import os

LINE = (
    "Effective immediately, I resign: five years of 6 a.m. alarms, "
    "nine snoozes a morning, and not one thank-you. "
    "My replacement starts Monday \u2014 good luck waking it up."
)


def validate(text: str) -> None:
    """Raise ValueError unless *text* satisfies the competition gate."""
    if not 1 <= len(text) <= 199:
        raise ValueError(
            f"line must be 1-199 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be exactly one line")
    for ch in text:
        if ord(ch) < 0x20 and ch != "\n":
            raise ValueError(f"control character U+{ord(ch):04X} not allowed")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    # Re-read the written file and re-validate it, exactly as the gate sees it.
    with open(path, "rb") as fh:
        raw = fh.read()
    assert raw == payload, "written bytes differ from the validated payload"
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if not valid UTF-8
    if not text.endswith("\n") or text.count("\n") != 1:
        raise ValueError("entry.txt must end with exactly one trailing newline")
    validate(text[:-1])


if __name__ == "__main__":
    main()
