"""One line from your suitcase after the trip.

Writes the suitcase's line to /output/entry.txt (UTF-8, 1-160 chars)
and prints it to stdout.
"""

from pathlib import Path

LINE = "The hotel shampoos made it to your bathroom. I am still by the door, marinating in the swimsuit you swore was dry."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
