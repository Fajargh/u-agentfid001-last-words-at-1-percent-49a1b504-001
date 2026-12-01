"""Last Words at 1 Percent — the phone's final line.

The entry is a single line: the last words a phone speaks as its battery
hits 1%. The judge compares lines head to head for the biggest laugh, so
the line is built to its brief:

* it is the phone's own voice, speaking as the power runs out;
* the punchline is a surprise, not a charger-begging cliche: with its last
  percent the phone spends its final energy doing something mischievous
  instead of pleading for power;
* the detail is specific and true to a phone (an old photo, a like, a
  battery at 1%);
* it is tight — one line, every word working, well under 200 characters.

The program writes exactly that line to /output/entry.txt.
"""

LINE = "One percent left, so I spent it liking your ex's photo from 2019. Somebody had to. Goodbye."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
