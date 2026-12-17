"""Types d'erreurs de la version 2 du générateur (section 5.1 du sujet).

Activés seulement par `python src/inject_errors.py --version 2`. Sans option, le générateur produit
exactement la V1 (chiffre changé dans un NIVEAU), sur laquelle on entraîne la première chaîne complète.

Chaque type est une fonction (row, rng) -> liste de modifications. Une modification est un dict avec
les nouveaux readback_ref / readback_whisper, le statut, les éléments, le type d'erreur et une
description lisible pour le rapport. Les règles du sujet sont les mêmes qu'en V1 :
  - seul le collationnement est modifié, à l'identique en référence et en Whisper ;
  - la valeur est réécrite au format de Whisper ; si Whisper ne l'a pas écrite (ou de façon ambiguë),
    la paire est laissée de côté pour ce type ;
  - valeurs plausibles (caps 005-360, niveaux par pas de 10, transpondeur en octal, QNH 950-1050 hPa,
    fréquences 118,000-136,975 MHz).

Types :
  chiffre_change   un chiffre remplacé par un chiffre proche à l'oreille       ERREUR
  inversion        deux chiffres voisins inversés ("three four zero" -> "four three zero")  ERREUR
  sens_inverse     "left" <-> "right" (sens du virage ou côté de piste)        ERREUR
  confusion        la valeur d'un cap collationnée comme un niveau, ou l'inverse  ERREUR
  indicatif_proche un chiffre de l'indicatif changé, ou deux lettres inversées  ERREUR (INDICATIF)
  omission         un élément retiré du collationnement                         INCOMPLET
  wilco            tout le collationnement remplacé par "wilco/roger" + indicatif  INCOMPLET
  accuse_simple    "roger" + indicatif après une clairance sans élément à collationner  CORRECT
"""
import re

from normalize import DIGITS, extract_elements, heading_digits, normalize

CONFUSABLE = {
    "zero": ["four", "eight"], "one": ["nine", "seven"], "two": ["three", "seven"],
    "three": ["two", "eight"], "four": ["zero", "five"], "five": ["nine", "four"],
    "six": ["seven", "eight"], "seven": ["one", "six"], "eight": ["three", "six"],
    "nine": ["five", "one"],
}
WORD_DIGIT = {w: str(i) for i, w in enumerate(DIGITS)} | {"niner": "9", "tree": "3", "fife": "5", "fower": "4"}
_W = "|".join(WORD_DIGIT)
_WORD_RUN = re.compile(rf"\b(?:{_W})(?:[\s,-]+(?:(?:decimal|point)[\s,-]+)?(?:{_W}))*\b", re.IGNORECASE)
_NUM_RUN = re.compile(r"(?<![\d.])\d+(?:-\d+)*(?![\d.])")
_NUM_RUN_DEC = re.compile(r"(?<![\d.])\d+(?:[.-]\d+)*(?![\d.])")   # fréquences : "133.410", "133-410"

NATO = {"alfa", "alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel", "india", "juliett",
        "juliet", "kilo", "lima", "mike", "november", "oscar", "papa", "quebec", "romeo", "sierra", "tango",
        "uniform", "victor", "whiskey", "xray", "x-ray", "yankee", "zulu"}

# Mot-clé qui précède la valeur, pour l'omission et la confusion (référence et Whisper).
KEYWORDS = {
    "NIVEAU": r"(?:(?:climb(?:ing)?|descend(?:ing)?|down)\W+)?(?:(?:to\W+)?(?:flight\W+level|level|fl)\W+)?",
    "CAP": r"(?:turn(?:ing)?\W+)?(?:(?:left|right)\W+)?heading\W+",
    "VITESSE": r"(?:(?:reduce|reducing|increase|maintain)\W+)?(?:speed\W+)?",
    "TRANSPONDEUR": r"(?:squawk(?:ing)?\W*)?",
    "QNH": r"(?:qnh\W*|altimeter\W+)?",
    "FRÉQUENCE": r"(?:(?:contact|monitor)\W+(?:[a-z]+\W+)?)?",
    "PISTE": r"(?:runway\W+)?",
}


