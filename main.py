#!/usr/bin/env python3
"""Print one tired wallet's Yelp review of its owner."""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 I have survived his thigh, three 2:17 a.m. "
    "ramen deliveries, and a meditation app he forgot he pays for; the "
    "service is broke, the ambience is lint, and I am never sitting here again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
