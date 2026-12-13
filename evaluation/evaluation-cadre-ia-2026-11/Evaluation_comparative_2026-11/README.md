# Évaluation comparative du cadre méthodologique MgLytics (novembre 2026)

Ce dossier documente une évaluation des skills `cadre-fact-checking-ia` et `sources-academiques` (https://mglytics.be/methodologie_ia, licence CC BY 4.0). Il est conçu pour être vérifié par une personne extérieure : chaque chiffre provient d'un script fourni, appliqué à des données brutes dont les empreintes SHA-256 sont publiées.

## Question évaluée

Un modèle de langage doté d'une recherche web produit-il des réponses **plus vérifiables et plus exactes** :
- avec le protocole (les deux skills, ou `cadre-fact-checking-ia` seule),
- qu'avec une simple consigne de vérification (placebo),
- ou sans aucune consigne ?

## État d'avancement

| Étape | Statut |
|:--|:--|
| Collecte : 12 questions × 4 bras × 2 modèles × 4 répétitions = 384 essais | Terminée (24-25/11/2026) |
| Niveau 1 : indicateurs automatiques (fiabilité, liens, effort de recherche, coût) | Terminé |
| Niveau 2 : exactitude, sur un échantillon de 188 réponses | Terminé (grilles, double notation, arbitrage, vérification d'un échantillon de 84 affirmations hors grille) |
| Rapport final | `04_rapport/rapport.md` (25/11/2026) |

## Contenu

| Dossier ou fichier | Contenu |
|:--|:--|
| `01_protocole/protocole.md` | Plan d'expérience : questions, bras, modèles, paramètres, dates, écarts au plan |
| `01_protocole/versions_testees/` | Copies exactes des skills, du placebo, des questions et du script du banc utilisés |
| `01_protocole/empreintes_sha256.txt` | Empreintes des versions testées et des 783 fichiers de données brutes (`empreintes.py` les recalcule) |
| `02_niveau1_indicateurs_automatiques/` | Méthode, script, données par essai, résultats |
| `03_niveau2_exactitude/` | Méthode, tirage de l'échantillon, grilles de référence, notations, arbitrages |
| `04_rapport/journal_evaluation.md` | Chronologie, décisions, écarts au plan, erreurs de l'évaluateur |
| `04_rapport/rapport.md` | Rapport (intermédiaire, puis final) |

## Données brutes

Les réponses des modèles sont dans `../Tests_serie_12_questions/` (un `.txt` et un `.json` par essai, et le journal `_journal_api_mistral.csv`). Elles n'ont jamais été modifiées : le banc d'essai mesure sans corriger.

## Reproduire les calculs

Depuis chaque dossier, avec Python 3.10 ou plus (aucune bibliothèque externe) :

```
cd 01_protocole
python empreintes.py --donnees ../../Tests_serie_12_questions --skills ../../../../skills
cd ../02_niveau1_indicateurs_automatiques
python calcul_niveau1.py --donnees ../../Tests_serie_12_questions
cd ../03_niveau2_exactitude
python tirage_echantillon.py --essais ../02_niveau1_indicateurs_automatiques/donnees_par_essai.csv
python anonymiser.py --donnees ../../Tests_serie_12_questions --sortie reponses_anonymisees_v2
python calcul_niveau2.py --final
cd arbitrages
python tirage_affirmations.py
python calcul_affirmations.py
```

Les notations des correcteurs (`03_niveau2_exactitude/notations/correcteur_*`), les arbitrages (`arbitrages/arbitrages.csv`, `arbitrages/affirmations_a_verifier.csv`) et les sources archivées (`sources/`) sont des données d'entrée : les scripts ne les modifient pas. Les empreintes des grilles, de la consigne et des scripts au moment de leur gel figurent dans `03_niveau2_exactitude/grilles/empreintes_grilles.txt`.

Les calculs aléatoires (bootstrap, tirage) utilisent la graine fixe 20261125 : les résultats sont identiques d'une exécution à l'autre.

## Auteurs et rôles

- Conception du cadre et décisions : Maxime Goelff (MgLytics).
- Banc d'essai, analyse et rédaction : Claude (Anthropic), dans Claude Code, sous la supervision de Maxime Goelff.
- Modèles testés : `zai-glm-5-3` et `mistral-large-4`, via l'API Conversations de Mistral.
