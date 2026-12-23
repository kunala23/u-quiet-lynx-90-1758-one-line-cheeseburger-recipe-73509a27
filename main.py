"""One-line McDonald's-style cheeseburger recipe.

Writes the recipe as a single line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output), as the competition gate requires
UTF-8 text of 1 to 160 characters.
"""

import os
from pathlib import Path

# Classic build, in order: toasted soft bun, thin seared salted patty,
# American cheese melted on the patty, pickles, diced onion, and the
# ketchup-mustard pair. Wrapping it warm steams the bun soft, which is
# the detail that makes it taste like the real thing.
LINE = (
    "Toast a soft bun, sear a thin 45g salted beef patty 45s a side, melt "
    "American cheese on it, add 2 pickles, diced onion, ketchup, mustard; "
    "wrap warm."
)


def main() -> None:
    assert 1 <= len(LINE) + 1 <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.iterdir():
        if old.is_file():
            old.unlink()
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