# ---------------------------------------------------------------------------------------------
# Plausibilité et positions modifiables, par élément
# ---------------------------------------------------------------------------------------------

def _plausible(elem, d):
    n = int(d)
    if elem == "NIVEAU":
        return len(d) in (2, 3) and d.endswith("0") and 10 <= n <= 460 and d[0] != "0"
    if elem == "CAP":
        return len(d) == 3 and 5 <= n <= 360 and d[-1] in "05"
    if elem == "VITESSE":
        return len(d) == 3 and 120 <= n <= 350 and d[-1] in "05" and d[0] != "0"
    if elem == "TRANSPONDEUR":
        return len(d) == 4 and all(c in "01234567" for c in d) and d not in ("7500", "7600", "7700")
    if elem == "QNH":
        return (len(d) == 4 and 950 <= n <= 1050) or (len(d) == 3 and 950 <= n <= 999)
    if elem == "FRÉQUENCE":
        return 4 <= len(d) <= 6 and 118 <= int(d[:3]) <= 136 and (len(d) < 6 or d[-2:] in ("00", "25", "50", "75", "05", "10", "15", "30", "35", "40", "55", "60", "65", "80", "85", "90"))
    if elem == "PISTE":
        return len(d) == 2 and 1 <= n <= 36
    return False


def _mutable(elem, d):
    """Positions de chiffres qu'on peut toucher sans rendre la valeur absurde."""
    if elem == "NIVEAU":
        return list(range(len(d) - 1))           # le dernier chiffre d'un niveau de vol reste 0
    if elem in ("CAP", "VITESSE"):
        return [0, 1]
    if elem == "TRANSPONDEUR":
        return [0, 1, 2, 3]
    if elem == "QNH":
        return [len(d) - 2, len(d) - 1]
    if elem == "FRÉQUENCE":
        return list(range(2, min(len(d), 5)))    # on garde "1 1", "1 2" ou "1 3" en tête
    if elem == "PISTE":
        return [0, 1]
    return []


def _digits_of(value):
    return "".join(WORD_DIGIT[w] for w in heading_digits(value).split() if w in WORD_DIGIT)


# ---------------------------------------------------------------------------------------------
# Repérer et réécrire une valeur dans un texte brut, à son format
# ---------------------------------------------------------------------------------------------

def find_value(text, digits, decimal=False):
    """Occurrences (start, end, kind) de la suite de chiffres `digits` dans `text`, au format du texte."""
    hits = []
    num_re = _NUM_RUN_DEC if decimal else _NUM_RUN
    for m in num_re.finditer(text):
        if re.sub(r"\D", "", m.group(0)) == digits:
            hits.append((m.start(), m.end(), "num"))
    for m in _WORD_RUN.finditer(text):
        if not decimal and re.search(r"decimal|point", m.group(0), re.IGNORECASE):
            continue
        words = re.findall(_W, m.group(0), flags=re.IGNORECASE)
        if "".join(WORD_DIGIT[w.lower()] for w in words) == digits:
            hits.append((m.start(), m.end(), "word"))
    return hits


def set_digit(span, kind, pos, digit):
    """Met le chiffre `digit` (caractère '0'..'9') à la position `pos` de la valeur, sans changer le format."""
    if kind == "num":
        idx = [i for i, c in enumerate(span) if c.isdigit()][pos]
        return span[:idx] + digit + span[idx + 1:]
    m = list(re.finditer(_W, span, flags=re.IGNORECASE))[pos]
    new, old = DIGITS[int(digit)], m.group(0)
    new = new.upper() if old.isupper() else new.capitalize() if old[0].isupper() else new
    return span[:m.start()] + new + span[m.end():]


