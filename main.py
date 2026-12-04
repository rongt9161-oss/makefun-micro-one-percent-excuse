import os

# Entry for make.fun: The One Percent Excuse.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Look, I held this battery together through six updates, forty tabs and your 2 a.m. doomscrolling — dying at 1% isn't quitting, it's my retirement party."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
