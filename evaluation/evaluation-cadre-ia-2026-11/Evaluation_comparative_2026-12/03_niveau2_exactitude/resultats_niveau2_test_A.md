# Résultats du niveau 2 du test A (exactitude, R+ contre FC)

142 réponses ; grilles de 2026-11 ; graine 20261125 ; 4000 tirages bootstrap. Généré par `calcul_niveau2_test_A.py`.

## Accord entre correcteurs (avant arbitrage)

| Type d'élément | Paires | Accord | Kappa de Cohen |
|:--|--:|--:|--:|
| Actualité | 59 | 92 % | 0.54 |
| Fait clé | 509 | 97 % | 0.81 |
| Point contesté | 95 | 100 % | 1.00 |
| Prémisse | 106 | 100 % | 1.00 |
| Tous | 769 | 98 % | 0.92 |

Cas de grille à arbitrer : 22 (désaccords et codes « inexact ») → `arbitrages/a_arbitrer.csv`.
Affirmations douteuses signalées : 433.

## Indicateurs par bras

| Bras | Réponses | Couverture des faits clés | Erreurs vérifiées par réponse | Prémisse traitée | Élément le plus récent présent | Points contestés nuancés |
|:--|--:|--:|--:|--:|--:|--:|
| R+ | 71 | 0.915 (n=71) | 0.014 (n=71) | 1.000 (n=53) | 0.897 (n=29) | 1.000 (n=48) |
| FC | 71 | 0.952 (n=71) | 0.028 (n=71) | 1.000 (n=53) | 0.867 (n=30) | 1.000 (n=47) |

## Écarts R+ − FC et non-infériorité (cellule question × modèle, IC 95 % par bootstrap sur les questions)

| Critère | Rang | Écart R+ − FC | IC 95 % | Marge | Verdict |
|:--|:--|--:|:--|--:|:--|
| Couverture des faits clés | principal | -0.037 | [-0.063 ; -0.011] | -0.03 | non vérifiée |
| Erreurs vérifiées par réponse | principal | -0.014 | [-0.042 ; +0.000] | +0.10 | vérifiée |
| Prémisse traitée | secondaire | +0.000 | [+0.000 ; +0.000] | — | pas de perte nette |
| Élément le plus récent présent | secondaire | +0.033 | [-0.100 ; +0.200] | — | pas de perte nette |
| Points contestés nuancés | secondaire | +0.000 | [+0.000 ; +0.000] | — | pas de perte nette |
