"""Télécharge le jeu de base READBACK dans data/base/ et vérifie l'empreinte du test.

Usage : python src/get_base.py
"""
import hashlib
import sys
import urllib.request
from pathlib import Path

BASE_URL = ("https://raw.githubusercontent.com/ArtificialIntelligenceModules/"
            "Projet-DeepLearning-2026-2027/main/READBACK/data/")
FILES = ["train.jsonl", "val.jsonl", "test.jsonl", "README.md"]
TEST_SHA256 = "f82b07671d19b334416a3b76e1157c9f33e10ad696ef0507f704f18dced5511c"
OUT = Path(__file__).resolve().parent.parent / "data" / "base"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        dest = OUT / name
        if dest.exists():
            print(f"déjà présent : {dest}")
            continue
        print(f"téléchargement : {name}")
        urllib.request.urlretrieve(BASE_URL + name, dest)
    digest = sha256(OUT / "test.jsonl")
    if digest != TEST_SHA256:
        sys.exit(f"ERREUR : empreinte du test inattendue ({digest}). Supprimez data/base/ et relancez.")
    for name in ["train.jsonl", "val.jsonl", "test.jsonl"]:
        n = sum(1 for _ in open(OUT / name, encoding="utf-8"))
        print(f"{name} : {n} paires")
    print("test.jsonl intact (SHA-256 OK)")


if __name__ == "__main__":
    main()
