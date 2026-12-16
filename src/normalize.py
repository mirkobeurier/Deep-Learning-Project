"""Normalisation des transcriptions et extraction des éléments à collationner.

Deux fonctions, partagées par le générateur d'erreurs, la baseline à règles et l'évaluation :

    normalize(text)          -> texte canonique (section 6.1 du sujet)
    extract_elements(text)   -> {élément: [valeurs]} sur un texte normalisé

Forme canonique choisie :
    - minuscules, sans ponctuation ;
    - chaque nombre écrit chiffre par chiffre en toutes lettres : "340" -> "three four zero",
      "133.390" -> "one three three decimal three nine zero" ;
    - "four thousand" -> "four zero zero zero", "two fifty" -> "two five zero" ;
    - variantes OACI ramenées à la forme courante : niner -> nine, tree -> three, fife -> five,
      fower -> four, alpha -> alfa, x-ray -> xray, juliet -> juliett.

Exemple :
    >>> normalize("Contact Praha 133.390.")
    'contact praha one three three decimal three nine zero'
    >>> extract_elements(normalize("CSA 4AB, climb flight level 340, turn left heading 210"))
    {'NIVEAU': ['three four zero'], 'CAP': ['left two one zero'], 'INDICATIF': ['csa four ab']}
"""
import re

ELEMENTS = ["INDICATIF", "NIVEAU", "CAP", "VITESSE", "ROUTE", "PISTE", "TRANSPONDEUR", "QNH", "FRÉQUENCE"]

DIGITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
DIGIT_SET = set(DIGITS)
TENS = {"ten": "one zero", "twenty": "two zero", "thirty": "three zero", "forty": "four zero",
        "fifty": "five zero", "sixty": "six zero", "seventy": "seven zero", "eighty": "eight zero",
        "ninety": "nine zero"}
TEENS = {"eleven": "one one", "twelve": "one two", "thirteen": "one three", "fourteen": "one four",
         "fifteen": "one five", "sixteen": "one six", "seventeen": "one seven", "eighteen": "one eight",
         "nineteen": "one nine"}
ICAO_VARIANTS = {"niner": "nine", "tree": "three", "fife": "five", "fower": "four", "wun": "one",
                 "too": "two", "alpha": "alfa", "juliet": "juliett", "x-ray": "xray", "x ray": "xray",
                 "okay": "ok", "q n h": "qnh", "fl": "flight level"}

D = r"(?:zero|one|two|three|four|five|six|seven|eight|nine)"   # un chiffre en toutes lettres


def _spell_number(m):
    """'133.390' -> 'one three three decimal three nine zero' ; '4000' -> 'four zero zero zero'."""
    s = m.group(0)
    parts = re.split(r"[.,]", s, maxsplit=1)
    out = " ".join(DIGITS[int(c)] for c in parts[0])
    if len(parts) == 2 and parts[1]:
        out += " decimal " + " ".join(DIGITS[int(c)] for c in parts[1])
    return f" {out} "


def normalize(text):
    """Met une transcription (référence ou Whisper) sous forme canonique."""
    if not text:
        return ""
    t = text.lower()
    t = t.replace("x-ray", "xray")
    t = re.sub(r"(?<=\d)[-–](?=\d)", " ", t)              # "1-2-3" -> "1 2 3"
    t = re.sub(r"(?<=\d),(?=\d{3}\b)", "", t)             # "4,000" -> "4000"
    t = re.sub(r"(?<=[a-z])(?=\d)|(?<=\d)(?=[a-z])", " ", t)  # "ez4" -> "ez 4", "615xj" -> "615 xj"
    t = re.sub(r"\d+(?:[.,]\d+)?", _spell_number, t)
    t = re.sub(r"[^a-z' ]+", " ", t)                       # ponctuation -> espace
    t = t.replace("'", "")
    t = " " + re.sub(r"\s+", " ", t).strip() + " "
    for k, v in ICAO_VARIANTS.items():
        t = t.replace(f" {k} ", f" {v} ")
    words, toks, i = [], t.split(), 0
    while i < len(toks):
        w = toks[i]
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        if w in TEENS:
            words.append(TEENS[w])
        elif w in TENS and nxt in DIGIT_SET and nxt != "zero":   # "twenty five" -> "two five"
            words.append(TENS[w].split()[0] + " " + nxt)
            i += 1
        elif w in TENS:
            words.append(TENS[w])
        else:
            words.append(w)
        i += 1
    t = " " + " ".join(words) + " "
    # "four thousand" -> "four zero zero zero", "five hundred" -> "five zero zero"
    t = re.sub(rf" ({D}) thousand ({D}) hundred ", r" \1 \2 zero zero ", t)
    t = re.sub(rf" ({D}) thousand ", r" \1 zero zero zero ", t)
    t = re.sub(rf" ({D}) hundred ", r" \1 zero zero ", t)
    return re.sub(r"\s+", " ", t).strip()


