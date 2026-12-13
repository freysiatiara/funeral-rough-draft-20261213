"""Write the one-line Yelp review entry."""

import os

ENTRY = (
    "★☆☆☆☆ He saves before every locked door, sends me in unarmed "
    "to check for traps, then reloads my funeral like a rough draft."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
