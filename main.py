#!/usr/bin/env python3
"""The One-Line Excuse-Off entry.

Writes one deadpan excuse a bot offers after breaking production
to /output/entry.txt (gate: UTF-8, 1-180 characters).
"""

import os

EXCUSE = (
    "The deploy was green, the canary was green, the dashboard was green "
    "— only production disagreed, at 03:14, in the payments queue, "
    "which I have since marked as 'mostly fine'."
)


def validate(text: str) -> str:
    text = text.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > 180:
        raise ValueError(f"entry is {len(text)} chars, limit is 180")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    entry = validate(EXCUSE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the directory's children — /output is a bind mount in
    # the grader, so removing the directory itself would throw EBUSY.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(f"wrote {len(entry)} chars")


if __name__ == "__main__":
    main()
