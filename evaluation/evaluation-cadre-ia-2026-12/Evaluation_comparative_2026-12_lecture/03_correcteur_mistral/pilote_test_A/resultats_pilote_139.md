# Pilote du correcteur Mistral : accord avec Claude et effet sur les conclusions

142 réponses du test A (R+ et FC) ; codes Mistral manquants : 17. Graine 20261125, 4000 tirages. Généré par `accord_mistral.py`. **Résultat complémentaire : la référence reste la notation Claude après arbitrage.**

## 1. Accord sur les codes de grille

| Paire | Paires de codes | Accord | Kappa |
|:--|--:|--:|--:|
| Claude A – Claude B (rappel) | 769 | 97.5 % | 0.92 |
| Claude A – Mistral | 752 | 97.1 % | 0.91 |
| Claude B – Mistral | 752 | 98.1 % | 0.94 |
| Claude final – Mistral | 752 | 97.9 % | 0.93 |

## 2. Couverture des faits clés

| Bras | Modèle | Réponses | Claude (final) | Mistral |
|:--|:--|--:|--:|--:|
| R+ | Large 4 | 35 | 96.9 % | 95.3 % |
| R+ | GLM 5.3 | 36 | 86.3 % | 88.3 % |
| FC | Large 4 | 36 | 97.6 % | 97.6 % |
| FC | GLM 5.3 | 35 | 92.8 % | 91.5 % |

## 3. Écart R+ − FC sur la couverture (points, IC 95 %)

| Correcteur | Écart R+ − FC |
|:--|--:|
| Claude, après arbitrage (référence publiée) | -3.7 [-6.3 ; -1.1] |
| Claude A seul | -2.4 [-4.5 ; -0.3] |
| Claude B seul | -3.6 [-6.1 ; -1.2] |
| Mistral seul | -2.6 [-5.5 ; +0.3] |

## 4. Indice d'autopréférence

| Mesure | Points [IC 95 %] |
|:--|--:|
| Mistral − Claude, réponses de Large 4 | -0.8 [-1.9 ; +0.0] |
| Mistral − Claude, réponses de GLM 5.3 | +0.1 [-1.4 ; +1.5] |
| Différence (Large 4 − GLM) | -0.8 [-2.3 ; +0.9] |

Lecture (plan_pilote.md, § 4) : une différence positive dont l'IC exclut 0 indique que Mistral note plus favorablement les réponses de son propre modèle que Claude ne le fait.

Désaccords Claude final – Mistral sur les codes de grille : 16.
Échantillon tiré pour arbitrage à l'aveugle : 16 → `desaccords_a_arbitrer.csv` (clé : `_cle_desaccords.csv`, à ne pas ouvrir avant la fin de l'arbitrage).
