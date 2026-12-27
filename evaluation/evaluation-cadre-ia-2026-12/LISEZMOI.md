# Évaluation du cadre méthodologique IA MgLytics : archive de décembre 2026 (évaluation 3)

Auteur : Maxime Goelff (MgLytics, https://mglytics.be). Licence : CC BY 4.0 pour les textes, les données et les grilles ; licence MIT pour les scripts (fichiers `.py` et `.js`), voir `LICENSE-CODE.txt`.
Présentation des résultats : https://mglytics.be/evaluation_cadre_ia#lecture

Cette archive permet de vérifier les chiffres publiés sur la règle de lecture des pages (216 essais, 3 et 4 décembre 2026).

## Contenu

| Dossier ou fichier | Contenu |
|:--|:--|
| `Evaluation_comparative_2026-12_lecture/rapport_test_decembre_2026.md` | Synthèse des résultats, limites et écarts au plan. À lire d'abord. |
| `.../01_protocole/` | Protocole, plan d'analyse, consignes testées et empreintes, figés avant la collecte. |
| `.../02_niveau1/` | Lecture des pages, marqueur et coût : scripts et résultats par essai. |
| `.../02_niveau1/complement_2026-12-27_ouvertures_echouees/` | Complément du 27/12/2026, fait après coup : part de lecture sans les pages restées inaccessibles (24 à 57 %). Liste des 576 ouvertures ; le recalcul se refait avec cette archive seule. |
| `.../03_correcteur_mistral/` | Pilote et scripts du troisième correcteur (Mistral Large 4). |
| `.../04_niveau2/` | Exactitude : plan figé, grilles, consigne, notations, arbitrages, décisions et résultats. |
| `journaux_essais/` | Journal du banc d'essai : une ligne par essai. |

Les fichiers `*_avant_controle_2026-12-26.*` donnent les résultats d'avant le contrôle humain du 26/12/2026.
Le dossier `Evaluation_comparative_2026-12` de l'archive de novembre contient l'évaluation 2 (26/11/2026) : ne pas le confondre avec celui-ci.

## Ce qui n'est pas inclus

Les réponses des modèles, leurs copies anonymisées et les réponses brutes de l'API du correcteur Mistral sont exclues pour des raisons de volume. Elles sont disponibles sur demande à maxime@mglytics.be. Les scripts qui les lisent ne peuvent donc pas être réexécutés en entier depuis cette archive ; leurs résultats par essai et par réponse sont fournis. Les fichiers d'empreintes citent aussi les fichiers non inclus.

Certains scripts et journaux contiennent des chemins locaux de l'ordinateur de l'auteur. Ils sont laissés tels quels, pour que les empreintes restent vérifiables.
