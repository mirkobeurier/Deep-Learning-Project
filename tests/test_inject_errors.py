"""Tests de src/inject_errors.py. Lancer : python -m pytest tests/"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from inject_errors import digit_changed_level, find_value, replace_digit  # noqa: E402


def test_find_value_formats():
    assert find_value("Climb flight level 340, Germania 8970.", "340") == [(19, 22, "num")]
    assert find_value("Down level 290127125", "290") == []          # suite trop longue : ambigu
    assert len(find_value("for a low one three zero with", "130")) == 1
    assert len(find_value("level 3-4-0 csa", "340")) == 1


def test_replace_digit_garde_le_format():
    assert replace_digit("340", "num", 0, "two") == "240"
    assert replace_digit("3-4-0", "num", 1, "eight") == "3-8-0"
    assert replace_digit("Three four zero", "word", 0, "two") == "Two four zero"


def test_paire_modifiee():
    row = {"clearance_ref": "csa one two climb flight level three four zero",
           "readback_ref": "climb flight level three four zero csa one two",
           "readback_whisper": "Climb flight level 340, CSA 12."}
    out = digit_changed_level(row, random.Random(0))
    old, new = out["_change"]
    assert old == "three four zero" and new != old and new.endswith("zero")
    assert new in out["readback_ref"]
    assert out["readback_whisper"].startswith("Climb flight level ") and "340" not in out["readback_whisper"]


def test_whisper_sans_la_valeur_est_ignore():
    row = {"clearance_ref": "csa one two climb flight level three four zero",
           "readback_ref": "climb flight level three four zero csa one two",
           "readback_whisper": "Thank you."}
    assert digit_changed_level(row, random.Random(0)) is None
