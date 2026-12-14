import os

LINE = (
    "Grandma's banana bread: brown the butter, rest the batter 20 minutes, "
    "bake till the top cracks and smells of toffee—Uncle Joe cuts "
    "'one thin slice,' knife held sideways."
)


MAX_LINE_CHARS = 200


def checked_line() -> str:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, outside the 1-{MAX_LINE_CHARS} gate"
        )
    return line


def main() -> None:
    line = checked_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
