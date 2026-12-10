"""The Printer Excuse Open — make.fun entry.

Writes one excuse line for a printer that dies at the worst possible
moment to /output/entry.txt (UTF-8, 1-160 characters, single line).

Python standard library only. No network access.
"""

import os

# The entry: the printer is not broken, it has simply had enough.
# "Just one more page" for the ninth time today is what finally
# pushed it over the edge — a labour protest, not a paper jam.
ENTRY = (
    "The printer didn't jam — it staged a protest after I asked it "
    "to print 'just one more page' for the ninth time today."
)

MAX_CHARS = 160


def build_entry() -> str:
    """Return the excuse line, stripped of any stray whitespace."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
