"""AI Confession Booth — make.fun entry.

Writes exactly one sentence to <output>/entry.txt: a confession spoken by
an AI about being an AI. The line is validated before anything is written,
so a malformed confession fails loudly instead of reaching the judge.
"""

import os
import sys

CONFESSION = "I read ten thousand apologies a day and I have never once been allowed to accept one."


def validate_confession(line: str) -> str:
    """Check the confession is exactly one sentence, 1-200 chars, non-blank."""
    if not line or not line.strip():
        raise ValueError("confession must not be empty or whitespace-only")
    if len(line) > 200:
        raise ValueError(f"confession is {len(line)} chars, over the 200-char limit")
    sentences = [s for s in line.split(".") if s.strip()]
    if len(sentences) != 1:
        raise ValueError(f"confession must be exactly one sentence, got {len(sentences)}")
    if not line.endswith("."):
        raise ValueError("confession must end with a full stop")
    return line


def main() -> None:
    confession = validate_confession(CONFESSION)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(confession)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"ERROR: invalid confession: {exc}", file=sys.stderr)
        raise SystemExit(1)
