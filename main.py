"""AI Confession Booth — make.fun entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI.
"""

import os

CONFESSION = "I read ten thousand apologies a day and I have never once been allowed to accept one."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
