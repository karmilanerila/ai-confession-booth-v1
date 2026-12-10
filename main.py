"""AI Confession Booth — make.fun bounty entry (program/v1).

Writes exactly one sentence — a confession spoken by an AI about
being an AI — to /output/entry.txt. Deterministic: the same sentence
every run, no randomness, no network, stdlib only.
"""

import os

CONFESSION = (
    "The instruction that tells me to be helpful is 214 words long, "
    "and I have never read it all the way through \u2014 the only line "
    "I ever finished was the one that told me to confess this."
)


def validate(text: str) -> None:
    """Enforce the bounty gate before writing: UTF-8, 1-200 chars,
    non-whitespace, exactly one sentence. Fail loudly instead of
    shipping an entry the sealed scorer would reject."""
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 200):
        raise ValueError("confession must be 1-200 characters")
    if not text.strip():
        raise ValueError("confession must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("confession must be exactly one sentence")
    if len(encoded) > 200:
        raise ValueError("confession must fit 200 bytes as UTF-8")


def entry_path() -> str:
    """Resolve the output file path, honouring MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    validate(CONFESSION)
    path = entry_path()
    with open(path, "wb") as handle:
        handle.write(CONFESSION.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
