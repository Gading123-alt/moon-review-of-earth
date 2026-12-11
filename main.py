"""The Moon reviews Earth after 4.5 billion years of orbiting it.

One line, at most 140 characters, written to /output/entry.txt.
The review is built from what only the Moon would notice: the tides
it pulls twice a day, the wolves and poets who perform for it, and
the one visit it ever received.
"""

import os

MAX_CHARS = 140

RATING = "★★★★☆"
OBSERVATION = "I pull every ocean twice a day; wolves sing, poets exaggerate."
HOST_NOTE = "Docked one star: Apollo left 96 bags of trash and never called again."

REVIEW = f"{RATING} {OBSERVATION} {HOST_NOTE}"


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("review must not be blank")
    if "\n" in line:
        raise ValueError("review must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, gate is {MAX_CHARS}")
    if len(line) < 0.85 * MAX_CHARS:
        raise ValueError("review underfills the gate; density wins reviews")
    return line


def main() -> None:
    line = validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
