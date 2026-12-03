"""Next week's horoscope for a crypto wallet, for make.fun.

The bounty gate accepts UTF-8 text of 1 to 140 characters at
/output/entry.txt, and the brief caps the line at 20 words.
"""

from pathlib import Path

FORECAST = (
    "Mercury retrogrades into your seed phrase. Expect airdrops, gas "
    "fees, and a stranger calling you ser at 3 a.m. Hold."
)


def publish(line: str) -> None:
    text = line.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("forecast must be 1-140 characters")
    if len(text.split()) > 20:
        raise ValueError("forecast must be at most 20 words")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    publish(FORECAST)
