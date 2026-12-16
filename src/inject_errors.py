"""Générateur d'erreurs simulées (section 5 du sujet), graine fixée.

Lit data/base/{train,val}.jsonl, fabrique des paires modifiées à partir des paires CORRECT, et écrit
data/enriched/{train,val}.jsonl (base + paires modifiées) et outputs/reports/generator_report.md.

Version 1 : un seul type d'erreur, un chiffre changé dans un NIVEAU ("three four zero" -> "three eight
zero"), de préférence par un chiffre qui se ressemble à l'oreille.

Règles du sujet appliquées (section 5.1) :
  1. seul le collationnement est modifié, jamais la clairance ;
  2. la même modification est faite dans la référence ET dans Whisper ; si Whisper n'a pas écrit la
     valeur (ou l'a écrite de façon ambiguë), la paire est laissée de côté ;
  3. la valeur est réécrite dans le format de Whisper pour cette transcription (chiffres "340",
     chiffres avec tirets "3-4-0" ou mots "three four zero", casse conservée) ;
  4. valeurs plausibles : niveaux de vol par pas de 10, entre FL010 et FL460 ;
  5. parent_pair_id et split de la paire d'origine conservés ;
  6. rien n'est injecté dans le test.

Usage : python src/inject_errors.py [--seed 13]
"""
import argparse
import json
import random
import re
from collections import Counter
from pathlib import Path

from normalize import DIGITS, extract_elements, normalize

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data" / "base"
OUT = ROOT / "data" / "enriched"
REPORT = ROOT / "outputs" / "reports" / "generator_report.md"

# Chiffres qui se confondent à l'oreille (radio), du plus au moins probable.
CONFUSABLE = {
    "zero": ["four", "eight"], "one": ["nine", "seven"], "two": ["three", "seven"],
    "three": ["two", "eight"], "four": ["zero", "five"], "five": ["nine", "four"],
    "six": ["seven", "eight"], "seven": ["one", "six"], "eight": ["three", "six"],
    "nine": ["five", "one"],
}
WORD_DIGIT = {w: str(i) for i, w in enumerate(DIGITS)} | {"niner": "9", "tree": "3", "fife": "5", "fower": "4"}
_WORD_RE = "|".join(WORD_DIGIT)
_WORD_RUN = re.compile(rf"\b(?:{_WORD_RE})(?:[\s,-]+(?:{_WORD_RE}))*\b", re.IGNORECASE)
_NUM_RUN = re.compile(r"(?<![\d.])\d+(?:-\d+)*(?![\d.])")


# ---------------------------------------------------------------------------------------------
# Repérer une valeur dans un texte brut, dans son propre format
# ---------------------------------------------------------------------------------------------

def find_value(text, digits):
    """Occurrences de la suite de chiffres `digits` (ex. "340") dans `text`, au format du texte.

    Renvoie une liste de (start, end, kind) où kind vaut "num" (chiffres, éventuellement avec tirets)
    ou "word" (chiffres en toutes lettres). Seules les suites EXACTEMENT égales comptent : "290" dans
    "290127125" n'est pas retenu, car on ne saurait pas où s'arrête la valeur.
    """
    hits = []
    for m in _NUM_RUN.finditer(text):
        if m.group(0).replace("-", "") == digits:
            hits.append((m.start(), m.end(), "num"))
    for m in _WORD_RUN.finditer(text):
        words = re.findall(_WORD_RE, m.group(0), flags=re.IGNORECASE)
        if "".join(WORD_DIGIT[w.lower()] for w in words) == digits:
            hits.append((m.start(), m.end(), "word"))
    return hits


def find_value_after_level(text, digits):
    """Repli pour la référence : "level two nine zero one two seven..." (niveau collé à une fréquence).
    On accepte la suite qui commence par la valeur juste après "level"."""
    words = " ".join(DIGITS[int(c)] for c in digits)
    m = re.search(rf"\blevel ({words})\b", text)
    return [(m.start(1), m.end(1), "word")] if m else []


def replace_digit(span_text, kind, pos, new_digit):
    """Remplace le pos-ième chiffre de span_text par new_digit (mot), en gardant le format."""
    if kind == "num":
        idx = [i for i, c in enumerate(span_text) if c.isdigit()][pos]
        return span_text[:idx] + str(DIGITS.index(new_digit)) + span_text[idx + 1:]
    ms = list(re.finditer(_WORD_RE, span_text, flags=re.IGNORECASE))
    m = ms[pos]
    old = m.group(0)
    new = new_digit.upper() if old.isupper() else new_digit.capitalize() if old[0].isupper() else new_digit
    return span_text[:m.start()] + new + span_text[m.end():]


# ---------------------------------------------------------------------------------------------
# Type d'erreur v1 : chiffre changé dans un niveau
# ---------------------------------------------------------------------------------------------

def plausible_level(digits):
    """Niveau de vol plausible : 2 ou 3 chiffres, finit par 0, entre FL010 et FL460."""
    return len(digits) in (2, 3) and digits.endswith("0") and 10 <= int(digits) <= 460


