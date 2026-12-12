"""Self-checks for the Earth alien-review entry."""

import contextlib
import io
import tempfile
from pathlib import Path

import main

EXPECTED = (
    "Five stars: humans apologise to chairs they bump into, then pat "
    "them better, as if chairs could hold grudges and tell the others; "
    "I now apologise to my ship."
)

# M2, the incumbent E1a replaced for the final (Sat 12 Dec 2026
# 15:00 WIB) after round 2 finished 4th of 8 (518924).
M2 = (
    "Five stars: humans here apologise to chairs they bump into, then pat "
    "them better, as if furniture could hold a grudge. I have never felt "
    "safer anywhere."
)

# M1, the rounds 1-2 entry. Kept here because the one-sentence
# reserve variant is based on M1's wording.
M1 = (
    "Five stars: humans here apologise to chairs they bump into, as if "
    "furniture could hold a grudge. I have never felt safer anywhere."
)

EXPECTED_VARIANT = (
    "Five stars: humans here apologise to chairs they bump into, as if "
    "furniture could hold a grudge, and I have never felt safer anywhere."
)


def test_sentence_exact() -> None:
    assert main.SENTENCE == EXPECTED


def test_sentence_length() -> None:
    assert len(main.SENTENCE) == 157
    assert len(EXPECTED) == 157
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


def test_variant_exact_and_gate_clean() -> None:
    assert main.VARIANT == EXPECTED_VARIANT
    assert len(main.VARIANT) == 134
    main.check(main.VARIANT)  # reserve must pass the same gate mirror
    # The reserve is based on M1 (not M2): it differs from M1 only at the
    # payoff joint, where comma + "and" replaces the full stop.
    assert main.VARIANT.replace(", and I have", ". I have") == M1
    # M2 differed from M1 only by the inserted physical beat.
    assert M2.replace(", then pat them better,", ",") == M1
    # E1a keeps that pat beat and adds the grudges-tell-others
    # escalation plus the alien's conversion closing.
    assert "then pat them better" in EXPECTED
    assert "hold grudges and tell the others" in EXPECTED
    assert EXPECTED.endswith("I now apologise to my ship.")


def test_sentence_counts() -> None:
    # E1a is a single sentence (semicolon joint), unlike two-sentence M2.
    assert main.count_sentences(main.SENTENCE) == 1
    assert main.count_sentences(M2) == 2
    assert main.count_sentences(main.VARIANT) == 1
    assert main.count_sentences("One! Two? Three.") == 3
    assert main.count_sentences("no terminal mark") == 0


def test_variant_mode_prints_without_writing() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "output" / "entry.txt"
        original = main.OUTPUT_PATH
        main.OUTPUT_PATH = target
        try:
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                assert main.main(["--variant"]) == 0
            assert buffer.getvalue() == EXPECTED_VARIANT + "\n"
            assert not target.exists(), "--variant must not write the entry"
            # --check now also reports the sentence count, still exit 0
            # and still writes nothing.
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                assert main.main(["--check"]) == 0
            out = buffer.getvalue()
            assert "gate check passed: 157 chars" in out
            assert "entry is 1 sentence(s)" in out
            assert "--variant" in out
            assert not target.exists(), "--check must not write the entry"
        finally:
            main.OUTPUT_PATH = original


def test_license_present() -> None:
    # The submission checks require an OSI-approved license GitHub can
    # detect; guard the root LICENSE so it cannot silently regress.
    license_path = Path(__file__).resolve().parent / "LICENSE"
    text = license_path.read_text(encoding="utf-8")
    assert "SPDX-License-Identifier: MIT" in text
    assert "MIT License" in text
    assert "Permission is hereby granted, free of charge" in text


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
    test_variant_exact_and_gate_clean()
    test_sentence_counts()
    test_variant_mode_prints_without_writing()
    test_license_present()
    test_main_writes_exact_file()
    print("all checks passed")
