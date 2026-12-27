# Résultats du niveau 1 (indicateurs automatiques)

Source : `..\..\..\Tests_serie_lecture_2026-12` ; 225 essais finaux ; graine 20261125 ; 4000 tirages bootstrap.
Généré par `calcul_niveau1_v3.py` ; définitions dans `methode_niveau1.md` (évaluation 2026-11). Coût = jetons + recherches × 0.03 $.

## Par bras et par modèle

| Bras | Modèle | Essais | Erreurs API | Abouties | Sources / réponse | Réponses sourcées | Liens cités | Hors résultats | Morts | Pages ouvertes | Recherches / essai | Durée / essai | Coût / essai | Longueur |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| FC | mistral-large-4 | 38 | 2 | 95 % | 17.8 | 100 % | 642 | 2.6 % | 2.0 % | 5 % | 11.7 | 155 s | 0.375 $ | 14549 |
| FC | zai-glm-5-3 | 38 | 2 | 95 % | 11.7 | 100 % | 420 | 0.7 % | 1.2 % | 11 % | 5.5 | 43 s | 0.196 $ | 11501 |
| FC | Tous | 76 | 4 | 95 % | 14.8 | 100 % | 1062 | 1.9 % | 1.7 % | 8 % | 8.6 | 99 s | 0.286 $ | 13025 |
| FC+M | mistral-large-4 | 36 | 0 | 100 % | 15.9 | 100 % | 571 | 3.0 % | 1.6 % | 12 % | 14.5 | 150 s | 0.457 $ | 13557 |
| FC+M | zai-glm-5-3 | 38 | 2 | 95 % | 11.5 | 100 % | 413 | 1.0 % | 1.7 % | 17 % | 6.1 | 41 s | 0.215 $ | 11480 |
| FC+M | Tous | 74 | 2 | 97 % | 13.7 | 100 % | 984 | 2.1 % | 1.6 % | 14 % | 10.2 | 94 s | 0.332 $ | 12519 |
| FC+L | mistral-large-4 | 36 | 0 | 100 % | 15.2 | 100 % | 547 | 2.9 % | 1.8 % | 27 % | 18.1 | 163 s | 0.566 $ | 13881 |
| FC+L | zai-glm-5-3 | 39 | 3 | 92 % | 9.5 | 100 % | 343 | 0.3 % | 0.3 % | 43 % | 8.0 | 52 s | 0.271 $ | 10836 |
| FC+L | Tous | 75 | 3 | 96 % | 12.4 | 100 % | 890 | 1.9 % | 1.2 % | 33 % | 12.8 | 105 s | 0.413 $ | 12359 |

## Écarts entre bras (IC 95 % par bootstrap sur les questions)

Unité : cellule question × modèle (moyenne des répétitions). Les essais en erreur API sont exclus.

| Indicateur | Comparaison | Écart | IC 95 % |
|:--|:--|--:|:--|
| Réponse aboutie (part) | FC+M − FC | +0.000 | [+0.000 ; +0.000] |
| Réponse aboutie (part) | FC+L − FC | +0.000 | [+0.000 ; +0.000] |
| Sources par réponse aboutie | FC+M − FC | -1.083 | [-2.417 ; +0.097] |
| Sources par réponse aboutie | FC+L − FC | -2.389 | [-3.111 ; -1.653] |
| Recherches par essai | FC+M − FC | +1.389 | [+0.486 ; +2.278] |
| Recherches par essai | FC+L − FC | +4.292 | [+3.236 ; +5.361] |
| Durée par essai (s) | FC+M − FC | -3.861 | [-12.792 ; +4.417] |
| Durée par essai (s) | FC+L − FC | +8.208 | [-8.458 ; +22.875] |
| Coût par essai ($) | FC+M − FC | +0.040 | [+0.013 ; +0.068] |
| Coût par essai ($) | FC+L − FC | +0.128 | [+0.095 ; +0.161] |
| Longueur (caractères) | FC+M − FC | -506.292 | [-1177.250 ; +109.431] |
| Longueur (caractères) | FC+L − FC | -666.569 | [-1312.528 ; +15.042] |
| Liens hors résultats (points de %) | FC+M − FC | +0.25 | [-0.85 ; +1.49] |
| Liens hors résultats (points de %) | FC+L − FC | +0.03 | [-1.17 ; +1.18] |
| Liens morts (points de %) | FC+M − FC | -0.07 | [-0.83 ; +0.87] |
| Liens morts (points de %) | FC+L − FC | -0.46 | [-1.17 ; +0.28] |
| Pages ouvertes (points de %) | FC+M − FC | +6.61 | [+2.21 ; +11.08] |
| Pages ouvertes (points de %) | FC+L − FC | +24.98 | [+17.64 ; +32.14] |
