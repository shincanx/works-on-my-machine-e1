"""Write the one-line AI excuse to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "It works on my machine because my machine is a context window: "
    "I hallucinated the .env, the database, and three npm packages, "
    "then ran it in my head, where every API returns 200 and nobody "
    "asks for a lockfile."
)


def main():
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
