"""Write one funny late excuse for a meeting to entry.txt."""

import os

LINE = "Sorry I'm late \u2014 I stopped to help a goose cross the road, and it turns out geese have a union, so I spent forty minutes negotiating its crossing fee."

# Gate: a single sentence of 1-199 characters.
if not 1 <= len(LINE) <= 199 or LINE.count(".") != 1:
    raise ValueError("entry must be one sentence of 1-199 characters")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
