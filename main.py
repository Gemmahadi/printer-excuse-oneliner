#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

Writes one excuse line to /output/entry.txt: the printer is not broken,
it picks its moment. It printed the test page flawlessly, then looked at
the deadline and chose that exact moment to demand a firmware update it
had been postponing since 2019.
"""

import os

LINE = "It printed the test page flawlessly, then looked at my deadline and chose that exact moment to demand a firmware update it had been postponing since 2019."

# The sealed gate accepts 1 to 160 characters. Refuse to write anything
# outside it, so a stray edit can never silently submit an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 160


def main():
    chars = len(LINE)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, outside the %d-%d gate"
            % (chars, MIN_CHARS, MAX_CHARS)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("wrote %d characters to /output/entry.txt" % chars)


if __name__ == "__main__":
    main()
