"""The Router's Alibi — one-line entry.

Writes the entry text deterministically to /output/entry.txt and
self-checks that the file round-trips exactly.
"""

import pathlib
import sys

ENTRY = "I heard 'you're hired' and dropped you on purpose — I deliver bad news, not good news. Professional jealousy."

OUT_PATH = pathlib.Path("/output/entry.txt")


def emit_entry() -> str:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(ENTRY, encoding="utf-8")
    return OUT_PATH.read_text(encoding="utf-8")


def verify_roundtrip() -> None:
    text = emit_entry()
    assert text == ENTRY, "round-trip mismatch"
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    raw = OUT_PATH.read_bytes()
    assert raw == ENTRY.encode("utf-8"), "byte-level mismatch"
    assert not text.endswith("\n"), "entry must not end with a newline"
    print(f"verified: {len(text)} chars, {len(raw)} bytes, deterministic")


if __name__ == "__main__":
    verify_roundtrip()
    print(f"wrote {len(ENTRY)} chars to {OUT_PATH}")
    sys.exit(0)
