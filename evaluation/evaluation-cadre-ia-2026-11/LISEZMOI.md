# Évaluation du cadre méthodologique IA MgLytics — archive publique

Auteur : Maxime Goelff (MgLytics, https://mglytics.be). Licence : CC BY 4.0 pour les textes, les données et les grilles ; licence MIT pour les scripts (fichiers `.py` et `.js`), voir `LICENSE-CODE.txt`.
Présentation des résultats : https://mglytics.be/evaluation_cadre_ia

Cette archive contient de quoi vérifier les chiffres publiés : protocoles et plans d'analyse figés avant chaque collecte, consignes testées, scripts du banc d'essai et des calculs, données par essai, grilles de référence, notations des correcteurs, arbitrages, résultats et errata.

## Contenu

| Dossier | Contenu |
|:--|:--|
| `Evaluation_comparative_2026-11/` | Évaluation 1 (384 essais, 24-25/11/2026). Lire d'abord son `README.md`. |
| `Evaluation_comparative_2026-12/` | Évaluation 2, ablation (360 essais, 26/11/2026), et errata de l'évaluation 1. Lire d'abord son `README.md`. |
| `journaux_essais/` | Journal du banc d'essai pour chaque série : une ligne par essai (modèle, consigne, durée, recherches, liens, coût). |
| `Visuels_PowerBI/` | Rapports Power BI (.pbix, FR et EN) des graphiques publiés sur la page d'évaluation, données incluses : ils s'ouvrent tels quels dans Power BI Desktop. Pour les actualiser à partir des CSV de l'archive, remplacer la valeur du paramètre `DossierCadre` (Accueil > Transformer les données > Modifier les paramètres) par le chemin du dossier `evaluation-cadre-ia-2026-11` extrait, puis actualiser. |

## Ce qui n'est pas inclus

- **Les réponses des modèles** (fichiers `.txt` et `.json` par essai, et leurs copies anonymisées notées au niveau 2) : plus de 1 500 fichiers, exclus pour des raisons de volume. Les scripts du niveau 1 et du test B, qui lisent ces réponses, ne peuvent donc pas être réexécutés depuis cette archive ; leurs résultats par essai (`donnees_par_essai.csv`, `test_B_par_essai.csv`, `indicateurs_par_reponse.csv`) et les calculs statistiques qui en découlent sont fournis. Les réponses sont disponibles sur demande à maxime@mglytics.be ; les fichiers d'empreintes permettent de vérifier qu'elles sont identiques à celles qui ont été analysées.
- **Les copies des pages sources** utilisées pour établir les grilles (`sources/fichiers`, `sources/extraits`) : ce sont des contenus de tiers. Le registre `sources/registre_sources.csv` donne pour chacune l'adresse, la date de consultation, l'empreinte SHA-256 de la copie locale et, quand elle existe, l'archive publique (Internet Archive).

Les fichiers d'empreintes (`empreintes_sha256.txt`) citent aussi les fichiers non inclus : ils permettent de vérifier que les données utilisées n'ont pas changé.

Certains scripts et journaux contiennent des chemins locaux de l'ordinateur de l'auteur. Ils sont laissés tels quels, pour que les empreintes des versions testées restent vérifiables.
