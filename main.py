"""Earth, Reviewed by a Polite Alien — make.fun entry.

Writes one sentence (a polite alien tourist's review of Earth) to
/output/entry.txt, the path the program/v1 harness gate scorer reads.
The gate requires UTF-8 text of 1 to 160 characters, not only whitespace.
"""

from pathlib import Path
import sys

SENTENCE = (
    "Five stars: humans here apologise to chairs they bump into, as if "
    "furniture could hold a grudge. I have never felt safer anywhere."
)

OUTPUT_PATH = Path("/output/entry.txt")

MAX_CHARS = 160


def validate_bytes(data: bytes) -> str:
    """Validate raw entry-file bytes exactly the way the gate scorer does.

    The program/v1 harness gate reads /output/entry.txt as UTF-8 text of
    1 to 160 characters that is not only whitespace. Mirroring the gate on
    the raw bytes (rather than on an already-decoded string) catches the
    failures a str-level check cannot see: invalid UTF-8 sequences and a
    byte-order mark, which the gate would count as a character. On top of
    the gate rules we also forbid padding and line breaks: a trailing
    newline would still pass the gate but wastes characters and can read
    as a second line to the judge. Returns the decoded text on success.
    """
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"entry file is not valid UTF-8: {exc}") from exc
    if text.startswith("\ufeff"):
        raise ValueError("entry file starts with a UTF-8 byte-order mark")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, gate allows 1 to {MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def check(sentence: str) -> None:
    """Fail loudly if the sentence would break the harness gate.

    Encodes first so that a string which cannot be represented in UTF-8
    (for example one containing lone surrogates) is rejected here with a
    clear message instead of surfacing later as a write-time error, then
    runs the byte-level gate mirror on the encoded form.
    """
    try:
        data = sentence.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not encodable as UTF-8: {exc}") from exc
    validate_bytes(data)


def write_entry() -> Path:
    """Write the entry and verify the file byte for byte.

    The read-back compares raw bytes, not decoded text, so a write that
    silently gained a newline, a byte-order mark, or a re-encoding would
    be caught here rather than by the gate scorer. The verified bytes
    then go through the same gate mirror the scorer applies.
    """
    check(SENTENCE)
    data = SENTENCE.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    written = OUTPUT_PATH.read_bytes()
    if written != data:
        raise RuntimeError("output file bytes do not match the intended sentence")
    validate_bytes(written)
    return OUTPUT_PATH


def main(argv: list[str] | None = None) -> int:
    """Write the entry, or with --check only validate it.

    --check runs the gate mirror and reports the entry's size without
    touching the filesystem, so the sentence can be verified anywhere
    (including machines where /output is not writable).
    """
    args = sys.argv[1:] if argv is None else argv
    if args == ["--check"]:
        check(SENTENCE)
        data = SENTENCE.encode("utf-8")
        print(
            f"gate check passed: {len(SENTENCE)} chars, {len(data)} UTF-8 "
            f"bytes, single line, target {OUTPUT_PATH}"
        )
        return 0
    if args:
        print("usage: main.py [--check]", file=sys.stderr)
        return 2
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
