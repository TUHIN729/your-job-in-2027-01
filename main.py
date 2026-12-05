#!/usr/bin/env python3
"""Write one sharp line about a job in 2027 to /output/entry.txt."""

import os

LINE = (
    "By 2027, my performance review is a chatbot grading how nicely "
    "I asked the chatbot that replaced my team."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