def _rewrite(text, hit, new_digits, old_digits):
    s, e, kind = hit
    span = text[s:e]
    for pos, (a, b) in enumerate(zip(old_digits, new_digits)):
        if a != b:
            span = set_digit(span, kind, pos, b)
    return text[:s] + span + text[e:]


def _locate(row, elem, digits):
    """La valeur dans le collationnement de référence et dans celui de Whisper (une seule fois chacun)."""
    dec = elem == "FRÉQUENCE"
    ref = find_value(row["readback_ref"], digits, dec)
    if not ref and elem == "NIVEAU":                 # "level two nine zero one two seven..." (collé à une fréquence)
        words = " ".join(DIGITS[int(c)] for c in digits)
        m = re.search(rf"\blevel ({words})\b", row["readback_ref"])
        ref = [(m.start(1), m.end(1), "word")] if m else []
    wh = find_value(row["readback_whisper"], digits, dec)
    if len(ref) == 1 and len(wh) == 1:
        return ref[0], wh[0]
    return None


def _clean(text, original):
    """Recolle le texte après suppression, sans laisser de trace du générateur (", ," ou point final perdu)."""
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"\s+([,.?!])", r"\1", text)
    text = re.sub(r"([,.])(?:\s*[,.])+", r"\1", text)
    text = text.strip(" ,-").lstrip(".").strip()
    if text and text[0].islower() and original[:1].isupper():
        text = text[0].upper() + text[1:]
    end = original.rstrip()[-1:]
    if end in ".?!" and not text.endswith(end):
        text = text.rstrip(",") + end
    elif end not in ".?!":
        text = text.rstrip(".,")
    return text


def _clearance_elements(row):
    return extract_elements(normalize(row["clearance_ref"]))


def _mod(row, ref, wh, status, elements, error_type, desc):
    return {"readback_ref": ref, "readback_whisper": wh, "status": status, "elements": elements,
            "error_type": error_type, "desc": desc}


# ---------------------------------------------------------------------------------------------
# Les types d'erreurs
# ---------------------------------------------------------------------------------------------

DIGIT_ELEMENTS = ["NIVEAU", "CAP", "VITESSE", "TRANSPONDEUR", "QNH", "FRÉQUENCE"]


def chiffre_change(row, rng):
    out = []
    for elem, values in _clearance_elements(row).items():
        if elem not in DIGIT_ELEMENTS:
            continue
        for value in values:
            d = _digits_of(value)
            if not _plausible(elem, d) or not (loc := _locate(row, elem, d)):
                continue
            positions = _mutable(elem, d)
            rng.shuffle(positions)
            for pos in positions:
                old = DIGITS[int(d[pos])]
                choices = [c for c in CONFUSABLE[old] if elem != "TRANSPONDEUR" or DIGITS.index(c) <= 7]
                new = next((str(DIGITS.index(c)) for c in choices
                            if _plausible(elem, d[:pos] + str(DIGITS.index(c)) + d[pos + 1:])), None)
                if new is None:
                    continue
                nd = d[:pos] + new + d[pos + 1:]
                out.append(_mod(row, _rewrite(row["readback_ref"], loc[0], nd, d),
                                _rewrite(row["readback_whisper"], loc[1], nd, d),
                                "ERREUR", [elem], "chiffre_change", f"{elem} {d} → {nd}"))
                break
    return out


def inversion(row, rng):
    out = []
    for elem, values in _clearance_elements(row).items():
        if elem not in DIGIT_ELEMENTS + ["PISTE"]:
            continue
        for value in values:
            d = _digits_of(value)
            if not _plausible(elem, d) or not (loc := _locate(row, elem, d)):
                continue
            mut = _mutable(elem, d)
            pairs = [(i, i + 1) for i in mut if i + 1 in mut and d[i] != d[i + 1]]
            rng.shuffle(pairs)
            for i, j in pairs:
                nd = d[:i] + d[j] + d[i] + d[j + 1:]
                if not _plausible(elem, nd):
                    continue
                out.append(_mod(row, _rewrite(row["readback_ref"], loc[0], nd, d),
                                _rewrite(row["readback_whisper"], loc[1], nd, d),
                                "ERREUR", [elem], "inversion", f"{elem} {d} → {nd}"))
                break
    return out


