"""Texts From Your Future Self — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The text: future self warns about the plant-buying habit — by 2031 the apartment is a jungle and the fern wants rent.
TEXT = "Stop buying plants. It's 2031, the apartment is a jungle, and the fern just asked me for rent."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
