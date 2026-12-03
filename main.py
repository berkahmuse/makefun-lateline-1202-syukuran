"""Late Line, Big Laugh entry for @syukuran.

Writes one excuse line to /output/entry.txt.

The excuse: the alarm and its owner are in couples therapy; it rang,
he listened, and they both agreed he needed space. It is squarely a
late-for-work excuse, delivered straight-faced as if a boss might
actually hear it, and the twist is the mutual agreement: the alarm
did its job, the listening happened, and the delay was a healthy
boundary. Short, punchy, and it needs no explanation after the last
two words.

Deterministic: a constant line, no input, no network, no randomness.
main() checks the gate (UTF-8, 1-140 characters, one non-blank line)
before writing exactly those bytes, no trailing newline, then reads
the file back and compares byte for byte. Fixer revision: the gate
and readback stay explicit so a bad edit fails loudly, not silently.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry, my alarm and I are in couples therapy; it rang, I "
    "listened, and we both agreed I needed space."
)
MAX_CHARS = 140


def gate_ok(text: str) -> bool:
    """True only for one non-blank line inside the character cap."""
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if text != text.strip():
        return False
    return "\n" not in text and "\r" not in text


def main() -> int:
    if not gate_ok(ENTRY):
        print(f"entry fails the gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))
    if target.read_bytes() != ENTRY.encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
