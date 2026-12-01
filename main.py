#!/usr/bin/env python3
"""The Dinner Table Argument Line — writes one unpopular food opinion to /output/entry.txt."""
import os

ENTRY = "Butter should reach the very edge of the toast \u2014 a dry border is just bread admitting it gave up."

def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
