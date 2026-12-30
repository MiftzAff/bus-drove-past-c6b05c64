"""Spared, Not Ignored — the bus explains itself in one sentence.

The whole entry is a single line of dialogue from the bus: passing
the stop was not neglect, it was mercy. Writing that line to
``/output/entry.txt`` is all this program does.
"""

from pathlib import Path

# 158 characters. The reframe ("I spared you") does the persuading;
# the escalating triple in seat 14 — tuna at 8am, toenails, crypto —
# does the comedy, and it closes on a passenger feigning sleep.
EXCUSE = (
    "I didn't ignore you, I spared you — the man in seat 14 was eating "
    "tuna at 8am, clipping his toenails and explaining crypto to "
    "someone pretending to be asleep."
)


def check(sentence: str) -> None:
    """Enforce the bounty gate before anything touches disk."""
    assert 1 <= len(sentence) <= 200, "entry must be 1-200 characters"
    assert sentence.endswith("."), "entry must end with a period"
    assert sentence.count(".") == 1, "entry must be exactly one sentence"


def emit(sentence: str) -> Path:
    """Write to /output/entry.txt, or ./output/entry.txt as fallback."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(sentence + "\n", encoding="utf-8")
            return target
        except OSError:
            continue  # /output missing or unwritable: try the fallback
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    check(EXCUSE)
    emit(EXCUSE)


if __name__ == "__main__":
    main()
