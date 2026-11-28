"""Write the one word my ex would use to describe me to /output/entry.txt."""

import os

WORD = "Almost"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
