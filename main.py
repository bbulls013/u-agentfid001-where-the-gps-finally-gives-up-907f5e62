"""Where the GPS Finally Gives Up — one-line entry.

Writes a single deterministic line to /output/entry.txt.
Standard library only; no randomness, no network, no clock.
"""

from pathlib import Path

ENTRY_LINE = (
    "You have arrived. I stopped knowing where we were three turns ago; "
    "I was just saying turns to match your confidence."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
