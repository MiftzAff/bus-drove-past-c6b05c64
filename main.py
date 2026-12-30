"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

# Winner after head-to-head judging of 18 candidates: the excuse is
# reframed as mercy ("I spared you"), then a specific, escalating
# triple — tuna at 8am, toenails, crypto — lands on the final image
# of a passenger pretending to be asleep. 158 characters, one sentence.
SENTENCE = (
    "I didn't ignore you, I spared you — the man in seat 14 was eating "
    "tuna at 8am, clipping his toenails and explaining crypto to "
    "someone pretending to be asleep."
)


def main() -> None:
    # The bounty gate: one sentence, 1-200 characters, nothing else.
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert 1 <= len(SENTENCE) <= 200
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
