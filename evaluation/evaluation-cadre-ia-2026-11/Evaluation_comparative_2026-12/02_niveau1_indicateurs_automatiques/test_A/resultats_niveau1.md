# Résultats du niveau 1 (indicateurs automatiques)

Source : `..\..\..\Tests_serie_A_ablation` ; 360 essais finaux ; graine 20261125 ; 4000 tirages bootstrap.
Généré par `calcul_niveau1_v3.py` ; définitions dans `methode_niveau1.md` (évaluation 2026-11). Coût = jetons + recherches × 0.03 $.

## Par bras et par modèle

| Bras | Modèle | Essais | Erreurs API | Abouties | Sources / réponse | Réponses sourcées | Liens cités | Hors résultats | Morts | Pages ouvertes | Recherches / essai | Durée / essai | Coût / essai | Longueur |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| P1 | mistral-large-4 | 36 | 0 | 92 % | 11.8 | 100 % | 389 | 7.2 % | 1.8 % | 8 % | 10.4 | 70 s | 0.320 $ | 6120 |
| P1 | zai-glm-5-3 | 36 | 0 | 100 % | 9.2 | 100 % | 331 | 2.1 % | 1.8 % | 1 % | 2.6 | 17 s | 0.089 $ | 4798 |
| P1 | Tous | 72 | 0 | 96 % | 10.4 | 100 % | 720 | 4.9 % | 1.8 % | 5 % | 6.5 | 43 s | 0.204 $ | 5430 |
| P2 | mistral-large-4 | 36 | 0 | 100 % | 14.4 | 100 % | 520 | 7.9 % | 1.7 % | 2 % | 9.6 | 76 s | 0.301 $ | 7089 |
| P2 | zai-glm-5-3 | 36 | 0 | 100 % | 10.4 | 100 % | 374 | 2.1 % | 1.6 % | 0 % | 2.7 | 21 s | 0.095 $ | 5148 |
| P2 | Tous | 72 | 0 | 100 % | 12.4 | 100 % | 894 | 5.5 % | 1.7 % | 1 % | 6.2 | 48 s | 0.198 $ | 6118 |
| R | mistral-large-4 | 36 | 1 | 94 % | 17.1 | 100 % | 581 | 3.1 % | 2.1 % | 15 % | 15.2 | 105 s | 0.469 $ | 8846 |
| R | zai-glm-5-3 | 36 | 0 | 100 % | 9.4 | 100 % | 339 | 0.3 % | 1.5 % | 34 % | 7.6 | 37 s | 0.243 $ | 6212 |
| R | Tous | 72 | 1 | 97 % | 13.1 | 100 % | 920 | 2.1 % | 1.8 % | 22 % | 11.4 | 71 s | 0.356 $ | 7492 |
| R+ | mistral-large-4 | 36 | 0 | 97 % | 16.0 | 100 % | 560 | 1.4 % | 0.9 % | 29 % | 18.7 | 173 s | 0.585 $ | 12298 |
| R+ | zai-glm-5-3 | 36 | 0 | 100 % | 8.9 | 100 % | 321 | 0.0 % | 1.9 % | 44 % | 8.6 | 60 s | 0.286 $ | 9391 |
| R+ | Tous | 72 | 0 | 99 % | 12.4 | 100 % | 881 | 0.9 % | 1.2 % | 34 % | 13.6 | 116 s | 0.435 $ | 10824 |
| FC | mistral-large-4 | 36 | 0 | 100 % | 17.8 | 100 % | 639 | 2.7 % | 1.9 % | 3 % | 13.1 | 159 s | 0.417 $ | 14360 |
| FC | zai-glm-5-3 | 36 | 1 | 97 % | 11.8 | 100 % | 412 | 0.7 % | 1.7 % | 15 % | 5.9 | 56 s | 0.212 $ | 11922 |
| FC | Tous | 72 | 1 | 99 % | 14.8 | 100 % | 1051 | 1.9 % | 1.8 % | 8 % | 9.5 | 108 s | 0.315 $ | 13158 |