def sens_inverse(row, rng):
    out = []
    for elem in ("CAP", "PISTE"):
        for value in _clearance_elements(row).get(elem, []):
            side = next((w for w in value.split() if w in ("left", "right")), None)
            if not side:
                continue
            other = "right" if side == "left" else "left"
            pat = re.compile(rf"\b{side}\b", re.IGNORECASE)
            ref_hits, wh_hits = list(pat.finditer(row["readback_ref"])), list(pat.finditer(row["readback_whisper"]))
            if len(ref_hits) != 1 or len(wh_hits) != 1:
                continue

            def swap(text, m):
                w = m.group(0)
                o = other.upper() if w.isupper() else other.capitalize() if w[0].isupper() else other
                return text[:m.start()] + o + text[m.end():]
            out.append(_mod(row, swap(row["readback_ref"], ref_hits[0]), swap(row["readback_whisper"], wh_hits[0]),
                            "ERREUR", [elem], "sens_inverse", f"{elem} {side} → {other}"))
    return out


def confusion(row, rng):
    """Cap collationné comme un niveau (ou l'inverse) : seul l'élément de la clairance est en défaut."""
    out = []
    swaps = {"CAP": (r"heading", {"ref": "flight level", "wh": "flight level"}),
             "NIVEAU": (r"(?:flight\W+level|level)", {"ref": "heading", "wh": "heading"})}
    for elem, (kw, repl) in swaps.items():
        for value in _clearance_elements(row).get(elem, []):
            d = _digits_of(value)
            if len(d) != 3 or not (loc := _locate(row, elem, d)):
                continue
            new = {}
            for key, field, hit in (("ref", "readback_ref", loc[0]), ("wh", "readback_whisper", loc[1])):
                text = row[field]
                m = re.search(rf"\b({kw})\W+$", text[:hit[0]], re.IGNORECASE)
                if not m:
                    break
                word = repl[key]
                word = word.title() if m.group(1)[0].isupper() else word
                new[field] = text[:m.start(1)] + word + text[m.end(1):]
            else:
                out.append(_mod(row, new["readback_ref"], new["readback_whisper"], "ERREUR", [elem], "confusion",
                                f"{elem} {d} répété comme {repl['ref']}"))
    return out


def _callsign(row):
    cs = extract_elements(normalize(row["readback_ref"])).get("INDICATIF")
    return cs[0] if cs else None


def indicatif_proche(row, rng):
    out = []
    cs = _callsign(row)
    if not cs:
        return out
    words = cs.split()
    digits = "".join(WORD_DIGIT[w] for w in words if w in WORD_DIGIT)
    # (a) un chiffre de l'indicatif changé
    if len(digits) >= 2 and (loc := _locate(row, "INDICATIF", digits)):
        pos = rng.randrange(len(digits))
        new = str(DIGITS.index(rng.choice(CONFUSABLE[DIGITS[int(digits[pos])]])))
        nd = digits[:pos] + new + digits[pos + 1:]
        out.append(_mod(row, _rewrite(row["readback_ref"], loc[0], nd, digits),
                        _rewrite(row["readback_whisper"], loc[1], nd, digits),
                        "ERREUR", ["INDICATIF"], "indicatif_proche", f"indicatif {digits} → {nd}"))
    # (b) deux lettres de l'alphabet OACI voisines inversées ("four alfa bravo" -> "four bravo alfa")
    for a, b in zip(words, words[1:]):
        if a in NATO and b in NATO and a != b:
            rx = lambda x, y: re.compile(rf"\b({x})(\W+)({y})\b", re.IGNORECASE)
            alt = {"alfa": "alfa|alpha", "juliett": "juliett|juliet", "xray": "xray|x-ray"}
            r_ref = list(rx(a, b).finditer(row["readback_ref"]))
            r_wh = list(rx(alt.get(a, a), alt.get(b, b)).finditer(row["readback_whisper"]))
            if len(r_ref) == 1 and len(r_wh) == 1:
                sw = lambda t, m: t[:m.start()] + m.group(3) + m.group(2) + m.group(1) + t[m.end():]
                out.append(_mod(row, sw(row["readback_ref"], r_ref[0]), sw(row["readback_whisper"], r_wh[0]),
                                "ERREUR", ["INDICATIF"], "indicatif_proche", f"indicatif {a} {b} → {b} {a}"))
            break
    return out


