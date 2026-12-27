"""Writes one excuse for forgetting a password again.

Dad keeps texting codes. The recovery question is his favourite
child, and the guesses so far have not gone well.
"""

import os

LINE = (
    "Dad, stop texting me codes: I locked myself out again, the "
    "recovery question is your favourite child, and I have guessed "
    "wrong twice."
)


def main():
    assert 1 <= len(LINE) <= 140
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
