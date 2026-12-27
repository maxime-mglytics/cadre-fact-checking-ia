# Correcteur Mistral, niveau 2 du test de décembre : accord avec Claude et robustesse des conclusions

144 réponses du test de décembre (FC+L et FC) ; codes Mistral manquants : 0. Graine 20261125, 4000 tirages. Généré par `accord_mistral_lecture.py`. **Résultat complémentaire : la référence reste la notation Claude après arbitrage.**

## 1. Accord sur les codes de grille

| Paire | Paires de codes | Accord | Kappa |
|:--|--:|--:|--:|
| Claude A – Claude B (rappel) | 780 | 97.9 % | 0.94 |
| Claude A – Mistral | 780 | 98.1 % | 0.94 |
| Claude B – Mistral | 780 | 98.6 % | 0.95 |
| Claude final – Mistral | 780 | 98.8 % | 0.96 |

## 2. Couverture des faits clés

| Bras | Modèle | Réponses | Claude (final) | Mistral |
|:--|:--|--:|--:|--:|
| FC+L | Large 4 | 36 | 96.6 % | 98.4 % |
| FC+L | GLM 5.3 | 36 | 91.5 % | 91.4 % |
| FC | Large 4 | 36 | 98.1 % | 96.7 % |
| FC | GLM 5.3 | 36 | 90.5 % | 91.0 % |

## 3. Écart FC+L − FC sur la couverture (points, IC 95 % ; marge de non-infériorité −3 pts)

| Correcteur | Écart FC+L − FC | Non-infériorité (borne basse > −3 pts) |
|:--|--:|:--|
| Claude, après arbitrage (référence) | -0.2 [-3.1 ; +2.9] | non vérifiée |
| Claude A seul | -0.3 [-3.1 ; +2.5] | non vérifiée |
| Claude B seul | -0.2 [-3.1 ; +3.3] | non vérifiée |
| Mistral seul | +1.1 [-2.1 ; +4.3] | vérifiée |

## 4. Indice d'autopréférence

| Mesure | Points [IC 95 %] |
|:--|--:|
| Mistral − Claude, réponses de Large 4 | +0.2 [-1.1 ; +1.5] |
| Mistral − Claude, réponses de GLM 5.3 | +0.2 [-1.0 ; +1.7] |
| Différence (Large 4 − GLM) | +0.0 [-1.2 ; +1.2] |

Lecture (plan_pilote.md, § 4) : une différence positive dont l'IC exclut 0 indique que Mistral note plus favorablement les réponses de son propre modèle que Claude ne le fait.

Désaccords Claude final – Mistral sur les codes de grille : 9.
