"""Entry for the make.fun bounty "The Funniest One-Line Excuse Your
Elevator Gave for Stopping Between Floors".

The program writes exactly one line (140 characters, first person,
the elevator speaking) to entry.txt in the output directory. It is
pure standard library and produces the same bytes on every run.
"""

import os

LINE = (
    "I stopped between 4 and 5 because the toddler in red shoes "
    "licked my alarm button again, and I will not ding cheerfully "
    "like that is normal."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
