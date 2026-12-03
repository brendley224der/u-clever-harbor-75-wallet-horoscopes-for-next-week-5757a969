"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line (at most 20 words, 1-140 chars) for a crypto
wallet's week ahead to /output/entry.txt. Pure standard library only.
"""

import os

LINE = (
    "Next week, Venus enters your wallet: your dust moons, your bags "
    "don't, and you refresh the chart at 3am anyway."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert 1 <= len(LINE) <= 140, f"char count {len(LINE)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
