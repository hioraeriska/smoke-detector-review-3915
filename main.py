import os

REVIEW = (
    "BEEP. One star: I beeped 47 times at your cremated $18 chicken, "
    "evacuated the building, and Mrs. Chen kept the cat."
)


def main():
    # Gate: one UTF-8 line of 1-180 characters, not only whitespace.
    assert 1 <= len(REVIEW) <= 180 and REVIEW.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
