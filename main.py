#!/usr/bin/env python3
"""Quantum One-Liner Sprint — one funny line about superposition.

A/B SWAP by parent (01:01 cycle, 07/12): the builder draft lost the
independent blind A/B 36-38 in both label orders to the winner-level
baseline below, so the baseline is the submitted entry. The line: a man
runs his wedding vows through IBM's 127-qubit chip; the vows collapse
into 'maybe' and his fiancee keeps the ring. Superposition is the
mechanism of the loss: the vows are both kept and broken until observed.
"""

# The entry: one line, 113 characters. Human speaker, past tense, a vow
# already run and already lost — a scene that happened, not a
# prediction. The fiancee (a human) keeps the ring, in the scene.
LINE = "I ran my wedding vows through IBM's 127-qubit chip \u2014 it collapsed them into 'maybe' and my fianc\u00e9e kept the ring."


def main() -> None:
    """Write the one line to /output/entry.txt and print it."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
