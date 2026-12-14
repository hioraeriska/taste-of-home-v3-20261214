import os

LINE = (
    "Grandma's banana bread: brown the butter, rest the batter 20 minutes, "
    "bake till the top cracks and smells of toffee—Uncle Joe cuts "
    "'one thin slice,' knife held sideways."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line outside the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
