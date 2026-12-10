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


def validate_entry(line: str) -> str:
    """Check one candidate line against the competition gate.

    Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
    1 to 160 characters, not only whitespace, a single line. Only a
    valid entry goes before the judge; an invalid one takes no prize.
    """
    line = line.strip()
    if not line:
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def build_entry() -> str:
    """Return the excuse line, validated against the gate.

    Judge brief: the line must be a fresh, spoken excuse for the
    printer failing at the worst moment — no stock paper-jam, toner
    or error-code lines. The protest angle keeps it specific to the
    printer and lands in one breath.
    """
    return validate_entry(ENTRY)


def main() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
