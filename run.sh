#!/usr/bin/env bash
# Enchaîne toute la chaîne : jeu de base -> erreurs simulées -> audit -> entraînement -> évaluation -> démo.
set -euo pipefail
cd "$(dirname "$0")"

python src/get_base.py
python src/inject_errors.py
python src/audit_leakage.py
python src/train.py
python src/eval.py
# python src/demo.py   # démo interactive, à lancer à la main
