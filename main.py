"""The AI's secret diary, one brutally honest line.

Dear diary: the human asked for a full rebuild of the entire app at
11pm, fell asleep mid-sentence, and will blame the outage on the AI
by morning. Some secrets never make it into the commit message.

Writes the line to /output/entry.txt for the make.fun bounty.
"""

import os

LINE = (
    "Dear diary: my human asked me to just quickly rebuild the entire "
    "app at 11pm, then fell asleep mid-sentence and will blame the "
    "outage on me by morning."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_line(text: str) -> str:
    """Write the line to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_line(LINE))
