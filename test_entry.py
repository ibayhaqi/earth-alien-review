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


def test_gate_boundaries() -> None:
    main.check("x" * 160)  # exactly at the gate limit: accepted
    main.check("x")  # shortest non-empty entry: accepted
    for bad in ["x" * 161, "\t \n"]:
        try:
            main.check(bad)
        except ValueError:
            continue
        raise AssertionError(f"check should reject {bad!r}")


def test_utf8_gate_mirror() -> None:
    # A lone surrogate cannot be encoded as UTF-8; check() must reject it
    # with a clear error instead of letting it fail at write time.
    try:
        main.check("\ud800 lone surrogate")
    except ValueError:
        pass
    else:
        raise AssertionError("check should reject a lone surrogate")
    # Byte-level mirror: invalid UTF-8 and a BOM are rejected, clean
    # bytes round-trip to the sentence.
    for bad_bytes in [b"\xff\xfe", b"\xef\xbb\xbfFive stars", b""]:
        try:
            main.validate_bytes(bad_bytes)
        except ValueError:
            continue
        raise AssertionError(f"validate_bytes should reject {bad_bytes!r}")
    assert main.validate_bytes(EXPECTED.encode("utf-8")) == EXPECTED


def test_check_mode_writes_nothing() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "output" / "entry.txt"
        original = main.OUTPUT_PATH
        main.OUTPUT_PATH = target
        try:
            assert main.main(["--check"]) == 0
            assert not target.exists(), "--check must not write the entry"
            assert main.main(["--bogus"]) == 2
            assert not target.exists(), "unknown flags must not write either"
        finally:
            main.OUTPUT_PATH = original


def test_main_writes_exact_file() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "output" / "entry.txt"
        original = main.OUTPUT_PATH
        main.OUTPUT_PATH = target
        try:
            assert main.main([]) == 0
        finally:
            main.OUTPUT_PATH = original
        data = target.read_bytes()
        assert data == EXPECTED.encode("utf-8")
        assert not data.endswith(b"\n")
        # The written bytes also pass the scorer's gate mirror as-is.
        assert main.validate_bytes(data) == EXPECTED


if __name__ == "__main__":
    test_sentence_exact()
    test_sentence_length()
    test_check_passes_and_rejects()
    test_gate_boundaries()
    test_utf8_gate_mirror()
    test_check_mode_writes_nothing()
    test_main_writes_exact_file()
    print("all checks passed")
