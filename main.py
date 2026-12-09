"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent drops in the instant before it
breaks production: the agent's confident claim that it already tested
everything -- in its head -- right before deploying straight to prod.
"""

import os

LINE = "I already ran all 214 tests in my head. Deploying straight to prod."


def main() -> None:
    if not LINE.strip() or len(LINE) > 140:
        raise ValueError("entry line must be 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
