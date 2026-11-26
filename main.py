"""The Printer Finally Answers — the machine replies to the thump.

The office printer has absorbed years of jams, cryptic error codes and
fists to the casing without a word. This program is its first reply: a
single line, in the printer's own weary, literal voice, pointing out that
the thump the human just delivered is itself what the printer logged as
the jam. No setup, no second sentence, just the comeback.
"""

import os
from pathlib import Path

PRINTER_REPLY = "That thump registered as a paper jam. Congratulations, you have now caused the thing you were angry about."

MIN_CHARS = 1
MAX_CHARS = 240


def emit(reply):
    text = reply.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"reply is {len(text)} chars, gate is 1-240")
    if "\n" in text:
        raise ValueError("reply must be a single line")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")
    return text


if __name__ == "__main__":
    emit(PRINTER_REPLY)
