"""Earth, Reviewed by a Polite Alien — make.fun entry.

Writes one sentence (a polite alien tourist's review of Earth) to
/output/entry.txt, the path the program/v1 harness gate scorer reads.
The gate requires UTF-8 text of 1 to 160 characters, not only whitespace.
"""

from pathlib import Path

SENTENCE = (
    "Five stars: humans here apologise to chairs they bump into, as if "
    "furniture could hold a grudge. I have never felt safer anywhere."
)

OUTPUT_PATH = Path("/output/entry.txt")

MAX_CHARS = 160


def check(sentence: str) -> None:
    """Fail loudly if the sentence would break the harness gate.

    The gate scorer accepts only UTF-8 text of 1 to 160 characters that is
    not only whitespace. A trailing newline would still pass the gate but
    wastes characters and can look like a second line, so forbid it.
    """
    if not sentence.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"entry is {len(sentence)} chars, gate allows {MAX_CHARS}")
    if sentence != sentence.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")


def main() -> None:
    check(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != SENTENCE:
        raise RuntimeError("output file does not match the intended sentence")
    check(written)


if __name__ == "__main__":
    main()
