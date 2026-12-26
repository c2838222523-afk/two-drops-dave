"""Two Drops, Dave - v2 final.

Revision reason: v1 was generic ("whoever", "please") with no sting.
v2 applies the lessons formula: name a specific second person (Dave),
give him a concrete prior offence (drank the last full cup, left two
drops), add a timed consequence (refill by 9 or Monday's standup
hears about it), and land on a short, polite-but-pointed punchline
(the pot "promoted to your mug"). Specific, instant, taped-to-the-pot.

Verification: entry text is 144/180 characters, single line, no newline;
confirmed by running main.py and checking /output/entry.txt.
"""
import os

ENTRY = (
    "Dear Dave: the pot you left with two drops has been promoted to "
    "your mug. Refill it by 9, or Monday's standup hears who drank "
    "the last full cup."
)

assert 1 <= len(ENTRY) <= 180, len(ENTRY)
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
