#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = "I cut out at 9:03 because Dimas was about to send 'per my last email' to his boss; I saved his job, and he repaid me by unplugging me twice and shaking the router."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
