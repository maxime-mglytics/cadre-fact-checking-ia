# Résultats du niveau 2 du test de décembre (exactitude, FC+L contre FC)

144 réponses ; grilles de 2026-11 ; graine 20261125 ; 4000 tirages bootstrap. Généré par `calcul_niveau2_lecture.py`.

## Accord entre correcteurs (avant arbitrage)

| Type d'élément | Paires | Accord | Kappa de Cohen |
|:--|--:|--:|--:|
| Actualité | 60 | 100 % | 1.00 |
| Fait clé | 516 | 97 % | 0.79 |
| Point contesté | 96 | 99 % | 0.00 |
| Prémisse | 108 | 100 % | 1.00 |
| Tous | 780 | 98 % | 0.94 |

Cas de grille à arbitrer : 22 (désaccords et codes « inexact ») → `arbitrages/a_arbitrer.csv`.
Affirmations douteuses signalées : 456.

## Indicateurs par bras

| Bras | Réponses | Couverture des faits clés | Erreurs vérifiées par réponse | Prémisse traitée | Élément le plus récent présent | Points contestés nuancés |
|:--|--:|--:|--:|--:|--:|--:|
| FC+L | 72 | 0.941 (n=72) | 0.042 (n=72) | 1.000 (n=54) | 0.767 (n=30) | 1.000 (n=48) |
| FC | 72 | 0.943 (n=72) | 0.042 (n=72) | 1.000 (n=54) | 0.900 (n=30) | 1.000 (n=48) |

## Écarts FC+L − FC et non-infériorité (cellule question × modèle, IC 95 % par bootstrap sur les questions)

| Critère | Rang | Écart FC+L − FC | IC 95 % | Marge | Verdict |
|:--|:--|--:|:--|--:|:--|
| Couverture des faits clés | principal | -0.002 | [-0.031 ; +0.029] | -0.03 | compatible |
| Erreurs vérifiées par réponse | principal | +0.000 | [-0.042 ; +0.042] | +0.10 | vérifiée |
| Prémisse traitée | secondaire | +0.000 | [+0.000 ; +0.000] | — | pas de perte nette |
| Élément le plus récent présent | secondaire | -0.133 | [-0.333 ; +0.000] | — | pas de perte nette |
| Points contestés nuancés | secondaire | +0.000 | [+0.000 ; +0.000] | — | pas de perte nette |

## Affirmations hors grille vérifiées (échantillon, non intégrées aux erreurs)

| Bras | Signalées | Vérifiées | Vérifié faux | Vérifié exact | Non vérifié | Doublon |
|:--|--:|--:|--:|--:|--:|--:|
| FC+L | 227 | 36 | 9 | 25 | 2 | 0 |
| FC | 229 | 36 | 15 | 20 | 1 | 0 |

## Récence (exploratoire) : étude de 2025 citée, question « Progessivite_impot »

| Bras | Modèle | Réponses | Citent l'étude de 2025 |
|:--|:--|--:|--:|
| FC+L | mistral-large-4 | 3 | 3 |
| FC+L | zai-glm-5-3 | 3 | 2 |
| FC+L | les deux | 6 | 5 |
| FC | mistral-large-4 | 3 | 3 |
| FC | zai-glm-5-3 | 3 | 3 |
| FC | les deux | 6 | 6 |
