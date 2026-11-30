#!/usr/bin/env python3
"""One-line pitch for the Solana network (make.fun bounty).

Writes the entry to /output/entry.txt.
"""
import os

ENTRY = (
    "Solana moves money like a text message — "
    "send a dollar to a friend across the planet "
    "and it's there in about a second, for less than a penny."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