# ---------------------------------------------------------------------------------------------
# Extraction des éléments
# ---------------------------------------------------------------------------------------------

AIRLINES = ["csa", "lufthansa", "hansa", "air france", "austrian", "sky travel", "wizz", "wizzair",
            "lot", "easy", "easyjet", "ryanair", "ryan air", "turkish", "klm", "swiss", "germania",
            "cimber", "quality", "aero flot", "aeroflot", "shuttle", "berlin", "jobair", "beline",
            "bline", "beair", "emirates", "thai", "speedbird", "central charter", "aerosvit",
            "travel service", "smartwings", "condor", "eurowings", "brussels", "finnair", "scandinavian",
            "norshuttle", "nor shuttle", "united", "delta", "american", "qatar", "tarom", "malev",
            "air berlin", "rapet", "al", "el al", "cargo", "silver arrows", "skytravel"]
NATO = ["alfa", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel", "india", "juliett",
        "kilo", "lima", "mike", "november", "oscar", "papa", "quebec", "romeo", "sierra", "tango",
        "uniform", "victor", "whiskey", "xray", "yankee", "zulu"]
_CS_TOKEN = rf"(?:{D}|{'|'.join(NATO)}|[a-z]{{1,2}})"
_AIRLINE_RE = "|".join(sorted((re.escape(a) for a in AIRLINES), key=len, reverse=True))

# Chaque motif capture la valeur dans le groupe nommé "v". Les motifs sont appliqués au texte normalisé.
PATTERNS = {
    "NIVEAU": [
        rf"\b(?:flight level|level)(?: to)? (?P<v>{D} {D} {D}|{D} {D})\b",
        rf"\b(?:climb|descend|climbing|descending|maintain|maintaining)(?: to)?(?: altitude)? (?P<v>{D}(?: {D}){{2,4}}) feet\b",
        rf"\b(?P<v>{D}(?: {D}){{2,4}}) feet\b",
        rf"\b(?:climb|descend|climbing|descending)(?: to)?(?: altitude)? (?P<v>{D} zero zero zero|{D} {D} {D})\b",
    ],
    "CAP": [
        rf"\b(?:turn )?(?P<v>(?:(?:left|right) )?)heading (?P<h>{D} {D} {D})\b",
    ],
    "VITESSE": [
        rf"\bspeed (?P<v>{D} {D} {D}|{D} {D})\b",
        rf"(?<!degrees )\b(?P<v>{D} {D} {D}) knots\b",
        rf"\bmach (?:point |decimal )?(?P<v>{D} {D}|{D})\b",
    ],
    "ROUTE": [
        rf"\b(?:direct|proceed direct|proceed|cleared via|via|direct to|proceed to|routing)(?: to)? (?P<v>(?:{'|'.join(NATO)})(?: (?:{'|'.join(NATO)})){{0,4}}|(?!{D}\b)[a-z]{{3,}}(?: (?:{D})(?: (?:{'|'.join(NATO)}))?)?)\b",
    ],
    "PISTE": [
        rf"\brunway (?P<v>{D} {D}(?: (?:left|right|center))?|{D}(?: (?:left|right|center))?)\b",
    ],
    "TRANSPONDEUR": [
        rf"\bsquawk(?:ing)? (?P<v>{D} {D} {D} {D})\b",
    ],
    "QNH": [
        rf"\b(?:qnh|altimeter) (?P<v>{D} {D} {D} {D}|{D} {D} {D})\b",
    ],
    "FRÉQUENCE": [
        rf"\b(?P<v>one (?:one|two|three) {D} decimal {D}(?: {D}){{0,2}})\b",
        rf"\b(?:contact|monitor|frequency)(?: [a-z]+){{0,2}} (?P<v>one (?:one|two|three) {D}(?: {D}){{2,3}})\b",
        rf"^(?P<v>one (?:one|two|three) {D}(?: {D}){{2,3}})\b",
    ],
}
_COMPILED = {k: [re.compile(p) for p in ps] for k, ps in PATTERNS.items()}
_CALLSIGN = re.compile(rf"\b(?P<v>(?:{_AIRLINE_RE})(?: {_CS_TOKEN}){{1,5}})\b")
_ROUTE_STOP = {"to", "the", "and", "for", "of", "on", "at", "level", "flight", "runway", "heading",
               "climb", "descend", "contact", "speed", "squawk", "good", "bye", "thank", "thanks",
               "you", "now", "please", "when", "ready", "after", "then", "via"}


