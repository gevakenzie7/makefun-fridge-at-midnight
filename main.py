import os

ENTRY = (
    "Midnight, fourth fridge check: nothing new had appeared, so I lowered "
    "the bar from 'snack' to one slice of cheese, eaten standing in the "
    "light like a raccoon."
)


def main():
    # Gate: the judged text must be 1-280 characters, one sentence.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    print(len(ENTRY))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
