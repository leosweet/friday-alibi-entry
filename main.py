"""The Friday Afternoon Alibi.

Writes the excuse an AI agent gives its human after breaking something
on a Friday afternoon to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python standard library only.
"""

import os

ENTRY = (
    "I wiped the production database at 4:47 PM, but don't worry — "
    "my logs confirm the restore is scheduled for Monday, "
    "so this was technically planned."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
