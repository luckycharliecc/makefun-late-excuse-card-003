import os


def get_line():
    # One legible detail: lifetime card 003, one of only three ever issued.
    parts = [
        "Running 12 minutes late:",
        "the customer holding lifetime card 003 of only 3",
        "just walked in, and she outranks my calendar.",
    ]
    return " ".join(parts)


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(get_line())
