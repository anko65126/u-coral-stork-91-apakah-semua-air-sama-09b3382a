#!/usr/bin/env python3
"""Produce the one-line answer for Apakah semua air sama?

The entry answers in Indonesian: no, bottled water tastes like a birthday
present and tap water like a punishment, and both come out of the same pipe.
The program writes it to /output/entry.txt, checking the published gate
first: UTF-8 text of 1 to 140 characters, a single line, nothing but the
line. It reads the file back to confirm the bytes match.
"""

import os

ENTRY = (
    "Tidak. Air botol Rp5.000 terasa seperti hadiah ulang tahun, air keran "
    "terasa seperti hukuman, dan keduanya keluar dari pipa yang sama."
)

OUT = "/output/entry.txt"
CHAR_LIMIT = 140


def gate_ok(text):
    """Raise unless text passes the published gate; return its length."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {CHAR_LIMIT} cap")
    return len(text)


def main():
    chars = gate_ok(ENTRY)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(OUT, encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("round-trip mismatch: file differs from entry")
    if len(back.encode("utf-8")) != len(ENTRY.encode("utf-8")):
        raise ValueError("round-trip mismatch: byte length differs")
    gate_ok(back)
    print(f"wrote {OUT}: {chars} chars")
    print(back)


if __name__ == "__main__":
    main()
