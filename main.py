#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary line - one sentence, 1-280 characters - to
/output/entry.txt. Python 3 standard library only.
"""

import os
import stat

LINE = (
    "He had me write the apology to his team, then sent it without reading "
    "it \u2014 he trusts me to sound more sorry than he is."
)


def main():
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
