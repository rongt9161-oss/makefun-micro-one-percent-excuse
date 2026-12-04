"""Entry for the make.fun bounty: The One Percent Excuse.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = "Look, I held this battery together through six updates, forty tabs and your 2 a.m. doomscrolling — dying at 1% isn't quitting, it's my retirement party."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
