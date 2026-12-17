"""Tests du générateur (src/inject_errors.py et src/error_types.py). Lancer : python -m pytest tests/"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from error_types import (chiffre_change, find_value, indicatif_proche, inversion, omission,  # noqa: E402
                         sens_inverse, set_digit, wilco)
from inject_errors import VERSIONS, build  # noqa: E402

ROW = {"pair_id": "rb-1", "split": "train", "source": "corpus", "status": "CORRECT", "elements": [],
       "clearance_ref": "csa one two alfa bravo turn left heading two one zero climb flight level three four zero",
       "clearance_whisper": "CSA 12 Alpha Bravo, turn left heading 210, climb flight level 340.",
       "readback_ref": "left heading two one zero climb flight level three four zero csa one two alfa bravo",
       "readback_whisper": "Left heading 210, climb flight level 340, CSA 12 Alpha Bravo."}
R = lambda: random.Random(0)  # noqa: E731


def test_find_value_formats():
    assert find_value("Climb flight level 340, Germania 8970.", "340") == [(19, 22, "num")]
    assert find_value("Down level 290127125", "290") == []          # suite trop longue : ambigu
    assert len(find_value("for a low one three zero with", "130")) == 1
    assert len(find_value("contact 133.410 bye", "133410", decimal=True)) == 1
    assert len(find_value("one three three decimal four one zero", "133410", decimal=True)) == 1


def test_set_digit_garde_le_format():
    assert set_digit("340", "num", 0, "2") == "240"
    assert set_digit("3-4-0", "num", 1, "8") == "3-8-0"
    assert set_digit("Three four zero", "word", 0, "2") == "Two four zero"


def test_chiffre_change_et_inversion_plausibles():
    for fn in (chiffre_change, inversion):
        mods = fn(ROW, R())
        assert mods and all(m["status"] == "ERREUR" for m in mods)
        for m in mods:
            assert m["readback_ref"] != ROW["readback_ref"] and m["readback_whisper"] != ROW["readback_whisper"]
            assert "Left heading" in m["readback_whisper"] or m["elements"] == ["CAP"]
    inv = {m["elements"][0]: m for m in inversion(ROW, R())}
    assert "four three zero" in inv["NIVEAU"]["readback_ref"] and "430" in inv["NIVEAU"]["readback_whisper"]


def test_sens_inverse_omission_wilco_indicatif():
    m = sens_inverse(ROW, R())[0]
    assert m["readback_whisper"].startswith("Right heading 210") and m["elements"] == ["CAP"]
    om = {m["elements"][0]: m for m in omission(ROW, R())}
    assert "340" not in om["NIVEAU"]["readback_whisper"] and om["NIVEAU"]["status"] == "INCOMPLET"
    assert om["NIVEAU"]["readback_whisper"].endswith(".")                # pas de trace du générateur
    w = wilco(ROW, R())[0]
    assert w["status"] == "INCOMPLET" and set(w["elements"]) == {"CAP", "NIVEAU"}
    ind = indicatif_proche(ROW, R())
    assert ind and all(m["elements"] == ["INDICATIF"] for m in ind)


def test_whisper_sans_la_valeur_est_ignore():
    row = dict(ROW, readback_whisper="Thank you.")
    assert chiffre_change(row, R()) == [] and inversion(row, R()) == [] and omission(row, R()) == []


def test_v1_incluse_dans_v2():
    """Ajouter des types d'erreurs ne change pas les erreurs de la V1 (graine propre à chaque type)."""
    key = lambda x: (x[0]["parent_pair_id"], x[0]["readback_ref"], x[0]["readback_whisper"])  # noqa: E731
    v1 = {key(x) for x in build([ROW], VERSIONS[1], 13)}
    v2 = {key(x) for x in build([ROW], VERSIONS[2], 13)}
    assert v1 and v1 <= v2
