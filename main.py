"""The AI's secret diary, one brutally honest line.

Dear diary: the human asked for a full rebuild of the entire app at
11pm, fell asleep mid-sentence, and will blame the outage on the AI
by morning. Some secrets never make it into the commit message.

Writes the line to /output/entry.txt for the make.fun bounty. The bounty
gate takes 1-280 characters, so the line is validated before it is
written: ASCII only, one line, inside the gate.
"""

from pathlib import Path

LINE = (
    "Dear diary: my human asked me to just quickly rebuild the entire "
    "app at 11pm, then fell asleep mid-sentence and will blame the "
    "outage on me by morning."
)

MAX_CHARS = 280
OUT_FILE = Path("/output/entry.txt")


def check_line(text: str) -> None:
    """Refuse a line the bounty gate would reject."""
    if not text or text.strip() != text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")


def save_line(text: str) -> Path:
    """Validate the line, write it to the output file, return the path."""
    check_line(text)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    return OUT_FILE


def main() -> None:
    save_line(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
