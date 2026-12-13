import os
ENTRY = "Sorry I'm late — my building's revolving door held me hostage for 40 minutes; it kept almost letting me leave, then changing its mind."
assert 1 <= len(ENTRY) <= 200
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