def digit_changed_level(row, rng):
    """Renvoie la paire modifiée (dict) ou None si la paire ne s'y prête pas."""
    levels = extract_elements(normalize(row["clearance_ref"])).get("NIVEAU", [])
    rng.shuffle(levels)
    for value in levels:
        digits = "".join(str(DIGITS.index(w)) for w in value.split())
        if not plausible_level(digits):
            continue                                   # altitudes en pieds : pas en v1
        ref_hits = find_value(row["readback_ref"], digits) or find_value_after_level(row["readback_ref"], digits)
        wh_hits = find_value(row["readback_whisper"], digits)
        if len(ref_hits) != 1 or len(wh_hits) != 1:
            continue                                   # absente ou ambiguë : on laisse de côté
        # Le dernier chiffre d'un niveau est toujours 0 : on change un des autres, au hasard.
        positions = list(range(len(digits) - 1))
        rng.shuffle(positions)
        for pos in positions:
            old = DIGITS[int(digits[pos])]
            for new in CONFUSABLE[old]:
                new_digits = digits[:pos] + str(DIGITS.index(new)) + digits[pos + 1:]
                if new_digits[0] != "0" and plausible_level(new_digits):
                    break
            else:
                continue
            out = dict(row)
            for field, (s, e, kind) in (("readback_ref", ref_hits[0]), ("readback_whisper", wh_hits[0])):
                t = row[field]
                out[field] = t[:s] + replace_digit(t[s:e], kind, pos, new) + t[e:]
            out["_change"] = (value, " ".join(DIGITS[int(c)] for c in new_digits))
            return out
    return None


GENERATORS = {"chiffre_change": (digit_changed_level, "ERREUR", ["NIVEAU"])}


def build(rows, rng):
    injected, stats = [], Counter()
    for row in rows:
        if row["status"] != "CORRECT" or row["source"] != "corpus":
            continue
        for k, (error_type, (fn, status, elements)) in enumerate(GENERATORS.items(), 1):
            mod = fn(row, rng)
            if mod is None:
                continue
            change = mod.pop("_change")
            mod.update(pair_id=f"{row['pair_id']}_e{k}", parent_pair_id=row["pair_id"], split=row["split"],
                       source="student_injected", status=status, elements=elements, error_type=error_type)
            injected.append((mod, row, change))
            for el in elements:
                stats[(error_type, el)] += 1
    return injected, stats


def write_report(per_split, base_counts, rng):
    lines = ["# Rapport du générateur d'erreurs", "",
             "Généré par `src/inject_errors.py`. Paires modifiées par split, type d'erreur et élément.", "",
             "| Split | Type d'erreur | Élément | Paires |", "|---|---|---|---|"]
    for split, (inj, stats) in per_split.items():
        for (t, el), n in sorted(stats.items()):
            lines.append(f"| {split} | {t} | {el} | {n} |")
    lines += ["", "## Répartition des statuts après enrichissement", "",
              "| Split | CORRECT | INCOMPLET | ERREUR | Total |", "|---|---|---|---|---|"]
    for split, (inj, _) in per_split.items():
        c = Counter(base_counts[split])
        c.update(m["status"] for m, _, _ in inj)
        tot = sum(c.values())
        lines.append(f"| {split} | " + " | ".join(f"{c[s]} ({c[s] / tot:.0%})" for s in
                                                    ("CORRECT", "INCOMPLET", "ERREUR")) + f" | {tot} |")
    lines += ["", "## Échantillon à relire (20 paires du train)", ""]
    sample = rng.sample(per_split["train"][0], min(20, len(per_split["train"][0])))
    for mod, orig, (old, new) in sample:
        lines += [f"**{mod['pair_id']}** · {old} → {new}", "",
                  f"- clairance (réf.) : `{orig['clearance_ref']}`",
                  f"- clairance (Whisper) : `{orig['clearance_whisper']}`",
                  f"- collationnement réf. : `{orig['readback_ref']}` → `{mod['readback_ref']}`",
                  f"- collationnement Whisper : `{orig['readback_whisper']}` → `{mod['readback_whisper']}`", ""]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", type=int, default=13)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    OUT.mkdir(parents=True, exist_ok=True)
    per_split, base_counts = {}, {}
    for split in ("train", "val"):                     # jamais le test
        rows = [json.loads(line) for line in open(BASE / f"{split}.jsonl", encoding="utf-8")]
        base_counts[split] = [r["status"] for r in rows]
        injected, stats = build(rows, rng)
        per_split[split] = (injected, stats)
        with open(OUT / f"{split}.jsonl", "w", encoding="utf-8") as f:
            for r in rows + [m for m, _, _ in injected]:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"{split} : {len(rows)} paires de base + {len(injected)} modifiées -> {OUT / f'{split}.jsonl'}")
    write_report(per_split, base_counts, rng)
    print(f"rapport : {REPORT}")


if __name__ == "__main__":
    main()
