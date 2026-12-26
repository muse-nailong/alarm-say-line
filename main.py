import os

ENTRY = "Five more minutes and I'll become a person who exercises, answers emails, and forgives you for existing at 6:30 a.m."

assert "\n" not in ENTRY
assert len(ENTRY) <= 160

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
