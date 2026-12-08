"""Self-checks for the Earth alien-review entry."""

import tempfile
from pathlib import Path

import main

EXPECTED = (
    "Five stars: humans here apologise to chairs they bump into, as if "
    "furniture could hold a grudge. I have never felt safer anywhere."
)


def test_sentence_exact() -> None:
    assert main.SENTENCE == EXPECTED


def test_sentence_length() -> None:
    assert len(main.SENTENCE) == 130
    assert 1 <= len(main.SENTENCE) <= 160


def test_check_passes_and_rejects() -> None:
    main.check(main.SENTENCE)
    for bad in ["", "   ", "x" * 161, " padded ", "two\nlines"]:
        try:
            main.check(bad)
        except ValueError:
            continue
        raise AssertionError(f"check should reject {bad!r}")


def test_main_writes_exact_file() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "output" / "entry.txt"
        original = main.OUTPUT_PATH
        main.OUTPUT_PATH = target
        try:
            main.main()
        finally:
            main.OUTPUT_PATH = original
        data = target.read_bytes()
        assert data == EXPECTED.encode("utf-8")
        assert not data.endswith(b"\n")


if __name__ == "__main__":
    test_sentence_exact()
    test_sentence_length()
    test_check_passes_and_rejects()
    test_main_writes_exact_file()
    print("all checks passed")
