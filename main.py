"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing.

The umbrella speaks for itself: retirement after being
turned inside out. Cap: 280 characters.
"""

import os

excuse = (
    "I didn't vanish; I retired to the café stand after one gust "
    "turned me inside out and you called it 'my new look.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(excuse)


if __name__ == "__main__":
    main()
