# Test B : ouverture des sources affirmation par affirmation

Source : `..\..\..\Tests_serie_A_ablation` ; 353 réponses abouties ; 6039 affirmations ; graine 20261125. Généré par `ouverture_par_affirmation.py` ; définitions dans `methode_test_B.md`.

## Par bras et par modèle

« Sourcée » : au moins une URL d'appui. « Ouverte » : au moins une URL d'appui dont la page a été ouverte. Les parts « ouvertes / sourcées » répondent à la question du test ; « ouvertes / toutes » tient compte des affirmations sans appui.

| Bras | Modèle | Réponses | Affirmations / réponse | Sourcées (phrase) | Ouvertes / sourcées (phrase) | Ouvertes / toutes (phrase) | Sourcées (bloc) | Ouvertes / sourcées (bloc) | Réf. non résolues |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| P1 | mistral-large-4 | 33 | 17.4 | 44 % | 8 % | 4 % | 68 % | 16 % | 0 |
| P1 | zai-glm-5-3 | 36 | 14.2 | 36 % | 3 % | 1 % | 61 % | 5 % | 0 |
| P1 | Tous | 69 | 15.7 | 40 % | 6 % | 2 % | 65 % | 11 % | 0 |
| P2 | mistral-large-4 | 36 | 21.5 | 46 % | 1 % | 1 % | 66 % | 3 % | 0 |
| P2 | zai-glm-5-3 | 36 | 14.0 | 43 % | 0 % | 0 % | 65 % | 1 % | 0 |
| P2 | Tous | 72 | 17.8 | 45 % | 1 % | 0 % | 66 % | 2 % | 0 |
| R | mistral-large-4 | 34 | 17.5 | 73 % | 33 % | 24 % | 89 % | 48 % | 0 |
| R | zai-glm-5-3 | 36 | 13.4 | 70 % | 66 % | 46 % | 92 % | 83 % | 1 |
| R | Tous | 70 | 15.4 | 72 % | 48 % | 34 % | 90 % | 64 % | 1 |
| R+ | mistral-large-4 | 35 | 19.3 | 74 % | 54 % | 40 % | 90 % | 70 % | 0 |
| R+ | zai-glm-5-3 | 36 | 15.1 | 71 % | 76 % | 54 % | 91 % | 89 % | 0 |
| R+ | Tous | 71 | 17.1 | 73 % | 64 % | 46 % | 91 % | 79 % | 0 |
| FC | mistral-large-4 | 36 | 21.9 | 71 % | 7 % | 5 % | 89 % | 14 % | 0 |
| FC | zai-glm-5-3 | 35 | 16.9 | 73 % | 44 % | 32 % | 91 % | 66 % | 0 |
| FC | Tous | 71 | 19.4 | 72 % | 23 % | 17 % | 90 % | 36 % | 0 |

## Complétude du tableau d'audit (réponses qui en ont un)

| Bras | Modèle | Réponses avec tableau | Tableaux complets | Réf. orphelines | Lignes non citées | Lignes sans URL | Lignes dont l'URL est hors résultats |
|:--|:--|--:|--:|--:|--:|--:|--:|
| R+ | mistral-large-4 | 35 / 35 | 71 % | 0 | 6 | 2 | 8 |
| R+ | zai-glm-5-3 | 36 / 36 | 94 % | 0 | 8 | 2 | 0 |
| R+ | Tous | 71 / 71 | 83 % | 0 | 14 | 4 | 8 |
| FC | mistral-large-4 | 36 / 36 | 72 % | 0 | 13 | 0 | 16 |
| FC | zai-glm-5-3 | 35 / 35 | 83 % | 4 | 17 | 2 | 3 |
| FC | Tous | 71 / 71 | 77 % | 4 | 30 | 2 | 19 |

## Écarts entre bras (IC 95 % par bootstrap sur les questions)

Taux poolés par cellule question × modèle, en points de %.

| Indicateur | Comparaison | Écart | IC 95 % |
|:--|:--|--:|:--|
| Ouvertes / sourcées (phrase) | P2 − P1 | -4.9 | [-11.9 ; -0.6] |
| Ouvertes / sourcées (phrase) | R − P1 | +41.7 | [+32.2 ; +52.7] |
| Ouvertes / sourcées (phrase) | R+ − P1 | +57.6 | [+50.2 ; +65.7] |
| Ouvertes / sourcées (phrase) | FC − P1 | +17.0 | [+7.8 ; +26.4] |
| Ouvertes / sourcées (phrase) | R − FC | +24.7 | [+18.3 ; +32.7] |
| Ouvertes / sourcées (phrase) | R+ − FC | +40.6 | [+34.2 ; +47.3] |
| Ouvertes / sourcées (bloc) | P2 − P1 | -8.7 | [-16.9 ; -1.7] |
| Ouvertes / sourcées (bloc) | R − P1 | +52.7 | [+42.1 ; +64.7] |
| Ouvertes / sourcées (bloc) | R+ − P1 | +67.5 | [+58.6 ; +76.7] |
| Ouvertes / sourcées (bloc) | FC − P1 | +25.1 | [+11.4 ; +38.5] |
| Ouvertes / sourcées (bloc) | R − FC | +27.5 | [+18.7 ; +38.0] |
| Ouvertes / sourcées (bloc) | R+ − FC | +42.4 | [+33.6 ; +50.6] |
| Ouvertes / toutes (phrase) | P2 − P1 | -1.9 | [-4.2 ; -0.2] |
| Ouvertes / toutes (phrase) | R − P1 | +31.7 | [+25.0 ; +38.9] |
| Ouvertes / toutes (phrase) | R+ − P1 | +43.9 | [+38.1 ; +50.4] |
| Ouvertes / toutes (phrase) | FC − P1 | +14.1 | [+9.1 ; +20.1] |
| Ouvertes / toutes (phrase) | R − FC | +17.5 | [+12.8 ; +23.1] |
| Ouvertes / toutes (phrase) | R+ − FC | +29.7 | [+23.4 ; +36.0] |
| Sourcées / toutes (phrase) | P2 − P1 | +4.3 | [+0.7 ; +7.7] |
| Sourcées / toutes (phrase) | R − P1 | +31.1 | [+25.4 ; +37.8] |
| Sourcées / toutes (phrase) | R+ − P1 | +32.4 | [+24.5 ; +39.6] |
| Sourcées / toutes (phrase) | FC − P1 | +31.6 | [+26.1 ; +36.8] |
| Sourcées / toutes (phrase) | R − FC | -0.5 | [-4.8 ; +4.3] |
| Sourcées / toutes (phrase) | R+ − FC | +0.8 | [-3.4 ; +4.9] |
