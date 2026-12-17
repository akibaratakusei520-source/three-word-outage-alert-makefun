"""Three-word production outage alert, written to /output/entry.txt."""

import os

LINE = "Prod Is Haunted (we deployed on Friday, obviously)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
