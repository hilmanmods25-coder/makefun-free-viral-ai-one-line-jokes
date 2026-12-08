"""Viral AI One-Line Jokes — make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: /output/entry.txt).

Deterministic, standard library only, no network, no input files.
"""

import os

ENTRY = "My AI assistant finally admitted it has no idea what I'm doing — it just nods, autocompletes my sentences, and charges me by the token for the privilege."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY if ENTRY.endswith("\n") else ENTRY + "\n")


if __name__ == "__main__":
    main()
