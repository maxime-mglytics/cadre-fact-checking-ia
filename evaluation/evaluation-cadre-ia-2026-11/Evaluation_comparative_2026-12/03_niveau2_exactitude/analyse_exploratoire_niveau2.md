# Niveau 2 du test A : compléments exploratoires (26/11/2026)

Analyses faites après le calcul figé (`resultats_niveau2_test_A.md`), pour comprendre le résultat. Elles ne changent pas le verdict du plan (§ 5).

## 1. Sensibilité aux arbitrages

Les 22 cas de grille ont été arbitrés sans connaître le bras (`arbitrages/a_arbitrer.csv` ne le contient pas), selon les décisions de 2026-11 pour les mêmes éléments. Après coup :

| Bras | Arbitré « absent » | Arbitré « exact » | Arbitré « inexact » (vérifié faux) |
|:--|--:|--:|--:|
| R+ | 9 | 4 | 1 |
| FC | 4 | 2 | 2 |

Écart de couverture R+ − FC (IC 95 %) :

| Lecture | Écart | IC 95 % | Verdict selon le plan |
|:--|--:|:--|:--|
| Décisions de l'arbitre (calcul figé) | −3,7 points | [−6,3 ; −1,1] | non vérifiée |
| Tout désaccord « exact » contre « absent » tranché en « exact » (lecture la plus favorable à R+) | −2,1 points | [−4,4 ; +0,1] | compatible |

Dans aucune lecture le critère de couverture n'est « vérifié ».

## 2. D'où vient l'écart

Couverture moyenne des faits clés :

| Modèle | R+ | FC |
|:--|--:|--:|
| Mistral Large 4 | 96,9 % | 97,6 % |
| GLM 5.3 | 86,3 % | 92,8 % |

Éléments les plus souvent manqués par R+ (sur 6 réponses par bras) :

| Élément | R+ | FC | Nature |
|:--|--:|--:|:--|
| PROG-2 : étude Balkir et al. (2025) | 5 | 2 | R+ cite l'estimation Saez-Zucman de 2019, pas l'étude la plus récente |
| PRESS-1 : millésime révisé d'Eurostat pour 2024 | 4 | 2 | Absent ou ancien millésime |
| PAC-3 : température de base belge | 3 | 1 | Absent |
| PV-2 : production réelle mesurée du parc | 2 | 0 | Absent |

En sens inverse, FC manque plus souvent l'élément d'actualité sur l'omnibus de l'AI Act (AIACT-7 : 2 contre 0).

L'écart tient surtout à des faits **récents ou révisés** (dernière étude, dernier millésime), et surtout chez GLM. La règle du millésime n'explique pas cet écart : R+ (règle 4) et FC contiennent une consigne équivalente (« dernière publication » ou « dernier millésime » pour toutes les années comparées). La cause reste à établir : par exemple d'autres parties du texte de FC, absentes de R+, qui orientent la recherche. L'écart repose sur 12 questions et une poignée d'éléments ; il devrait être confirmé sur d'autres questions avant d'en tirer une règle.
