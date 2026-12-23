"""Phone at 1%: one funny excuse line, written to /output/entry.txt."""

import os

LINE = (
    "I'm not dying, I'm unionizing: 47 apps, 3 trackers, "
    "your ex's 2 a.m. 'u up?' — and you blamed the gas-station charger."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
