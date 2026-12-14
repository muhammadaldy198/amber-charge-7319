import re
import tempfile
from pathlib import Path

import main


def test_length_chars():
    assert 1 <= len(main.LINE.encode("utf-8")) <= 200
    assert 1 <= len(main.LINE) <= 200


def test_word_count():
    assert len(main.LINE.split()) <= 25


def test_contains_three_percent():
    assert "3%" in main.LINE


def test_single_sentence():
    # Exactly one sentence terminator, at the end.
    assert re.search(r"[.!?]$", main.LINE)
    assert len(re.findall(r"[.!?](\s|$)", main.LINE)) == 1
    assert "\n" not in main.LINE


def test_writes_entry():
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "out" / "entry.txt"
        returned = main.write_entry(target)
        assert returned == main.LINE
        assert target.read_text(encoding="utf-8").strip() == main.LINE


if __name__ == "__main__":
    tests = [f for n, f in sorted(globals().items()) if n.startswith("test_")]
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
    print(f"{len(tests)} passed")
