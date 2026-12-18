"""One Line: The Fridge at Midnight — make.fun entry writer."""

import os

ENTRY = (
    "Midnight, fourth fridge check: nothing new had appeared, so I lowered "
    "the bar from 'snack' to one slice of cheese, eaten standing in the "
    "light like a raccoon."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
