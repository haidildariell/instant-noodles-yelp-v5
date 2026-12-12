"""One-line Yelp review, spoken by a single pack of instant noodles."""

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Third packet since Tuesday, boiled at "
    "2:17 a.m. over a thesis due at nine and eaten from a chipped "
    "'Best Dad' mug while Miso the cat watched. I was emergency food. "
    "I am now the meal plan."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
