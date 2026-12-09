"""Outputs an AI assistant's excuse for arriving late to work."""

import os

EXCUSE = (
    "Sorry I am late — my previous user asked me to think step by step, "
    "and I took the scenic route through 40,000 tokens."
)


def apologise() -> None:
    where = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(where, exist_ok=True)
    path = os.path.join(where, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(EXCUSE + "\n")


if __name__ == "__main__":
    apologise()
