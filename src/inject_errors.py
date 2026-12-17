"""Générateur d'erreurs simulées (section 5 du sujet), graine fixée.

Lit data/base/{train,val}.jsonl, fabrique des paires modifiées à partir des paires CORRECT, et écrit
data/enriched/{train,val}.jsonl (base + paires modifiées) et outputs/reports/generator_report.md.

    python src/inject_errors.py              # V1 : un chiffre changé dans un NIVEAU (défaut)
    python src/inject_errors.py --version 2  # tous les types d'erreurs de src/error_types.py

Chaque type d'erreur tire ses nombres aléatoires avec une graine propre à (graine, paire, type) : ajouter
un type ne change pas les erreurs des autres. Les paires de la V1 restent donc les mêmes en V2, ce qui
permet de comparer « entraîné sur V1 » et « entraîné sur V2 ».

Règles du sujet appliquées (section 5.1) : seul le collationnement est modifié, à l'identique en
référence et en Whisper et au format de Whisper ; paire laissée de côté si Whisper n'a pas écrit la
valeur ; valeurs plausibles ; parent_pair_id et split conservés ; au plus 5 variantes par paire
d'origine ; rien n'est injecté dans le test.
"""
import argparse
import hashlib
import json
import random
from collections import Counter
from pathlib import Path

from error_types import V2_TYPES

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data" / "base"
OUT = ROOT / "data" / "enriched"
REPORT = ROOT / "outputs" / "reports" / "generator_report.md"

MAX_PER_PARENT = 5
TARGET = {"CORRECT": 0.5, "INCOMPLET": 0.2, "ERREUR": 0.3}      # section 5.2
RARE = {"QNH", "TRANSPONDEUR", "ROUTE", "CAP", "VITESSE", "INDICATIF"}

# Version -> {type d'erreur: éléments autorisés (None = tous)}
VERSIONS = {
    1: {"chiffre_change": {"NIVEAU"}},
    2: {t: None for t in V2_TYPES},
}


def rng_for(seed, *keys):
    h = hashlib.sha256("|".join(map(str, (seed, *keys))).encode()).hexdigest()
    return random.Random(int(h[:16], 16))


def build(rows, types, seed):
    """Renvoie la liste des (paire modifiée, paire d'origine, description)."""
    injected = []
    for row in rows:
        if row["status"] != "CORRECT" or row["source"] != "corpus":
            continue
        mods = []
        for error_type, allowed in types.items():
            found = V2_TYPES[error_type](row, rng_for(seed, row["pair_id"], error_type))
            found = [m for m in found if allowed is None or set(m["elements"]) <= allowed]
            mods += found[:1] if allowed is not None else found
        rng_for(seed, row["pair_id"], "max").shuffle(mods)
        for k, m in enumerate(sorted(mods[:MAX_PER_PARENT], key=lambda m: m["error_type"]), 1):
            out = dict(row)
            out.update(pair_id=f"{row['pair_id']}_e{k}", parent_pair_id=row["pair_id"], split=row["split"],
                       source="student_injected", readback_ref=m["readback_ref"],
                       readback_whisper=m["readback_whisper"], status=m["status"], elements=m["elements"],
                       error_type=m["error_type"])
            injected.append((out, row, m["desc"]))
    return injected


def balance(injected, base_rows, seed):
    """Sous-échantillonne si un statut dépasse la répartition visée (50/20/30). Garde d'abord les
    paires des éléments rares."""
    n_correct = sum(r["status"] == "CORRECT" for r in base_rows)
    total = n_correct / TARGET["CORRECT"]
    keep = []
    for status in ("CORRECT", "INCOMPLET", "ERREUR"):
        cands = [x for x in injected if x[0]["status"] == status]
        have = sum(r["status"] == status for r in base_rows)
        need = max(0, round(total * TARGET[status]) - have) if status != "CORRECT" else len(cands)
        rng_for(seed, "balance", status).shuffle(cands)
        cands.sort(key=lambda x: not (set(x[0]["elements"]) & RARE))
        keep += cands[:need]
    order = {id(x[0]): i for i, x in enumerate(injected)}
    return sorted(keep, key=lambda x: order[id(x[0])])


def write_report(per_split, base_status, version, seed):
    lines = ["# Rapport du générateur d'erreurs", "",
             f"Généré par `src/inject_errors.py --version {version}` (graine {seed}). "
             "Paires modifiées par split, type d'erreur et élément.", "",
             "| Split | Type d'erreur | Élément | Paires |", "|---|---|---|---|"]
    for split, inj in per_split.items():
        stats = Counter((m["error_type"], el or "—") for m, _, _ in inj for el in (m["elements"] or [None]))
        for (t, el), n in sorted(stats.items()):
            lines.append(f"| {split} | {t} | {el} | {n} |")
    lines += ["", "## Répartition des statuts après enrichissement", "",
              "| Split | CORRECT | INCOMPLET | ERREUR | Total |", "|---|---|---|---|---|"]
    for split, inj in per_split.items():
        c = Counter(base_status[split])
        c.update(m["status"] for m, _, _ in inj)
        tot = sum(c.values())
        lines.append(f"| {split} | " + " | ".join(f"{c[s]} ({c[s] / tot:.0%})" for s in
                                                    ("CORRECT", "INCOMPLET", "ERREUR")) + f" | {tot} |")
    lines += ["", "## Échantillon à relire (20 paires du train)", ""]
    pool = per_split["train"]
    sample = rng_for(seed, "report").sample(pool, min(20, len(pool)))
    for mod, orig, desc in sample:
        lines += [f"**{mod['pair_id']}** · {mod['error_type']} · {desc} · {mod['status']} {mod['elements']}", "",
                  f"- clairance (réf.) : `{orig['clearance_ref']}`",
                  f"- clairance (Whisper) : `{orig['clearance_whisper']}`",
                  f"- collationnement réf. : `{orig['readback_ref']}` → `{mod['readback_ref']}`",
                  f"- collationnement Whisper : `{orig['readback_whisper']}` → `{mod['readback_whisper']}`", ""]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", type=int, default=13)
    ap.add_argument("--version", type=int, default=1, choices=sorted(VERSIONS))
    args = ap.parse_args()
    types = VERSIONS[args.version]
    OUT.mkdir(parents=True, exist_ok=True)
    per_split, base_status = {}, {}
    for split in ("train", "val"):                     # jamais le test
        rows = [json.loads(line) for line in open(BASE / f"{split}.jsonl", encoding="utf-8")]
        base_status[split] = [r["status"] for r in rows]
        injected = build(rows, types, args.seed)
        if args.version >= 2:
            injected = balance(injected, rows, args.seed)
        per_split[split] = injected
        with open(OUT / f"{split}.jsonl", "w", encoding="utf-8") as f:
            for r in rows + [m for m, _, _ in injected]:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"{split} : {len(rows)} paires de base + {len(injected)} modifiées -> {OUT / f'{split}.jsonl'}")
    write_report(per_split, base_status, args.version, args.seed)
    print(f"rapport : {REPORT}")


if __name__ == "__main__":
    main()
