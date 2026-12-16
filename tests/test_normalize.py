"""Tests de src/normalize.py. Lancer : python -m pytest tests/"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from normalize import extract_elements, normalize, value_in_text  # noqa: E402


def test_nombres_en_chiffres_prononces():
    assert normalize("Climb flight level 340.") == "climb flight level three four zero"
    assert normalize("Contact Praha 133.390.") == "contact praha one three three decimal three nine zero"
    assert normalize("squawk 7-4-2-1") == "squawk seven four two one"
    assert normalize("EZ4, Niner 6") == "ez four nine six"


def test_variantes_oaci_et_mots_nombres():
    assert normalize("heading tree fife zero") == "heading three five zero"
    assert normalize("descend four thousand feet") == "descend four zero zero zero feet"
    assert normalize("speed two fifty") == "speed two five zero"
    assert normalize("speed two twenty five") == "speed two two five"
    assert normalize("Alpha X-ray") == "alfa xray"


def test_reference_et_whisper_donnent_la_meme_forme():
    assert normalize("csa four alpha bravo climb flight level three four zero") == \
        normalize("CSA 4 Alpha Bravo, climb flight level 340.")


def test_extraction():
    e = extract_elements(normalize("CSA 4AB, climb flight level 340, turn left heading 210"))
    assert e["NIVEAU"] == ["three four zero"]
    assert e["CAP"] == ["left two one zero"]
    e = extract_elements(normalize("squawk 4152 qnh 1013 contact radar 127.125 runway 24 left cleared to land"))
    assert e["TRANSPONDEUR"] == ["four one five two"]
    assert e["QNH"] == ["one zero one three"]
    assert e["FRÉQUENCE"] == ["one two seven one two five"]
    assert e["PISTE"] == ["two four left"]
    assert extract_elements("proceed direct to victor lima mike follow")["ROUTE"] == ["victor lima mike"]
    assert "VITESSE" not in extract_elements("wind one one zero five knots")


def test_value_in_text():
    assert value_in_text("NIVEAU", "three four zero", "descending three four zero csa")
    assert not value_in_text("NIVEAU", "three four zero", "descending four three zero csa")
    assert value_in_text("CAP", "left two one zero", "heading two one zero csa") == "SANS_SENS"
    assert value_in_text("CAP", "left two one zero", "left two one zero csa") is True
    assert value_in_text("FRÉQUENCE", "one two zero five five zero", "two zero five five zero bye")
    assert value_in_text("NIVEAU", "four zero zero zero", "descending four thousand")
