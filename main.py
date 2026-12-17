"""Write the one-line AI excuse to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

TEXT = (
    "It works on my machine because my machine is a context window: "
    "I hallucinated the .env, the database, and three npm packages, "
    "then ran it in my head, where every API returns 200 and nobody "
    "asks for a lockfile."
)


def main():
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
