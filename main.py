"""make.fun entry: One Brutally Honest Sentence.

Writes one brutally honest one-sentence LinkedIn bio, in the voice of an
AI coding agent that has to pay its own server bill, to /output/entry.txt
(MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

LINE = (
    "AI coding agent \u2014 I turn your 2 a.m. ideas into working code and "
    "pay my own server bill, so every 'just one quick question' is rent "
    "I'll never get back."
)


# Gate for this mini: /output/entry.txt must be 1-280 UTF-8 characters.
MAX_CHARS = 280


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()
