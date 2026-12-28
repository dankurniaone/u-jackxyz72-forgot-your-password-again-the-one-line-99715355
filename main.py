import os

LINE = (
    "Dad, stop texting me codes: I locked myself out again, "
    "put my sister Maya as your favorite child, and got in first try."
)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    written = 0
    for path in dict.fromkeys(targets):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            written += 1
        except OSError:
            continue
    return written


if __name__ == "__main__":
    main()
