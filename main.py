#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry program.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl:
browned butter (beurre noisette) poured over the noodles.

The program holds one fixed line, checks the bounty gate itself
(UTF-8, 1-180 characters, one line, not only whitespace), writes it
exactly (no trailing newline) to /output/entry.txt (or argv[1]),
then reads the file back and prints its sha256 for verification.
Offline, no randomness, no clock: two runs write identical bytes.
"""

import hashlib
import sys

LINE = (
    "Brown a knob of butter until it smells of toasted hazelnuts, "
    "then pour it over the noodles so every strand turns glossy, "
    "golden and deeply savoury."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 180:
        raise SystemExit(f"gate: {len(line)} characters, need 1-180")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate: line must be a single line")
    if not line.strip():
        raise SystemExit("gate: line must not be only whitespace")
    if line != line.strip():
        raise SystemExit("gate: no leading or trailing space")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("gate: no control characters")
    if "butter" not in line or "noodles" not in line:
        raise SystemExit("on-task: line must name the butter upgrade "
                         "for the noodles")
    if not line.endswith("."):
        raise SystemExit("on-task: line must be one sentence ending "
                         "with a period")
    if line.count(".") != 1:
        raise SystemExit("on-task: line must be exactly one sentence")


def main() -> None:
    check(LINE)
    data = LINE.encode("utf-8")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "wb") as f:
        f.write(data)
    with open(out, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("verify: read-back differs from what was written")
    print(f"wrote {len(data)} bytes to {out}")
    print("sha256:", hashlib.sha256(back).hexdigest())


if __name__ == "__main__":
    main()
