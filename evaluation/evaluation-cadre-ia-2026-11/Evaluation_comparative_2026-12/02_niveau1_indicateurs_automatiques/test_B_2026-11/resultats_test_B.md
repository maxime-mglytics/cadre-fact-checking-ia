# Test B : ouverture des sources affirmation par affirmation

Source : `..\..\..\Tests_serie_12_questions` ; 363 réponses abouties ; 6499 affirmations ; graine 20261125. Généré par `ouverture_par_affirmation.py` ; définitions dans `methode_test_B.md`.

## Par bras et par modèle

« Sourcée » : au moins une URL d'appui. « Ouverte » : au moins une URL d'appui dont la page a été ouverte. Les parts « ouvertes / sourcées » répondent à la question du test ; « ouvertes / toutes » tient compte des affirmations sans appui.

| Bras | Modèle | Réponses | Affirmations / réponse | Sourcées (phrase) | Ouvertes / sourcées (phrase) | Ouvertes / toutes (phrase) | Sourcées (bloc) | Ouvertes / sourcées (bloc) | Réf. non résolues |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| Sans cadre | mistral-large-4 | 37 | 18.9 | 1 % | 0 % | 0 % | 2 % | 0 % | 0 |
| Sans cadre | zai-glm-5-3 | 48 | 13.2 | 1 % | 0 % | 0 % | 2 % | 0 % | 0 |
| Sans cadre | Tous | 85 | 15.7 | 1 % | 0 % | 0 % | 2 % | 0 % | 0 |
| Placebo | mistral-large-4 | 45 | 21.1 | 47 % | 2 % | 1 % | 67 % | 3 % | 0 |
| Placebo | zai-glm-5-3 | 45 | 14.2 | 39 % | 2 % | 1 % | 69 % | 3 % | 0 |
| Placebo | Tous | 90 | 17.6 | 44 % | 2 % | 1 % | 68 % | 3 % | 0 |
| Fact-checking seul | mistral-large-4 | 45 | 22.0 | 74 % | 13 % | 10 % | 91 % | 22 % | 0 |
| Fact-checking seul | zai-glm-5-3 | 48 | 16.0 | 75 % | 48 % | 36 % | 90 % | 67 % | 0 |
| Fact-checking seul | Tous | 93 | 18.9 | 74 % | 28 % | 21 % | 91 % | 41 % | 0 |
| Cadre complet | mistral-large-4 | 47 | 21.6 | 75 % | 20 % | 15 % | 90 % | 33 % | 0 |
| Cadre complet | zai-glm-5-3 | 48 | 16.8 | 71 % | 70 % | 49 % | 89 % | 85 % | 0 |
| Cadre complet | Tous | 95 | 19.1 | 74 % | 41 % | 30 % | 89 % | 56 % | 0 |

## Complétude du tableau d'audit (réponses qui en ont un)

| Bras | Modèle | Réponses avec tableau | Tableaux complets | Réf. orphelines | Lignes non citées | Lignes sans URL | Lignes dont l'URL est hors résultats |
|:--|:--|--:|--:|--:|--:|--:|--:|
| Fact-checking seul | mistral-large-4 | 45 / 45 | 91 % | 0 | 11 | 2 | 2 |
| Fact-checking seul | zai-glm-5-3 | 48 / 48 | 83 % | 1 | 27 | 3 | 4 |
| Fact-checking seul | Tous | 93 / 93 | 87 % | 1 | 38 | 5 | 6 |
| Cadre complet | mistral-large-4 | 47 / 47 | 85 % | 0 | 11 | 0 | 8 |
| Cadre complet | zai-glm-5-3 | 48 / 48 | 90 % | 0 | 10 | 3 | 3 |
| Cadre complet | Tous | 95 / 95 | 87 % | 0 | 21 | 3 | 11 |

## Écarts entre bras (IC 95 % par bootstrap sur les questions)

Taux poolés par cellule question × modèle, en points de %.

| Indicateur | Comparaison | Écart | IC 95 % |
|:--|:--|--:|:--|
| Ouvertes / sourcées (phrase) | Fact-checking seul − Placebo | +26.8 | [+20.3 ; +34.1] |
| Ouvertes / sourcées (phrase) | Cadre complet − Placebo | +39.8 | [+32.6 ; +46.9] |
| Ouvertes / sourcées (phrase) | Cadre complet − Fact-checking seul | +13.0 | [+4.4 ; +21.9] |
| Ouvertes / sourcées (bloc) | Fact-checking seul − Placebo | +38.3 | [+29.6 ; +48.0] |
| Ouvertes / sourcées (bloc) | Cadre complet − Placebo | +53.0 | [+43.1 ; +62.6] |
| Ouvertes / sourcées (bloc) | Cadre complet − Fact-checking seul | +14.7 | [+4.5 ; +25.9] |
| Ouvertes / toutes (phrase) | Fact-checking seul − Placebo | +20.4 | [+15.7 ; +25.8] |
| Ouvertes / toutes (phrase) | Cadre complet − Placebo | +29.7 | [+24.7 ; +34.8] |
| Ouvertes / toutes (phrase) | Cadre complet − Fact-checking seul | +9.3 | [+3.3 ; +15.3] |
| Sourcées / toutes (phrase) | Fact-checking seul − Placebo | +30.8 | [+26.1 ; +36.1] |
| Sourcées / toutes (phrase) | Cadre complet − Placebo | +29.9 | [+25.0 ; +35.4] |
| Sourcées / toutes (phrase) | Cadre complet − Fact-checking seul | -0.9 | [-3.3 ; +1.2] |
