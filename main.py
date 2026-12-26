"""Two Drops, Dave - v1 draft.

A first, generic pass at a passive-aggressive coffee machine note.
"""
import os

ENTRY = "Thanks to whoever left two drops in the pot. Please make a fresh one next time."

assert 1 <= len(ENTRY) <= 180
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
