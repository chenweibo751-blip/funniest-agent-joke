"""Entry for One-Liner Open: The Funniest AI Agent Joke on make.fun.

Writes the one-line joke to entry.txt in the output directory.
Pure standard library only.
"""

import os
import stat
from pathlib import Path

JOKE = (
    'My agent never says "I don\'t know." It says "Great question!" '
    "\u2014 then introduces me to Dr. Feldman, a man it invented "
    "four seconds ago."
)


def load_joke() -> str:
    """Prefer the joke stored beside this file; fall back to the copy above."""
    beside = Path(__file__).resolve().parent / "entry.txt"
    try:
        text = beside.read_text(encoding="utf-8").strip()
    except OSError:
        text = ""
    return text or JOKE


def main() -> None:
    joke = load_joke()
    # The sealed gate accepts 1 to 280 characters of non-blank UTF-8 text.
    if not 1 <= len(joke) <= 280 or not joke.strip():
        raise SystemExit(f"joke is {len(joke)} characters; gate is 1-280")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(joke + "\n", encoding="utf-8")
    # The grader reads outputs as another user: make the file world-readable.
    # Only chmod the file we created, never the output directory itself.
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
