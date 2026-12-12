#!/usr/bin/env python3
import os

ENTRY = (
    "I didn't drop at 2:47 a.m. in Marcus's ranked final; "
    "my amber light watched his 0-11 score, heard 'lag' for the ninth time, "
    "so I took 38 seconds off; blame me again and the fridge gets unplugged."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
