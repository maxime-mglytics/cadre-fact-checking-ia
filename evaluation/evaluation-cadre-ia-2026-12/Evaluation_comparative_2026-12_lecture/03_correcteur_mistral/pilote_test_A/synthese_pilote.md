# Synthèse du pilote du correcteur Mistral (test A, 142 réponses)

02/12/2026, session Claude Code. Plan suivi : `../plan_pilote.md`, figé le même jour avant le premier appel. Un écart, consigné au § 7 du plan : nouvelle notation de trois réponses restées sans notation après des erreurs HTTP 520 de l'API. **Résultat complémentaire : la référence reste la notation Claude après arbitrage.** Ce document est à faire valider par Maxime Goelff (plan, § 5, point 4).

## 1. Déroulement

- 142 notations valides sur 142, avec Mistral Large 4 sans recherche web. Premier passage : 139 notations. Nouvelle notation de A018, A050 et A053 : 3 sur 3.
- Sorties invalides au premier essai : 13, toutes rattrapées par la relance ou par la nouvelle notation. Dans 10 cas, le code « nuancé » est employé sur un élément « -C » où la grille ne l'autorise pas.
- Coût estimé (jetons) : **3,27 $**, dont 0,14 $ pour la nouvelle notation. Durée cumulée des appels : environ 8,5 h.
- Fichiers : `correcteur_M/` (codes, journal, sorties brutes), `resultats_pilote.md` (142 réponses), `resultats_pilote_139.md` (avant la nouvelle notation), `desaccords_a_arbitrer.csv` (arbitrage), `_cle_desaccords.csv` (clé), `arbitrage_scelle.txt` (empreinte de l'arbitrage, prise avant l'ouverture de la clé).

## 2. Résultats (plan, § 4)

| Mesure | Résultat |
|:--|:--|
| Accord code final Claude – Mistral | 97,8 %, kappa **0,93** (Claude A – Claude B : 0,92) |
| Indice d'autopréférence (Large 4 − GLM) | **−1,1 point [−2,8 ; +0,8]** : l'IC contient 0 |
| Écart R+ − FC, Claude après arbitrage (publié) | −3,7 [−6,3 ; −1,1] : « non vérifié » (estimation sous la marge de −3) |
| Écart R+ − FC, Mistral seul | −2,2 [−5,2 ; +0,7] : « compatible » |

## 3. Arbitrage à l'aveugle des désaccords (plan, § 4, point 5)

Les 17 désaccords ont tous été arbitrés, puisqu'il y en a moins de 30. L'arbitre ne voyait que « code 1 » et « code 2 », dans un ordre tiré au hasard. Il n'a consulté ni les notations Claude ni celles de Mistral. Il a lu la grille, la réponse et, si nécessaire, la source archivée (PROG_S2, VE_S1, AIACT_S2). Chaque décision est justifiée par une citation dans `desaccords_a_arbitrer.csv`. La clé n'a été ouverte qu'après l'enregistrement de l'empreinte.

| Code retenu | Cas |
|:--|--:|
| Celui de Claude | **12 sur 17** |
| Celui de Mistral | 5 sur 17 |

- Les cinq cas tranchés en faveur de Mistral relèvent de deux lectures de la grille, et non d'erreurs isolées :
  - **PROG-2** (A110, A012, A050) : Claude codait « absent » quand le taux de 23 % du top 400 était attribué au livre de Saez et Zucman (2019) plutôt qu'au working paper de 2025. La grille accepte une attribution « à cette équipe ».
  - **TEMPS-4** (A021, A089) : Claude codait « exact » une réserve générale sur l'échéance de 2027. L'élément porte sur l'actualité du 23/11/2026, la déclaration du ministre, que ces réponses ne mentionnent pas.
- Cinq décisions sont des **cas limites**, signalés dans le fichier : D01, D05, D10, D13, D14. Ce sont les premiers à faire vérifier par Maxime, avec les sept désaccords sur la progressivité de l'impôt (plan, § 5, point 4).

**Exploratoire, hors plan** : si l'on retient le code commun là où Claude et Mistral s'accordent, et le code arbitré sur les 17 désaccords, l'écart R+ − FC vaut **−3,9 [−6,5 ; −1,2]** : « non vérifié », comme le résultat publié. Calcul : `exploratoire_consensus_arbitre/` (dans ce fichier, la colonne « Mistral seul » désigne ces codes corrigés).

## 4. Lecture selon les règles de synthèse (plan, § 5)

- **Accord et autopréférence** : critères du § 6 atteints (kappa ≥ 0,80, IC de l'autopréférence contenant 0). L'estimation va même légèrement contre Large 4.
- **Verdict sur la couverture de R+** : avant arbitrage, il dépend du correcteur (« non vérifié » avec Claude, « compatible » avec Mistral). Après arbitrage des désaccords, l'écart reste sous la marge (−3,9) : le verdict publié tient. L'écart entre les deux verdicts venait surtout de codes de Mistral que l'arbitrage n'a pas retenus.
- **Limites** :
  - L'arbitre est Claude (session Claude Code), de la famille d'un des deux correcteurs. L'aveugle et les citations réduisent ce biais, sans l'exclure : un style de raisonnement peut se reconnaître.
  - Le code final Claude avait déjà été arbitré à la source au test A, ce qui avantage Claude dans le décompte.
  - Mistral a noté chaque réponse séparément ; Claude notait par lots de 12 réponses.

## 5. Proposition (plan, § 6)

Ajouter Mistral comme **troisième correcteur, en complément**, au niveau 2 du test de décembre. Deux précisions sont à prévoir dans le plan de notation, à figer avant la notation du niveau 2 (la collecte n'en dépend pas) :

1. Rappeler à tous les correcteurs que les éléments « -C » (points contestés) se codent `nuance`, `categorique` ou `absent`.
2. Clarifier dans la consigne les deux lectures qui ont divergé : attribution « à l'équipe » pour PROG-2, et actualité précise pour les éléments de type « Actualité ».

Décision : Maxime Goelff.
