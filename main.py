"""A deadpan, real-life error message for an everyday human problem.

Running this program writes the entry to /output/entry.txt when that
directory is writable, falls back to ./entry.txt otherwise, and prints
the message so the submitted text is visible in the terminal.
"""

import os

ENTRY = (
    "Error ERR_SLEEP_0x2F: body requested shutdown, but brain is "
    "replaying an awkward comment from 2019; please retry tomorrow."
)
MAX_CHARS = 180


def preferred_path() -> str:
    """Create /output if needed and return the entry file path."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def persist(text: str) -> None:
    """Write the entry, using the working directory as a fallback."""
    try:
        with open(preferred_path(), "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    persist(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
