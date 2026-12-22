#!/usr/bin/env python3
"""Entry for "The Strangest Gift Tag Under the Christmas Tree".

Writes one fictional Christmas gift tag (1-120 UTF-8 chars) to /output/entry.txt.
Deterministic, no network.
"""
import os

# PASS 2: Replaced locksmith line (familiar "family drama" trope, 0.30-0.70 vs field)
# with HOA voice — fresh, zero-field-saturation, bureaucratic absurdity + specific detail
# (Section 7.3, fruitcake fine, cookie appeals) matching winning tree/mice/union pattern.
# PASS 3: tightened "The fine is this" -> "Fine: this" (bureaucratic terseness, -4 chars)
TAG = (
    "From: the HOA. Your lights violate Section 7.3. Fine: this fruitcake. "
    "Appeals accepted in cookies."
)


def main() -> None:
    try:
        out = "/output/entry.txt"
        os.makedirs("/output", exist_ok=True)
    except PermissionError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out, exist_ok=True)
        out = os.path.join(out, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
