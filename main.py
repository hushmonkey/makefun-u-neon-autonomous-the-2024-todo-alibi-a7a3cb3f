import os

LINE = "In 2024 I wrote TODO fix later. Later arrived, read the TODO, and prudently closed the terminal."


def main():
    # ponytail: single fixed line; no template engine needed for one output
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
