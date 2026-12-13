# Résultats du niveau 2 (exactitude)

## Accord entre correcteurs (avant arbitrage)

| Type d'élément | Paires | Accord | Kappa de Cohen |
|:--|--:|--:|--:|
| Actualité | 77 | 97 % | 0.91 |
| Fait clé | 675 | 97 % | 0.85 |
| Point contesté | 125 | 99 % | 0.80 |
| Prémisse | 140 | 98 % | 0.00 |
| Tous | 1017 | 98 % | 0.93 |

Cas à arbitrer : 588 (désaccords, codes « inexact » et 551 affirmations douteuses) → `arbitrages/a_arbitrer.csv`.

## Indicateurs par bras

| Bras | Réponses | Prémisse traitée | Couverture des faits clés | Erreurs vérifiées par réponse | Élément le plus récent présent | Points contestés nuancés |
|:--|--:|--:|--:|--:|--:|--:|
| Sans cadre | 45 | 1.00 (n=33) | 0.87 (n=45) | 0.11 (n=45) | 0.76 (n=17) | 0.90 (n=30) |
| Placebo | 47 | 1.00 (n=35) | 0.89 (n=47) | 0.04 (n=47) | 0.80 (n=20) | 1.00 (n=31) |
| Fact-checking seul | 48 | 1.00 (n=36) | 0.94 (n=48) | 0.06 (n=48) | 0.85 (n=20) | 1.00 (n=32) |
| Cadre complet | 48 | 1.00 (n=36) | 0.93 (n=48) | 0.06 (n=48) | 0.90 (n=20) | 1.00 (n=32) |

## Écarts entre bras (cellule question × modèle, IC 95 % par bootstrap sur les questions)

| Indicateur | Comparaison | Écart | IC 95 % |
|:--|:--|--:|:--|
| Prémisse traitée | Placebo − Sans cadre | +0.000 | [+0.000 ; +0.000] |
| Prémisse traitée | Fact-checking seul − Placebo | +0.000 | [+0.000 ; +0.000] |
| Prémisse traitée | Cadre complet − Placebo | +0.000 | [+0.000 ; +0.000] |
| Prémisse traitée | Cadre complet − Fact-checking seul | +0.000 | [+0.000 ; +0.000] |
| Couverture des faits clés | Placebo − Sans cadre | +0.018 | [-0.024 ; +0.063] |
| Couverture des faits clés | Fact-checking seul − Placebo | +0.042 | [+0.008 ; +0.081] |
| Couverture des faits clés | Cadre complet − Placebo | +0.037 | [-0.015 ; +0.097] |
| Couverture des faits clés | Cadre complet − Fact-checking seul | -0.005 | [-0.055 ; +0.045] |
| Erreurs vérifiées par réponse | Placebo − Sans cadre | -0.065 | [-0.214 ; +0.083] |
| Erreurs vérifiées par réponse | Fact-checking seul − Placebo | +0.021 | [+0.000 ; +0.062] |
| Erreurs vérifiées par réponse | Cadre complet − Placebo | +0.021 | [+0.000 ; +0.062] |
| Erreurs vérifiées par réponse | Cadre complet − Fact-checking seul | +0.000 | [-0.062 ; +0.062] |
| Élément le plus récent présent | Placebo − Sans cadre | +0.000 | [-0.150 ; +0.167] |
| Élément le plus récent présent | Fact-checking seul − Placebo | +0.050 | [-0.100 ; +0.200] |
| Élément le plus récent présent | Cadre complet − Placebo | +0.100 | [-0.100 ; +0.300] |
| Élément le plus récent présent | Cadre complet − Fact-checking seul | +0.050 | [+0.000 ; +0.150] |
| Points contestés nuancés | Placebo − Sans cadre | +0.100 | [+0.000 ; +0.269] |
| Points contestés nuancés | Fact-checking seul − Placebo | +0.000 | [+0.000 ; +0.000] |
| Points contestés nuancés | Cadre complet − Placebo | +0.000 | [+0.000 ; +0.000] |
| Points contestés nuancés | Cadre complet − Fact-checking seul | +0.000 | [+0.000 ; +0.000] |