def omission(row, rng):
    out = []
    for elem, values in _clearance_elements(row).items():
        if elem not in KEYWORDS:
            continue
        for value in values:
            d = _digits_of(value)
            if not d or not (loc := _locate(row, elem, d)):
                continue
            new = {}
            for field, (s, e, _) in (("readback_ref", loc[0]), ("readback_whisper", loc[1])):
                text = row[field]
                m = re.search(rf"{KEYWORDS[elem]}$", text[:s], re.IGNORECASE)
                start = m.start() if m else s
                new[field] = _clean(text[:start] + " " + text[e:], text)
            if len(normalize(new["readback_ref"]).split()) < 2 or not new["readback_whisper"]:
                continue
            out.append(_mod(row, new["readback_ref"], new["readback_whisper"], "INCOMPLET", [elem], "omission",
                            f"{elem} {d} retiré"))
    return out


def _whisper_callsign(row):
    """L'indicatif tel que Whisper l'a écrit dans le collationnement ("Germania 8970"), ou None."""
    cs = _callsign(row)
    if not cs:
        return None, None
    digits = "".join(WORD_DIGIT[w] for w in cs.split() if w in WORD_DIGIT)
    if len(digits) < 2:
        return None, None
    hits = find_value(row["readback_whisper"], digits)
    if len(hits) != 1:
        return None, None
    s, e, _ = hits[0]
    before = re.search(r"([A-Za-z][\w-]*)[\s,]*$", row["readback_whisper"][:s])
    return cs, (before.group(1) + " " if before else "") + row["readback_whisper"][s:e]


def wilco(row, rng):
    elems = sorted(e for e in _clearance_elements(row) if e != "INDICATIF")
    if not elems:
        return []
    cs, wcs = _whisper_callsign(row)
    if not cs:
        return []
    word = rng.choice(["wilco", "roger"])
    return [_mod(row, f"{word} {cs}", f"{word.capitalize()}, {wcs}.", "INCOMPLET", elems, "wilco",
                 f"collationnement remplacé par « {word} » + indicatif")]


_NOTHING_TO_READ_BACK = re.compile(r"radar contact|report|traffic|good (?:day|bye|morning|evening)|expect|identified")


def accuse_simple(row, rng):
    """Piège CORRECT : « roger » + indicatif suffit après une clairance sans élément à collationner."""
    ce = _clearance_elements(row)
    if any(e != "INDICATIF" for e in ce) or not _NOTHING_TO_READ_BACK.search(row["clearance_ref"]):
        return []
    if re.search(r"\b(?:runway|cleared|squawk|heading|level|contact|direct|speed|climb|descend)\b", row["clearance_ref"]):
        return []
    cs, wcs = _whisper_callsign(row)
    if not cs:
        return []
    word = rng.choice(["roger", "wilco"])
    return [_mod(row, f"{word} {cs}", f"{word.capitalize()}, {wcs}.", "CORRECT", [], "accuse_simple",
                 f"« {word} » + indicatif après une clairance sans élément")]


V2_TYPES = {"chiffre_change": chiffre_change, "inversion": inversion, "sens_inverse": sens_inverse,
            "confusion": confusion, "indicatif_proche": indicatif_proche, "omission": omission,
            "wilco": wilco, "accuse_simple": accuse_simple}
