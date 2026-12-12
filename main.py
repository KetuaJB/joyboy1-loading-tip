"""Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip for surviving everyday adult life to
/output/entry.txt. A single sentence of at most 25 words.
"""

import os

LINE = (
    "Tip: The laundry chair isn't a wardrobe; it's a progress bar "
    "that's been stuck at 90% since Tuesday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
