"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (name + one-line celebration, <=140 chars)
to entry.txt in the grader output directory.
"""
import os

ENTRY = (
    "Pocket Confetti Day: keep one paper dot in your pocket. "
    "Drop it wherever today looks too plain, then walk away festive."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
