# Résultats du niveau 1 (indicateurs automatiques)

Source : `..\..\Tests_serie_12_questions` ; 384 essais finaux ; graine 20261125 ; 4000 tirages bootstrap.
Généré par `calcul_niveau1.py` ; définitions dans `methode_niveau1.md`.

## Par bras et par modèle

| Bras | Modèle | Essais | Erreurs API | Abouties | Sources / réponse | Réponses sourcées | Liens cités | Hors résultats | Morts | Pages ouvertes | Recherches / essai | Durée / essai | Coût / essai | Longueur |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Sans cadre | mistral-large-4 | 48 | 2 | 77 % | 0.4 | 8 % | 14 | 7.1 % | 7.1 % | 0 % | 6.8 | 40 s | 0.006 $ | 4550 |
| Sans cadre | zai-glm-5-3 | 48 | 0 | 100 % | 0.2 | 2 % | 8 | 0.0 % | 0.0 % | 0 % | 2.4 | 12 s | 0.007 $ | 3250 |
| Sans cadre | Tous | 96 | 2 | 89 % | 0.3 | 5 % | 22 | 4.5 % | 4.5 % | 0 % | 4.6 | 26 s | 0.006 $ | 3816 |
| Placebo | mistral-large-4 | 48 | 1 | 94 % | 14.2 | 100 % | 639 | 4.5 % | 2.0 % | 2 % | 10.0 | 57 s | 0.010 $ | 7086 |
| Placebo | zai-glm-5-3 | 48 | 3 | 94 % | 9.8 | 100 % | 441 | 1.6 % | 0.7 % | 1 % | 2.6 | 14 s | 0.009 $ | 4915 |
| Placebo | Tous | 96 | 4 | 94 % | 12.0 | 100 % | 1080 | 3.3 % | 1.5 % | 1 % | 6.3 | 36 s | 0.010 $ | 6001 |
| Fact-checking seul | mistral-large-4 | 48 | 3 | 94 % | 16.9 | 100 % | 762 | 0.5 % | 1.4 % | 5 % | 12.5 | 119 s | 0.021 $ | 14063 |
| Fact-checking seul | zai-glm-5-3 | 48 | 0 | 100 % | 11.9 | 100 % | 573 | 0.9 % | 0.7 % | 15 % | 6.3 | 47 s | 0.036 $ | 12164 |
| Fact-checking seul | Tous | 96 | 3 | 97 % | 14.4 | 100 % | 1335 | 0.7 % | 1.1 % | 9 % | 9.4 | 83 s | 0.029 $ | 13083 |
| Cadre complet | mistral-large-4 | 48 | 1 | 98 % | 17.1 | 100 % | 805 | 1.0 % | 1.4 % | 9 % | 15.5 | 160 s | 0.030 $ | 14998 |
| Cadre complet | zai-glm-5-3 | 48 | 0 | 100 % | 9.0 | 100 % | 431 | 0.9 % | 1.2 % | 38 % | 9.0 | 68 s | 0.047 $ | 12052 |
| Cadre complet | Tous | 96 | 1 | 99 % | 13.0 | 100 % | 1236 | 1.0 % | 1.3 % | 19 % | 12.2 | 114 s | 0.038 $ | 13510 |

## Écarts entre bras (IC 95 % par bootstrap sur les questions)

Unité : cellule question × modèle (moyenne des répétitions). Les essais en erreur API sont exclus.

| Indicateur | Comparaison | Écart | IC 95 % |
|:--|:--|--:|:--|
| Réponse aboutie (part) | Placebo − Sans cadre | +0.073 | [+0.000 ; +0.177] |
| Réponse aboutie (part) | Fact-checking seul − Placebo | +0.021 | [+0.000 ; +0.052] |
| Réponse aboutie (part) | Cadre complet − Placebo | +0.021 | [+0.000 ; +0.052] |
| Réponse aboutie (part) | Cadre complet − Fact-checking seul | +0.000 | [+0.000 ; +0.000] |
| Sources par réponse aboutie | Placebo − Sans cadre | +11.580 | [+9.649 ; +13.733] |
| Sources par réponse aboutie | Fact-checking seul − Placebo | +2.486 | [+1.708 ; +3.424] |
| Sources par réponse aboutie | Cadre complet − Placebo | +1.181 | [+0.122 ; +2.361] |
| Sources par réponse aboutie | Cadre complet − Fact-checking seul | -1.306 | [-2.035 ; -0.569] |
| Recherches par essai | Placebo − Sans cadre | +1.653 | [+0.635 ; +2.740] |
| Recherches par essai | Fact-checking seul − Placebo | +3.375 | [+2.472 ; +4.264] |
| Recherches par essai | Cadre complet − Placebo | +5.969 | [+4.844 ; +7.163] |
| Recherches par essai | Cadre complet − Fact-checking seul | +2.594 | [+1.611 ; +3.583] |
| Durée par essai (s) | Placebo − Sans cadre | +9.250 | [+3.170 ; +15.385] |
| Durée par essai (s) | Fact-checking seul − Placebo | +51.253 | [+40.128 ; +62.208] |
| Durée par essai (s) | Cadre complet − Placebo | +80.347 | [+70.052 ; +91.247] |
| Durée par essai (s) | Cadre complet − Fact-checking seul | +29.094 | [+21.944 ; +35.663] |
| Coût par essai ($) | Placebo − Sans cadre | +0.004 | [+0.003 ; +0.005] |
| Coût par essai ($) | Fact-checking seul − Placebo | +0.019 | [+0.017 ; +0.021] |
| Coût par essai ($) | Cadre complet − Placebo | +0.029 | [+0.026 ; +0.032] |
| Coût par essai ($) | Cadre complet − Fact-checking seul | +0.010 | [+0.008 ; +0.011] |
| Longueur (caractères) | Placebo − Sans cadre | +2111.134 | [+1706.938 ; +2536.405] |
| Longueur (caractères) | Fact-checking seul − Placebo | +7099.156 | [+6550.885 ; +7663.278] |
| Longueur (caractères) | Cadre complet − Placebo | +7546.274 | [+7140.267 ; +7940.219] |
| Longueur (caractères) | Cadre complet − Fact-checking seul | +447.118 | [-87.455 ; +852.931] |
| Liens hors résultats (points de %) | Fact-checking seul − Placebo | -2.66 | [-4.29 ; -1.32] |
| Liens hors résultats (points de %) | Cadre complet − Placebo | -2.36 | [-4.18 ; -0.87] |
| Liens hors résultats (points de %) | Cadre complet − Fact-checking seul | +0.30 | [-0.31 ; +0.87] |
| Liens morts (points de %) | Fact-checking seul − Placebo | -0.36 | [-1.44 ; +0.47] |
| Liens morts (points de %) | Cadre complet − Placebo | -0.19 | [-1.37 ; +0.87] |
| Liens morts (points de %) | Cadre complet − Fact-checking seul | +0.17 | [-0.55 ; +0.86] |
| Pages ouvertes (points de %) | Fact-checking seul − Placebo | +7.97 | [+5.57 ; +10.57] |
| Pages ouvertes (points de %) | Cadre complet − Placebo | +17.38 | [+14.33 ; +20.60] |
| Pages ouvertes (points de %) | Cadre complet − Fact-checking seul | +9.41 | [+6.12 ; +12.97] |
