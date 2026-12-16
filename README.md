# READBACK : détecteur d'erreurs de collationnement avec Transformers

Projet de groupe du module de Deep Learning (ELISA Aerospace, 2026-2027). Le système écoute une clairance du
contrôleur et le collationnement du pilote, puis dit si le collationnement est CORRECT, INCOMPLET ou ERREUR, et
quels éléments posent problème. Sujet : [Projet-DeepLearning-2026-2027](https://github.com/ArtificialIntelligenceModules/Projet-DeepLearning-2026-2027/tree/main/READBACK).

Rendu : dimanche 10 janvier 2027, 23 h 59.

## Installation

```bash
git clone https://github.com/mirkobeurier/Deep-Learning-Project.git
cd Deep-Learning-Project
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python src/get_base.py          # télécharge le jeu de base dans data/base/ et vérifie le test
```

## Lancer toute la chaîne

```bash
./run.sh
```

## Organisation du dépôt

```
data/base/        jeu de base (téléchargé, non versionné)
data/enriched/    train et val enrichis par le générateur d'erreurs
data/team/        nos enregistrements et leurs labels (audio sur Google Drive)
src/              get_base, inject_errors, audit_leakage, transcribe, train, eval, demo
outputs/          baselines, checkpoint du transformer, rapports et métriques
```

## Règles de travail

- Une branche par tâche (`feat/inject-errors`, `feat/baseline-rules`…), puis une pull request relue par un
  autre membre avant de fusionner dans `main`.
- Le code vit dans `src/*.py` ; les notebooks Colab ne font qu'appeler ces scripts.
- Le test est fermé : ni entraînement ni réglage de seuil dessus, empreinte SHA-256 vérifiée avant chaque
  évaluation. Avant chaque évaluation sur le test, on fige modèle et seuils dans un commit taggé.
- Tags aux jalons : `v1.0-data`, `v2.0-baselines`, `v3.0-transformer`.

## Licence et citation

Les paires viennent du corpus UWB-ATCC, sous licence CC BY-NC-SA 4.0 (usage non commercial, citation, partage
dans les mêmes conditions). Nos jeux dérivés sont partagés sous la même licence.

- J. Šmídl, J. Švec, D. Tihelka, J. Matoušek, J. Romportl, P. Ircing. « Air traffic control communication (ATCC)
  speech corpora and their use for ASR and TTS development ». Language Resources and Evaluation, 53(3),
  p. 449-464, 2019.
- J. Zuluaga-Gomez et al. « How Does Pre-trained Wav2Vec 2.0 Perform on Domain-Shifted ASR? An Extensive Benchmark
  on Air Traffic Control Communications ». IEEE SLT, 2022.
