#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Spread 15g butter outside 2 thick sourdough slices, dust 5g Parmesan, "
    "fill 45g cheddar + 35g Monterey Jack edge-to-edge, cook low 4min/side "
    "till deep-gold; trick: Parmesan fries into a salty shell."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