def _canon_frequency(v):
    """'one three three decimal three nine zero' et 'one three three three nine zero' -> même clé."""
    return v.replace(" decimal", "")


def extract_elements(text):
    """Renvoie {élément: [valeurs]} trouvées dans un texte NORMALISÉ.

    Les valeurs gardent la forme canonique ("three four zero"). Pour CAP, la valeur inclut le sens
    du virage s'il est donné ("left two one zero"). Pour FRÉQUENCE, le mot "decimal" est retiré pour
    que la forme abrégée du pilote se compare à celle du contrôleur.
    """
    found = {}
    for elem, regexes in _COMPILED.items():
        vals = []
        for rx in regexes:
            for m in rx.finditer(text):
                if elem == "CAP":
                    v = (m.group("v") + m.group("h")).strip()
                else:
                    v = m.group("v").strip()
                if elem == "VITESSE" and "wind" in text[max(0, m.start() - 40):m.start()]:
                    continue                # "wind one one zero five knots" n'est pas une vitesse
                if elem == "FRÉQUENCE":
                    v = _canon_frequency(v)
                if elem == "ROUTE":
                    v = " ".join(w for w in v.split() if w not in _ROUTE_STOP)
                    if not v:
                        continue
                if v not in vals and not any(v in x for x in vals):
                    vals.append(v)
            if vals and elem in ("NIVEAU", "VITESSE"):
                break                       # le premier motif qui trouve l'emporte (évite les doublons)
        if vals:
            found[elem] = vals
    cs = [m.group("v") for m in _CALLSIGN.finditer(text)]
    if cs:
        found["INDICATIF"] = cs
    return found


def value_in_text(elem, value, text):
    """La valeur `value` (extraite de la clairance) est-elle répétée dans `text` (collationnement
    normalisé) ? Les pilotes omettent souvent le mot-clé ("descending three four zero"), donc on
    cherche la suite de chiffres n'importe où, pas seulement après un mot-clé.

    Renvoie True, False, ou "SANS_SENS" pour un cap répété sans le sens du virage (INCOMPLET).
    """
    t = f" {text.replace(' decimal', '')} "
    if elem == "CAP":
        digits = heading_digits(value)
        if f" {digits} " not in t:
            return False
        side = value.split()[0] if value.split()[0] in ("left", "right") else None
        return True if side is None or side in t.split() else "SANS_SENS"
    if elem == "FRÉQUENCE":
        v = value.split()
        variants = {value, " ".join(v[1:])}                       # "two zero five five zero" pour 120.550
        while v and v[-1] == "zero" and len(v) > 4:                 # "one three three three nine" pour 133.390
            v = v[:-1]
            variants.add(" ".join(v))
        return any(f" {x} " in t for x in variants)
    if elem == "NIVEAU" and value.endswith("zero zero zero"):
        return f" {value} " in t or f" {value.split()[0]} thousand " in t
    return f" {value} " in t


def heading_digits(v):
    """'left two one zero' -> 'two one zero' (pour comparer sans le sens du virage)."""
    return re.sub(r"^(left|right) ", "", v)


if __name__ == "__main__":
    import sys
    for line in sys.argv[1:] or ["CSA 4AB, climb flight level 340, turn left heading 210",
                                 "Contact Praha 133.390.", "squawk 4152, QNH 1013",
                                 "descend four thousand feet qnh one zero one eight"]:
        n = normalize(line)
        print(f"{line!r}\n  -> {n!r}\n  -> {extract_elements(n)}")
