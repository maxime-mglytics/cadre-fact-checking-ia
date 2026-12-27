# Test B : ouverture des sources affirmation par affirmation

Source : `..\..\..\Tests_serie_lecture_2026-12` ; 216 réponses abouties ; 4139 affirmations ; graine 20261125. Généré par `ouverture_par_affirmation.py` ; définitions dans `methode_test_B.md`.

## Par bras et par modèle

« Sourcée » : au moins une URL d'appui. « Ouverte » : au moins une URL d'appui dont la page a été ouverte. Les parts « ouvertes / sourcées » répondent à la question du test ; « ouvertes / toutes » tient compte des affirmations sans appui.

| Bras | Modèle | Réponses | Affirmations / réponse | Sourcées (phrase) | Ouvertes / sourcées (phrase) | Ouvertes / toutes (phrase) | Sourcées (bloc) | Ouvertes / sourcées (bloc) | Réf. non résolues |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| FC | mistral-large-4 | 36 | 21.5 | 75 % | 12 % | 9 % | 88 % | 24 % | 0 |
| FC | zai-glm-5-3 | 36 | 16.9 | 75 % | 40 % | 30 % | 92 % | 64 % | 0 |
| FC | Tous | 72 | 19.2 | 75 % | 24 % | 18 % | 90 % | 42 % | 0 |
| FC+M | mistral-large-4 | 36 | 21.7 | 73 % | 30 % | 22 % | 90 % | 44 % | 0 |
| FC+M | zai-glm-5-3 | 36 | 16.1 | 72 % | 52 % | 38 % | 88 % | 79 % | 1 |
| FC+M | Tous | 72 | 18.9 | 73 % | 39 % | 29 % | 89 % | 59 % | 1 |
| FC+L | mistral-large-4 | 36 | 22.3 | 73 % | 49 % | 36 % | 90 % | 70 % | 0 |
| FC+L | zai-glm-5-3 | 36 | 16.5 | 75 % | 77 % | 58 % | 93 % | 94 % | 0 |
| FC+L | Tous | 72 | 19.4 | 74 % | 61 % | 45 % | 91 % | 80 % | 0 |

## Complétude du tableau d'audit (réponses qui en ont un)

| Bras | Modèle | Réponses avec tableau | Tableaux complets | Réf. orphelines | Lignes non citées | Lignes sans URL | Lignes dont l'URL est hors résultats |
|:--|:--|--:|--:|--:|--:|--:|--:|
| FC | mistral-large-4 | 36 / 36 | 58 % | 2 | 8 | 1 | 17 |
| FC | zai-glm-5-3 | 36 / 36 | 89 % | 0 | 28 | 1 | 3 |
| FC | Tous | 72 / 72 | 74 % | 2 | 36 | 2 | 20 |
| FC+M | mistral-large-4 | 35 / 36 | 66 % | 0 | 10 | 3 | 14 |
| FC+M | zai-glm-5-3 | 36 / 36 | 89 % | 2 | 20 | 0 | 3 |
| FC+M | Tous | 71 / 72 | 77 % | 2 | 30 | 3 | 17 |
| FC+L | mistral-large-4 | 36 / 36 | 75 % | 0 | 6 | 0 | 16 |
| FC+L | zai-glm-5-3 | 36 / 36 | 86 % | 0 | 17 | 4 | 1 |
| FC+L | Tous | 72 / 72 | 81 % | 0 | 23 | 4 | 17 |

## Écarts entre bras (IC 95 % par bootstrap sur les questions)

Taux poolés par cellule question × modèle, en points de %.

| Indicateur | Comparaison | Écart | IC 95 % |
|:--|:--|--:|:--|
| Ouvertes / sourcées (phrase) | FC+M − FC | +15.2 | [+4.7 ; +25.1] |
| Ouvertes / sourcées (phrase) | FC+L − FC | +36.9 | [+24.6 ; +47.3] |
| Ouvertes / sourcées (bloc) | FC+M − FC | +16.7 | [+5.2 ; +28.4] |
| Ouvertes / sourcées (bloc) | FC+L − FC | +38.1 | [+26.7 ; +48.6] |
| Ouvertes / toutes (phrase) | FC+M − FC | +10.6 | [+2.4 ; +18.4] |
| Ouvertes / toutes (phrase) | FC+L − FC | +27.2 | [+18.7 ; +35.1] |
| Sourcées / toutes (phrase) | FC+M − FC | -1.8 | [-4.1 ; +0.2] |
| Sourcées / toutes (phrase) | FC+L − FC | -0.6 | [-3.6 ; +2.3] |