## Écarts entre bras (IC 95 % par bootstrap sur les questions)

Unité : cellule question × modèle (moyenne des répétitions). Les essais en erreur API sont exclus.

| Indicateur | Comparaison | Écart | IC 95 % |
|:--|:--|--:|:--|
| Réponse aboutie (part) | P2 − P1 | +0.042 | [+0.000 ; +0.097] |
| Réponse aboutie (part) | R − P1 | +0.028 | [+0.000 ; +0.083] |
| Réponse aboutie (part) | R+ − P1 | +0.028 | [-0.028 ; +0.097] |
| Réponse aboutie (part) | FC − P1 | +0.042 | [+0.000 ; +0.111] |
| Réponse aboutie (part) | R − FC | -0.014 | [-0.042 ; +0.000] |
| Réponse aboutie (part) | R+ − FC | -0.014 | [-0.042 ; +0.000] |
| Réponse aboutie (part) | FC − P2 | +0.000 | [+0.000 ; +0.000] |
| Sources par réponse aboutie | P2 − P1 | +1.771 | [+0.757 ; +2.806] |
| Sources par réponse aboutie | R − P1 | +2.646 | [+1.361 ; +3.986] |
| Sources par réponse aboutie | R+ − P1 | +1.778 | [+1.007 ; +2.604] |
| Sources par réponse aboutie | FC − P1 | +4.090 | [+3.181 ; +5.035] |
| Sources par réponse aboutie | R − FC | -1.444 | [-2.576 ; -0.222] |
| Sources par réponse aboutie | R+ − FC | -2.312 | [-3.049 ; -1.611] |
| Sources par réponse aboutie | FC − P2 | +2.319 | [+1.319 ; +3.278] |
| Recherches par essai | P2 − P1 | -0.333 | [-1.556 ; +0.750] |
| Recherches par essai | R − P1 | +5.167 | [+4.236 ; +6.194] |
| Recherches par essai | R+ − P1 | +7.125 | [+5.583 ; +8.847] |
| Recherches par essai | FC − P1 | +3.160 | [+2.389 ; +3.861] |
| Recherches par essai | R − FC | +2.007 | [+1.056 ; +3.083] |
| Recherches par essai | R+ − FC | +3.965 | [+2.542 ; +5.597] |
| Recherches par essai | FC − P2 | +3.493 | [+2.792 ; +4.167] |
| Durée par essai (s) | P2 − P1 | +5.347 | [-4.583 ; +15.139] |
| Durée par essai (s) | R − P1 | +28.972 | [+20.389 ; +37.625] |
| Durée par essai (s) | R+ − P1 | +73.333 | [+60.125 ; +88.264] |
| Durée par essai (s) | FC − P1 | +65.493 | [+54.826 ; +77.285] |
| Durée par essai (s) | R − FC | -36.521 | [-48.694 ; -25.667] |
| Durée par essai (s) | R+ − FC | +7.840 | [-3.674 ; +19.646] |
| Durée par essai (s) | FC − P2 | +60.146 | [+49.556 ; +72.465] |
| Coût par essai ($) | P2 − P1 | -0.006 | [-0.043 ; +0.026] |
| Coût par essai ($) | R − P1 | +0.161 | [+0.133 ; +0.193] |
| Coût par essai ($) | R+ − P1 | +0.231 | [+0.182 ; +0.284] |
| Coût par essai ($) | FC − P1 | +0.114 | [+0.090 ; +0.136] |
| Coût par essai ($) | R − FC | +0.047 | [+0.016 ; +0.080] |
| Coût par essai ($) | R+ − FC | +0.117 | [+0.072 ; +0.170] |
| Coût par essai ($) | FC − P2 | +0.121 | [+0.099 ; +0.142] |
| Longueur (caractères) | P2 − P1 | +584.285 | [+194.458 ; +919.125] |
| Longueur (caractères) | R − P1 | +2023.278 | [+1773.139 ; +2285.750] |
| Longueur (caractères) | R+ − P1 | +5249.847 | [+4640.903 ; +5833.993] |
| Longueur (caractères) | FC − P1 | +7604.292 | [+7219.354 ; +8069.500] |
| Longueur (caractères) | R − FC | -5581.014 | [-6055.833 ; -5129.097] |
| Longueur (caractères) | R+ − FC | -2354.444 | [-3005.090 ; -1715.944] |
| Longueur (caractères) | FC − P2 | +7020.007 | [+6544.722 ; +7523.778] |
| Liens hors résultats (points de %) | P2 − P1 | +0.62 | [-1.11 ; +2.06] |
| Liens hors résultats (points de %) | R − P1 | -2.80 | [-6.56 ; -0.06] |
| Liens hors résultats (points de %) | R+ − P1 | -3.95 | [-7.38 ; -1.56] |
| Liens hors résultats (points de %) | FC − P1 | -2.96 | [-6.34 ; -0.44] |
| Liens hors résultats (points de %) | R − FC | +0.16 | [-0.95 ; +1.48] |
| Liens hors résultats (points de %) | R+ − FC | -0.99 | [-1.86 ; -0.21] |
| Liens hors résultats (points de %) | FC − P2 | -3.58 | [-7.74 ; -0.82] |
| Liens morts (points de %) | P2 − P1 | -0.13 | [-1.65 ; +1.15] |
| Liens morts (points de %) | R − P1 | +0.04 | [-1.10 ; +1.22] |
| Liens morts (points de %) | R+ − P1 | -0.56 | [-1.45 ; +0.61] |
| Liens morts (points de %) | FC − P1 | +0.00 | [-1.24 ; +0.97] |
| Liens morts (points de %) | R − FC | +0.04 | [-0.96 ; +1.08] |
| Liens morts (points de %) | R+ − FC | -0.56 | [-1.61 ; +0.95] |
| Liens morts (points de %) | FC − P2 | +0.13 | [-0.64 ; +0.96] |
| Pages ouvertes (points de %) | P2 − P1 | -4.02 | [-9.26 ; -0.25] |
| Pages ouvertes (points de %) | R − P1 | +16.60 | [+9.21 ; +24.69] |
| Pages ouvertes (points de %) | R+ − P1 | +29.14 | [+21.56 ; +38.07] |
| Pages ouvertes (points de %) | FC − P1 | +2.76 | [-2.71 ; +6.98] |
| Pages ouvertes (points de %) | R − FC | +13.84 | [+9.72 ; +19.27] |
| Pages ouvertes (points de %) | R+ − FC | +26.38 | [+19.90 ; +34.02] |
| Pages ouvertes (points de %) | FC − P2 | +6.78 | [+5.16 ; +8.59] |

## Part du gain obtenue (hypothèse H1)

Part = (X − Base) / (Ref − Base), sur le taux de liens poolé ; 1 = tout le gain de Ref, 0 = aucun.
Rapport de coût = coût moyen par essai de X / coût moyen par essai de Ref. IC 95 % : bootstrap sur les questions.

| Indicateur | X | Base | Ref | Valeur | IC 95 % |
|:--|:--|:--|:--|--:|:--|
| Part du gain — Liens hors résultats | R | P1 | FC | 0.95 | [-0.03 ; 1.65] |
| Part du gain — Pages ouvertes | R | P1 | FC | 6.02 | [-33.21 ; 55.02] |
| Rapport de coût par essai | R | — | FC | 1.15 | [1.05 ; 1.25] |
| Part du gain — Liens hors résultats | R+ | P1 | FC | 1.34 | [1.05 ; 3.40] |
| Part du gain — Pages ouvertes | R+ | P1 | FC | 10.56 | [-79.85 ; 89.96] |
| Rapport de coût par essai | R+ | — | FC | 1.37 | [1.22 ; 1.53] |
