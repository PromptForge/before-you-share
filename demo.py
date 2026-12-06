# SPDX-License-Identifier: Apache-2.0
"""Exact finite example of a recipient's posterior before and after a disclosure."""
import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
ALL = tuple(range(7))
OTHER = tuple(i for i, d in enumerate(DAYS) if d != "Wed")
TARGET = DAYS.index("Wed")
WORLDS = tuple(product((0, 1), repeat=7))
# Each supported sentence describes an exact count in the same fixed week.
MESSAGES = {
    "Three days were flagged this week.": (ALL, 3),
    "Two of the six days other than Wednesday were flagged.": (OTHER, 2),
    "Exactly two flags occurred outside Wednesday.": (OTHER, 2),
}


def evaluate(prior_worlds, messages):
    candidates = prior_worlds
    rows = []
    for message in messages:
        if message not in MESSAGES:
            raise ValueError("Unrecognised statement. Assessment requires review.")
        indices, count = MESSAGES[message]
        before = Fraction(sum(w[TARGET] for w in candidates), len(candidates))
        updated = tuple(w for w in candidates if sum(w[i] for i in indices) == count)
        if not updated:
            raise ValueError("The observations contradict the declared model.")
        after = Fraction(sum(w[TARGET] for w in updated), len(updated))
        rows.append({"message": message, "matched_worlds": len(updated),
                     "prior_probability": str(before), "posterior_probability": str(after),
                     "absolute_shift": str(abs(after - before))})
        candidates = updated
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with bundled reference")
    args = parser.parse_args()
    weekly, partial, restated = MESSAGES
    result = {
        "model": "Uniform over all 128 binary seven-day histories. Messages follow a fixed script.",
        "target": "Was Wednesday flagged?",
        "recipient_A": evaluate(WORLDS, [weekly, partial, restated]),
        "recipient_B": evaluate(WORLDS, [partial]),
        "recipient_C_knows_Wednesday_was_flagged": evaluate(
            tuple(w for w in WORLDS if w[TARGET]), [weekly, partial]),
    }
    if args.check:
        with Path(__file__).with_name("expected.json").open() as reference:
            if result != json.load(reference):
                raise SystemExit("Results differ from the reference.")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
