#!/usr/bin/env python3
"""Quantum One-Liner Sprint — one funny line about superposition.

The line: a man bets his $800 rent on a qubit being 0. The qubit is
0 AND 1, so the bookie charges him twice. Superposition is not the
jargon here — it is the mechanism of the loss: he loses both ways.
"""

# The entry: one line, 91 characters. Human speaker, past tense, a bet
# already placed and already lost — a scene that happened, not a
# prediction. The bookie (a human) takes the rent twice, in the scene.
LINE = "I bet my $800 rent on the qubit being 0 \u2014 it was 0 and 1, so the bookie took my rent twice."


def main() -> None:
    """Write the one line to /output/entry.txt and print it."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
