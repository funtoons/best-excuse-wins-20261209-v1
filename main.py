"""Best Excuse Wins: one deadline excuse, reversal on the last beat."""

import os

LINE = (
    "I finished it yesterday in my head, then spent today "
    "discovering my head has no export button."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
