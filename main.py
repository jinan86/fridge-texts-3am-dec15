#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

Writes one line of text -- the message a fridge sends its owner at
3 a.m. -- to ``entry.txt`` in the output directory.

The output directory defaults to ``/output`` and can be overridden
with the ``MAKEFUN_OUTPUT_DIR`` environment variable, which is handy
for local testing.  Standard library only; fully deterministic.
"""

import os
from pathlib import Path

# One line, dry and a little needy, from the fridge at 3 a.m.
ENTRY = (
    "you only text when you're hungry, but i still light up "
    "every time you open me. it's 3am. take the cheese."
)


def validate(text: str) -> str:
    """Check the entry against the competition rules, failing hard.

    The entry must be a single line of 1-160 characters, must not be
    whitespace only, and must encode cleanly as UTF-8.  Returns the
    text unchanged when it is valid; raises ``ValueError`` otherwise.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if not 1 <= len(text) <= 160:
        raise ValueError(
            f"entry must be 1-160 characters, got {len(text)}"
        )
    # Raises UnicodeEncodeError if the text is not valid UTF-8.
    text.encode("utf-8", errors="strict")
    return text


def output_dir() -> Path:
    """Return the directory the entry file should be written to."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return Path(override)
    return Path("/output")


def main() -> None:
    text = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
