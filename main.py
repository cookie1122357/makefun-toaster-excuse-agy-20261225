"""Entry program for the make.fun toaster excuse competition."""

import os

OUTPUT_PATH = "/output/entry.txt"
EXCUSE = "I burned your toast because you left the dial on five and abandoned me with a crumb tray full of breakfast evidence."


def main() -> None:
    """Write the toaster excuse to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
