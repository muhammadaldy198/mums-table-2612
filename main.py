"""Write one funny line about typing dots that stop."""

import os

LINE = (
    "At 7:40 my sister's dots stopped, and at Mum's table "
    "I'd already announced she'd said yes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
