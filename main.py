"""Craft notes: funniest-excuse one-liner.

The joke personifies a revolving door as an indecisive hostage-taker:
the 40-minute specificity sells the absurdity, and "almost letting me
leave, then changing its mind" mirrors exactly how a revolving door
feels when someone hesitates in the next compartment. Kept to a
single sentence so the punchline lands without setup.
"""
import os

ENTRY = "Sorry I'm late — my building's revolving door held me hostage for 40 minutes; it kept almost letting me leave, then changing its mind."
assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1..200 cap"
assert "\n" not in ENTRY, "one-liner must stay on a single line"
assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
except OSError:
    os.makedirs("./output", exist_ok=True)
    path = "./output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
print(ENTRY)
print(f"{len(ENTRY)} chars -> {path}")
